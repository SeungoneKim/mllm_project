# Idea 2+3 experiments after the midterm

This file lists each experiment we ran after the midterm (2026-11-23 to 2026-11-26), what we changed, what we measured, and what we concluded. The full details and the code paths are in `README.md`, and the paper tables are in `out/tables/` (`python tables_post.py`).

## How we measure

- **Benchmark.** MMLongBench-Doc, with 310 multi-page questions (2 to 5 gold pages) as the main test set and 453 single-page questions as a control. A selector built for multi-page questions should not hurt the single-page ones.
- **Retrieval metric.** Complete@5 is the share of questions whose every gold page is among the 5 selected pages.
- **Answer metric.** Reader accuracy on the same 5 pages, scored as in MMLongBench-Doc.
- **Statistics.** Paired comparisons count the questions one method gets right and the other gets wrong (W/L), with an exact McNemar test.
- **Dev and test split.** We split the documents into dev (a third, 96 multi-page questions) and test (214), and made every choice of setting on dev only.

## Summary

| Question | Answer |
|---|---|
| Does evidence-aware selection retrieve more complete evidence than top-k? | Yes. Complete@5 rises from 51.3 to 62.6 (46 wins, 11 losses, p < 0.001), and to 64.5 with the second table round. |
| Do better pages give better answers? | Yes with Qwen3 readers. With the 32B reader that reasons first, accuracy is 50.3 on our pages and 44.2 on top-k pages (p = 0.009). The midterm's 7B reader hid most of this gain. |
| Does the modality-aware form gate (H2) help? | No. Even with the true evidence forms it changes nothing. |
| Does the gain carry over to a second benchmark (LongDocURL)? | Only a little. Complete@5 rises from 42.2 to 44.8 (p = 0.026), and the answers do not change significantly. |

## 1. Retrieval experiments on MMLongBench-Doc

Each step below is added on top of the one before. The numbers are complete@5 at k = 5.

| Step | Multi | Dev | Test | Single | vs. top-k (W/L, p) |
|---|---|---|---|---|---|
| Top-k (ColQwen2.5, as M3DocRAG) | 51.3 | 51.0 | 51.4 | 86.3 | |
| Need coverage (v0) | 52.9 | 53.1 | 52.8 | 86.5 | 6/1, 0.125 |
| VLM reads the candidate pages and states facts | 57.7 | 62.5 | 55.6 | 89.2 | 31/11, 0.003 |
| + the page a table continues on | 59.0 | 63.5 | 57.0 | 89.2 | 35/11, <0.001 |
| + table text in the fill-up | 61.0 | 64.6 | 59.3 | 89.2 | 42/12, <0.001 |
| + page text channel | 62.6 | 66.7 | 60.7 | 89.2 | 46/11, <0.001 |
| + statement needs, table headings and rows for the VLM's candidates | **64.5** | **67.7** | 63.1 | 90.9 | 54/13, <0.001 |

### 1.1 Page context for the VLM (v3a, v3b, v3c)

- **Question.** At the midterm, the VLM did better reading whole pages than element crops. Can we keep the page context and still point the VLM at the right element?
- **What we tried.**
  - v3a: whole pages with the best elements drawn as boxes.
  - v3b: crops with the page's heading and caption as text.
  - v3c: a small thumbnail of the page plus high-resolution crops.
- **Result.** None of them beat whole pages: v3a 56.5, v3b 56.8 and v3c 54.8, against 57.7 for whole pages.
- **Conclusion.** We kept whole pages as the reference.

### 1.2 Parser fix and retry

- **Problem.** At the midterm, 25% of multi-page questions got no fact from the VLM.
- **What we did.** A parser that also salvages replies with broken JSON, and one retry with a simpler prompt for questions with no fact.
- **Result.** The retry ran on the questions that still had no fact. Complete@5 of the evidence selector stayed at 57.7, but the later steps build on these facts.

### 1.3 Continuation pages

- **Problem.** The VLM's typical loss at the midterm was a page next to a kept gold page, where a table runs over a page break.
- **What we did.** After the facts' pages, we add the page a table continues on, when the table reaches the bottom of one page and the next page starts with a table.
- **Result.** 57.7 to 59.0.

### 1.4 Second decomposer prompt (d2)

