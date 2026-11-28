# RQ1 results: does set-level selection help when the evidence information is held fixed?

Status on 2026-11-27: P0.1 to P0.4 are done on cached inputs. The readers have since answered every new page set
(GPU runs, see "Reader answers" below), and the comparison was repeated on the facts of the P1.2 hybrid candidates. The full tables are in `out/rq1_tables.md` (pre-registered
comparisons) and `out/rq1_explore.md` (exploratory comparisons), and the per-question selections are in
`out/<bench>/<version>/selections.jsonl`.

## Short answer

With the VLM's facts and every score held fixed, set-level selection adds about one point of complete-evidence
recall at k = 5 on MMLongBench-Doc and nothing on LongDocURL, and it is slightly behind independent ranking at k = 3
on both benchmarks. Nearly all of the evidence selector's gain over page top-k comes from the VLM reading the
candidate pages and stating facts, which is a better relevance signal, and not from choosing pages as a set. The one
consistent set-level effect is small. Need coverage without VLM facts beats question top-k on MMLongBench-Doc
questions with two or more needs (6 wins, 0 losses), and the same mechanism appears in the fill-up on two financial
ratio questions.

## Where set-level selection can act in the current method

The evidence selector has a fact stage and a fill-up (see PLAN.md). The audit found that the two stages give set
selection very different room.

- **Fact stage.** The facts of a multi-page question lie on a median of 2 pages. They exceed the budget for 7.6% of
  MMLongBench-Doc questions and 7.8% of LongDocURL questions at k = 5. When the fact pages fit, coverage takes all of
  them, and so does any independent ranking, so the two rules can disagree only on those few questions or on
  questions with joint facts.
- **Fill-up.** At k = 5 about 3 of the 5 pages come from the fill-up (mean 3.0 selected pages without any fact on
  MMLongBench-Doc and 2.8 on LongDocURL). The fill-up is itself a coverage greedy over element-level need scores,
  started from the fact pages.

## Confirmatory tests (pre-registered, multi-page complete@5, plain setting)

| benchmark | coverage | independent | coverage % | independent % | diff (95% CI) | W / L | p | Holm p |
|---|---|---|---|---|---|---|---|---|
| MMLB v2_page_fix_pt | fact_cov+fill_cov | fact_rel+fill_cov | 60.3 | 60.3 | 0.0 (0.0 to 0.0) | 0 / 0 | 1 | 1 |
| MMLB v2_page_fix_pt | fact_cov+fill_cov | fact_rel+fill_rel | 60.3 | 56.8 | +3.5 (0.0 to 6.9) | 19 / 8 | 0.052 | 0.26 |
| MMLB v2_page_fix_pt | need_cov | need_rel | 55.5 | 49.4 | +6.1 (2.6 to 9.8) | 24 / 5 | 0.0005 | 0.003 |
| LDU v2_page_tab_nr | fact_cov+fill_cov | fact_rel+fill_cov | 44.6 | 44.8 | -0.3 (-0.6 to 0.1) | 1 / 4 | 0.38 | 0.75 |
| LDU v2_page_tab_nr | fact_cov+fill_cov | fact_rel+fill_rel | 44.6 | 43.0 | +1.5 (-0.3 to 3.4) | 66 / 48 | 0.11 | 0.33 |
| LDU v2_page_tab_nr | need_cov | need_rel | 43.1 | 41.4 | +1.7 (0.2 to 3.3) | 58 / 38 | 0.052 | 0.26 |

The confidence intervals come from a bootstrap over documents. Only the third test passes the Holm correction, and it
does not show a contribution of set selection on its own, for the reason given in the next section.

- **Fact stage.** Coverage and independent ranking of the fact pages give the same outcome on MMLongBench-Doc (the
  page sets differ for 2.9% of questions and no outcome changes) and differ by one question net on LongDocURL. The two
  other independent fact rules, `fact_rel_strict` (a joint fact counts only for the pages that hold it alone) and
  `fact_rel_max` (a page is as good as its best fact), are within one question of coverage too.
