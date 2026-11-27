# Summary (interim, 2026-11-27)

This summary covers P0.1 to P0.4, P0.6 and P0.7. They use only cached inputs, and no new VLM or reader job was run.
P0.5 (evidence structure) and all P1 steps are not done yet. Details are in `results_complementarity.md` and
`results_generalizability.md`, the plan and its deviations in `PLAN.md`.

## Measured results

- Every selection script reproduces the stored selections of the existing selectors page for page, on both
  benchmarks, before it writes anything.
- **Fact stage.** Coverage over the VLM's facts and independent ranking of the same fact pages give the same
  complete@5 on MMLongBench-Doc (0 wins, 0 losses) and differ by one question net on LongDocURL (1 / 4). The facts lie
  on a median of 2 pages, so the two rules can differ on only about 8% of questions at k = 5.
- **Whole selector.** Against an independent selector that ranks the fact pages and fills the rest by the question
  score, the existing selector is +1.0 (3 / 0) and +0.3 (3 / 2) on MMLongBench-Doc and -0.6 (2 / 9) on LongDocURL at
  k = 5, and -1.3, 0.0 and -1.1 (LongDocURL 7 / 20, p = 0.019) at k = 3. These comparisons are exploratory.
- **Pre-registered tests.** Of six, only need coverage against the pre-registered independent need ranking passes the
  Holm correction (MMLongBench-Doc, +6.1, 24 / 5). That baseline is 4 points below plain question top-k, so the test
  does not isolate set selection.
- **VLM facts.** Ranked independently, the facts beat page top-k by +5.8 to +9.0 points on MMLongBench-Doc and +2.3
  on LongDocURL.
- **Relations.** The VLM marks no redundant copy in any multi-page question, so `same_as` never acts. Disabling
  joint-evidence handling costs 0.3 to 0.6 points.
- **Stages.** On both benchmarks the selector keeps 96 to 97% of gold pages that have a fact. LongDocURL loses 15.3
  points more of its questions at the candidate stage and 4.5 points more at fact extraction.
- **Candidates.** At the same page count, the element route is 5.8 points below the page ranking on LongDocURL
  (p < 0.001) and 2.3 points above on MMLongBench-Doc. A fixed round-robin of the two is the best route on both
  (+2.9 and +6.2 over the element route).

## Answers to the research questions so far

1. **Does set selection beat independent ranking with the same evidence information?** Not measurably in the current
   pipeline. With the same facts and scores, the difference is within about 1 point on both benchmarks and both
   budgets, and its sign is not stable.
2. **How much of the improvement is set selection?** At most about 1 point of the 9 to 11 points that the evidence
   selector gains over the matched top-k on MMLongBench-Doc, and none of the 1.9 points on LongDocURL. The VLM reading
   the candidate pages accounts for the rest. Without facts, need coverage adds about 2 points over top-k on
   MMLongBench-Doc, all on questions with two or more needs.
3. **Which evidence structures benefit?** Not answered yet (P0.5). The observed cases point in two directions. Coverage
   helps when a formula needs inputs from different statements (two Amazon ratio questions). It hurts when evidence
   runs over consecutive pages, because the second page looks redundant to the need scores.
4. **Which stage explains the smaller gain on LongDocURL?** Mainly the candidate stage, then VLM extraction. The
   selector loses the same small share of questions on both benchmarks. The element route was built around tables and
   figures, while LongDocURL's evidence is mostly text and layout.
5. **Can one frozen configuration improve both benchmarks without hurting single-page retrieval?** At the candidate
   stage, the round-robin hybrid does so offline. The end-to-end test needs a new VLM run (P1.2).
6. **Do retrieval gains turn into answer gains?** For the existing selector against top-k on MMLongBench-Doc, yes (32B
   reasoning reader, +4.8 to +6.1, p = 0.009 to 0.036). For the RQ1 page sets, the reader has not been run.
7. **Supported and unsupported claims.** See below.

## Supported interpretations

- The evidence selector's gain is a gain in relevance estimation from the VLM reading candidate pages and stating
  facts. Set-level selection over those facts adds little or nothing.
- The method's transfer problem is in candidate generation, specifically the element route, and not in the selection
  objective.

## Rejected or unsupported claims

- "Complementarity-aware set selection is the source of the improvement" is not supported by the matched comparisons.
- "The VLM's redundancy relations help selection" cannot hold for this VLM, because it never marks redundancy on
  multi-page questions.
- "LongDocURL has fewer complementary questions" is neither supported nor rejected, since structure labels are missing.

## Limitations

- The decisive RQ1 comparison uses an independent baseline added after the first results. It is the plainest
  baseline and was not tuned, but it is exploratory.
- Both dev and test documents were used in earlier development on both benchmarks, so nothing here is a clean held-out
  evaluation.
- Fact correctness is not audited, and gold fact annotations for "distinct facts covered" do not exist.

## Next steps and their cost

| step | why | new model calls |
|---|---|---|
| P0.5 structure labels | needed for question 3 and for the LongDocURL composition question | an annotation pass, on a sample or with a VLM checked against the 20 hand labels |
| reader on the RQ1 page sets | check that the null retrieval result also holds for answers | about 40 (MMLB) and 175 (LDU) reader jobs per reader for `fact_rel+fill_q` |
| reader on matched top-k, LongDocURL | the existing LDU reader table uses v0 top-k | about 645 reader jobs per reader |
| P1.2 end-to-end hybrid_pt candidates | test whether the candidate gain survives the VLM and selector | one Qwen3-VL-8B fact run per benchmark, about 1.3 GPU hours (MMLB) and 4.5 GPU hours (LDU) at the measured 6.2 s per question |
| relation-rich facts | the only setting where set selection over facts could still differ | a stronger VLM (the midterm 32B on crops marked redundancy in 30% and joint facts in 25% of questions) |