- **Problem.** 56% of multi-page questions were split into a single need, and there coverage picks the same pages as top-k.
- **What we did.** We added rules for counting, formulas and comparisons to the decomposer prompt.
- **Result.** Little change: need coverage 53.2 against 52.9.

### 1.5 Oracle forms (H2)

- **Question.** Does the form gate help if the form predictor were perfect?
- **What we did.** We gave each need the true form of its gold page.
- **Result.** Nothing changes (v1: 0 wins, 0 losses on dev; element coverage: 6 wins, 6 losses).
- **Conclusion.** H2 should be written up as a negative result.

### 1.6 Table text in the fill-up

- **Problem.** Tables are the form every selector misses most (46.2% of table gold pages under top-k).
- **What we did.** After the facts' pages, the remaining pages are chosen with a bonus for table elements whose PDF text matches the question or a need (BM25). We tried the weights 0.25, 0.5 and 1 on dev, and 0.25 was best.
- **Result.** 59.0 to 61.0.

### 1.7 Table check by hand

- **Question.** Where are the remaining table gold pages lost?
- **What we did.** For each table gold page the best selector drops, we found the first pipeline stage that loses it (`table_check.py`).
- **Result.** Of 54 dropped table pages, 45 never reach the VLM, and 37 of those are financial statements behind a ratio question ("interest coverage ratio"). ColQwen2.5 ranks these pages around 40th.

### 1.8 Page text channel

- **What we did.** Each page is described by its headings, table titles and captions. We score that description against the question and needs with Qwen3-Embedding-4B, and add it to ColQwen2.5's page score with weight 0.25, chosen on dev.
- **Result.** 61.0 to 62.6, with 5 wins and 0 losses against the step before. Top-k with the page text channel alone also rises, from 51.3 to 53.5.

### 1.9 Tables at retrieval, second round

- **What we tried.**
  - **Statement needs (d3).** Each input of a formula gets a need that names the statement it is reported in, e.g. "interest expense for Activision Blizzard in F2019 in the consolidated statements of income".
  - **Heading crops.** Each table crop is widened to take in the text lines above it, because the detector often leaves the statement title outside the table's box.
  - **Table rows as text.** Each table row becomes "heading. header. row", and a table gets a bonus from its best row.
- **Offline sweep (before any VLM run).** With all three changes, 169 of the 195 table gold pages reach the VLM, against 148. On dev, all gold pages reach the VLM for 75.0% of questions, against 71.9%.
- **After the VLM run (v2_page_tab).** More table pages are kept (missed tables 51 to 36), but Layout and Figure pages are pushed out of the 5. Complete@5 only moves from 62.6 to 62.9.
- **Fix (v2_page_tab_nr).** We use the row bonus only to choose the VLM's candidates, not in the final selection. Complete@5 is then 64.5 (dev 67.7, test 63.1, single-page 90.9).
- **Caveats.** Against the previous best this is 12 wins and 6 losses (p = 0.24), so it is not significant. We chose the variant after seeing both splits, and its dev margin is one question.
- **Effect on the answers.** None (see 2.4).

### 1.10 Gold pages missed by evidence form

| Step | Text | Layout | Table | Chart | Figure |
|---|---|---|---|---|---|
| Top-k | 30.1 | 24.5 | 46.2 | 29.1 | 31.7 |
| VLM facts from whole pages | 28.0 | 20.4 | 33.3 | 19.4 | 34.1 |
| + page text channel | 27.4 | 20.4 | 26.2 | 18.4 | 33.7 |
| + second table round (v2_page_tab_nr) | 26.9 | 30.6 | 17.9 | 19.4 | 34.6 |

Table misses fell from 46.2% to 17.9%. Figures are now the form missed most (about 34%), so they are the next target.

## 2. Reader experiments on MMLongBench-Doc

### 2.1 Stronger readers

**Question.** At the midterm, the 7B reader got only 32.9% right even from the gold pages. Do stronger readers show the retrieval gain?

Multi-page accuracy at k = 5 on v2_page_fix_pt's pages:

| Pages | Qwen2.5-VL-7B | Qwen3-VL-8B | Qwen3-VL-32B (FP8) |
|---|---|---|---|
| Top-k | 24.2 | 26.1 | 31.9 |
| Need coverage | 24.5 | 26.8 | 33.2 |
| VLM evidence | 26.1 | 30.6 | 37.1 |
| Best selector | 26.1 | 31.0 | 37.7 |
| Gold pages | 32.9 | 34.8 | 41.6 |
| Best vs. top-k (W/L, p) | 14/8, 0.286 | 20/5, 0.004 | 25/7, 0.002 |

