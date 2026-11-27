# RQ2 results: why the gain is smaller on LongDocURL

Status on 2026-11-27: P0.6 (stage-wise trace) and P0.7 (offline candidate routes) are done on cached data. The
dataset comparison of P0.2 is done except for evidence structure, which waits for the P0.5 annotation pass. Transfer
(P1.3) and the end-to-end candidate runs (P1.2) need new VLM calls and have not been started. Tables:
`out/stagewise.md`, `out/candidates_tables.md`, `out/candidates_comparisons.csv`; per-question rows:
`out/<bench>/stagewise.jsonl` and `out/<bench>/candidates/routes.jsonl`.

## Short answer

The smaller gain on LongDocURL comes mainly from the candidate stage. The element route that chooses the pages the VLM
reads holds every gold page for 58.4% of LongDocURL's multi-page questions, which is 5.8 points below the plain page
ranking at the same page count, while on MMLongBench-Doc it is 2.3 points above. The VLM extraction stage adds a
smaller loss. The selector itself loses about the same small share of questions on both benchmarks. A fixed
round-robin of the page ranking and the element route is the best or tied-best candidate route on both benchmarks
offline, which makes it the candidate for the end-to-end test.

## Matched baselines

The README compares the best selector with v0 top-k (raw ColQwen2.5). With the same version's top-k, which uses the
same page text channel, the gains are +11.0 points of complete@5 on MMLongBench-Doc (53.5 to 64.5) and +1.9 on
LongDocURL (42.9 to 44.8). The gap between the benchmarks is still large.

## Dataset characteristics (multi-page questions)

| | MMLongBench-Doc | LongDocURL |
|---|---|---|
| questions | 310 | 1,176 |
| document length, median pages (IQR) | 30 (23 to 63) | 84 (67 to 111) |
| gold pages 2 / 3 / 4 to 5 (%) | 75.8 / 12.9 / 11.3 | 76.9 / 15.6 / 7.6 |
| gold span, median pages | 2 | 2 |
| questions with two adjacent gold pages (%) | 57.4 | 62.1 |
| cross-modality questions (%) | 35.2 | 46.9 |
| needs from the d3 decomposer, 1 / 2 / 3+ (%) | 33.5 / 58.7 / 7.7 | 36.1 / 52.0 / 11.8 |
| gold page forms, harmonised: Text / Layout / Table / Figure incl. Chart (%) | 25.1 / 6.6 / 26.3 / 42.0 | 48.4 / 23.0 / 18.1 / 10.6 |
| answer format: Str / List / Int / Float (%) | 18.4 / 20.0 / 41.3 / 20.3 | 41.3 / 36.8 / 16.3 / 5.4 |
| gold pages, median raw ColQwen2.5 rank | 3 | 3 |
| gold pages ranked in top 10 / beyond 20 (%) | 79.6 / 11.4 | 76.2 / 14.1 |

- The question shapes are close. Both have about three quarters two-page questions, a median gold span of 2 pages,
  and a similar share of decompositions with two or more needs.
- The evidence forms differ most. MMLongBench-Doc's gold pages are mostly figures, charts and tables, while
  LongDocURL's are mostly text and layout (71% against 32%). The element route was built and tuned on MMLongBench-Doc
  with a table emphasis (per-form retrieval, table heading crops, the rows bonus).
- LongDocURL documents are almost three times longer, yet the median gold-page rank is the same (3), so a longer
  document does not by itself make the gold pages harder for ColQwen2.5 to find.
- The structure labels of Analysis 2 (partition, composition, redundant, locator) exist for 20 MMLongBench-Doc
  multi-page questions and none on LongDocURL. Whether LongDocURL has fewer questions where complementarity should
  help is therefore still open (P0.5). Page count and modality are not used as a stand-in.

## Stage-wise trace (P0.6)

Same configuration on both benchmarks: v2_page_tab_nr, selector evidence_cont_tab0.25, k = 5, Qwen3-VL-8B reading
whole candidate pages, and the Qwen3-VL-8B reasoning reader.

| stage | metric | MMLB | LDU |
|---|---|---|---|
| initial retrieval | top-k complete@5 (page text fused) | 53.5 | 42.9 |
| candidates | all gold pages among the VLM's pages | 72.9 | 58.4 |
| candidates | gold pages among the VLM's pages | 82.7 | 77.4 |
| VLM extraction | gold page has a fact, given it is a candidate | 72.0 | 70.3 |
| VLM extraction | every gold page has a fact, given all are candidates | 51.8 | 39.7 |
| selection | gold page selected, given it has a fact | 96.4 | 96.9 |
| selection | gold page selected, given it is a candidate without a fact | 70.3 | 63.5 |
| selection | complete@5, given all gold pages are candidates | 86.7 | 75.8 |
| final | complete@5 | 64.5 | 44.8 |
| reader | accuracy with complete / incomplete evidence | 54.0 / 21.8 | 71.2 / 55.6 |
| reader | accuracy on gold pages only | 51.3 | 68.4 |

Where each multi-page question is first lost (% of questions):

| | MMLB | LDU |
|---|---|---|
| complete | 64.5 | 44.8 |
| a gold page never reaches the candidates | 25.8 | 41.1 |
| all gold pages are candidates, but one gets no fact | 8.1 | 12.6 |
| every gold page has a fact, but one is not selected | 1.6 | 1.5 |

- **Candidates explain most of the gap.** The share of questions lost before the VLM sees the evidence is 15.3 points
  higher on LongDocURL, out of a 19.7-point difference in final complete@5.
