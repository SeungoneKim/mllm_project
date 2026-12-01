"""Final report tables and headline statistics (CPU), recomputed from the committed outputs only.

  python rq12/report_final.py      writes rq12/out/final_tables.md and out/tables/tab_final_{ladder,matched}.tex

Unlike the other rq12 reports this needs no element cache. It reads the stored selections
(out*/<version>/selections.jsonl and the reader page sets out*/rq12_<version>/selections.jsonl), the cached reader
answers (out*/<reader>/answers_*.jsonl, keyed by question and sorted pages) and the question files of the two
benchmarks: MMLongBench-Doc as in common.py, and LongDocURL_public.jsonl from LDU_DIR (default
/data/user_data/$USER/longdocurl, the file of dengchao/LongDocURL on Hugging Face). On LongDocURL the evaluation sets
are taken from the stored selections, so the PDFs are not needed; the script checks that they hold the 1,176
multi-page and 1,091 single-page questions of common.eval_sets.

Statistics, as in report_rq1.py: exact McNemar on paired outcomes, a 95% interval for the difference in percentage
points from a bootstrap over documents (2,000 resamples, seed 0), and dev / test by compare.is_dev. The headline
family below is fixed in this file and Holm-corrected. It was chosen after the results were known (it summarises
them for the report), so its p values are descriptive.
"""
import json
import os
import sys
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
IDEA23 = HERE.parent
sys.path.insert(0, str(IDEA23))
sys.path.insert(0, str(HERE))
from report_rq1 import boot_ci, holm, mcnemar  # noqa: E402

OUTS = {"mmlb": IDEA23 / "out", "longdocurl": IDEA23 / "out_longdocurl"}
LDU_FILE = Path(os.environ.get("LDU_DIR", "/data/user_data/" + os.environ.get("USER", "") + "/longdocurl")) \
    / "LongDocURL_public.jsonl"
N_SETS = {"mmlb": (310, 453), "longdocurl": (1176, 1091)}
FINAL = "v2_page_hyb"  # the one frozen configuration run on both benchmarks
READERS = {  # label -> answer folder
    "7B": "reader", "8B": "reader_qwen3vl8b", "8B-R": "reader_cot_qwen3vl8b",
    "32B": "reader_qwen3vl32b", "32B-R": "reader_cot_qwen3vl32b"}
BEST = "evidence_cont_tab0.25"

# The retrieval ladder: (label, {bench: (version, method)}), each final step on top of the one before.
LADDER = [
    ("midterm", "Top-$k$ (M3DocRAG)", {"mmlb": ("v0", "topk"), "longdocurl": ("v0", "topk")}),
    ("midterm", "v0: coverage over needs", {"mmlb": ("v0", "coverage"), "longdocurl": ("v0", "coverage")}),
    ("midterm", "v1: + expected forms", {"mmlb": ("v1", "coverage_mod")}),
    ("midterm", "v2: crops, VLM facts", {"mmlb": ("v2", "evidence")}),
    ("midterm", "v2$_\\text{page}$: whole pages", {"mmlb": ("v2_page", "evidence")}),
    ("final", "whole pages, rebuilt index", {"mmlb": ("v2_page_fix", "evidence")}),
    ("final", "+ continuation pages", {"mmlb": ("v2_page_fix", "evidence_cont")}),
    ("final", "+ table text in fill-up", {"mmlb": ("v2_page_fix", BEST)}),
    ("final", "+ page text channel", {"mmlb": ("v2_page_fix_pt", BEST)}),
    ("final", "+ table-aware candidates", {"mmlb": ("v2_page_tab_nr", BEST), "longdocurl": ("v2_page_tab_nr", BEST)}),
    ("final", "+ hybrid candidates", {"mmlb": (FINAL, BEST), "longdocurl": (FINAL, BEST)}),
    ("ref", "Matched top-$k$", {"mmlb": (FINAL, "topk"), "longdocurl": (FINAL, "topk")}),
    ("ref", "Gold pages", {"mmlb": (FINAL, "gold"), "longdocurl": (FINAL, "gold")}),
]

