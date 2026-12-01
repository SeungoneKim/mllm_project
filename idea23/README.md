# Ideas 2 + 3: complementarity-aware evidence selection (midterm baseline)

Multi-page questions in MMLongBench-Doc usually need every one of their evidence pages (partition or composition,
Analysis 2), but a page retriever scores pages one at a time, and its top 5 holds all of them for only about half of
these questions. This folder holds the midterm baseline: one retrieve, select, read pipeline in which only the page
selector changes, so that set-level selectors can be compared with top-k under the same reader and page budget.

```
question ─▶ decompose (Qwen3-8B) ─▶ needs d_1..d_m
pages ─────▶ ColQwen2.5 ─▶ s(q, p), s(d_j, p), page vectors ─▶ selector (k pages) ─▶ Qwen2.5-VL-7B ─▶ answer ─▶ score
```

## Versions

One flag, `IDEA23_VERSION` (set by `pipeline.py --version`), chooses what the selector works with. The reader, its
prompt and the page budget k stay fixed, so every version hands the reader exactly k pages.

| version | unit | what the selector knows | own methods | idea |
|---|---|---|---|---|
| `v0` page | page | page scores of the question and of its needs | `coverage`, `coverage_beam` | 2 |
| `v1` page_mod | page | + the forms each need expects (Qwen3-8B, from the question only) and the forms on each page (layout detector) | `coverage_mod`, `coverage_mod_beam` | 2 + 3 at page level |
| `v2` evidence | element (text block, table, chart, figure, heading) | + element scores; per-form retrieval of elements; a VLM merges the retrieved elements into atomic facts (redundant copies, jointly necessary elements); coverage over facts | `elem_topk`, `elem_coverage`, `elem_coverage_mod`, `evidence` | 2 + 3 at evidence level |

```
v1:  need forms (Qwen3-8B) ──┐
     page forms (PP-DocLayoutV3) ─▶ coverage with a discount for pages of another form
v2:  pages ─▶ elements (PP-DocLayoutV3 + figure classifier) ─▶ ColQwen2.5 on each crop
           ─▶ candidates (<= 28): best elements of the first 8 coverage pages + per-form retrieval for each need
           ─▶ VLM (Qwen3-VL) ─▶ atomic facts {evidence, same_as, needs} ─▶ Qwen3-Embedding ─▶ coverage over facts
           ─▶ the facts' pages, then coverage over elements for the rest of the budget ─▶ reader (k pages)
```

