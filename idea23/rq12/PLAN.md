# Plan for RQ1 (complementarity) and RQ2 (generalizability)

This folder holds the experiments that test whether set-level selection itself helps, and why the gain is smaller on
LongDocURL. Every script here reads the existing caches of `idea23/out/` and `idea23/out_longdocurl/` and writes only
to `rq12/out/`. Nothing in the existing output folders is changed.

This file was written on 2026-11-27, before any of the comparisons below were run. Changes made after seeing results
are listed under "Deviations" at the end, with the date.

## What the audit found (P0.1)

The audit read `versions.py`, `selection.py`, `evidence.py`, `aggregate.py`, `units.py`, `pipeline.py`, the README and
the stored outputs. `TODO.md` at the repository root is empty.

### Reference numbers, checked against the stored outputs

| benchmark, set | configuration | complete@5 | source |
|---|---|---|---|
| MMLongBench-Doc, multi (310) | v0 top-k (ColQwen2.5 only) | 51.3 | `out/v0/retrieval.md` |
| | v0 need coverage | 52.9 | same |
| | v2_page_fix_pt top-k (page text fused) | 53.5 | `out/v2_page_fix_pt/retrieval.md` |
| | v2_page_fix_pt evidence_cont_tab0.25 | 62.6 | same |
| | v2_page_tab_nr evidence_cont_tab0.25 | 64.5 | `out/v2_page_tab_nr/retrieval.md` |
| | v2_page_tab_plain evidence_cont_tab0.25 | 64.8 | `out/v2_page_tab_plain/retrieval.md` |
| LongDocURL, multi (1,176) | v0 top-k | 42.2 | `out_longdocurl/v0/retrieval.md` |
| | v0 need coverage | 43.0 | same |
| | v2_page_tab_nr top-k (page text fused) | 42.9 | `out_longdocurl/v2_page_tab_nr/retrieval.md` |
| | v2_page_tab_nr evidence_cont_tab0.25 | 44.8 | same |

The headline gains in the README (+13.2 on MMLongBench-Doc, +2.6 on LongDocURL) compare the best selector with v0
top-k, which has no page text channel. Against the top-k of the same version, which uses the same fused page scores,
the gains are +11.0 (53.5 to 64.5) and +1.9 (42.9 to 44.8). Comparisons in this folder always use the top-k of the
same version.

The candidate numbers in the brief are also confirmed. All gold pages are among the VLM's candidate pages for 72.9% of
multi-page questions in v2_page_tab_nr on MMLongBench-Doc and for 58.4% on LongDocURL. The matched baseline (70.6% and
64.2%) is the top pages by the page-text-fused score at the same page count per question, not raw ColQwen2.5.

### How the evidence selector works

The `evidence` selector (`selection.select_elements`) has two stages, and set-level selection can act in each of them.

- **Fact stage.** `evidence.coverage_with_units` runs greedy coverage over the VLM's facts. A fact u has a score
  r(u, d_j) for each need and r(u, q) for the question (Qwen3-Embedding-4B, clipped at 0). Its gain is
  sum_j (1/m) max(0, r(u, d_j) - cov_j) + (1/k) r(u, q), divided by the number of new pages it costs. A fact can be
  bought through any of its options. An option is the set of pages of its `evidence` ids, or one `same_as` page when
  `evidence` has a single id. The greedy keeps buying while any fact has positive gain, and the question term is
  positive for nearly every fact, so in practice it buys every fact page until the budget is full.
- **Fill-up.** The remaining slots come from `coverage_greedy` over element-level need scores (elem_coverage_mod),
  started from the fact pages, over the pool of the 20 pages with the best element score. The fill-up is itself a
  set-level step, because each need's gain is measured against the coverage the fact pages already give.
- `evidence_cont` adds the next page of a table that runs over a page break, after the fact pages and before the
  fill-up. `evidence_cont_tab<w>` also adds a BM25 table-text bonus of weight w to the fill-up scores.

### Which VLM relations the selector uses

| field | used in selection? | how | how often it occurs (multi-page questions) |
|---|---|---|---|
| `same_as` | yes | extra one-page options of a one-id fact (`VersionInputs.units`) | 0.0% of questions on both benchmarks |
| multi-id `evidence` (joint necessity) | yes | the option is the set of all its pages, bought together | 4.6% of questions (MMLB v2_page_fix_pt), 6.3% (LDU v2_page_tab_nr), all across pages |
| `needs` | yes | the fact's score for needs it does not serve is multiplied by gamma = 0.5 | on 98% of facts |
| `missing` | no | stored only | |