# The matched selector comparison on the final configuration's facts (rq12/select_matched.py page sets, k = 5).
MATCHED = [
    ("Matched top-$k$", "rq_topk"),
    ("Coverage over needs", "coverage"),
    ("Facts, ranked independently", "rq_ind_full"),
    ("Facts, set coverage", "rq_cov_full"),
    ("Gold pages", "gold"),
]


def read_jsonl(p):
    with open(p) as f:
        return [json.loads(l) for l in f if l.strip()]


def is_dev(doc_id):
    import hashlib
    return int(hashlib.md5(doc_id.encode()).hexdigest(), 16) % 3 == 0


def questions(bench):
    """qid-indexed frame with doc_id, set, gold, answer, answer_format. On LongDocURL the answer keeps its JSON type
    (answer_raw in common.load_ldu), which is what score_ldu scores."""
    if bench == "mmlb":
        from common import load_qa, test_questions
        q = test_questions(load_qa()).set_index("qid")
        return q[["doc_id", "set", "gold", "answer", "answer_format"]]
    raw = read_jsonl(LDU_FILE)
    sets = {r["qid"]: r["set"] for r in read_jsonl(OUTS[bench] / FINAL / "selections.jsonl") if r["method"] == "gold"}
    formats = {"String": "Str", "Integer": "Int", "Float": "Float", "List": "List", "None": "None"}
    rows = [{"qid": i, "doc_id": r["doc_no"] + ".pdf", "set": sets[i], "gold": sorted(set(r["evidence_pages"])),
             "answer": r["answer"], "answer_format": formats.get(r["answer_format"], "Str")}
            for i, r in enumerate(raw) if i in sets]
    return pd.DataFrame(rows).set_index("qid")