The candidate set was revised once after a diagnostic on the test questions: per-form retrieval alone put all gold
pages of a multi-page question among its candidates for 53.9% of the questions, against 60.3% for ColQwen's top pages
at the same page count, so the candidates now also hold the best elements of the first 8 pages that element coverage
selects (70.0%, the same as ColQwen's top pages at the same count; `out/v2/candidates.md`). Nothing else was changed
after looking at results.

The ladder inside v2 separates the parts: `elem_topk` and `elem_coverage` change only the granularity of the scores,
`elem_coverage_mod` adds the forms, and `evidence` adds the VLM's facts. `versions.py` lists each version's methods;
`evidence.py` defines the v1 and v2 selectors. Three controls of v2 are versions too (`pipeline.py --plan` lists six):
`v2_page` and `v2_page_eq` (the VLM reads the candidates' whole pages, at 1,024 or 384 visual tokens a page) and
`v2_32b` (Qwen3-VL-32B, multi-page questions only); see "Controls" below.

## Selectors

Scores s^ are ColQwen2.5 MaxSim scores min-max normalised over the pages of the document. Rerankers choose from the
same candidate pool C, the ColQwen top-20.

| method | rule | source |
|---|---|---|
| `topk` | top k by s(q, p) | M3DocRAG |
| `bm25` | top k by BM25 over the text layer | text channel |
| `hybrid` | top k by z(s(q, .)) + z(BM25) | text + image channels fused |
| `mmr` | greedy a s^(q, p) - (1 - a) max cos(e_p, e_p'), a = 0.5, mean-pooled page vectors | MMR / DF-RAG |
| `decomp_rrf` | reciprocal-rank fusion (c = 60) of the rankings of q and every need | Ammann et al. 2025 |
| `coverage` | greedy max F(S) = sum_j (1/m) max_{p in S} s^(d_j, p) + (1/k) sum_{p in S} s^(q, p) | ours, v0 |
| `coverage_beam` | the same, beam search with B = 3 | ours, ablation |
| `coverage_full` | coverage over the whole document instead of C | ablation, retrieval only |
| `gold` | the gold evidence pages | reader upper bound |

The constants were fixed before looking at results; `out/sensitivity.csv` shows how the retrieval numbers move with
them, for discussion only.

## Test sets

Nothing is trained, so all questions are test data. Valid labels: every evidence page inside the PDF, at least one
evidence-source label, and not one of the two mismatched PDFs (`BAD_DOCS`, see idea2/README.md).

- `multi`: answerable, 2 to 5 distinct evidence pages, 310 questions (201 `same_mod`, 109 `cross_multi`); the same
  population as the retrieval check of Analysis 2.
- `control`: answerable, one evidence page, 453 questions; a multi-page selector should not hurt them.

## Steps

Shared inputs (every version) are written to `out/`, the selections, metrics and analysis of a version to
`out/<version>/`, and the reader's answers to the shared cache `out/reader/` (a (question, pages) pair is read once,
whichever version selected it).

| step | command | where | output | versions |
|---|---|---|---|---|
| 1 | `python decompose.py` | GPU, Qwen3-8B | `out/decomp.jsonl` | all |
| 2a | `python embed.py pages` | GPU, ColQwen2.5 | `$IDEA23_CACHE/colqwen/*.pt` (page embeddings) | all |
| 2b | `python embed.py score` | GPU | `out/scores.pkl` | all |
| 2c | `python segment.py` | GPU, PP-DocLayoutV3 + figure classifier | `$IDEA23_CACHE/elements/*.json` | v1, v2 |
| 2d | `python need_forms.py` | GPU, Qwen3-8B | `out/need_forms.jsonl` | v1, v2 |
| 2e | `python embed.py elements` / `score_elements` | GPU, ColQwen2.5 | `$IDEA23_CACHE/colqwen_elements/`, `out/element_scores.pkl` | v2 |
| 2f | `python selection.py --candidates` | CPU | `out/<v>/candidates.{jsonl,md}`: up to 28 elements per question | v2 |
| 2g | `python aggregate.py` | GPU, Qwen3-VL-8B (v2) or -32B (v2_32b) | `out/<v>/aggregate/<model>/facts_*.jsonl` | v2 |
| 2h | `python units.py` | GPU, Qwen3-Embedding-4B | `out/<v>/unit_scores.pkl` | v2 |
| 3 | `python selection.py` | CPU, minutes | `out/<v>/selections.jsonl`, `retrieval.{md,csv}`, `sensitivity.csv` | all |
| 4 | `python reader.py --shard i --nshards n` | GPU, Qwen2.5-VL-7B | `out/reader/answers_<v>_<i>.jsonl` | all |
| 4b | `IDEA23_READER=out/reader_cot python reader.py --methods topk,coverage,gold --ks 5 --sets multi --reason` | GPU | ablation: the reader reasons before answering | v0 |
| 4c | `python tag_pages.py` | GPU, Qwen2.5-VL-7B | `out/page_tags.jsonl`: evidence form of each gold page | analysis |
| 5 | `python analyze.py` | CPU | `out/<v>/analysis/{summary.md,metrics.json,per_question.csv,examples.md}` | all |
| 6 | `python export.py` | CPU | `out/dashboard/*.json`, the tables behind the results dashboard | all |
| 6b | `python error_export.py` | CPU | `out/dashboard/errors.json`, the per-question disagreements behind `out/dashboard/errors.html` (standard library only) | all |
| 6c | `python figures.py` | CPU, pdflatex | `out/figures/*.pdf`, the paper figures | all |
| 6d | `python tables.py` | CPU | `out/tables/*.tex`, the result tables as booktabs LaTeX | all |
| 6e | `python paper.py` | CPU | `out/paper/`: `idea2.tex` plus `figures/idea2/` and `tables/idea2/`, the tree for Overleaf | all |

Every script reads the version from `IDEA23_VERSION` (default `v0`). On Babel, `pipeline.py` submits a version's
steps as SLURM jobs with dependencies, skipping the model steps whose outputs are complete (the partition `general`
takes no job without a GPU, so the CPU steps hold one for a few minutes):

```
python pipeline.py --version v2 --plan              # steps and what is done
python pipeline.py --version v2 --submit            # everything not done; --dry prints the sbatch commands
python pipeline.py --version v2 --submit --steps aggregate,units --partition l3lab
python pipeline.py --version v2_32b --submit       # v2 with Qwen3-VL-32B as the VLM, 2 GPUs per shard
IDEA23_VERSION=v2 python analyze.py && python export.py
```

Each job copies the Python environment (`jobs/requirements.lock`, built with `uv`) and the models it needs to the
node's own disk first (`jobs/stage.sh`): on 2026-10-21 `/data/user_data` read at about 10 MB/s, too slow to import
torch from, while PyPI and the Hugging Face hub fill a local disk in a few minutes. `STAGE=0` runs from the shared env
in `jobs/env.sh` instead. The scratch `/tmp` of a login node is not visible to jobs. Do not set `HF_HUB_OFFLINE`: the
ColQwen processor looks up a `config.json` that the adapter repository does not have, which fails offline.

All steps that call a model are resumable. Packages: torch 2.12, transformers 5.17, colpali-engine 0.3.18 (as idea1),
pymupdf, opencv-python-headless, pandas, numpy, pillow, tabulate, and kernels 0.16 for the FP8 Qwen3-VL-32B reader
(`jobs/requirements.lock`).

## First results (2026-10-21)

### v0 (page)

Full tables: `out/v0/retrieval.md`, `out/v0/analysis/summary.md`, examples in `out/v0/analysis/examples.md`.

| multi-page, k = 5 | complete-evidence recall | reader accuracy |
|---|---|---|
| top-k (M3DocRAG) | 51.3 | 24.2 |
| hybrid / MMR / decompose + RRF | 47.7 / 43.9 / 49.4 | 23.2 / 23.9 / 23.2 |
| coverage (ours, v0) | 52.9 (k = 3: 42.6 vs 40.0) | 24.5 |
| gold pages | 100 | 32.9 (single-page control: 59.8) |

- Reading is the larger bottleneck: the gold pages fix only 36 of top-k's 235 wrong answers. Asking the reader to
  reason first lifts gold-page accuracy to 38.7, still far below single-page questions.
- Coverage helps only where the decomposer finds several needs (m = 2: complete@5 70.9 vs 66.7); 56% of
  multi-page questions get a single need (counting, enumeration, implicit formulas such as financial ratios), where
  it picks the same five pages as top-k for 91% of them. Needs rank a gold page first for only 39% of gold pages,
  which is why greedy, beam and the whole document give the same result.
- The coverage gain is a direction, not yet evidence: at k = 5 it completes 6 questions top-k does not and loses 1
  (McNemar p = 0.13), and answers 2 more right and 1 fewer (accuracy +0.3).
- MMR, fusion with BM25 and decompose + RRF lose evidence on multi-page questions and 1-2 points on the single-page
  control; coverage does not (control complete@5 86.5 vs 86.3).
- Hardest pages: tables in same-modality questions (median ColQwen rank 6, missed by top-k 53% of the time);
  financial reports (complete@5 21%, accuracy 0%).

### v1 (page_mod)

Full tables: `out/v1/retrieval.md`, `out/v1/analysis/summary.md`.

| multi-page, k = 5 | complete-evidence recall | reader accuracy |
|---|---|---|
| v0 coverage | 52.9 | 24.5 |
| v1 coverage + forms | 52.9 (k = 3: 41.9 vs 42.6) | 24.2 |

- Page-level modality changes almost nothing: against v0 coverage at k = 5, coverage + forms completes 1 more question
  and 1 fewer, and answers 0 more and 1 fewer; the control is unchanged (complete@5 86.8, accuracy 53.9). The form
  discount gamma moves complete@5 only between 52.9 and 53.5 (`out/v1/sensitivity.csv`).
- Why: almost every page has text, and 79% of gold pages already hold a form their question's needs expect, so the
  discount rarely separates pages. The predicted forms are noisy too: they include one of the question's labelled
  evidence sources for 72% of multi-page questions and all of them for 48%.

### v2 (evidence, Qwen3-VL-8B)

Full tables: `out/v2/retrieval.md`, `out/v2/candidates.md`, `out/v2/analysis/summary.md` (examples with the VLM's
facts in `examples.md`).

| k = 5 | multi complete | multi accuracy | single-page complete | single-page accuracy |
|---|---|---|---|---|
| top-k | 51.3 | 24.2 | 86.3 | 53.4 |
| v0 coverage | 52.9 | 24.5 | 86.5 | 53.9 |
| element coverage + forms (no VLM) | 51.9 | 25.5 | 87.2 | 52.8 |
| evidence facts (v2) | 53.9 | 26.8 | 88.3 | 54.3 |
| gold pages | 100 | 32.9 | 100 | 59.8 |

- The clearest gain is on single-page questions at three pages: the VLM reading the candidate regions finds the one
  evidence page more often (complete@3 85.9 vs 82.3 for top-k, 27 wins / 11 losses, p = 0.014) and the reader
  answers more of them (56.1 vs 52.3, 23 / 6, p = 0.002).
- On multi-page questions v2 is about one point of complete-evidence recall above v0 coverage at k = 5 (16 / 13,
  p = 0.71) and 2.3 points of accuracy (14 / 7, p = 0.19): a direction, not evidence. Finer granularity alone costs
  recall at small budgets (element coverage + forms 38.4 vs coverage 42.6 at k = 3); the VLM's facts win it back
  (42.3). See "Multiple comparisons" below before reading any single p-value.
- The VLM gives no fact for 25% of multi-page questions (18 replies did not parse), and those are the hard ones:
  complete@5 is 32-33% there under every selector, against 61% (evidence) and 60% (coverage) where it gives facts. They
  concentrate in financial reports (49% without a fact), the same documents where v0 retrieves complete evidence for
  only 21% of questions.
- The modality forms show nothing on these questions, at page (v1) or element level (element coverage + forms vs
  element coverage). How much redundant and jointly necessary evidence the VLM finds depends on the VLM: Qwen3-VL-8B
  marks a redundant copy for 1% of multi-page questions and a jointly necessary fact for 9% (6.5% across pages),
  Qwen3-VL-32B for 30% and 25% (14% across pages; `v2_32b` below). So such structure is less rare among the retrieved
  regions than Analysis 2's 3 of 30 gold-evidence cases suggested; whether handling it helps selection is not yet
  separated from the 32B's other gains, and the synthetic cases remain the controlled test.
- Cost: one VLM pass per question over about 18 candidate crops (about 4,000 visual tokens; ~10 s per question on an
  L40S with Qwen3-VL-8B), on top of v0's retrieval.

### Controls: what in v2 does the work

`v2_page` is v2 with one change: the VLM reads the candidates' whole pages (1,024 visual tokens each, about 2.7 times
the crops' total budget) instead of the element crops. Same candidates, prompt, fact retrieval and selection.

| | multi complete@5 | multi acc@5 | multi complete@3 | single-page complete@3 | single-page acc@3 |
|---|---|---|---|---|---|
| top-k | 51.3 | 24.2 | 40.0 | 82.3 | 52.3 |
| v0 coverage | 52.9 | 24.5 | 42.6 | 83.4 | 52.3 |
| v2, VLM reads element crops | 53.9 | 26.8 | 42.3 | 85.9 | 56.1 |
| v2_page, VLM reads whole pages | 57.1 | 27.4 | 46.5 | 87.6 | 55.6 |
| v2_page_eq, whole pages at the crops' budget | 55.8 | 26.8 | 47.1 | 86.8 | 55.2 |
| v2_32b, Qwen3-VL-32B reads the crops (multi only) | 56.5 | 25.8 | 45.5 | - | - |

- The VLM reading the candidates is what helps; reading them as element crops does not add to it. With whole pages
  the selector beats top-k on multi-page complete-evidence recall (k = 5: 29 / 11, p = 0.006; k = 3: 34 / 14,
  p = 0.006) and v0 coverage (k = 5: 23 / 10, p = 0.035), and it beats the crop version directly (k = 5: 14 / 4;
  k = 3: 22 / 9; both p = 0.03). Accuracy follows only as a direction (multi acc@5 27.4 vs 24.2, 18 / 8, p = 0.08).
- So on MMLongBench-Doc the element level shows no measurable contribution of its own: as scoring granularity it
  matches page scores (element coverage 52.3 vs coverage 52.9 at k = 5), as the unit the 8B VLM reads it loses to
  whole pages (the 32B was run on crops only), and the candidate pages it yields hold all gold pages as often as
  ColQwen's top pages of the same count
  (70.0% for both). What works is the VLM reading about ten candidate pages and stating facts, with coverage over
  those facts choosing the pages (Idea 2's set selection, done over facts). Elements may still matter where evidence
  is split across modalities by construction, which is what the synthetic cases test.
- Page context, not budget, is what the crops lose: at the crops' own visual-token budget (384 tokens a page,
  `v2_page_eq`) whole pages still beat the crops on multi-page complete-evidence recall (k = 3: 47.1 vs 42.3,
  22 / 7, p = 0.008; k = 5: 55.8 vs 53.9, 9 / 3, p = 0.15); the larger budget adds a little at k = 5 only. The gain
  is mostly in same-modality questions (k = 3: 12 / 2), where several pages hold evidence of one kind; a plausible
  but unchecked reason is that a crop drops the headings and captions that tell such pages apart.
- A stronger VLM narrows the gap for crops: Qwen3-VL-32B leaves 15.8% of multi-page questions without a fact (8B:
  25.2%; financial reports 28% vs 49%) and reaches complete@5 56.5 (vs top-k 30 / 14, p = 0.023; vs the 8B on crops
  13 / 5, p = 0.10), about what the 8B reaches on whole pages. Accuracy does not follow (25.8 at k = 5): with better
  pages the reader stays the bottleneck. It runs at about one question a minute on two L40S GPUs (8B: ~10 s on one).
  Ignore the single-page rows of `out/v2_32b/analysis/summary.md`: 12 of those questions were read by the 32B before
  the run was limited to multi-page questions, the rest fall back to element coverage.

### Multiple comparisons

The six `summary.md` files report about 1,100 paired cells, many of them repeated across versions; nothing survives a
Bonferroni correction over all of them (p < 0.00005). Over the 60 headline tests (each new method against top-k at
three and five pages and against v0 coverage at five, on complete retrieval and on answers, for multi-page and
single-page questions), the threshold is about 0.0008, and only v2_page's single-page retrieval at three pages passes
it (30 / 6, p = 0.0001). The multi-page retrieval gains of v2_page and v2_32b (p = 0.006 to 0.03) point the same way at
every budget and in both strata but do not pass it one by one; no accuracy difference comes close.

## Error analysis

`error_export.py` writes `out/dashboard/errors.json`: one row per test question with every version's page set at
k = 5, its retrieval outcome, the reader's answer, the VLM's facts and three diagnostics that say where v2 lost a
page (was it in the candidate crops, did the VLM state a fact on it, is it adjacent to a gold page that was kept).
`out/dashboard/errors.html` reads that file; serve the folder over HTTP (`python -m http.server` from
`out/dashboard/`) or open the published copy. What it shows, on the 310 multi-page questions at k = 5:

- **Only two decisions move pages at scale.** Coverage changes 35 page sets against top-k and the form gate 31 more,
  while element scores plus VLM facts change 203 - two thirds of the set - trading 16 questions won for 13 lost.
- **v2's chain leaks at the reading step.** The candidate crops hold 80% of the gold pages (596 of 744) but the VLM
  states a fact about only 52% of the ones it sees (309); reading the same candidates as whole pages lifts that to
  57%, which is where the `v2_page` gain comes from. 11 of the 13 losses drop a page that was already in the pool.
- **Continuation pages are the characteristic v2 loss.** In 9 of 13 the dropped gold page is directly adjacent to a
  gold page that was kept: the VLM states one fact off the first page of a spread, the second adds nothing to the
  coverage objective, and the budget goes elsewhere. A related case is the VLM resolving both needs on one page
  (q214, q206), which satisfies coverage and leaves the second evidence page unbought.
- **The characteristic v2 win is buried or scattered evidence**: a row of an appendix table (q190), page footers
  (q241), a list item many pages from its siblings (q45) - regions a page-level score pools away.
- **The form gate never bites.** It moves 31 page sets, but 25 of those swaps exchange one non-gold page for another
  and only 2 outcomes change; 79% of gold pages already hold a form their needs expect.
- **The reader eats the gains.** Of the wrong answers a selector gives while holding every gold page, 85-90% are also
  wrong from the gold pages alone, and on the single-page set 79% of the answer flips between top-k and v2 happen
  with no change in retrieval outcome at all.

Three things bound every version, and are larger than anything that separates them.

- **The page budget costs more than the ranking wins.** On the 313 single-page questions whose gold page is already
  ColQwen's rank 1 - the evidence is in the page set at every budget, so the extra pages are the only difference -
  the reader answers 65.5% from that one page and 58.5% when four others are added (30 wins / 8 losses,
  McNemar p = 0.0005). Most of the loss is the first two extra pages (one to three: 65.5 to 59.1, p = 0.002; three to
  five: flat). Multi-page questions complete at both budgets move the same way (41.9 to 37.9 at k = 3 to 5, 9/4,
  p = 0.27, n = 124). No selector comparison in this folder reaches that effect size, and this is the only test here
  that clears the Bonferroni threshold of the 60 headline comparisons. It is Idea 1's question - how much to read -
  not Idea 2's.
- **119 of the 310 multi-page questions are missed by every selector**, and they are shaped so that set selection
  cannot help: 76% get a single need from the decomposer (against 43% elsewhere), 41% need three or more pages
  (14% elsewhere), the median gold span is 4 pages against 2, and they concentrate in financial reports (27% of the
  block against 6% elsewhere) and same-modality Table and Figure questions. Complete@5 by number of needs is the
  clearest statement of Idea 2's scope: 39.9% for every version at one need, 66.7 to 75.2% at two.
- **The reader cannot compute across pages.** From the gold pages alone it answers 12.7% of multi-page questions whose
  answer is a float, against 53.8% of single-page ones; string answers hold at 53% on the same multi-page set, and
  financial reports sit at 7%. A selector win converts to an answer win about one time in four.

## Figures

`figures.py` draws the budget curve of the results dashboard ("all evidence pages selected, by page budget") as
TikZ, and compiles it with `pdflatex` into figures to include in the paper (pgfplots is not installed on Babel, so
the axes are drawn directly). Numbers come from `out/<version>/retrieval.csv`; nothing is recomputed.

| file | lines |
|---|---|
| `out/figures/fig_budget_versions.pdf` | top-k, v0, v1, v2 |
| `out/figures/fig_budget_v2.pdf` | the v2 controls: v2 (crops), `v2_page`, `v2_page_eq`, `v2_32b`, with v0 as a grey reference |
| `*_single.pdf` | the same two on the single-page control set |
| `out/figures/fig_budget_column.pdf` | the three panels (a) versions / (b) v2 controls / (c) versions on the control set, stacked at single-column width (7.8 x 13.6 cm) |
| `out/figures/figure_column.tex` | a paste-able `figure` environment for both, with the caption written out |
| `out/figures/fig_failure.pdf` | where the wrong answers come from: every question in one of four bands, per selector |
| `out/figures/fig_reasoning.pdf` | the short-answer reader against the same reader asked to reason first |
| `out/figures/fig_missed_form.pdf` | the share of gold pages of each evidence form that each selector drops |
| `out/figures/fig_ablation_*.pdf` | one per added component (decompose, form, granularity, vlm), split by whether that component worked |

The legends carry names only (`v0`, `v1`, `v2`, `v2_page`, ...); what each version is belongs in the caption, and
`figure_column.tex` has one ready. The stacked figure repeats the x tick labels on every panel but the axis title
only on the lowest.

```latex
\begin{figure}[t]\centering
  \includegraphics[width=\columnwidth]{figures/fig_budget_versions.pdf}
  \caption{Complete-evidence recall against the page budget on the 310 multi-page questions.}
\end{figure}
```

Three drawing decisions worth knowing when reading them, and worth repeating in the caption. The multi-page
panels start at k = 3: at k = 1 a question needing two pages is incomplete for every method, so the point is 0
everywhere. **The y axis is truncated** - 40 to 75 on the multi-page panels, 65 to 95 on the single-page ones -
because the versions are one to four points apart and a full 0-100 axis draws them as a single line; read the
vertical distances as small. And v1 is drawn dashed over v0, because the two coincide almost everywhere: a solid v1
would hide v0 completely, and that they coincide is the result.

## Failure analysis

Three figures and a set of ablation panels, all from `errors.json`:

- **Where the wrong answers come from** (`fig_failure.pdf`). Each selector's 310 multi-page questions in four
  bands: right; wrong although every evidence page was selected; wrong with evidence missing but answerable from
  the gold pages; wrong with evidence missing and wrong from the gold pages too. Only the third band is a
  retrieval problem, and it is 17 to 25 questions wide against 103 to 112 in the second.
- **Does reasoning help the reader** (`fig_reasoning.pdf`). Reasoning first is worth +1.3 on top-k pages, +2.3 on
  v0's and **+5.8 on the gold pages** (39/21, p = 0.03): the reader's headroom is largest where the evidence is
  already right. Run for top-k, v0 and gold only - `out/reader_cot` does not hold v1's or v2's page sets (289 of
  310 and 108 of 310), and scoring the covered part would be scoring the subset where they agree with v0.
- **By modality** (`fig_missed_form.pdf`). Share of gold pages of each form that a selector drops, with the form
  of each gold page from `tag_pages.py`. Tables are the hard case for every version - missed 46.2% (top-k), 44.1
  (v0), 43.1 (v1), 40.0 (v2) against 22-32% for Text, Layout, Chart and Figure - and the only form on which the
  versions separate at all. v2's one regression is Figure (32.2 against v0's 31.2).
- **Per component** (`fig_ablation_*.pdf`), the same splits as the `ablation` table above.

## The paper section

`tables.py` writes each result table as a bare booktabs `table` environment (`out/tables/*.tex`) and `paper.py`
assembles the tree the Overleaf project expects:

```
out/paper/
  idea2.tex              section structure and the floats, no prose
  figures/idea2/*.pdf    18 figures from figures.py
  tables/idea2/*.tex     10 tables from tables.py
  push_to_overleaf.sh    copy those three paths into the Overleaf clone, commit, push
```

`idea2.tex` follows the results order used throughout this folder: setup, v0 against the baselines and the reader's
headroom, the three versions with the two failure views, the ladder and controls inside v2, then each component's
own quality and whether the selector converts it. Where a figure and a table carry the same numbers the table is
active and the figure sits commented out beside it, so dropping one is a one-line edit. The skeleton compiles on
its own with `graphicx`, `booktabs` and `amsmath`; add `\input{idea2.tex}` to the main document.

```
bash out/paper/push_to_overleaf.sh        # clones the project into a temporary directory first
bash out/paper/push_to_overleaf.sh .      # from inside a clone you already have
```

## Reader and scoring

The reader sees the selected pages in document order, each labelled with its page number, at most 1,024 visual
tokens per page, and is asked for a short answer in the expected format (prompt as idea5). A (question, page set)
pair is read once and shared by every method that selected it. Answers are scored with `idea5/analysis/score.py`, the
rule-based part of the benchmark's scorer; a question is correct when its score is above 0.

## After the midterm: P0 to P2 (2026-11-23)

`TODO.md` (repo root) lists the plan. Tables: `out/compare_p0.md`, `out/compare_p1.md`, `out/compare_p2.md`, written by
`compare.py`, which also splits every number into dev (one document in three, by a hash of the file name) and test.

**Rebuild.** The element cache was not on this account and was rebuilt. 13 of 133 documents came out with one or two
elements more or fewer (detections at the confidence threshold), so the element scores and the VLM's facts were redone:
`v2_page_r` is v2_page on the rebuilt elements and the reference below. It reproduces the midterm (complete@5 57.7
against 57.1, one question apart; same 70.0% candidate ceiling). The midterm folders are unchanged;
`out/element_scores_midterm.pkl` keeps the midterm's element scores.

Multi-page complete-evidence recall (%), k = 5 unless marked; wins / losses against `v2_page_r` evidence at k = 5:

| | what changes | visual tokens / q | c@3 | c@5 | tables missed | W / L |
|---|---|---|---|---|---|---|
| `v2_page_r` evidence | reference: the VLM reads whole candidate pages | 10,300 | 45.8 | 57.7 | 37.4 | |
| `v3a` | the same pages with the candidate elements boxed in red | 10,300 | 47.1 | 56.5 | 39.0 | 2 / 6 |
| `v3b` | crops, each labelled with its page heading and nearest text | 3,600 | 44.2 | 56.8 | 40.5 | 8 / 11 |
| `v3c` | each page at low resolution, then its crops | 4,100 | 43.2 | 54.8 | 41.0 | 2 / 11 |
| `v2_page_r` evidence_cont | + the next page of a table that runs over a page break | 10,300 | 47.4 | 59.0 | 35.4 | 4 / 0 |
| `v2_page_fix` evidence | + one retry for the questions with no fact | 10,300 | 45.2 | 57.7 | 33.3 | 2 / 2 |
| `v2_page_fix` evidence_cont | both | 10,300 | 46.8 | 59.0 | 31.3 | 6 / 2 |

- **P0: no v3 variant beats whole pages.** Boxes add nothing to a page the VLM already reads (v3a). Page context
  closes most of the gap between crops and pages at a third of the tokens (v3b 56.8, against 53.9 for v2's bare
  crops in the midterm, on the old elements), but does not pass whole pages. A low-resolution page next to the crops
  (v3c) is the weakest at the same budget. The crops make the VLM report more jointly necessary facts (11% of
  questions against 4.5%), but that does not turn into better page sets.
- **P1: continuation pages help a little and never hurt** (+1.3 at k = 5, +1.6 at k = 3, 4 wins and no loss, the same
  direction on dev and test). It is the only change here that does not trade wins for losses.
- **P1: the retry fixes the symptom, not the problem.** It gives facts to 58 of the 64 multi-page questions that had
  none (20.6% to 1.9%), but complete evidence does not move: those questions are hard because their evidence is hard
  to find, not because the VLM did not answer.
- **P1: parsing.** All unparsed replies were cut off at the 768-token limit; `aggregate.parse` now keeps the facts that
  were complete before the cut (no unparsed reply left in any run).
- **P1: tables.** A BM25 channel over the PDF text of table elements (`elem_coverage_tab`) lowers the table miss rate
  from 42.6% to 35.4% against element coverage and raises its complete@5 from 52.3 to 54.5, but costs about a point on
  single-page questions, and dev (3 / 4) and test (11 / 3) disagree. It is not yet part of the evidence selector.
- **P1: decomposer.** The second prompt (`DECOMP=d2`, rules for counting, formulas and comparisons) cuts the multi-page
  questions left as one need from 173 to 108, but coverage gains one question (complete@5 52.9 to 53.2; on the 66
  questions that now split, 34.8 to 36.4). The new needs, e.g. "net income for fiscal year 2022", do not rank the
  right statement pages higher than the question did.
- **P2: the form gate does not help even with the true forms.** With each need given the form of its gold page,
  coverage + forms reaches 52.6 at page level and 51.9 at element level (52.9 and 52.3 without a gate); a hard gate
  (gamma = 0) gives 52.9 and 52.3. H2 is a negative result, and the gate is left out of what follows.

Not done yet: the reader on the `v3*` page sets and the second benchmark (the reader on `evidence_cont` and the reasoning
reader are in the next section). Every new number above is on the same test questions the plan was made from; the dev / test columns of the
tables are there to check that a direction holds on both halves.

## Table channel in the evidence selector, and the reader on the best page sets (2026-11-23)

**Table channel.** The BM25 channel over table text now also feeds the fill-up of `evidence_cont` (the pages added
after the facts' pages): `evidence_cont_tab<w>` in `v2_page_fix`, for w in 0.25, 0.5 and 1 (`selection.TAB_WEIGHTS`).
The weight was chosen on the dev documents only: 0.25 is best there (multi complete@5 64.6 against 63.5 for the other
two, single-page unchanged). On test it then gives 59.3 against 57.0 for `evidence_cont` (6 wins, 1 loss, p = 0.12).
Over all 310 multi-page questions: complete@5 61.0 (59.0 without the channel), tables missed 27.7% (31.3%), and 13
wins against 3 losses over the reference `v2_page_r` evidence (p = 0.02). Table: `out/compare_tab.md`.

**Reader (Qwen2.5-VL-7B, short answer).** Retrieval gains do not reach the answers:

| multi-page, k = 5 | complete@5 | accuracy | accuracy, reasoning first |
|---|---|---|---|
| topk | 51.3 | 24.2 | 25.5 |
| coverage | 52.9 | 24.5 | 26.8 |
| `v2_page_fix` evidence | 57.7 | 26.5 | 28.1 |
| evidence_cont | 59.0 | 26.5 | |
| evidence_cont_tab0.25 | 61.0 | 26.1 | 27.7 |
| gold pages | 100 | 32.9 | 38.7 |

- The 4 questions that `evidence_cont` makes complete are all answered the same as before (0 wins, 0 losses), and
  the table channel trades 1 answer win for 2 losses against it. At k = 3 it is the best (27.4), so the differences
  are within a question or two.
- When all gold pages are among the 5, the reader is right on 62 of 189 questions (33%). Of the 102 wrong answers
  with partial or no retrieval, only 15 become right with the gold pages. Most errors are now the reader's.
- Reasoning before the answer adds 1.3 to 2.3 points on every page set and 5.8 on gold pages, so it does not close
  the gap either.

So with this reader, better page sets no longer show up in accuracy. The best selector is 6.8 points below gold
pages with short answers and 11 with reasoning, and most of that gap is on questions whose pages are already found.
A stronger reader is needed to measure further retrieval gains. The numbers are in `out/v2_page_fix/analysis/summary.md`; the reasoning answers are in `out/reader_cot/answers_v2_page_fix_0.jsonl`.

## Tables at retrieval, and stronger readers (2026-11-23)

**Where table pages are lost** (`table_check.py`, `out/v2_page_fix/table_check.md`). Of the 54 table gold pages that
`evidence_cont_tab0.25` drops at k = 5, 45 never reach the VLM (not among its candidate pages; median ColQwen rank 38),
7 are read but get no fact, 2 have no detected table, and none is dropped by the selector after a fact. 39 of the 54
are in financial reports, where the question names a ratio ("interest coverage ratio") and the page that holds its
inputs is a statement ColQwen ranks low.

**Page text channel** (`page_text.py`, `page_text_sweep.py`). Each page is described by its headings, the first words
of each table (e.g. "CONSOLIDATED STATEMENTS OF OPERATIONS ...") and its chart and figure captions; the description is
scored against the question and each need with Qwen3-Embedding-4B and added to the ColQwen page scores:
minmax(ColQwen) + w * minmax(text). On dev the dense channel at w = 0.25 with the original needs is best (BM25 and
larger weights are worse; `out/page_text_sweep.md`). It reorders pages but hardly changes what the VLM reads (4 more
table gold pages among its candidates, 148 against 144 of 195), while it would change the candidates of 711 of 763
questions, so `v2_page_fix_pt` keeps `v2_page_fix`'s VLM facts and uses the fused scores in the selectors and the
fill-up only (`out/compare_pagetext.md`):

| multi-page complete@5 | without | with the page text channel |
|---|---|---|
| top-k | 51.3 | 53.5 |
| coverage | 52.9 | 55.5 |
| evidence_cont_tab0.25 | 61.0 | **62.6** (5 wins, 0 losses; dev 64.6 to 66.7, test 59.3 to 60.7) |
| table gold pages missed by it | 27.7% | 26.2% |

**Stronger reader.** Qwen3-VL-8B as the reader (`IDEA23_READER=out/reader_qwen3vl8b VLM_MODEL=Qwen/Qwen3-VL-8B-Instruct`,
same prompt and pixels; 768 of its tokens per page). Answers are cached by (question, pages) only, so each reader model
writes to its own folder and `analyze.py` writes `out/<version>/analysis_<folder>/`. Multi-page accuracy at k = 5:

| pages | complete@5 | Qwen2.5-VL-7B | Qwen3-VL-8B | Qwen3-VL-32B (FP8) |
|---|---|---|---|---|
| top-k | 51.3 | 24.2 | 25.8 | 31.6 |
| coverage | 52.9 | 24.5 | 27.1 | 33.2 |
| evidence | 57.7 | 26.5 | 29.4 | 36.5 |
| evidence_cont | 59.0 | 26.5 | 29.4 | 36.8 |
| evidence_cont_tab0.25 | 61.0 | 26.1 | 30.6 | 37.4 |
| top-k, page text channel | 53.5 | 24.2 | 26.1 | 31.9 |
| evidence_cont, page text channel | 61.6 | 26.5 | **31.3** | 37.4 |
| evidence_cont_tab0.25, page text channel | 62.6 | 26.1 | 31.0 | **37.7** |
| gold pages | 100 | 32.9 | 34.8 | 41.6 |

- With the 8B reader the better page sets do give better answers: evidence_cont_tab0.25 against top-k is 23 answer
  wins to 8 losses (p = 0.01; with the page text channel 20 to 5 against its own top-k, p = 0.004). With the 7B reader
  the same comparison is 15 to 9 (p = 0.31). The gap to gold pages shrinks from 6.8 points (7B) to 3.5 (8B, best set).
- The 8B reader gains little on gold pages (34.8 against 32.9). Where all gold pages are among the 5, it is right on
  70 of 189. Its errors there are mostly reasoning: counting questions 32% (33% from the gold pages alone), compare /
  compute 21% (25%). Lists are the exception: 41% from the 5 pages against 62% from the gold pages alone, so the extra
  pages distract it there.
- Qwen3-VL-32B on two 48 GB L40S cards (device_map="auto") returned garbage and took seconds per token; one card of
  80 GB was not free, so the 32B reader runs as Qwen3-VL-32B-Instruct-FP8 on one L40S (needs the `kernels` package,
  0.16.x, now in `jobs/requirements.lock`; `out/<version>/analysis_reader_qwen3vl32b/`).
- With the 32B reader accuracy follows complete-evidence recall step by step (31.6, 33.2, 36.5, 36.8, 37.4, 37.7 in
  the order of the table): evidence_cont_tab0.25 with the page text channel is 6.1 points above top-k and 3.9 below
  gold pages; against top-k it is 26 answer wins to 8 losses (p = 0.003). Single-page accuracy does not drop (59.2
  top-k, 61.1 evidence_cont_tab0.25, 64.0 gold). The retrieval gains were mostly hidden by the 7B reader, which
  could not use the pages it was given: of the 189 fully retrieved questions the 32B answers 91 correctly, the 7B 62.
- Reasoning first (`reader.py --reason`, answers in `out/reader_cot_qwen3vl8b/`) is worth far more for the 8B reader
  than for the 7B (+1.3 to 2.3): multi-page accuracy at k = 5 with the page text channel goes from 26.1 to 37.4 on
  top-k, 30.6 to 41.3 on evidence, 31.0 to **41.9** on evidence_cont_tab0.25, and 34.8 to 51.3 on gold pages. The 8B
  reasoning reader is above the 32B short-answer reader on every page set. The selection gain holds (evidence_cont_tab0.25
  against top-k, both reasoning: 29 wins, 15 losses, p = 0.049), but the gap to gold pages widens to 9.4 points, so
  with a reader that can reason, retrieval is again the larger share of what is left. On fully retrieved top-k
  questions reasoning lifts accuracy from 37.3 to 55.4; on partly retrieved ones only from 15.3 to 18.0.

## Qwen3-VL-32B reasoning first (2026-11-24)

The 32B reader (FP8) asked to reason before answering (`out/reader_cot_qwen3vl32b/`, `READER_BATCH=2`: at 4 the
512-token replies ran out of memory on one L40S) gives the best numbers so far. Multi-page accuracy at k = 5 with the
page text channel:

| pages | 32B short answer | 32B reasoning first |
|---|---|---|
| top-k | 31.9 | 44.2 |
| coverage | 33.2 | 45.8 |
| evidence | 37.1 | 49.0 |
| evidence_cont_tab0.25 | 37.7 | **50.3** |
| gold pages | 41.6 | 56.5 |

- The best selector against top-k, both reasoning, is 34 answer wins to 15 losses (p = 0.009), a gain of 6.1 points,
  the same size as with short answers (5.8).
- The gap to gold pages is 6.2 points, against 9.4 for the 8B reasoning reader, so the stronger reader closes part of
  it and the rest is retrieval.
- On top-k questions where every gold page is among the 5, reasoning lifts accuracy from 47.6 to 63.3; where only
  some are, from 14.4 to 23.4.

## Tables at retrieval, second round (2026-11-24)

Of the 54 table gold pages that the best selector drops, 45 never reach the VLM, and 37 of those are financial
statements behind a ratio question (`out/v2_page_fix/table_check.md`). We tried three changes, each scored offline
before any VLM run (`table_sweep.py`, `out/table_sweep.md`), with the page text channel on as in v2_page_fix_pt.

- Needs that name the statement (decomposer d3, `DECOMP=d3 python decompose.py`). The d2 prompt already splits a
  formula into its inputs, and d3 also asks for the statement or table that reports each input, e.g. "interest
  expense for Activision Blizzard in F2019 in the consolidated statements of income". Other questions get the same
  needs as before.
- Table crops with their heading (`python embed.py tables_head`). The layout detector often leaves the statement
  title out of the table's box, and on page 59 of NIKE_2021_10K.pdf the title "CONSOLIDATED STATEMENTS OF INCOME" is
  not an element at all. Each table crop is widened to take in the text lines just above it.
- Table rows as text (`table_text.py`). Each row of a table becomes "heading. header. row", e.g. "NIKE, INC.
  CONSOLIDATED STATEMENTS OF INCOME. YEAR ENDED MAY 31, (In millions) 2021 2020 2019. Cost of sales 24,576 21,162
  21,643", and a table scores a query by its best row (Qwen3-Embedding-4B or BM25). The score is added to the table
  element's score, w * minmax over the document's tables.

The table below counts, on the multi-page questions, the table gold pages among the pages the VLM is shown, the
questions with every gold page shown, and element coverage complete@5 (before any VLM facts).

| setting | table pages shown (of 195) | all gold shown, dev | all gold shown, test | elem. coverage c@5, dev | single-page c@5 |
|---|---|---|---|---|---|
| v2_page_fix_pt's inputs | 148 | 71.9 | 68.2 | 56.2 | 87.9 |
| + heading crops | 150 | 70.8 | 68.7 | 59.4 | 88.7 |
| + d3 needs | 162 | 72.9 | 71.5 | 58.3 | 88.7 |
| + rows, dense, w = 0.25 | 169 | **75.0** | 72.0 | 57.3 | 87.4 |
| + rows, BM25, w = 0.25 | 168 | 74.0 | 71.0 | 56.2 | 89.0 |
| + rows, dense, w = 0.5 | 171 | 75.0 | 72.4 | 50.0 | 85.7 |

The d3 needs move the most table pages into the VLM's view, and the rows add a few more. A row weight of 0.5 shows
slightly more tables but costs about 7 points of element coverage (57.3 to 50.0 on dev), because table rows then
outscore the other forms. On dev
the best setting is d3 + heading crops + dense rows at 0.25, which is version `v2_page_tab` (versions.py). Its
candidates differ from v2_page_fix's, so the VLM reads them again (8 jobs), followed by the reparse, the retry and
the selectors.

After the VLM run the table pages do get in, but other pages are pushed out of the 5. With v2_page_tab, table gold
pages missed by the best selector go from 51 to 36 of 195, while Layout misses go from 10 to 15 and Figure misses
from 70 to 75, and complete@5 only moves from 62.6 to 62.9 (13 wins, 12 losses). Two selection-only variants on the
same facts and candidates show where the crowding comes from:

| version (evidence_cont_tab0.25) | multi | dev | test | single | table pages missed | layout pages missed |
|---|---|---|---|---|---|---|
| v2_page_fix_pt (before) | 62.6 | 66.7 | 60.7 | 89.2 | 51 | 10 |
| v2_page_tab (rows bonus in candidates and selectors) | 62.9 | 65.6 | 61.7 | 89.6 | 36 | 15 |
| v2_page_tab_nr (rows bonus in candidates only) | **64.5** | **67.7** | 63.1 | 90.9 | 35 | 15 |
| v2_page_tab_plain (also no heading crops in selectors) | 64.8 | 67.7 | 63.6 | 90.9 | 35 | 15 |

The rows bonus helps the VLM see the table pages, but in the selectors it lifts every table above the pages of other
forms. Without it in the selectors, the same table pages are kept through the VLM's facts and the other pages come
back. v2_page_tab_nr and _plain tie on dev for this selector; v2_page_tab_nr is ahead on dev for evidence_cont
(66.7 against 64.6), so it is the version the readers read. Against v2_page_fix_pt it is 12 wins to 6 losses
(p = 0.24; dev 2 to 1), so the gain is small and not significant. The variants were chosen after seeing
v2_page_tab's result on both splits, so the dev margin of one question is the only clean evidence for the choice.

Figures are now the form the best selector misses most: 33.7% of figure gold pages against 26.2% of table gold pages
(`out/tables/tab_post_missed_form.tex`).

### Readers on v2_page_tab_nr (2026-11-25)

The retrieval gain of v2_page_tab_nr does not reach the answers. Multi-page accuracy at k = 5 on its best selector
(evidence_cont_tab0.25) against v2_page_fix_pt's:

| reader | v2_page_fix_pt | v2_page_tab_nr |
|---|---|---|
| Qwen3-VL-8B | 31.0 | 28.1 |
| Qwen3-VL-32B (FP8) | 37.7 | 37.1 |
| Qwen3-VL-8B, reasoning first | 41.9 | 42.6 |
| Qwen3-VL-32B, reasoning first | 50.3 | 50.0 |

Top-k and gold pages are the same pages in both versions (31.9 and 41.6 for the 32B). The extra complete questions
come with more table pages and fewer pages of other forms, and the readers do not answer more of them; we have not
yet looked at which questions moved. v2_page_fix_pt stays the version the reader tables use.

### The reader shown the VLM's facts (2026-11-25)

`READER_FACTS=v2_page_fix_pt` lists the facts the VLM wrote while reading the candidate pages before the question,
with their pages (`out/reader_facts_qwen3vl8b/`, `out/reader_facts_cot_qwen3vl8b/`). The facts come from about 10
candidate pages, so the reader sees more of the document than its 5 pages. Qwen3-VL-8B, multi-page, k = 5:

| pages | short | short + facts | reasoning | reasoning + facts |
|---|---|---|---|---|
| top-k | 26.1 | 37.1 (40 / 6, p < 0.001) | 37.4 | 41.0 (28 / 17, p = 0.14) |
| evidence_cont_tab0.25 | 31.0 | 37.1 (36 / 17, p = 0.013) | 41.9 | 43.5 (28 / 23, p = 0.58) |
| gold pages | 34.8 | 41.6 (35 / 14, p = 0.004) | 51.3 | 48.4 (23 / 32, p = 0.28) |

For a short answer the facts help as much as reasoning does, but they add little on top of reasoning, and on gold
pages they hurt a little (the facts then add noise about pages that are not needed). With facts the page set matters
less (37.1 for both top-k and the best selector), because the facts carry evidence from pages outside the 5.

## Second benchmark: LongDocURL (2026-11-24)

LongDocURL (Deng et al., ACL 2025; `dengchao/LongDocURL` on Hugging Face, apache-2.0) has 2,325 questions over 396
PDFs of 51 to 149 pages. None of its documents are in MMLongBench-Doc. With the rules of `common.eval_sets` there are
1,176 multi-page and 1,091 single-page test questions over 393 documents (33,689 pages).

- `IDEA23_BENCH=longdocurl` switches every step to LongDocURL. Its outputs go to `out_longdocurl/` and its caches to
  `cache/longdocurl/`, so nothing of MMLongBench-Doc is overwritten. The data is in `/data/user_data/$USER/longdocurl`
  (`LDU_DIR`).
- Its evidence labels are Text, Layout, Table and Figure. Charts are labelled Figure, so there is no Chart label.
- `score_ldu.py` is a port of the official scorer (utils_score_v3.eval_score). The score is continuous, with ANLS for
  strings and partial credit for lists, and we count an answer as correct when the score is at least 0.5, so that the
  paired tests work as on MMLongBench-Doc. The official pipeline first has GPT-4o pull a short answer out of a long
  reply, and our reader answers in the short format already. The paper's numbers use a 30-page window around the
  evidence, so they are not comparable with our whole-document retrieval.
- `bm25_pages.py` makes the BM25 page scores that idea1 gives for MMLongBench-Doc.
- The index steps run with more shards (`pipeline.py`, SHARDS).

First retrieval results on LongDocURL (`out_longdocurl/<version>/retrieval.md`), complete@5 on the 1,176
multi-page questions: top-k 42.2 (v0), need coverage 43.0, and v2_page_tab_nr's best selector 44.8 (dev 46.9 against
43.6, test 43.8 against 41.5; 107 wins, 76 losses, p = 0.026). Single-page complete@5 is 92.8 for top-k and 93.9 for
the best selector. The gain is real but much smaller than on MMLongBench-Doc (+2.6 against +13.2 points). One reason
is the VLM's candidates: they hold every gold page for 58.4% of the multi-page questions, against 64.2% for
ColQwen2.5's top pages at the same count (72.9 against 70.6 on MMLongBench-Doc), so the candidate routes
(Elements.candidates) do not carry over.

Readers on LongDocURL (Qwen3-VL-8B, `out_longdocurl/reader_qwen3vl8b/` and `reader_cot_qwen3vl8b/`; top-k and
coverage from v0, the rest from v2_page_tab_nr). Accuracy is the share of questions with an official score of at
least 0.5 (score_ldu.Binary); the official "generalized accuracy" (mean score) is 2 to 3 points lower throughout.

| pages | multi, short | multi, reasoning first | single, short |
|---|---|---|---|
| top-k | 61.5 | 61.2 | 61.7 |
| need coverage | 61.1 | 61.4 | 61.9 |
| evidence | 61.6 | **63.1** | 61.9 |
| evidence_cont_tab0.25 | 61.7 | 62.6 | 61.6 |
| gold pages | 69.1 | 68.4 | 66.2 |

- The selectors do not change the answers on LongDocURL. evidence_cont_tab0.25 against top-k is 46 wins to 43
  losses with short answers (p = 0.83) and 82 to 66 with reasoning (p = 0.22; dev 23 to 24, test 59 to 42).
  Single-page accuracy does not drop (32 to 33).
- Reasoning first does not help the 8B reader here (61.5 against 61.2 on top-k), unlike on MMLongBench-Doc (+11).
- Gold pages are 7 to 8 points above top-k, so there is room for retrieval, but our selectors take only 2.6 points
  of complete@5 from it, and those do not reach the answers.
- Accuracy is much higher than on MMLongBench-Doc (61 against 26 on top-k) because the official scorer gives credit
  for close matches: strings by ANLS (a misspelt string scores 0.98), list items by their best ANLS match, so
  "ITEM NUMBER 26" in place of "28" counts. Strings are right 79% of the time, integers and lists about 50%.
