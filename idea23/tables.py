"""Step 6d (CPU, no dependencies): the result tables as LaTeX, one file per table.

  python tables.py        # writes out/tables/*.tex from out/dashboard/errors.json

Each file is a bare `table` environment with booktabs rules, ready for \\input{} in the paper. Nothing is
recomputed here: every number comes from errors.json (error_export.py), which comes from the per-question tables
analyze.py writes.
"""
import json
from pathlib import Path

OUT = Path(__file__).resolve().parent / "out"
TAB = OUT / "tables"


def f(v, nd=1):
    return "--" if v is None else f"{v:.{nd}f}"


def wl(w, l):
    return "--" if w is None else f"{w}/{l}"


def table(body, caption, label, cols, width=False, note=None):
    inner = "\n".join("  " + r for r in body)
    resize = ("\\resizebox{\\columnwidth}{!}{%\n", "}%\n") if width else ("", "")
    return (f"\\begin{{table}}[t]\n\\centering\n\\small\n{resize[0]}"
            f"\\begin{{tabular}}{{{cols}}}\n\\toprule\n{inner}\n\\bottomrule\n\\end{{tabular}}%\n{resize[1]}"
            + (f"\\vspace{{2pt}}\n{{\\footnotesize {note}}}\n" if note else "")
            + f"\\caption{{{caption}}}\n\\label{{{label}}}\n\\end{{table}}\n")


def versions(d):
    """One row per thing a version may or may not do. The last four are the four parts the v2 ablation takes
    apart (Table~ref tab:idea2_ladder), in the same order, so the two tables can be read against each other:
    set coverage is shared by all three versions, and the VLM is v2 alone."""
    rows = [
        r"\textbf{} & \textbf{v0} & \textbf{v1} & \textbf{v2} \\", r"\midrule",
        r"Multimodal-aware & No & Yes & Yes \\",
        r"\midrule",
        r"Retrieval granularity & Page-level & Page-level & Element-level \\",
        r"Set coverage over needs & over pages & over pages & over the VLM's facts \\",
        r"Expected evidence form & Not considered & Considered & Considered \\",
        r"Evidence form detection & No & Yes & Yes \\",
        r"VLM reads the candidates & No & No & Yes \\",
    ]
    return table(rows,
                 "Comparison of retrieval pipeline versions. The lower block lists the four parts the v2 ablation "
                 "takes apart in Table~\\ref{tab:idea2_ladder}, in the same order. Set coverage is what separates "
                 "v0 from top-$k$ and is shared by all three versions; the VLM that reads the retrieved candidates "
                 "is v2 alone.",
                 "tab:idea2_pipeline_versions", "lccc", width=True)


def baselines(d, group="multi"):
    rows = [r"Selector & All evidence & Reader acc. & vs.\ top-$k$ & $p$ \\", r"\midrule"]
    for r in d["baselines"]:
        if r["group"] != group:
            continue
        name = r["label"]
        if r["method"] == "coverage":
            rows.append(r"\midrule")
            name = r"\textbf{v0: set coverage}"
        acc = "--" if r["acc"] is None else f(r["acc"])
        p = "--" if r["p"] is None else f"{r['p']:.4f}"
        w = "--" if r["p"] is None else wl(r["wins"], r["losses"])  # top-k is the baseline: no pair with itself
        rows.append(f"{name} & {f(r['complete'])} & {acc} & {w} & {p} \\\\")
    return table(rows,
                 "Set coverage against the published baselines on the 310 multi-page questions at $k=5$. "
                 "\\emph{All evidence} is the share of questions whose every labelled evidence page is selected. "
                 "Wins/losses and the exact McNemar $p$ are against top-$k$ on the same questions. BM25 is scored "
                 "but not read.",
                 "tab:idea2_baselines", "lrrrr", width=True)