def scorer(bench):
    if bench == "longdocurl":
        from score_ldu import Binary
        return Binary
    import importlib.util
    spec = importlib.util.spec_from_file_location("idea5_score", IDEA23.parent / "idea5" / "analysis" / "score.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class Bench:
    def __init__(self, bench):
        self.bench, self.out = bench, OUTS[bench]
        self.Q = questions(bench)
        n = (self.Q.set == "multi").sum(), (self.Q.set == "control").sum()
        assert n == N_SETS[bench], (bench, n)
        self.score = scorer(bench)
        self._sel, self._ans, self._ok = {}, {}, {}

    def pages(self, version, method, k=5):
        """{qid: pages} of a stored selection; rq_* methods come from the reader page sets of rq12_<version>."""
        src = f"rq12_{version}" if method.startswith("rq_") else version
        if src not in self._sel:
            self._sel[src] = {(r["qid"], r["method"], r["k"]): r["pages"]
                              for r in read_jsonl(self.out / src / "selections.jsonl")}
        sel = self._sel[src]
        return {q: sel[(q, method, k if method != "gold" else sel_k(sel, q))] for q in self.Q.index
                if (q, method, k if method != "gold" else sel_k(sel, q)) in sel}

    def complete(self, version, method, k=5):
        p = self.pages(version, method, k)
        return pd.Series({q: float(set(r.gold) <= set(p[q])) for q, r in self.Q.iterrows() if q in p})

    def answers(self, reader):
        if reader not in self._ans:
            a = {}
            for f in sorted((self.out / READERS[reader]).glob("answers_*.jsonl")):
                for r in read_jsonl(f):
                    a[(r["qid"], tuple(sorted(r["pages"])))] = r["pred"]
            self._ans[reader] = a
        return self._ans[reader]

    def correct(self, version, method, reader, k=5):
        """Per-question correctness on the multi-page questions, or None unless every question is cached."""
        key = (version, method, reader, k)
        if key not in self._ok:
            a, p = self.answers(reader), self.pages(version, method, k)
            multi = self.Q[self.Q.set == "multi"]
            got = {}
            for q, r in multi.iterrows():
                if q in p and (q, tuple(sorted(p[q]))) in a:
                    pred = a[(q, tuple(sorted(p[q])))]
                    got[q] = float(self.score.score(r.answer, pred, r.answer_format) > 0)
            self._ok[key] = pd.Series(got) if len(got) == len(multi) else None
        return self._ok[key]


def sel_k(sel, q):
    """The gold selection is stored once per question, at the k of its first row."""
    for k in (1, 3, 5, 10, None):
        if (q, "gold", k) in sel:
            return k
    return None


def pct(s, idx=None):
    s = s if idx is None else s.reindex(idx).dropna()
    return 100 * s.mean()


def paired(a, b, docs):
    """a minus b on the same questions: diff (pp), 95% document-bootstrap interval, W/L, exact McNemar p."""
    idx = a.index.intersection(b.index)
    a, b = a[idx], b[idx]
    d = (a - b).to_numpy()
    lo, hi = boot_ci(d, docs[idx].to_numpy())
    w, l = int(((a == 1) & (b == 0)).sum()), int(((a == 0) & (b == 1)).sum())
    return {"diff": 100 * d.mean(), "lo": lo, "hi": hi, "W": w, "L": l, "p": mcnemar(w, l), "n": len(idx)}


def fmt(v, nd=1):
    if v is None or (isinstance(v, float) and np.isnan(v)):
        return "--"
    return "100" if abs(v - 100) < 1e-9 else f"{v:.{nd}f}"


def p_str(p):
    return "<0.001" if p < 0.001 else f"{p:.3f}"


def main():
    B = {b: Bench(b) for b in OUTS}
    lines = ["# Final report tables (written by rq12/report_final.py)", "",
             "Multi-page complete@5 (%) unless marked; accuracy is the share of multi-page questions answered "
             "correctly from the 5 pages. Readers: 7B Qwen2.5-VL-7B, 8B Qwen3-VL-8B, 32B Qwen3-VL-32B-FP8; -R "
             "reasoning first. A dash: not run, or not every question cached.", ""]

    # ---- the ladder
    lad = []
    for stage, label, where in LADDER:
        row = {"stage": stage, "label": label}
        for b, X in B.items():
            if b not in where:
                continue
            v, m = where[b]
            c = X.complete(v, m)
            multi, single = X.Q.index[X.Q.set == "multi"], X.Q.index[X.Q.set == "control"]
            test = [q for q in multi if not is_dev(X.Q.doc_id[q])]
            row[f"{b}_multi"], row[f"{b}_test"], row[f"{b}_single"] = pct(c, multi), pct(c, test), pct(c, single)
            for rd in READERS:
                ok = X.correct(v, m, rd)
                row[f"{b}_{rd}"] = None if ok is None else pct(ok)
        lad.append(row)
    cols = [("mmlb_multi", "MMLB multi"), ("mmlb_test", "MMLB test"), ("mmlb_single", "MMLB single"),
            ("mmlb_7B", "7B"), ("mmlb_8B-R", "8B-R"), ("mmlb_32B-R", "32B-R"),
            ("longdocurl_multi", "LDU multi"), ("longdocurl_single", "LDU single"),
            ("longdocurl_8B", "LDU 8B"), ("longdocurl_8B-R", "LDU 8B-R")]
    lines += ["## Retrieval ladder (k = 5)", "", "| stage | selector | " + " | ".join(c for _, c in cols) + " |",
              "|---|---|" + "---|" * len(cols)]
    for r in lad:
        lines.append(f"| {r['stage']} | {r['label']} | " + " | ".join(fmt(r.get(k)) for k, _ in cols) + " |")

    # ---- the matched comparison on the final configuration
    lines += ["", f"## Matched selectors on {FINAL} (k = 5)", ""]
    mat = {}
    for b, X in B.items():
        rds = ["8B", "8B-R", "32B-R"] if b == "mmlb" else ["8B", "8B-R"]
        lines += [f"### {b}", "", "| selector | multi | test | single | " + " | ".join(rds) + " |",
                  "|---|---|---|---|" + "---|" * len(rds)]
        for label, m in MATCHED:
            c = X.complete(FINAL, m)
            multi, single = X.Q.index[X.Q.set == "multi"], X.Q.index[X.Q.set == "control"]
            test = [q for q in multi if not is_dev(X.Q.doc_id[q])]
            accs = {rd: X.correct(FINAL, m, rd) for rd in rds}
            mat[(b, m)] = {"multi": pct(c, multi), "single": pct(c, single),
                           **{rd: (None if a is None else pct(a)) for rd, a in accs.items()}}
            lines.append(f"| {label} | {fmt(pct(c, multi))} | {fmt(pct(c, test))} | {fmt(pct(c, single))} | "
                         + " | ".join(fmt(mat[(b, m)][rd]) for rd in rds) + " |")
        lines.append("")

    # ---- the headline family
    fam = []

    def ret(b, a, ref, label, sset="multi"):
        X = B[b]
        idx = X.Q.index[X.Q.set == sset]
        ca, cr = X.complete(*a)[idx], X.complete(*ref)[idx]
        fam.append({"bench": b, "comparison": label, "metric": f"complete@5, {sset}",
                    "a": pct(ca), "b": pct(cr), **paired(ca, cr, X.Q.doc_id)})

    def acc(b, a, ref, reader, label):
        X = B[b]
        ca, cr = X.correct(*a, reader), X.correct(*ref, reader)
        fam.append({"bench": b, "comparison": label, "metric": f"accuracy {reader}", "a": pct(ca), "b": pct(cr),
                    **paired(ca, cr, X.Q.doc_id)})

    for b in B:
        ret(b, (FINAL, BEST), (FINAL, "topk"), "final vs matched top-k")
        for rd in (["8B-R", "32B-R"] if b == "mmlb" else ["8B-R"]):
            acc(b, (FINAL, BEST), (FINAL, "topk"), rd, "final vs matched top-k")
        ret(b, (FINAL, "rq_cov_full"), (FINAL, "rq_ind_full"), "set coverage vs independent ranking of the facts")
        acc(b, (FINAL, "rq_cov_full"), (FINAL, "rq_ind_full"), "32B-R" if b == "mmlb" else "8B-R",
            "set coverage vs independent ranking of the facts")
    ret("longdocurl", (FINAL, BEST), ("v2_page_tab_nr", BEST), "hybrid vs element-route candidates")
    adj = holm(np.array([r["p"] for r in fam]))
    lines += ["## Headline comparisons (A minus B, Holm over the rows of this table)", "",
              "| bench | comparison | metric | A | B | diff | 95% CI | W / L | p | Holm p |", "|---" * 10 + "|"]
    for r, h in zip(fam, adj):
        r["holm"] = h
        lines.append(f"| {r['bench']} | {r['comparison']} | {r['metric']} | {fmt(r['a'])} | {fmt(r['b'])} | "
                     f"{r['diff']:+.1f} | {r['lo']:+.1f} to {r['hi']:+.1f} | {r['W']} / {r['L']} | {p_str(r['p'])} | "
                     f"{p_str(h)} |")
    # the single-page control: the final selector must not hurt it
    lines += ["", "Single-page control, final vs matched top-k:"]
    for b, X in B.items():
        idx = X.Q.index[X.Q.set == "control"]
        r = paired(X.complete(FINAL, BEST)[idx], X.complete(FINAL, "topk")[idx], X.Q.doc_id)
        lines.append(f"- {b}: {r['diff']:+.1f} ({r['lo']:+.1f} to {r['hi']:+.1f}), {r['W']} / {r['L']}, "
                     f"p = {p_str(r['p'])}")
    lines += ["", *missed_by_form(B["mmlb"]), "", *lost_stage()]
    (HERE / "out" / "final_tables.md").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))
    latex(lad, mat)