- **Fill-up and need coverage.** These tests show gains of 3.5 and 6.1 points, but the independent rules they are
  measured against are weak. The rules were fixed in advance as F({p}), the coverage objective of each page alone,
  which ranks by the mean need score plus 1/k of the question score. Both rules fall below plain question top-k on the
  same scores (need_rel 49.4 against page_rel 53.5, elem_need_rel 46.1 against elem_q_rel 51.6).

## Why the pre-registered independent rules are weak

With one need (m = 1, 56% of MMLongBench-Doc questions under the d1 decomposer), the coverage greedy takes the best
page for the need and then ranks the rest by the question score alone, because the need term gives no further gain
once its best page is held. Coverage therefore falls back on the question score, and the question score retrieves
evidence better than the need score here. An independent rule that keeps weighting the need score for every page
loses that fallback. A win of coverage over F({p}) therefore measures how the question and need scores are weighted,
and not whether pages are chosen as a set.

## Exploratory tests against independent rules that use the question score

These rules were added after the results above (PLAN.md, Deviations), so they are exploratory. They use the same or
less information than coverage. Multi-page complete-evidence recall, k = 5:

| | MMLB v2_page_fix_pt | MMLB v2_page_tab_nr | LDU v2_page_tab_nr |
|---|---|---|---|
| page top-k (`page_rel`) | 53.5 | 53.5 | 42.9 |
| need coverage (`need_cov`) | 55.5 | 55.5 | 43.1 |
| independent facts, fill by question score (`fact_rel+fill_q`, plain) | 59.4 | 62.6 | 45.2 |
| existing evidence selector (`fact_cov+fill_cov`, plain) | 60.3 | 62.9 | 44.6 |
| independent, with continuation and table bonus (`fact_rel+fill_q`, full) | 62.3 | 64.2 | 45.3 |
| existing `evidence_cont_tab0.25` (`fact_cov+fill_cov`, full) | 62.6 | 64.5 | 44.8 |

Paired tests (coverage minus independent, wins and losses for coverage):

| comparison | MMLB v2_page_fix_pt | MMLB v2_page_tab_nr | LDU v2_page_tab_nr |
|---|---|---|---|
| fact_cov+fill_cov vs fact_rel+fill_q, k = 5 | +1.0, 3 / 0, p = 0.25 | +0.3, 3 / 2, p = 1 | -0.6, 2 / 9, p = 0.065 |
| the same, k = 3 | -1.3, 3 / 7, p = 0.34 | 0.0, 5 / 5 | -1.1, 7 / 20, p = 0.019 |
| fill_cov vs fill_q after the same fact pages, full, k = 5 | +0.3, 1 / 0 | +1.0, 3 / 0 | -0.3, 2 / 5 |
| need_cov vs page_rel, k = 5 | +1.9, 6 / 0, p = 0.031 | +1.9, 6 / 0, p = 0.031 | +0.3, 11 / 8, p = 0.65 |
| independent facts vs page top-k, k = 5 | +5.8, 28 / 10, p = 0.005 | +9.0, 36 / 8, p < 0.001 | +2.3, 84 / 57, p = 0.028 |

- Against an independent rule that ranks by the question score, set selection is within about one question in a
  hundred on both benchmarks and both budgets, and on LongDocURL the independent rule is slightly ahead.
- The VLM facts, ranked independently, account for the gain over top-k: +5.8 to +9.0 points on MMLongBench-Doc and
  +2.3 on LongDocURL. The existing selector adds at most about 1 point on top of that on MMLongBench-Doc.
- Need coverage beats question top-k only on questions with two or more needs (MMLongBench-Doc v2_page_fix_pt, m >= 2:
  70.1 against 65.7, 6 wins and 0 losses; m = 1: identical). The six wins and zero losses repeat in v2_page_tab_nr.
  This is the one consistent sign of complementarity in the data, and it is about 2 points over all multi-page
  questions. On LongDocURL the same comparison is +0.7 on m >= 2 (11 wins, 6 losses, p = 0.33).
- At element level, `elem_cov_mod` beats question ranking over elements by +3.5 on MMLongBench-Doc v2_page_fix_pt
  (11 wins, 0 losses, p = 0.001), 9 of the 11 wins on m >= 2. On LongDocURL the difference is +0.7 (16 / 8, p = 0.15).
  Once the VLM's fact pages are in the set, most of that difference is gone (fill_cov vs fill_q above).