def main_table(d):
    order = ["top-k", "v0 coverage", "v1 coverage + forms", "v2 facts, VLM reads crops", "gold pages only"]
    name = {"top-k": "Top-$k$ (M3DocRAG)", "v0 coverage": r"\textbf{v0}: need coverage",
            "v1 coverage + forms": r"\textbf{v1}: + expected form",
            "v2 facts, VLM reads crops": r"\textbf{v2}: evidence facts",
            "v2_page facts, VLM reads pages": r"\quad v2$_\text{page}$: VLM reads whole pages",
            "v2_page_eq, pages at the crops' budget": r"\quad v2$_\text{page-eq}$: pages, crop budget",
            "v2_32b facts, Qwen3-VL-32B on crops": r"\quad v2$_\text{32B}$: Qwen3-VL-32B",
            "gold pages only": "Gold pages (reader ceiling)"}
    get = lambda label, group: next((r for r in d["budget"] if r["label"] == label and r["group"] == group
                                     and (r["k"] == 5 or label == "gold pages only")), None)
    rows = [r"& \multicolumn{2}{c}{Multi-page (310)} & \multicolumn{2}{c}{Single-page (453)} \\",
            r"\cmidrule(lr){2-3}\cmidrule(lr){4-5}",
            r"Selector & All evid. & Acc. & All evid. & Acc. \\", r"\midrule"]
    for label in order:
        m, c = get(label, "multi"), get(label, "control")
        if not m and not c:
            continue
        if label == "gold pages only":
            rows.append(r"\midrule")
        cells = []
        for r in (m, c):
            cells.append("--" if (not r or label == "gold pages only") else f(r["complete"]))
            cells.append("--" if not r or r["acc"] is None else f(r["acc"]))
        rows.append(f"{name.get(label, label)} & " + " & ".join(cells) + r" \\")
    return table(rows,
                 "The three pipeline versions at $k=5$; the v2 variants are in Table~\\ref{tab:idea2_ladder}. "
                 "\\emph{All evid.} is the share "
                 "of questions whose every labelled evidence page is selected; \\emph{Acc.} is reader accuracy on "
                 "the same pages. The single-page set is the control a multi-page selector must not damage.",
                 "tab:idea2_main", "lrrrr", width=True)


# Which of v2's four parts each configuration still runs: element scoring, set coverage over needs, the
# expected-form discount, and the VLM that reads the candidates and states facts.
PARTS = ["Elem", "Cov", "Form", "VLM"]
CONFIGS = [
    ("evidence", r"\textbf{v2} (full)", (1, 1, 1, 1)),
    ("elem_coverage_mod", r"\quad $-$ VLM facts", (1, 1, 1, 0)),
    ("elem_coverage", r"\quad $-$ expected-form discount", (1, 1, 0, 0)),
    ("elem_topk", r"\quad $-$ set coverage", (1, 0, 0, 0)),
    ("topk", r"\quad $-$ element scoring $=$ top-$k$", (0, 0, 0, 0)),
]
PAGE_CONFIGS = [("coverage", r"\quad v0: coverage over whole pages", (0, 1, 0, 0)),
                ("coverage_mod", r"\quad v1: + form discount", (0, 1, 1, 0))]
SWAPS = [("v2_page facts, VLM reads pages", r"\quad crops $\rightarrow$ whole pages"),
         ("v2_page_eq, pages at the crops' budget", r"\quad whole pages, same token budget"),
         ("v2_32b facts, Qwen3-VL-32B on crops", r"\quad Qwen3-VL-8B $\rightarrow$ 32B")]