FORM_ROWS = [("Top-$k$ (M3DocRAG)", "v0", "topk"), ("Top-$k$, page text channel", FINAL, "topk"),
             ("v2_page (midterm)", "v2_page", "evidence"), ("Final", FINAL, BEST)]


def missed_by_form(X):
    """Share of the multi-page questions' gold pages of each evidence form (one form per gold page,
    out/page_tags.jsonl) that the k = 5 pages miss."""
    tags = {(r["qid"], r["page"]): r["form"] for r in read_jsonl(X.out / "page_tags.jsonl")}
    multi = X.Q[X.Q.set == "multi"]
    forms = ["Text", "Layout", "Table", "Chart", "Figure"]
    out = ["## Gold pages missed by form (MMLongBench-Doc, multi, k = 5, %)", "",
           "| selector | " + " | ".join(f"{f} ({sum(tags.get((q, g)) == f for q, r in multi.iterrows() for g in r.gold)})"
                                      for f in forms) + " |", "|---|" + "---|" * len(forms)]
    for label, v, m in FORM_ROWS:
        p = X.pages(v, m)
        cells = []
        for f in forms:
            gp = [(q, g) for q, r in multi.iterrows() for g in r.gold if tags.get((q, g)) == f]
            cells.append(fmt(100 * sum(g not in p[q] for q, g in gp) / len(gp)))
        out.append(f"| {label} | " + " | ".join(cells) + " |")
    return out