## Relation ablations (P0.4)

The selector uses three relations from the VLM's facts. Removing each one, with everything else fixed:

| variant (fact_cov+fill_cov) | MMLB v2_page_fix_pt c@5, plain / full | MMLB v2_page_tab_nr | LDU v2_page_tab_nr | page sets changed (all questions, k = 3 and 5) |
|---|---|---|---|---|
| all relations | 60.3 / 62.6 | 62.9 / 64.5 | 44.6 / 44.8 | |
| no `same_as` | 60.3 / 62.6 | 62.9 / 64.5 | 44.6 / 44.8 | 0.0% on every run |
| no joint necessity | 59.7 / 61.9 | 62.3 / 63.9 | 44.3 / 44.5 | 0.7% to 1.7% |
| neither | 59.7 / 61.9 | 62.3 / 63.9 | 44.3 / 44.5 | as no joint |
| no fact-need tags | 60.3 / 62.6 | 62.9 / 64.5 | 44.6 / 44.8 | 0.0% to 0.3% |

- **`same_as` has no effect** because Qwen3-VL-8B reading whole pages marks a redundant copy for 0 of the multi-page
  questions on either benchmark (0.2% to 0.4% of single-page questions). The redundancy handling in the code is
  present but unused by this VLM, so the redundancy ablation is not applicable in practice.
- **Joint necessity** is used. Treating a multi-page fact as obtainable from any one of its pages costs 2 questions
  on MMLongBench-Doc (0.6 points) and 3 to 4 on LongDocURL (0.3 points). Joint facts across pages occur in 4.6% (MMLB)
  and 6.3% (LDU) of multi-page questions. The effect is in the expected direction and too small to test.
- **The fact-need tags** change almost nothing, because the embedding scores already separate the needs.

## Representative cases

- **Coverage wins by completing a formula (MMLongBench-Doc q1056 and q1057, Amazon 10-K).** Each question asks for a
  ratio with two needs, e.g. "FY2017 interest expense" and "FY2017 average long-term debt". The VLM's facts cover one
  input. The coverage fill-up then buys the page that best matches the other need (the balance sheet on page 40 or
  50), while ranking by the question score picks a page that resembles the question as a whole. These two cases are
  the clearest examples of complementarity in the data, and they come from the fill-up, not the fact stage.
- **Coverage loses on consecutive pages (LongDocURL q224, q615, q930, q966).** The gold evidence runs over adjacent
  pages, e.g. 33, 34 and 36, or 62 and 63. After the first page is chosen, the next page adds little to the need
  scores, so coverage treats it as redundant and spends the slot elsewhere. Question ranking keeps the adjacent page
  because it scores well on its own. The midterm error analysis found the same failure on MMLongBench-Doc, and the
  continuation rule only catches tables that run over a page break.

## What this means

- The answer to RQ1 for the current method is case 2 of the plan. Both fact-based selectors beat page top-k, and
  fact coverage does not beat independent fact ranking once the independent ranking uses the question score. The
  improvement comes from evidence understanding (the VLM reading about ten candidate pages), not from set selection.
- The evidence on complementarity is limited by the method itself. The VLM states facts for a median of 2 pages, and
  the joint and redundant relations are rare or absent, so the fact-level objective has almost no room to differ from
  independent ranking. The present data cannot tell whether a set objective would help with richer fact structure. A
  stronger VLM marks more of it (the midterm 32B run on crops: redundant copies in 30% of questions, joint facts in
  25%), which is a possible next test.
- The answers follow the retrieval results (next section). Set selection gives no answer gain over the independent
  selector on any reader or benchmark, while both selectors beat page top-k by about the same amount.

## Reader answers for the matched page sets (GPU runs, 2026-11-27)

The frozen readers answered every new page set (`out*/rq12_<version>/selections.jsonl`, the answers in the shared
caches). Accuracy difference in points, coverage (`fact_cov+fill_cov`) minus the independent selector
(`fact_rel+fill_q`), multi-page questions, k = 5, with wins and losses for coverage:

