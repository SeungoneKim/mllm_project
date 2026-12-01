"""The three versions of the pipeline, selected with IDEA23_VERSION (pipeline.py --version sets it).

Every version answers the same test questions with the same frozen reader and gives it exactly k pages; the versions
differ in the unit that is retrieved and in what the selector knows about modality.

  v0  page       Pages are the units. Coverage over the decomposed needs of the question (Idea 2, the midterm
                 baseline).
  v1  page_mod   v0 plus modality at page level. Each need is labelled with the evidence forms it expects (text,
                 table, chart, figure, layout; predicted from the question only) and each page with the forms it
                 contains (from the layout detector); a page of another form covers a need only at a discount
                 (Idea 3 at page level).
  v2  evidence   Evidence units. Pages are split into elements by a layout detector and elements are retrieved per
                 form; a VLM merges the retrieved elements into atomic facts, keeping one copy of redundant evidence
                 and marking facts that need several elements together; coverage then runs over facts, and the
                 pages that hold the chosen facts go to the reader (Ideas 2 and 3 together, at evidence level).

`methods` are the selectors a version computes (selection.py) and `reader` those the reader answers. Selectors shared
with an earlier version give the same pages, so their answers come from the shared answer cache at no cost. `main` is
the version's own method, and analyze.py compares every method with each of the `paired` baselines. v2 reads the
elements with `agg_model`; v2_32b is the same version with a larger VLM, and v2_page a control in which the same VLM
reads the candidates' whole pages (1,024 visual tokens each) instead of the element crops, so that what the evidence
level adds can be told apart from what a VLM reading the candidates adds; v2_page_eq gives the pages only the crops'
total visual-token budget (384 tokens a page).
"""

VERSIONS = {
    "v0": {
        "name": "page",
        "methods": ["topk", "bm25", "hybrid", "mmr", "decomp_rrf", "coverage", "coverage_beam", "coverage_full", "gold"],
        "reader": ["topk", "hybrid", "mmr", "decomp_rrf", "coverage", "coverage_beam", "gold"],
        "main": "coverage",
        "paired": ["topk"],
    },
    "v1": {
        "name": "page_mod",
        "methods": ["topk", "coverage", "coverage_mod", "coverage_mod_beam", "gold"],
        "reader": ["topk", "coverage", "coverage_mod", "coverage_mod_beam", "gold"],
        "main": "coverage_mod",
        "paired": ["topk", "coverage"],
    },
    "v2": {
        "name": "evidence",
        "methods": ["topk", "coverage", "coverage_mod", "elem_topk", "elem_coverage", "elem_coverage_mod", "evidence",
                    "gold"],
        "reader": ["topk", "coverage", "coverage_mod", "elem_topk", "elem_coverage", "elem_coverage_mod", "evidence",
                   "gold"],
        "main": "evidence",
        "paired": ["topk", "coverage", "elem_coverage_mod"],
        "agg_model": "Qwen/Qwen3-VL-8B-Instruct",
    },
}
VERSIONS["v2_32b"] = {**VERSIONS["v2"], "name": "evidence_32b", "agg_model": "Qwen/Qwen3-VL-32B-Instruct",
                      "agg_sets": "multi",  # about 1 question per minute on two GPUs: multi-page questions only
                      "rename": {"evidence": "evidence_32b"}}  # how export.py tells it apart from v2
VERSIONS["v2_page"] = {**VERSIONS["v2"], "name": "evidence_page_vlm", "agg_unit": "page", "page_tokens": 1024,
                       "rename": {"evidence": "evidence_pagevlm"}}
# the same control at the crops' visual-token budget (about 4,000 per question over about 10.5 pages)
VERSIONS["v2_page_eq"] = {**VERSIONS["v2_page"], "name": "evidence_page_vlm_eq", "page_tokens": 384,
                          "rename": {"evidence": "evidence_pagevlm_eq"}}

# ---- after the midterm (TODO.md P0-P2) ----
# P1: v2_page with every reply re-read by the salvaging parser and one retry (simpler prompt) for the questions that
# still have no fact. The fair reference for the v3 runs, which use the same parser.
_ELEM_EXTRA = ["elem_coverage_tab", "evidence_cont"]
# The element cache was rebuilt on 2026-11-23 (the midterm's was not on this account); 13 of 133 documents came out
# with one or two elements more or fewer (detections at the confidence threshold), so the element scores and the
# VLM's facts were redone. v2_page_r is v2_page on the rebuilt elements: the reference for everything below.
# Old midterm folders are left as they were; out/element_scores_midterm.pkl is the midterm's element scores.
VERSIONS["v2_page_r"] = {**VERSIONS["v2_page"], "name": "evidence_page_vlm_rebuilt",
                         "methods": VERSIONS["v2"]["methods"][:-1] + _ELEM_EXTRA + ["gold"],
                         "reader": VERSIONS["v2"]["reader"][:-1] + _ELEM_EXTRA + ["gold"],
                         "rename": {"evidence": "evidence_pagevlm_r"}}