- **VLM extraction explains a smaller part.** The per-page fact rate is nearly the same (72.0 against 70.3), but
  LongDocURL questions more often have one gold page without a fact, 4.5 points more of all questions.
- **The selector is not the cause.** Once a gold page has a fact it is kept 96 to 97% of the time on both benchmarks,
  and the selector loses 1.5 to 1.6% of questions on both. Together with RQ1, the selection objective is not what
  fails to transfer.
- **Answers depend less on complete evidence on LongDocURL.** The reader is right on 55.6% of LongDocURL questions
  with incomplete evidence, against 21.8% on MMLongBench-Doc, and the gold pages add only 7 points over v0 top-k
  pages (68.4 against 61.2 with the same reader).
  LongDocURL's scorer gives credit for close string and list matches, and many of its "multi-page" questions can be
  answered from one of the pages. So the same retrieval gain moves accuracy less there. The two benchmarks' raw
  accuracies are not comparable, because their scorers differ.
- A fact citing a gold page is not checked for correctness here. The extraction numbers are an upper bound on correct
  extraction until a sample of facts is audited.

## Candidate routes at matched page counts (P0.7)

Every route is cut to the same number of unique pages per question. "n" is the number of pages the VLM actually read
for that question (10.6 on MMLongBench-Doc and 12.2 on LongDocURL on average), so the elem row at n is the existing
candidate set. All routes use v2_page_tab's inputs, and no VLM is called. Multi-page candidate-complete recall (%):

| route | MMLB N = 5 | N = 10 | N = n | N = 20 | LDU N = 5 | N = 10 | N = n | N = 20 |
|---|---|---|---|---|---|---|---|---|
| colqwen (raw page ranking) | 51.3 | 68.4 | 70.3 | 81.9 | 42.2 | 58.6 | 62.8 | 74.0 |
| colqwen_need_rrf (question and needs fused) | 48.1 | 67.7 | 69.4 | 83.9 | 39.7 | 56.3 | 61.1 | 72.2 |
| pagetext (ColQwen2.5 + page text) | 53.5 | 69.7 | 70.6 | 83.5 | 42.9 | 60.5 | 64.2 | 74.1 |
| pagetext_need_rrf | 48.4 | 69.4 | 69.7 | 86.1 | 39.9 | 57.1 | 61.8 | 72.7 |
| elem (existing element route) | 56.1 | 72.9 | 72.9 | 86.8 | 39.1 | 55.3 | 58.4 | 71.3 |
| hybrid (colqwen and elem, round robin) | 56.5 | 71.9 | 74.5 | 86.5 | 42.2 | 58.2 | 64.2 | 74.1 |
| hybrid_pt (pagetext and elem, round robin) | 56.1 | 74.2 | **75.8** | 86.8 | 41.9 | 59.4 | **64.6** | 74.1 |
| hybrid3_pt (pagetext, pagetext_need_rrf and elem) | 54.8 | 73.2 | 75.5 | 86.5 | 42.3 | 59.1 | 64.2 | 74.2 |

Paired at N = n (multi-page, wins and losses for the first route):

| comparison | MMLB | LDU |
|---|---|---|
| elem vs pagetext | +2.3, 26 / 19, p = 0.37 | -5.8, 48 / 116, p < 0.001 (dev -7.6, test -4.9) |
| hybrid_pt vs elem | +2.9, 15 / 6, p = 0.08 | +6.2, 93 / 20, p < 0.001 |
| hybrid_pt vs pagetext | +5.2, 23 / 7, p = 0.005 | +0.4, 38 / 33, p = 0.64 |

- **The element route does not transfer.** It is the best single route on MMLongBench-Doc and the worst on
  LongDocURL, and the loss is consistent on dev and test. By form, it gains on tables on both benchmarks (MMLB 86.7%
  of table gold pages against 77.4% for pagetext; LDU 85.8% against 85.6%) and loses on text, layout and figures on
  LongDocURL (text 78.7 against 82.0, layout 68.0 against 71.7, figure 77.5 against 80.3). LongDocURL's evidence is
  mostly text and layout, so the losses outweigh the gain.
- **Need-aware page retrieval does not help** at any budget below 20 on either benchmark. Fusing the needs with the
  question by reciprocal-rank fusion is 0.3 to 5.1 points below the question alone.
- **The fixed round-robin hybrid is the best route on both benchmarks** at the VLM's own page count: +2.9 over the
  existing route on MMLongBench-Doc and +6.2 on LongDocURL, and at most 1.1 points below the best single route at
  N = 10 or n (LongDocURL, N = 10: 59.4 against 60.5 for pagetext). It also keeps single-page recall (94.3% at n on MMLB against 94.9% for elem, 96.4% on LDU
  against 95.6%). It has no weights to tune.
- These are candidate ceilings, not final retrieval. Whether the extra candidates become complete@5 depends on the
  VLM stating facts for them, which is the P1.2 end-to-end test. Since the selector keeps 96 to 97% of gold pages with
  a fact, the candidate gain should carry through in proportion to the fact rate (about 70%), but that is a
  prediction to test, not a result.

## Remaining limitations and open questions

- Evidence structure on both benchmarks (P0.5) is not labelled yet, so whether LongDocURL has fewer questions where
  set selection could help is not known.
- The matched top-k page sets on LongDocURL (page text fused) have cached reader answers for only 531 of 1,176
  multi-page questions. The README's LongDocURL reader table compares the selector with v0 top-k (raw ColQwen2.5), a
  different configuration. A matched reader comparison needs about 645 reader jobs per reader.
- Fact correctness is not audited, and the routes were chosen and compared on the same questions as all earlier work.