def ladder(d, group="multi"):
    """Everything that answers "what in v2 does the work". The tick grid says which of the four parts each row
    still runs, so a removal row is readable without tracing the text; the swaps keep all four and change what
    the VLM is given. Every delta is against the full system."""
    by = {r["method"]: r for r in d["ladder"] if r["group"] == group}
    var = {r["label"]: r for r in d["budget"] if r["group"] == group and r["k"] == 5}
    full = by["evidence"]
    tick = lambda on: " & ".join(r"$\bullet$" if x else "" for x in on)

    def signed(diff):
        return ("+" if diff > 0 else "$-$" if diff < 0 else "$\\pm$") + f"{abs(diff):.1f}"

    def line(label, r, on, prev=None):
        d_full = "--" if r is full else signed(r["complete"] - full["complete"])
        d_step = "--" if prev is None else signed(r["complete"] - prev)
        return (f"{label} & {tick(on)} & {f(r['complete'])} & {d_full} & {d_step} & "
                f"{f(r['acc'])} \\\\")

    rows = [r"Configuration & " + " & ".join(PARTS) +
            r" & All evid. & $\Delta$ full & $\Delta$ step & Acc. \\", r"\midrule"]
    rows.append(line(CONFIGS[0][1], full, CONFIGS[0][2]))
    rows += [r"\midrule", r"\multicolumn{9}{l}{\textit{remove a part (cumulative, top to bottom)}} \\"]
    prev = full["complete"]
    for m, lab, on in CONFIGS[1:]:
        if m not in by:
            continue
        rows.append(line(lab, by[m], on, prev))
        prev = by[m]["complete"]
    rows += [r"\midrule", r"\multicolumn{9}{l}{\textit{keep all four, change what the VLM is given}} \\"]
    rows += [line(lab, var[k], (1, 1, 1, 1)) for k, lab in SWAPS if k in var]
    rows += [r"\midrule", r"\multicolumn{9}{l}{\textit{page-level counterparts, for reference}} \\"]
    rows += [line(lab, by[m], on) for m, lab, on in PAGE_CONFIGS if m in by]
    return table(rows,
                 "What in v2 does the work, on the multi-page questions at $k=5$. The ticks are the four parts v2 "
                 "is made of: \\emph{Elem}, a page is scored by its best element crop rather than as a whole; "
                 "\\emph{Cov}, set coverage over the decomposed needs; \\emph{Form}, the discount on elements "
                 "whose form the need does not expect; \\emph{VLM}, a VLM reads the candidates and coverage runs "
                 "over the facts it states. Removals are cumulative, so the last row has nothing left and is plain "
                 "top-$k$. $\\Delta$~full is against the full system; $\\Delta$~step is against the row above, "
                 "that is, the effect of removing \\emph{only} the part named on the line given that everything "
                 "above it is already gone. A positive $\\Delta$~step means the part was costing the system "
                 "points: only set coverage and the VLM's facts earn their place, while the form discount "
                 "($+0.4$) and element scoring ($+1.6$) are better off removed. The swaps are each a single "
                 "change to the full system, so their $\\Delta$~full is already a one-step effect, and all three "
                 "beat it.",
                 "tab:idea2_ladder", "lcccc rrrr", width=True)


def component_quality(d):
    """One row per component: the metric that says how well it does its own job, and a reference point, because
    a bare percentage says nothing about whether the component is good."""
    q = d["component_quality"]
    dc, ef, gr, vl = q["decomposition"], q["expected_form"], q["granularity"], q["vlm_facts"]
    rows = [r"Component & Model & Its own metric & Value & For reference \\", r"\midrule",
            (r"Decomposition & Qwen3-8B & gold pages ranked first by some need & "
             f"{dc['gold_pages_ranked_first_by_some_need_pct']:.1f}\\% & "
             f"every gold page of a question for {dc['all_gold_ranked_first_by_needs_pct']:.1f}\\%; "
             f"it splits {100 - dc['single_need_pct']:.1f}\\% of questions \\\\"),
            (r"Expected evidence form & Qwen3-8B & micro F1 vs.\ the evidence-source labels & "
             f"{ef['micro_f1']:.1f}\\% & {ef['constant_baseline_f1']:.1f}\\% for the constant "
             f"``{ef['constant_baseline']}'' \\\\"),
            (r"Evidence form detection & PP-DocLayoutV3 & --- & \emph{not measured} & "
             r"no layout annotation in the benchmark \\"),
            (r"Element-level retrieval & ColQwen2.5 & gold pages reaching the candidate pool & "
             f"{gr['gold_pages_in_candidate_pool_pct']:.1f}\\% & "
             f"all of a question's for {gr['all_gold_in_pool_pct']:.1f}\\% of questions \\\\"),
            (r"VLM fact aggregation & Qwen3-VL-8B & gold pages it saw and stated a fact about & "
             f"{vl['fact_recall_of_seen_gold_pct']:.1f}\\% & "
             f"{vl['fact_recall_whole_pages_pct']:.1f}\\% reading whole pages; no fact at all for "
             f"{vl['no_fact_pct']:.1f}\\% \\\\")]
    return table(rows,
                 "How well each component does its own job, before asking whether the selector converts it. "
                 "Decomposition has no reference to score against -- the benchmark carries no gold "
                 "decomposition -- so its figure is functional: whether a sub-query ranks an evidence page first "
                 "in the document. "
                 "The reference column is what the number should be read against: the form predictor is clearly "
                 "better than a constant answer, and the question is therefore not whether it works but whether "
                 "the selector uses it (Table~\\ref{tab:idea2_ablation}). Evidence form detection has no entry: "
                 "MMLongBench-Doc carries no layout annotation. The form predictor is broken down per form in the "
                 "appendix.",
                 "tab:idea2_component_quality", "lllrl", width=True)