- **Conclusion.** With Qwen3 readers the better pages give better answers, and the gain is significant. The 7B reader could not use the pages it was given. Of the 189 questions where all gold pages were selected, the 32B answers 91 correctly and the 7B 62.
- **Note on the 32B.** Split over two 48 GB GPUs in bf16, it answered garbage, so we run the FP8 version on one GPU.

### 2.2 Reasoning first

The reader first reasons step by step, then writes its answer on a last line.

| Pages | 8B short | 8B reasoning | 32B short | 32B reasoning |
|---|---|---|---|---|
| Top-k | 26.1 | 37.4 | 31.9 | 44.2 |
| Best selector | 31.0 | 41.9 | 37.7 | **50.3** |
| Gold pages | 34.8 | 51.3 | 41.6 | 56.5 |
| Best vs. top-k (W/L, p) | 20/5, 0.004 | 29/15, 0.049 | 25/7, 0.002 | 34/15, 0.009 |

- **Gain.** Reasoning adds 11 to 13 points for both Qwen3 readers. For the 7B it added only 1.3 to 2.3.
- **Model size.** The 8B reasoning reader beats the 32B answering directly.
- **Selection.** The gain from our pages holds with reasoning, about 6 points for the 32B.
- **Gap to gold pages.** 6.2 points for the 32B and 9.4 for the 8B. On top-k pages, the 32B reasoning reader answers 63.3% correctly when all gold pages are among the 5, and 23.4% when only some are.

### 2.3 VLM facts shown to the reader

- **What we did.** The reader also gets the facts the VLM wrote while reading the candidate pages, as notes with their page numbers. The facts come from about 10 candidate pages, so the reader sees more of the document than its 5 pages.
- **Result** (Qwen3-VL-8B; W/L against no notes):

| Pages | Short | Short + notes | Reasoning | Reasoning + notes |
|---|---|---|---|---|
| Top-k | 26.1 | 37.1 (40/6, p < 0.001) | 37.4 | 41.0 (28/17, p = 0.14) |
| Best selector | 31.0 | 37.1 (36/17, p = 0.013) | 41.9 | 43.5 (28/23, p = 0.58) |
| Gold pages | 34.8 | 41.6 (35/14, p = 0.004) | 51.3 | 48.4 (23/32, p = 0.28) |

- **Conclusion.** For short answers the notes help as much as reasoning does. On top of reasoning they add little, and on gold pages they lower accuracy a little.

### 2.4 Readers on the second table round (v2_page_tab_nr)

| Reader | v2_page_fix_pt, best pages | v2_page_tab_nr, best pages |
|---|---|---|
| Qwen3-VL-8B | 31.0 | 28.1 |
| Qwen3-VL-32B | 37.7 | 37.1 |
| Qwen3-VL-8B, reasoning first | 41.9 | 42.6 |
| Qwen3-VL-32B, reasoning first | 50.3 | 50.0 |

The 1.9 points of complete@5 from the second table round do not reach the answers, so v2_page_fix_pt stays the version for the reader tables.

### 2.5 Cost per question (one NVIDIA L40S)

| Step | Model | GPU seconds | Input tokens |
|---|---|---|---|
| VLM reads the candidate pages for facts | Qwen3-VL-8B | 6.2 | 10,334 (10.5 pages) |
| Answer from 5 pages | Qwen3-VL-32B (FP8) | 3.3 | 3,221 |
| Answer from 5 pages, reasoning first | Qwen3-VL-32B (FP8) | 19.3 | 3,379 |

The index steps (segmentation and page embeddings) were not timed cleanly, because their runs were resumed on different GPUs.

## 3. Second benchmark: LongDocURL

**Setup.** LongDocURL (ACL 2025) has 1,176 multi-page and 1,091 single-page test questions over 393 PDFs (33,689 pages), and none of its documents are in MMLongBench-Doc. We ported its official scorer, which gives partial credit for close matches, and we count an answer as correct when its score is at least 0.5. We ran the full v2_page_tab_nr pipeline on it with no changes.