### How often the two stages can differ

The facts of a multi-page question lie on a median of 2 pages (mean 2.36 on MMLB v2_page_fix_pt, 2.44 on LDU
v2_page_tab_nr). The fact pages exceed the budget for only 7.6% (MMLB) and 7.8% (LDU) of multi-page questions at
k = 5, and for 16.8% and 19.1% at k = 3. When the fact pages fit in the budget, coverage takes all of them, and any
independent ranking of fact pages takes the same pages. So a fact-stage comparison can only change the selection on
those questions, or on questions with joint facts. Most of the budget at k = 5 is filled by the fill-up. For this
reason the comparison below varies the fact stage and the fill-up separately.

All gold pages are among the fact pages for 35.9% of multi-page questions on MMLB and 23.2% on LDU, so the fill-up
decides the outcome for most questions.

## RQ1, P0.2 and P0.3: the selector comparison

### Selectors

All selectors in one comparison use the same version's candidates, needs, facts, fact scores, element scores, page
scores, candidate pool and page budget k. Only the selection rule changes. Let F be the existing objective of each
stage. An independent selector ranks pages by F of the page alone, F({p}), so it uses exactly the same scores and
weights and only drops the conditioning on the pages already chosen.

Fact stage (on the pages that hold facts):

- `fact_cov`. The existing `coverage_with_units`.
- `fact_rel`. Rank pages by F({p}) = sum_j (1/m) max_{u on p} r(u, d_j) + (1/k) sum_{u on p} r(u, q), and take the
  top pages with F({p}) > 0, at most k. A fact counts as "on p" when p is one of its evidence pages or one of its
  `same_as` pages. A joint fact therefore gives its full score to each of its pages. This is the primary independent
  baseline, chosen because it does not penalise joint facts.
- `fact_rel_strict`. The same, but a fact counts as on p only when one of its options is {p} alone, which is exactly
  F({p}) of the coverage objective. A joint fact then gives nothing to a single page. Secondary.
- `fact_rel_max`. Page score = the best singleton gain of a fact on the page, max_u [sum_j (1/m) r(u, d_j) +
  (1/k) r(u, q)], with joint facts credited as in `fact_rel`. Secondary, as a check on the aggregation rule.

Fill-up (the remaining slots, from the same pool of 20 pages):

- `fill_cov`. The existing `coverage_greedy`, started from the fact pages.
- `fill_rel`. Rank the remaining pool pages by sum_j (1/m) s(d_j, p) + (1/k) s(q, p) on the same element-level scores,
  ignoring the pages already chosen.

A full selector is a pair, e.g. `fact_cov+fill_cov` (the existing `evidence`) or `fact_rel+fill_rel` (fully
independent). Each pair is run in two settings:

- `plain`: no table heuristics (as the existing `evidence`).
- `full`: continuation pages and the table-text bonus w = 0.25 in the fill-up, applied identically to both stages'
  outputs (as the existing `evidence_cont_tab0.25`).

Need-level comparisons without VLM facts (secondary):

- page level, on the version's page scores (ColQwen2.5 fused with the page text channel), pool = top 20 pages:
  `page_rel` (top-k by s(q, p)), `need_rel` (rank by sum_j (1/m) s(d_j, p) + (1/k) s(q, p)), `need_cov` (the existing
  `coverage`), and the existing `decomp_rrf` as a second independent need baseline.
- element level, on the element scores with the form gate: `elem_need_rel` against the existing `elem_coverage_mod`.

Check: `fact_cov+fill_cov` must reproduce the stored `evidence` selections and, in the `full` setting, the stored
`evidence_cont_tab0.25` selections page for page. The script stops if they differ.

### Relation ablations (P0.4)

On `fact_cov+fill_cov`, both settings, with everything else fixed:

| variant | change |
|---|---|
| `rel_full` | all relations, as the existing method |
| `no_same` | `same_as` options removed |
| `no_joint` | a multi-page fact can be bought through any one of its pages (its pages become alternatives) |
| `no_both` | both of the above |
| `no_needs` | the gamma down-weighting from the fact's `needs` field removed |

`same_as` occurs in no multi-page question, so `no_same` is expected to change nothing, and the table will show that.

### Data and versions