VERSIONS["v1_r"] = {**VERSIONS["v1"], "name": "page_mod_rebuilt", "reader": []}  # selection only, vs v1_oracle
VERSIONS["v2_page_fix"] = {**VERSIONS["v2_page_r"], "name": "evidence_page_vlm_fix", "agg_base": "v2_page_r",
                           "methods": VERSIONS["v2"]["methods"][:-1] + _ELEM_EXTRA + ["gold"],
                           "reader": VERSIONS["v2"]["reader"][:-1] + _ELEM_EXTRA + ["gold"],
                           "rename": {"evidence": "evidence_pagevlm_fix"}}
# P0: page context with element precision. Same candidates, prompt, reply limit (768) and parser as v2_page_r.
VERSIONS["v3a"] = {**VERSIONS["v2_page_r"], "name": "pages_boxed", "agg_unit": "page_boxes", "page_tokens": 1024,
                   "rename": {"evidence": "evidence_v3a"}}
VERSIONS["v3b"] = {**VERSIONS["v3a"], "name": "crops_context", "agg_unit": "element_ctx",
                   "rename": {"evidence": "evidence_v3b"}}
# 192 tokens per thumbnail and 256 per crop: about 4,100 visual tokens per question, against 3,850 for v2_page_eq
# and 3,650 for v2's crops (25 random questions), so v3c is compared at the crops' budget.
VERSIONS["v3c"] = {**VERSIONS["v3a"], "name": "thumb_crops", "agg_unit": "page_crops", "thumb_tokens": 192,
                   "element_tokens": 256, "rename": {"evidence": "evidence_v3c"}}
# P2: the form gate with oracle forms (each need gets the form of the gold page it scores highest, from
# out/page_tags.jsonl). Retrieval only: if even the true forms change nothing, the gate is dropped.
VERSIONS["v1_oracle"] = {**VERSIONS["v1"], "name": "page_mod_oracle", "forms": "oracle", "reader": []}
VERSIONS["v2_oracle"] = {**VERSIONS["v2"], "name": "evidence_mod_oracle", "forms": "oracle", "reader": [],
                         "methods": ["topk", "coverage", "coverage_mod", "elem_coverage", "elem_coverage_mod", "gold"], "main": "elem_coverage_mod",
                         "paired": ["topk", "coverage"]}
# P1: the decomposer with rules for counting / enumeration, implicit formulas and comparisons (decompose.py
# PROMPTS["v2"]); its needs are scored into out/scores_d2.pkl. v0's selectors on the new needs.
VERSIONS["v0_d2"] = {**VERSIONS["v0"], "name": "page_decomp2", "decomp": "d2"}

# After P0-P2: the table channel in the fill-up of evidence_cont (selection.TAB_WEIGHTS), its weight chosen on dev.
VERSIONS["v2_page_fix"]["methods"] = VERSIONS["v2_page_fix"]["methods"][:-1] + [
    "evidence_cont_tab0.25", "evidence_cont_tab0.5", "evidence_cont_tab1", "gold"]
# The weight 0.25 was the best on dev (multi c@5 64.6 against 63.5 for 0.5 and 1, single-page unchanged); the reader
# answers that and its references.
VERSIONS["v2_page_fix"]["reader"] = ["topk", "coverage", "elem_coverage_mod", "evidence", "evidence_cont", "evidence_cont_tab0.25",
                                     "gold"]
VERSIONS["v2_page_fix"]["main"] = "evidence_cont_tab0.25"
VERSIONS["v2_page_fix"]["paired"] = ["topk", "elem_coverage_mod", "evidence", "evidence_cont"]

# Tables, retrieval side: 45 of the 54 table gold pages evidence_cont_tab0.25 drops never reach the VLM
# (out/v2_page_fix/table_check.md). page_text.py describes each page by its headings, table titles and captions and
# scores it with Qwen3-Embedding-4B; the dense channel at w = 0.25 with the d1 needs was best on dev
# (out/page_text_sweep.md). It changes the VLM's candidate pages, so the facts are redone (reused where unchanged).
VERSIONS["v2_page_pt"] = {**VERSIONS["v2_page_fix"], "name": "evidence_page_vlm_pagetext", "agg_base": "v2_page_pt",
                          "page_text": {"channel": "dense", "w": 0.25},
                          "rename": {"evidence": "evidence_pagevlm_pt"}}
# The fused scores move only 4 more table gold pages into the VLM's candidates (148 against 144 of 195) while changing
# the candidates of 711 of 763 questions, so v2_page_pt's VLM run is not worth it. v2_page_fix_pt keeps v2_page_fix's
# facts (its candidates and VLM replies, out/v2_page_fix/unit_scores.pkl copied) and uses the fused page scores only
# in the selectors and the fill-up after the facts' pages.
VERSIONS["v2_page_fix_pt"] = {**VERSIONS["v2_page_fix"], "name": "evidence_page_vlm_fix_pagetext",
                              "page_text": {"channel": "dense", "w": 0.25},
                              "rename": {"evidence": "evidence_pagevlm_fix_pt"}}