| page sets | Qwen3-VL-8B short | Qwen3-VL-8B reasoning | Qwen3-VL-32B reasoning |
|---|---|---|---|
| MMLB v2_page_fix_pt, plain | 0.0 (2 / 2) | -0.6 (1 / 3) | 0.0 (1 / 1) |
| MMLB v2_page_fix_pt, full | 0.0 (3 / 3) | -0.3 (2 / 3) | -0.6 (1 / 3) |
| MMLB v2_page_tab_nr, plain | -1.3 (1 / 5) | +0.3 (3 / 2) | +0.6 (4 / 2) |
| MMLB v2_page_tab_nr, full | -1.9 (0 / 6, p = 0.03) | +0.3 (3 / 2) | -0.3 (3 / 4) |
| MMLB v2_page_hyb, plain | -1.9 (0 / 6, p = 0.03) | +0.6 (5 / 3) | +0.3 (3 / 2) |
| MMLB v2_page_hyb, full | -2.3 (0 / 7, p = 0.02) | +1.0 (6 / 3) | -0.3 (3 / 4) |
| LDU v2_page_tab_nr, plain | +0.5 (11 / 5) | +0.2 (12 / 10) | not run |
| LDU v2_page_tab_nr, full | +0.1 (8 / 7) | -0.1 (10 / 11) | not run |
| LDU v2_page_hyb, plain | 0.0 (9 / 9) | -0.3 (12 / 15) | not run |
| LDU v2_page_hyb, full | 0.0 (8 / 8) | -0.6 (9 / 16) | not run |

- No reader shows an answer gain for set selection. The only cells below p = 0.05 favour the independent selector
  (Qwen3-VL-8B short answers on MMLB, 6 or 7 questions each). They are three tests out of about thirty and pass no
  correction, so they are a direction at most.
- The independent selector against page top-k gives +3.5 to +5.5 points of accuracy on MMLongBench-Doc (32B
  reasoning reader: 29 / 14, p = 0.032 on v2_page_fix_pt; 28 / 11, p = 0.009 on v2_page_tab_nr) and +0.6 to +1.5 on
  LongDocURL (n.s.). It is about what the existing selector gains over top-k. So the answer gains of the evidence
  selector come from the VLM's facts, as its retrieval gains do.
- On LongDocURL the matched top-k (page text fused) was read in full for the first time: 60.5 (short) and 61.4
  (reasoning), against 61.7 and 62.6 for evidence_cont_tab0.25 (+1.2, 49 / 35, p = 0.16; +1.2, 78 / 64, p = 0.28).

## The same comparison on better candidates (v2_page_hyb)

The P1.2 run (results_generalizability.md) gives new facts from different candidate pages, which hold all gold pages
more often (MMLB 75.8%, LDU 64.6%). If set selection had failed only because complementary evidence was missing from
the candidates, it should help more here. It does not. Multi-page complete@5, coverage minus independent:

| | k = 5, plain | k = 5, full | k = 3, plain | k = 3, full |
|---|---|---|---|---|
| MMLB v2_page_hyb | -0.3 (2 / 3) | -0.3 (2 / 3) | -0.3 (5 / 6) | 0.0 (6 / 6) |
| LDU v2_page_hyb | -0.1 (8 / 9) | -0.3 (6 / 9) | -0.1 (15 / 16) | -0.2 (14 / 16) |

The fact-stage comparison is null again (`fact_cov` against `fact_rel` with the same fill-up: +0.1 and -0.1 on LDU),
and the selection-only check reproduced the stored selections of the new version exactly.

## Limitations

- The decisive comparison (against `fill_q`) was added after the pre-registered ones and is exploratory. Its rule is
  the plainest independent baseline available, uses less information than coverage, and was not tuned, but it was
  chosen after seeing that the pre-registered baseline was weak.
- Both dev and test documents were used in earlier development. The dev and test splits agree in direction on every
  comparison above (see `out/rq1_tables.md`), but neither is a clean held-out set.
- "Distinct required facts covered" and "selected redundancy" need gold fact annotations, which do not exist yet.
  They are not computed from the VLM's own facts, because that would score the objective with itself.
