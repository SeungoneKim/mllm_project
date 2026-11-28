# Summary (2026-11-27)

This summary covers P0.1 to P0.4, P0.6, P0.7, the readers on every new page set, and the end-to-end run of the
hybrid candidates (P1.2). P0.5 (evidence structure) and the remaining P1 steps are not done. Details are in
`results_complementarity.md` and `results_generalizability.md`, the plan and its deviations in `PLAN.md`.

## Measured results

- Every selection script reproduces the stored selections of the existing selectors page for page, on both
  benchmarks and on the new hybrid version, before it writes anything.
- **Fact stage.** Coverage over the VLM's facts and independent ranking of the same fact pages give the same
  complete@5 on MMLongBench-Doc (0 wins, 0 losses) and differ by at most one question net on LongDocURL. The facts lie
  on a median of 2 pages, so the two rules can differ on only about 8% of questions at k = 5.
- **Whole selector.** Against an independent selector that ranks the fact pages and fills the rest by the question
  score, the existing selector is between -0.6 and +1.0 points at k = 5 and between -1.3 and 0.0 at k = 3 over five
  runs (two benchmarks, three versions). The comparison is exploratory, because the baseline was added after the first
  results.
- **Answers.** With the readers held fixed (Qwen3-VL-8B short and reasoning, Qwen3-VL-32B reasoning), set selection
  gives no answer gain over the independent selector in any of 26 comparisons. The three cells below p = 0.05 all
  favour the independent selector by 6 or 7 questions, and none passes a correction.
- **Pre-registered tests.** Of six, only need coverage against the pre-registered independent need ranking passes the
  Holm correction (MMLongBench-Doc, +6.1, 24 / 5). That baseline is 4 points below plain question top-k, so the test
  does not isolate set selection.
- **VLM facts.** Ranked independently, the facts beat page top-k by +5.8 to +10.3 points of complete@5 on
  MMLongBench-Doc and +2.3 to +4.0 on LongDocURL. In answers they give +3.5 to +5.5 points on MMLongBench-Doc
  (significant with the 32B reasoning reader) and +0.6 to +1.5 on LongDocURL (not significant).
- **Relations.** The VLM marks no redundant copy in any multi-page question, so `same_as` never acts. Disabling
  joint-evidence handling costs 0.3 to 0.6 points.
- **Stages.** On both benchmarks the selector keeps 96 to 98% of gold pages that have a fact. LongDocURL loses 15.3
  points more of its questions at the candidate stage and 4.5 points more at fact extraction.
- **Candidates, offline.** At the same page count, the element route is 5.8 points below the page ranking on
  LongDocURL (p < 0.001) and 2.3 points above on MMLongBench-Doc. A fixed round robin of the two is the best route on
  both (+2.9 and +6.2 over the element route).
- **Candidates, end to end.** With the VLM reading the round-robin candidates at the same visual-token budget, the
  best selector's complete@5 rises from 44.8 to 47.4 on LongDocURL (59 / 28, p = 0.001, both splits) and from 64.5 to
  65.2 on MMLongBench-Doc (8 / 6, n.s.), with no loss on single-page questions. Answers do not change on either
  benchmark.

## Answers to the research questions

1. **Does set selection beat independent ranking with the same evidence information?** No, not measurably. With the
   same facts and scores, the difference is within about 1 point of complete evidence on both benchmarks, both
   budgets and both candidate sets, and the readers' answers show no difference either.
2. **How much of the improvement is set selection?** At most about 1 point of the 9 to 12 points that the evidence
   selector gains over the matched top-k on MMLongBench-Doc, and none of the gain on LongDocURL. The VLM reading the
   candidate pages accounts for the rest. Without facts, need coverage adds about 2 points over top-k on
   MMLongBench-Doc, all on questions with two or more needs.
3. **Which evidence structures benefit?** Not answered yet (P0.5). The observed cases point in two directions. Coverage
   helps when a formula needs inputs from different statements (two Amazon ratio questions). It hurts when evidence
   runs over consecutive pages, because the second page looks redundant to the need scores.
4. **Which stage explains the smaller gain on LongDocURL?** Mainly the candidate stage, then VLM extraction. Changing
   only the candidates raised LongDocURL's complete@5 by 2.6 points, which confirms the candidate stage causally. The
   selector loses the same small share of questions on both benchmarks. The reader also turns complete evidence into
   correct answers less often on LongDocURL, where incomplete evidence already gives 56% accuracy.
5. **Can one frozen configuration improve both benchmarks without hurting single-page retrieval?** For retrieval, yes.
   The round-robin candidates improve LongDocURL significantly and leave MMLongBench-Doc and both single-page sets
   unchanged. The configuration was chosen after looking at both benchmarks offline, so this is a retrospective
   result, not held-out transfer.
6. **Do retrieval gains turn into answer gains?** On MMLongBench-Doc, the gain of the facts over top-k does (+3.5 to
   +6.1 points with the Qwen3 readers). On LongDocURL, no retrieval change tested here moves accuracy significantly
   with Qwen3-VL-8B, including the 4.5-point complete@5 gain of the best selector over the matched top-k.
7. **Supported and unsupported claims.** See below.

## Supported interpretations

- The evidence selector's gain is a gain in relevance estimation from the VLM reading candidate pages and stating
  facts. Set-level selection over those facts adds nothing measurable, in retrieval or in answers.
- The method's transfer problem is in candidate generation, specifically the element route. Replacing it with a fixed
  round robin of page and element retrieval recovers part of the LongDocURL gap without hurting MMLongBench-Doc.

## Rejected or unsupported claims

- "Complementarity-aware set selection is the source of the improvement" is not supported by the matched comparisons,
  and the result does not change when the candidates are improved.
- "The VLM's redundancy relations help selection" cannot hold for this VLM, because it never marks redundancy on
  multi-page questions.
- "LongDocURL has fewer complementary questions" is neither supported nor rejected, since structure labels are missing.

## Limitations

- The decisive RQ1 comparison uses an independent baseline added after the first results. It is the plainest
  baseline and was not tuned, but it is exploratory.
- Both dev and test documents were used in earlier development on both benchmarks, so nothing here is a clean held-out
  evaluation. The dev and test splits agree in direction on the main comparisons.
- Fact correctness is not audited, and gold fact annotations for "distinct facts covered" do not exist.
- The 32B reader was run on MMLongBench-Doc only.

## Next steps

| step | why | cost |
|---|---|---|
| P0.5 structure labels | needed for question 3 and for the composition of LongDocURL | an annotation pass, by hand on a sample or with a VLM checked against the 20 hand labels |
| relation-rich facts | the one setting where set selection over facts could still differ: a VLM that marks joint and redundant evidence | a Qwen3-VL-32B fact run (the midterm 32B on crops marked redundancy in 30% and joint facts in 25% of questions) |
| 32B reader on LongDocURL | to see whether its retrieval gains can show in answers with a stronger reader | about 10 GPU hours with short answers, 37 with reasoning |
| make the hybrid route the default | it is the only change here that helps on one benchmark and costs nothing on the other | rerun of the reader tables on v2_page_hyb |