VERSIONS["v2_page_fix_pt"]["reader"] = ["topk", "coverage", "evidence", "evidence_cont", "evidence_cont_tab0.25", "gold"]
VERSIONS["v2_page_fix_pt"]["main"] = "evidence_cont_tab0.25"
VERSIONS["v2_page_fix_pt"]["paired"] = ["topk", "evidence", "evidence_cont"]

# Tables at retrieval, the second round (table_text.py, embed.py tables_head, decompose.py d3; out/table_sweep.md):
# the needs name the statement a quantity is reported in (d3), each table is scored by its crop widened to take in its
# heading, and table elements get a text bonus from their best row (dense, w = 0.25). Chosen on dev by the share of
# questions with every gold page among the VLM's candidates (75.0 against 71.9 for v2_page_fix_pt's inputs); table
# gold pages among the candidates go from 148 to 169 of 195. It changes the candidates, so the VLM reads them again:
# its own aggregation (agg_base is itself), then reparse and retry as in v2_page_fix.
VERSIONS["v2_page_tab"] = {**VERSIONS["v2_page_fix_pt"], "name": "evidence_page_vlm_tables", "agg_base": "v2_page_tab",
                           "decomp": "d3", "tables": {"heading": True, "rows": {"channel": "dense", "w": 0.25}},
                           "rename": {"evidence": "evidence_pagevlm_tab"}}
# v2_page_tab moves table gold pages in (missed 26.2% -> 18.5%) but pushes others out (Layout 20.4% -> 30.6%), and
# complete@5 is 13 wins to 12 losses against v2_page_fix_pt. Selection-only variants on v2_page_tab's facts and
# candidates (out/v2_page_tab/unit_scores.pkl and candidates.jsonl copied), to see which part does the crowding.
# _nr drops the rows bonus, _plain also the heading crops (the d3 needs stay: the facts were scored against them).
VERSIONS["v2_page_tab_nr"] = {**VERSIONS["v2_page_tab"], "name": "evidence_page_vlm_tables_norows",
                              "tables": {"heading": True}, "rename": {"evidence": "evidence_pagevlm_tab_nr"}}
VERSIONS["v2_page_tab_plain"] = {**VERSIONS["v2_page_tab_nr"], "name": "evidence_page_vlm_tables_plain",
                                 "tables": {}, "rename": {"evidence": "evidence_pagevlm_tab_plain"}}
# Result (selection only, same facts): the rows bonus in the selectors is what crowds the other forms out. With the
# rows used for the VLM's candidates only, the best selector reaches complete@5 64.5 (dev 67.7, test 63.1; single
# 90.9), against 62.9 for v2_page_tab and 62.6 for v2_page_fix_pt (12 wins, 6 losses, p = 0.24). _plain ties on dev for
# the best selector (67.7) and is behind for evidence_cont (64.6 against 66.7), so v2_page_tab_nr is the version read.
VERSIONS["v2_page_tab_nr"]["reader"] = VERSIONS["v2_page_fix_pt"]["reader"]

# ---- rq12 (rq12/PLAN.md): RQ1 and RQ2 follow-ups, 2026-11-27 ----
# Selection-only versions holding page sets of the matched selector comparison (rq12/select_matched.py), so that the
# frozen readers answer them through the shared answer caches. rq12/export_reader.py writes
# out*/rq12_<base>/selections.jsonl; nothing is selected by selection.py for these.
#   rq_ind_plain / rq_ind_full  fact_rel+fill_q (independent fact ranking, fill by question score), plain / full
#   rq_cov_plain / rq_cov_full  fact_cov+fill_cov (= evidence / evidence_cont_tab0.25, already read)
#   rq_topk                     page_rel (the version's own top-k, page text fused)
# P1.2: the VLM reads the candidates of the round-robin hybrid route (rq12/candidates_offline.py hybrid_pt: the page
# text ranking and the element route alternating), cut to the same number of pages per question as v2_page_tab's
# candidates, so the visual-token budget is unchanged. Everything else as v2_page_tab_nr; a new aggregation (its own
# agg_base for reparse and retry). Candidates written by rq12/make_hybrid_candidates.py.
VERSIONS["v2_page_hyb"] = {**VERSIONS["v2_page_tab_nr"], "name": "evidence_page_vlm_hybrid", "agg_base": "v2_page_hyb",
                           "rename": {"evidence": "evidence_pagevlm_hyb"}}
for _b in ("v2_page_fix_pt", "v2_page_tab_nr", "v2_page_hyb"):
    VERSIONS[f"rq12_{_b}"] = {**VERSIONS[_b], "name": f"rq12_{_b}",
                              "reader": ["rq_ind_plain", "rq_ind_full", "rq_cov_plain", "rq_cov_full", "rq_topk"]}