def form_accuracy(d):
    rows = [r"Form & Labelled & Predicted & P & R & F1 & Gold page \\", r"\midrule"]
    for r in d["component_quality"]["expected_form"]["per_form"]:
        rows.append(f"{r['form']} & {r['labelled']} & {r['predicted']} & {f(r['precision'])} & "
                    f"{f(r['recall'])} & {f(r['f1'])} & {f(r['page_hit'])} \\\\")
    q = d["component_quality"]["expected_form"]
    rows += [r"\midrule",
             (r"\textit{micro} & -- & -- & " + f"{f(q['micro_precision'])} & {f(q['micro_recall'])} & "
              f"{f(q['micro_f1'])} & {f(q['gold_page_form_predicted_pct'])} \\\\")]
    return table(rows,
                 "The expected-evidence-form predictor, per form, on the multi-page questions. P/R/F1 are against "
                 "the benchmark's question-level evidence-source labels, which the predictor never sees. "
                 "\\emph{Gold page} is the share of gold pages whose actual form (from the reader's page tagging) "
                 "the prediction contains.",
                 "tab:idea2_form_accuracy", "lrrrrrr", width=True)


def ablation(d):
    # Block titles carry the tick-grid abbreviation of Table~ref tab:idea2_ladder, so the three tables interlock.
    title = {"decomposition": r"\textbf{Set coverage over needs} (\emph{Cov}; top-$k$ $\rightarrow$ v0)",
             "expected form": r"\textbf{Evidence-form gate} (\emph{Form}; v0 $\rightarrow$ v1)",
             "granularity": r"\textbf{Element-level retrieval} (\emph{Elem}; v0 $\rightarrow$ v2)",
             "modality": r"\textbf{The same gate, by where the evidence sits} (\emph{Form}; v0 $\rightarrow$ v1)",
             "vlm facts": r"\textbf{VLM reads the candidates} (\emph{VLM}; v0 $\rightarrow$ v2)"}
    # (component, question, block title). The VLM's own facts are deliberately absent: splitting by where those
    # facts landed conditions on what v2 itself produced, and v2 takes the pages its facts point at first, so the
    # positive row would be true by construction. Its unconditioned contribution is in Table~ref tab:idea2_ladder.
    blocks = [("decomposition", "did the question split into several needs?"),
              ("expected form", "did the prediction match the form actually on each gold page?"),
              ("modality", "does the gate help where the evidence spans modalities?"),
              ("granularity", "did every evidence page reach the VLM in the candidates?")]
    rows = [r"Split & $n$ & Before & After & $\Delta$ & W/L & $p$ \\"]
    for component, q in blocks:
        rows.append(r"\midrule")
        rows.append(r"\multicolumn{7}{l}{" + title[component] + r"} \\")
        for r in d["ablation"]:
            if r["component"] != component or r["question"] != q:
                continue
            delta = r["new_complete"] - r["base_complete"]
            sign = "+" if delta > 0 else "$-$" if delta < 0 else "$\\pm$"
            rows.append(f"\\quad {r['split']} & {r['n']} & {f(r['base_complete'])} & {f(r['new_complete'])} & "
                        f"{sign}{abs(delta):.1f} & {r['wins']}/{r['losses']} & {r['p']:.3f} \\\\")
    return table(rows,
                 "Each component against the version below it, with the multi-page questions split by whether "
                 "that component did its job. The blocks are the parts named in "
                 "Tables~\\ref{tab:idea2_pipeline_versions} and~\\ref{tab:idea2_ladder}, with the tick-grid "
                 "abbreviation in italics. \\emph{Before} and \\emph{After} are the two versions in each block "
                 "header; both numbers are complete-evidence recall at $k=5$ on that split alone, and W/L counts "
                 "questions \\emph{After} completes and \\emph{Before} does not, and the reverse. A component "
                 "that matters shows a large $\\Delta$ where it succeeded and none where it failed. Every split here is "
                 "decided before any version runs, so the groups are not an artefact of what a version chose to "
                 "do. Three notes on reading it. \\emph{Cov} is the component, while the split is by what the "
                 "decomposer handed it: with a single need the coverage objective reduces to top-$k$ by "
                 "construction. \\emph{Form} is the gate as a whole, since the expected form and the detected "
                 "form are only ever compared with each other and disabling either one disables the gate "
                 "identically; the first split grades the prediction side, the only side with a reference to "
                 "score against, and the second asks whether the gate pays off where Idea~3 predicts it should. "
                 "The VLM\'s own facts are not a block here: splitting by where they landed would condition on "
                 "what v2 itself produced, and since v2 takes the pages its facts point at first, the positive "
                 "row would be true by construction; its unconditioned contribution is the $-2.0$ in "
                 "Table~\\ref{tab:idea2_ladder}. The splits were chosen after seeing the aggregate results, so "
                 "the $p$-values are descriptive.",
                 "tab:idea2_ablation", "lrrrrrr", width=True)