- MMLongBench-Doc: `v2_page_fix_pt` (the brief's starting point, Qwen3-VL-8B facts from whole pages) and
  `v2_page_tab_nr` (the matched configuration for LongDocURL).
- LongDocURL: `v2_page_tab_nr`, the only version with VLM facts there.
- Sets: the 310 / 1,176 multi-page questions (main) and the 453 / 1,091 single-page questions (control).
- Budgets: k = 3 and 5. k = 5 is primary.

### Metrics

- Primary: complete-evidence recall at k = 5 on multi-page questions.
- Secondary: complete@3, gold-page recall, single-page complete@3 and @5, the share of questions whose page set
  changes, and for diagnosis the number of selected pages that hold no fact.
- Distinct required facts covered and selected redundancy need independent fact annotations, which do not exist for
  these questions. They are left to P0.5 and are not computed from the VLM's own facts, because that would measure the
  objective with itself.
- Answer accuracy: only from cached reader answers in this step. A reader run for the new page sets waits until P0.2
  and P0.7 are done, as the brief asks.

### Statistics

- For each pair: the difference in percentage points, wins and losses, an exact McNemar test, and a 95% confidence
  interval from a bootstrap that resamples documents (2,000 resamples, seed 0).
- The confirmatory family is fixed now. It has six tests, all on multi-page complete@5 in the `plain` setting, with a
  Holm correction:
  1. `fact_cov+fill_cov` against `fact_rel+fill_cov` (only the fact-stage rule changes), MMLB v2_page_fix_pt.
  2. `fact_cov+fill_cov` against `fact_rel+fill_rel` (both stages independent), MMLB v2_page_fix_pt.
  3. `need_cov` against `need_rel`, MMLB v2_page_fix_pt.
  4. to 6. the same three on LDU v2_page_tab_nr.
- Everything else, including the `full` setting, k = 3, the other independent variants, MMLB v2_page_tab_nr, the
  relation ablations and all subgroups, is exploratory.
- Every number is also split into dev and test documents with the existing split (`compare.is_dev`, one document in
  three is dev). Both splits were already used in earlier work, so neither is a clean held-out set.

### How the results will be read

- If coverage beats the independent rule in tests 1 or 2, set-level selection has a contribution of its own.
- If both fact selectors beat the page-level top-k but not each other, the gain comes from the VLM's facts, i.e.
  better relevance, and not from set selection.
- If coverage helps only in some evidence structures, P0.5 will describe where.
- No setting will be changed after seeing these results to make a difference appear.

## Later steps

- P0.5, evidence structure. The Analysis 2 labels cover only 30 questions (20 multi-page), so structure labels for the
  full sets need a new annotation pass. The plan for that pass will be added here before it is run.
- P0.6, stage-wise failure analysis on both benchmarks with v2_page_tab_nr.
- P0.7, offline candidate routes at matched unique page counts N = 5, 10, 20.
- P1 steps (synthetic cases, end-to-end candidate runs, transfer, readers) only after P0.

## Deviations

- **2026-11-27, after the first RQ1 results.** The pre-registered independent rules `need_rel` and `fill_rel` (rank by
  the mean need score plus (1/k) times the question score) turned out weaker than plain question top-k (MMLB
  v2_page_fix_pt multi c@5 49.4 against 53.5). A win of coverage over them therefore does not separate set selection
  from the choice of score weights. Exploratory independent rules were added: `fill_q` and `elem_q_rel` (rank by the
  question score alone), `need_relmax`, `elem_need_relmax` and `fill_relmax` (rank by the best need score plus (1/k)
  times the question score), and the split by number of needs m (`explore_rq1.py`). They are reported as exploratory.
  The six confirmatory tests are reported unchanged.
- **2026-11-27, P0.7.** The candidate routes were fixed in `candidates_offline.py` before its tables were computed: raw
  ColQwen2.5, the page text fused score, reciprocal-rank fusion of the question and needs on each, the existing element
  route, and round-robin hybrids. N = "n" (the VLM's own page count per question) was added to N = 5, 10, 20 so that
  each route can be compared with the existing candidates at exactly their size.
- **2026-11-27, P0.6** was run before P0.5, because it uses only cached outputs and P0.5 needs a new annotation pass.
- **2026-11-27, GPU runs (approved by the user after P0.2 and P0.7).** Three runs, each with the frozen models,
  prompts and budgets of the earlier runs:
  - Readers on the RQ1 page sets. New selection-only versions `rq12_<version>` in versions.py hold the page sets
    (`export_reader.py`). Readers: Qwen3-VL-8B short and reasoning on both benchmarks, and Qwen3-VL-32B-FP8 reasoning
    on MMLongBench-Doc. Only uncached (question, pages) pairs were run.
  - P1.2. New version `v2_page_hyb`: the VLM reads the hybrid_pt candidates (`make_hybrid_candidates.py`) at the same
    page count per question, then reparse, retry, units and selection as for v2_page_tab. The hybrid route was chosen
    from the offline P0.7 tables of both benchmarks, so the run is a retrospective test of a benchmark-independent
    configuration, not held-out transfer.
  - The matched selector comparison (`select_matched.py`) repeated on the v2_page_hyb facts, and its page sets read by
    the same readers.
  - Operational notes. One node (babel-m5-32) ran readers about 10 times slower than the others. Its two jobs were
    cancelled and resubmitted with that node excluded, and the readers resumed from their saved answers. A duplicate
    LongDocURL chain, left by a submission that hit the job limit halfway, was cancelled before it ran.

## How to reproduce the GPU steps

Submitted from `idea23/` with `jobs/gpu.sbatch`, as the earlier runs (the exact `sbatch` lines are in the SLURM
accounting under the job names `rq12_*` and `hyb_*`):

| step | command (inside the job) | GPU time |
|---|---|---|
| readers, RQ1 page sets | `python rq12/export_reader.py <version>`, then `IDEA23_VERSION=rq12_<version> python reader.py --ks 5 --sets multi[,control] [--reason]` with `IDEA23_READER` and `VLM_MODEL` set per reader | about 3 GPU hours in all |
| P1.2 candidates (CPU) | `python rq12/make_hybrid_candidates.py` | 1 min |
| P1.2 facts | `IDEA23_VERSION=v2_page_hyb python aggregate.py --shard i --nshards 8` (16 on LongDocURL) | about 1.3 (MMLB) and 4.5 (LDU) GPU hours |
| P1.2 post | `python aggregate.py --reparse && python aggregate.py --retry && python units.py && python selection.py` | 20 to 40 min |
| P1.2 comparison and readers | `python rq12/select_matched.py v2_page_hyb && python rq12/export_reader.py v2_page_hyb`, then the readers with `IDEA23_VERSION=rq12_v2_page_hyb` | about 2 GPU hours |
| tables (CPU) | `cd rq12 && python report_rq1.py && python explore_rq1.py && python stagewise.py`, and `python rq12/report_p12.py` per benchmark | 5 min |

## How to reproduce

All steps are CPU only, on a node with the env `/scratch/eunsukim/idea23/env` (or `jobs/requirements.lock`), with
`IDEA23_CACHE=/data/user_data/eunsukim/idea23_cache`. Run from `idea23/`.

| step | command | runtime | output |
|---|---|---|---|
| P0.2 to P0.4 | `python rq12/select_matched.py v2_page_fix_pt`, the same with `v2_page_tab_nr`, and `IDEA23_BENCH=longdocurl python rq12/select_matched.py v2_page_tab_nr` | 20 s, 20 s, 3 min | `rq12/out/<bench>/<version>/selections.jsonl` |
| RQ1 tables | `cd rq12 && python report_rq1.py && python explore_rq1.py` | 2 min | `rq12/out/rq1_tables.md`, `rq1_comparisons.csv`, `rq1_explore.md` |
| P0.7 | `python rq12/candidates_offline.py`, and with `IDEA23_BENCH=longdocurl` | 30 s, 3 min | `rq12/out/<bench>/candidates/routes.jsonl` |
| P0.7 tables | `cd rq12 && python report_candidates.py` | 1 min | `rq12/out/candidates_tables.md`, `candidates_comparisons.csv` |
| P0.6 | `cd rq12 && python stagewise.py` | 2 min | `rq12/out/<bench>/stagewise.jsonl`, `rq12/out/stagewise.md` |
| final report | `python rq12/report_final.py` (no cache needed; LongDocURL needs `LongDocURL_public.jsonl` in `LDU_DIR`) | 20 s | `rq12/out/final_tables.md`, `out/tables/tab_final_{ladder,matched}.tex` |

Each selection script first checks that it reproduces the stored selections of the existing selectors page for page
(`evidence`, `evidence_cont_tab0.25`, `coverage`, `topk`, `elem_coverage_mod`, and the stored candidate pages), and
writes nothing if any question differs. All checks passed with zero differences.