LOST = ["complete", "a gold page never reaches the candidates", "all in candidates, a gold page gets no fact",
        "every gold page has a fact, one is not selected"]


def lost_stage():
    """Where each multi-page question is first lost (rq12/stagewise.py rows of the final configuration), and how the
    Qwen3-VL-8B reasoning reader does on complete and incomplete evidence."""
    from stagewise import stage
    out = [f"## Where each multi-page question is lost ({FINAL}, k = 5, % of questions)", "",
           "| | mmlb | longdocurl |", "|---|---|---|"]
    rows = {b: pd.read_json(HERE / "out" / b / f"stagewise_{FINAL}.jsonl", lines=True) for b in OUTS}
    st = {b: df.apply(stage, axis=1) for b, df in rows.items()}
    for s in LOST:
        out.append(f"| {s} | " + " | ".join(fmt(100 * (st[b] == s).mean()) for b in OUTS) + " |")
    for lab, cond in [("8B-R accuracy, complete", True), ("8B-R accuracy, incomplete", False)]:
        out.append(f"| {lab} | " + " | ".join(
            fmt(100 * rows[b].correct[(st[b] == "complete") == cond].mean()) for b in OUTS) + " |")
    out.append("| 8B-R accuracy, gold pages | " + " | ".join(fmt(100 * rows[b].correct_gold.mean()) for b in OUTS)
               + " |")
    return out


def latex(lad, mat):
    """The two tables of the final report: the retrieval ladder and the matched selectors (tabular only; the report
    wraps them in its own table environment and caption)."""
    tab = IDEA23 / "out" / "tables"
    head = ("\\begin{tabular}{@{}lrrrrrr@{}}\n\\toprule\n"
            "& \\multicolumn{4}{c}{MMLongBench-Doc} & \\multicolumn{2}{c}{LongDocURL} \\\\\n"
            "\\cmidrule(lr){2-5}\\cmidrule(l){6-7}\n")
    rows = ["Selector & Multi & Test & Single & 32B-R & Multi & 8B-R \\\\", "\\midrule",
            "\\multicolumn{7}{@{}l}{\\emph{Midterm}} \\\\"]
    for r in lad:
        if r["stage"] == "final" and r["label"].startswith("whole pages"):
            rows += ["\\midrule", "\\multicolumn{7}{@{}l}{\\emph{Final, each row adds one change}} \\\\"]
        if r["stage"] == "ref" and r["label"].startswith("Matched"):
            rows.append("\\midrule")
        rows.append(" & ".join([r["label"]] + [fmt(r.get(k)) for k in (
            "mmlb_multi", "mmlb_test", "mmlb_single", "mmlb_32B-R", "longdocurl_multi", "longdocurl_8B-R")])
            + " \\\\")
    (tab / "tab_final_ladder.tex").write_text(head + "\n".join(rows) + "\n\\bottomrule\n\\end{tabular}\n")
    rows = ["Pages & C@5 & 8B-R & 32B-R & C@5 & 8B-R \\\\", "\\midrule"]
    for label, m in MATCHED:
        a, b = mat[("mmlb", m)], mat[("longdocurl", m)]
        rows.append(" & ".join([label] + [fmt(x) for x in (a["multi"], a["8B-R"], a["32B-R"], b["multi"],
                                                           b["8B-R"])]) + " \\\\")
        if m == "rq_cov_full":
            rows.append("\\midrule")
    (tab / "tab_final_matched.tex").write_text(
        "\\begin{tabular}{@{}lrrrrr@{}}\n\\toprule\n"
        "& \\multicolumn{3}{c}{MMLongBench-Doc} & \\multicolumn{2}{c}{LongDocURL} \\\\\n"
        "\\cmidrule(lr){2-4}\\cmidrule(l){5-6}\n" + "\n".join(rows) + "\n\\bottomrule\n\\end{tabular}\n")


if __name__ == "__main__":
    main()