def failure(d, group="multi"):
    """Three bands, divided by what the same reader does with the gold pages."""
    name = {"topk": "Top-$k$", "coverage": "v0", "coverage_mod": "v1", "evidence": "v2",
            "evidence_pagevlm": r"v2$_\text{page}$"}
    rows = [r"& & \multicolumn{3}{c}{Wrong, right with gold pages} & \\",
            r"\cmidrule(lr){3-5}",
            r"Selector & Answered right & had the evidence & missed it & total & Wrong even with gold pages \\",
            r"\midrule"]
    for r in d["failure_split"]:
        if r["group"] != group:
            continue
        rows.append(f"{name.get(r['method'], r['method'])} & {r['right']} & "
                    f"{r['wrong_gold_right_had_evidence']} & {r['wrong_gold_right_missed_evidence']} & "
                    f"{r['wrong_gold_right']} & {r['wrong_gold_wrong']} \\\\")
    return table(rows,
                 "Where the wrong answers come from, on the 310 multi-page questions at $k=5$. Every question "
                 "falls in exactly one band, and the line between them is what the \\emph{same} reader does when "
                 "it is handed the labelled evidence pages instead of the selected ones. Only the middle band is "
                 "reachable: it is split by whether the selector already had every evidence page, so that the "
                 "extra pages are what broke the answer, or missed one. The last band is four to six times larger "
                 "and no selector moves it.",
                 "tab:idea2_failure", "lrrrrr", width=True)


def missed_form(d, group="multi"):
    methods = [("topk", "Top-$k$"), ("coverage", "v0"), ("coverage_mod", "v1"), ("evidence", "v2")]
    data = [r for r in d["missed_by_form"] if r["group"] == group]
    forms = []
    for r in data:
        if r["form"] not in forms:
            forms.append(r["form"])
    rows = [r"Form & Gold pages & " + " & ".join(lab for _, lab in methods) + r" \\", r"\midrule"]
    for form in forms:
        got = {r["method"]: r for r in data if r["form"] == form}
        n = next(iter(got.values()))["pages"]
        rows.append(f"{form} & {n} & " + " & ".join(f(got[m]["missed_pct"]) if m in got else "--"
                                                    for m, _ in methods) + r" \\")
    return table(rows,
                 "Share of the gold pages of each evidence form that the selector left out, over the multi-page "
                 "questions at $k=5$. The form of a gold page is the one the reader names for it. Tables are the "
                 "hard modality for every version and the only form on which the versions separate.",
                 "tab:idea2_missed_form", "lrrrrr", width=True)


def reasoning(d):
    name = {"topk": "Top-$k$'s five pages", "coverage": "v0's five pages", "gold": "The gold pages only"}
    rows = [r"Pages given & Short answer & Reason first & $\Delta$ & W/L & $p$ \\", r"\midrule"]
    for r in d["reasoning"]:
        delta = r["reasoning"] - r["short"]
        rows.append(f"{name.get(r['method'], r['method'])} & {f(r['short'])} & {f(r['reasoning'])} & "
                    f"+{delta:.1f} & {r['wins']}/{r['losses']} & {r['p']:.3f} \\\\")
    return table(rows,
                 "Reader accuracy on the multi-page questions when the same reader is asked to reason before "
                 "answering, on the same page sets. Run for top-$k$, v0 and the gold pages only: the cache does "
                 "not hold v1's or v2's page sets.",
                 "tab:idea2_reasoning", "lrrrrr", width=True)


TABLES = [("tab_versions", versions), ("tab_baselines", baselines), ("tab_reasoning", reasoning),
          ("tab_main", main_table), ("tab_failure", failure), ("tab_missed_form", missed_form),
          ("tab_ladder", ladder), ("tab_component_quality", component_quality),
          ("tab_form_accuracy", form_accuracy), ("tab_ablation", ablation)]


def main():
    d = json.loads((OUT / "dashboard" / "errors.json").read_text())
    TAB.mkdir(parents=True, exist_ok=True)
    print("tables in", TAB)
    for name, fn in TABLES:
        (TAB / f"{name}.tex").write_text(fn(d))
        print(f"  {name}.tex")


if __name__ == "__main__":
    main()