### 3.1 Retrieval

| Selector | Multi complete@5 | Single complete@5 |
|---|---|---|
| Top-k | 42.2 | 92.8 |
| Need coverage | 43.0 | 93.2 |
| Best selector | 44.8 | 93.9 |

- **Best selector against top-k.** 107 wins, 76 losses (p = 0.026). The gain is 2.6 points, against 13.2 on MMLongBench-Doc.
- **Likely cause.** The VLM's candidate pages hold every gold page for only 58.4% of multi-page questions, while ColQwen2.5's top pages at the same count hold them for 64.2%. On MMLongBench-Doc the candidates were ahead (72.9 against 70.6).

### 3.2 Readers (Qwen3-VL-8B)

| Pages | Multi, short | Multi, reasoning first | Single, short |
|---|---|---|---|
| Top-k | 61.5 | 61.2 | 61.7 |
| Need coverage | 61.1 | 61.4 | 61.9 |
| VLM evidence | 61.6 | 63.1 | 61.9 |
| Best selector | 61.7 | 62.6 | 61.6 |
| Gold pages | 69.1 | 68.4 | 66.2 |

- **Selectors.** They do not change the answers significantly. Best against top-k is 46/43 with short answers (p = 0.83) and 82/66 with reasoning (p = 0.22).
- **Reasoning.** It does not help the 8B reader here (61.2 against 61.5 on top-k).
- **Why accuracy is high.** It is much higher than on MMLongBench-Doc because the official scorer gives credit for close matches. For example, a misspelled string still scores 0.98.

## 4. What is still open

- **LongDocURL candidates.** Find out why the VLM's candidates are weaker than ColQwen's plain top pages there.
- **Figures.** Figure pages are now missed most, so they are the next retrieval target.
- **Statistics.** Done (2026-12-01), see section 5.
- **Paper text.** Done (2026-12-01): the final report's Research Idea 2 section uses the tables of section 5.
- **Old plan items.**
  - Stop one page counting for two needs unless the VLM states a separate fact for each.
  - Run the synthetic split cases.
- **Optional.** The 32B reader on LongDocURL (about 10 GPU hours with short answers, 37 with reasoning).

## 5. Numbers for the final report (2026-12-01)

`rq12/report_final.py` recomputes the final report's tables and a fixed list of headline comparisons from the
committed outputs only (stored selections, cached reader answers, and the question files of both benchmarks), with an
exact McNemar test, a 95% interval from a bootstrap over documents and a Holm correction over the ten comparisons. It
writes `rq12/out/final_tables.md` and `out/tables/tab_final_{ladder,matched}.tex`. On LongDocURL it needs only
`LongDocURL_public.jsonl` (from `dengchao/LongDocURL` on Hugging Face) in `LDU_DIR`, not the PDFs. Every number it
prints matches the earlier tables.

The final configuration is `v2_page_hyb` with `evidence_cont_tab0.25`, the one frozen setting run on both benchmarks.

| comparison (multi-page, k = 5) | MMLongBench-Doc | LongDocURL |
|---|---|---|
| complete@5, final vs matched top-k (page text fused) | 65.2 vs 53.5, +11.6 [+7.2, +15.9], 45 / 9 | 47.4 vs 42.9, +4.6 [+2.2, +6.8], 106 / 52 |
| accuracy, Qwen3-VL-8B reasoning | 43.2 vs 37.4, +5.8 [+1.8, +10.0], p = 0.010 (Holm 0.067) | 62.7 vs 61.4, +1.3, p = 0.24 |
| accuracy, Qwen3-VL-32B reasoning | 49.4 vs 44.2, +5.2 [+1.2, +9.7], p = 0.033 (Holm 0.20) | not run |
| complete@5, set coverage vs independent ranking of the same facts | 65.2 vs 65.5, -0.3 [-1.4, +0.7] | 47.4 vs 47.7, -0.3 [-0.9, +0.4] |
| single-page complete@5, final vs matched top-k | +3.1 [+0.0, +6.7], p = 0.020 | +1.8 [+0.9, +3.0], p < 0.001 |

The answer gains over top-k are significant one by one but not after the Holm correction. With
`v2_page_fix_pt`'s pages the 32B gain was larger (50.3 vs 44.2, p = 0.009), and the steps after the page text channel
add complete evidence but no accuracy.

