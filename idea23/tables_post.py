"""Step 6f (CPU): the tables for the work after the midterm, as LaTeX and as one Markdown file.

  python tables_post.py      writes out/tables/tab_post_{retrieval,missed_form,readers,cost}.tex and out/tables/post.md

Unlike tables.py (which reads errors.json), every number here is recomputed from the selections
(out/<version>/selections.jsonl), the reader answers (out/reader*/answers_*.jsonl, cached by question and pages) and
the job logs, so the tables follow the runs as they land. Multi-page questions at k = 5 unless a column says otherwise;
dev and test are the document split of compare.is_dev (md5(doc_id) % 3 == 0 is dev). Paired comparisons are exact
McNemar tests on the questions both sides answer.
"""
import datetime as dt
import glob
import importlib.util
import json
import re
from math import comb
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "out"
TAB = OUT / "tables"
K = 5

from common import answer_scorer
idea5_score = answer_scorer()  # idea5's scorer on MMLongBench-Doc, the official one (binary at 0.5) on LongDocURL

# (label, version, method): the retrieval steps after the midterm, each on top of the one before
STEPS = [
    ("Top-$k$ (M3DocRAG)", "v2_page_fix", "topk"),
    ("v0: need coverage", "v2_page_fix", "coverage"),
    ("v2: element coverage, expected form", "v2_page_fix", "elem_coverage_mod"),
    ("VLM facts from whole pages", "v2_page_fix", "evidence"),
    ("+ page a table continues on", "v2_page_fix", "evidence_cont"),
    ("+ table text in the fill-up", "v2_page_fix", "evidence_cont_tab0.25"),
    ("+ page text channel", "v2_page_fix_pt", "evidence_cont_tab0.25"),
]
EXTRA_STEPS = [  # added when the version exists (table retrieval, TODO: tables)
    ("+ statement needs, table headings and rows for the VLM's candidates", "v2_page_tab_nr", "evidence_cont_tab0.25"),
]
REF = ("Top-$k$, page text channel", "v2_page_fix_pt", "topk")
# reader columns: (label, answer folder, reasoning first)
READERS = [("Qwen2.5-VL-7B", "reader", False), ("Qwen3-VL-8B", "reader_qwen3vl8b", False),
           ("Qwen3-VL-32B", "reader_qwen3vl32b", False), ("Qwen3-VL-8B, reasons first", "reader_cot_qwen3vl8b", True),
           ("Qwen3-VL-32B, reasons first", "reader_cot_qwen3vl32b", True)]
PAGE_SETS = [("Top-$k$", "topk"), ("Need coverage", "coverage"), ("VLM evidence", "evidence"),
             ("Best selector", "evidence_cont_tab0.25"), ("Gold pages", "gold")]


def read_jsonl(p):
    with open(p) as f:
        return [json.loads(l) for l in f if l.strip()]


def is_dev(doc_id):
    import hashlib
    return int(hashlib.md5(doc_id.encode()).hexdigest(), 16) % 3 == 0


def qa():
    from common import load_qa, test_questions
    return test_questions(load_qa()).set_index("qid")


def selections(version):
    return {(r["qid"], r["method"]): r["pages"] for r in read_jsonl(OUT / version / "selections.jsonl")
            if r["method"] == "gold" or r["k"] == K}


def mcnemar(w, l):
    n = w + l
    if n == 0:
        return 1.0
    return min(1.0, 2 * sum(comb(n, i) for i in range(0, min(w, l) + 1)) / 2 ** n)


def p_str(p):
    return "<0.001" if p < 0.001 else f"{p:.3f}"


def retrieval(Q):
    multi, single = Q[Q.set == "multi"], Q[Q.set == "control"]
    rows, ref = [], None
    steps = STEPS + [s for s in EXTRA_STEPS if (OUT / s[1] / "selections.jsonl").exists()] + [REF]
    cache = {}
    for label, v, m in steps:
        sel = cache.setdefault(v, selections(v))
        ok = {q: set(r.gold) <= set(sel[(q, m)]) for q, r in Q.iterrows() if (q, m) in sel}
        if ref is None:
            ref = ok
        dev = [ok[q] for q, r in multi.iterrows() if is_dev(r.doc_id)]
        test = [ok[q] for q, r in multi.iterrows() if not is_dev(r.doc_id)]
        w = sum(ok[q] and not ref[q] for q in multi.index)
        l = sum(ref[q] and not ok[q] for q in multi.index)
        rows.append({"step": label, "multi": 100 * sum(ok[q] for q in multi.index) / len(multi),
                     "dev": 100 * sum(dev) / len(dev), "test": 100 * sum(test) / len(test),
                     "single": 100 * sum(ok[q] for q in single.index) / len(single),
                     "vs top-k": f"{w}/{l}" if label != steps[0][0] else "--",
                     "p": p_str(mcnemar(w, l)) if label != steps[0][0] else "--"})
    return rows, (len(multi), sum(is_dev(r.doc_id) for _, r in multi.iterrows()), len(single))


def missed_by_form(Q):
    """For each retrieval step, the share of the multi-page questions' gold pages of each evidence form (one form per
    gold page, out/page_tags.jsonl) that the k = 5 pages miss."""
    tags = {(r["qid"], r["page"]): r["form"] for r in read_jsonl(OUT / "page_tags.jsonl")}
    multi = Q[Q.set == "multi"]
    forms = ["Text", "Layout", "Table", "Chart", "Figure"]
    steps = STEPS + [s for s in EXTRA_STEPS if (OUT / s[1] / "selections.jsonl").exists()]
    rows, cache = [], {}
    for label, v, m in steps:
        sel = cache.setdefault(v, selections(v))
        row = {"step": label}
        for f in forms:
            pages = [(q, g) for q, r in multi.iterrows() for g in r.gold if tags.get((q, g)) == f]
            row[f] = 100 * sum(g not in sel[(q, m)] for q, g in pages) / len(pages) if pages else None
            row[f"n_{f}"] = len(pages)
        rows.append(row)
    return rows, forms


def answers(folder):
    out = {}
    for p in sorted(glob.glob(str(OUT / folder / "answers_*.jsonl"))):
        for r in read_jsonl(p):
            out[(r["qid"], tuple(sorted(r["pages"])))] = r["pred"]
    return out


def readers(Q):
    multi = Q[Q.set == "multi"]
    sel = selections("v2_page_fix_pt")
    cols, correct = [], {}
    for label, folder, _ in READERS:
        a = answers(folder)
        got = {}
        for m in [m for _, m in PAGE_SETS]:
            for q, r in multi.iterrows():
                key = (q, tuple(sorted(sel[(q, m)])))
                if key in a:
                    got[(q, m)] = idea5_score.score(r.answer, a[key], r.answer_format) > 0
        if all((q, "topk") in got and (q, "evidence_cont_tab0.25") in got for q in multi.index):
            cols.append(label)
            correct[label] = got
    rows = []
    for name, m in PAGE_SETS:
        row = {"pages": name}
        for c in cols:
            xs = [correct[c][(q, m)] for q in multi.index if (q, m) in correct[c]]
            row[c] = 100 * sum(xs) / len(xs) if len(xs) == len(multi) else None
        rows.append(row)
    row = {"pages": "Best vs.\\ top-$k$ (W/L, $p$)"}
    for c in cols:
        w = sum(correct[c][(q, "evidence_cont_tab0.25")] and not correct[c][(q, "topk")] for q in multi.index)
        l = sum(correct[c][(q, "topk")] and not correct[c][(q, "evidence_cont_tab0.25")] for q in multi.index)
        row[c] = f"{w}/{l}, {p_str(mcnemar(w, l))}"
    rows.append(row)
    return rows, cols


def span(path):
    """Minutes between a job log's `host ...` and `finished ...` lines, or None."""
    s = open(path, errors="ignore").read()
    h, e = re.search(r"^host \S+, (.+)$", s, re.M), re.search(r"^finished (.+)$", s, re.M)
    if not h or not e:
        return None

    def parse(x):
        x = re.sub(r" E[SD]T", "", x.strip())
        return dt.datetime.strptime(x, "%a %b %d %I:%M:%S %p %Y" if x.endswith(("AM", "PM")) or " AM " in x
                                    or " PM " in x else "%a %b %d %H:%M:%S %Y")
    try:
        return (parse(e.group(1)) - parse(h.group(1))).total_seconds() / 60
    except ValueError:
        return None


def gpu_minutes(pattern):
    """(minutes, items) summed over the complete job logs matching the pattern; items is the final "answered n/N" or
    "facts n/N" count of each run in the log, so the time is divided by what those jobs did."""
    mins, items = 0.0, 0
    for p in glob.glob(str(OUT / "logs" / pattern)):
        m = span(p)
        done = [int(x) for x in re.findall(r"(?:answered|facts) (\d+)/\d+", open(p, errors="ignore").read())]
        if m and done:  # a log may run several versions in turn: add the last count of each run
            mins, items = mins + m, items + sum(x for x, nxt in zip(done, done[1:] + [0]) if nxt < x)
    return (mins, items) if items else (None, 0)


def cost(Q):
    """Per-question cost of the VLM steps, measured on one L40S from complete job logs. The index steps (segmentation,
    ColQwen2.5 embeddings) are left out: their logs cover resumed runs on mixed GPUs, not one clean pass."""
    facts = [r for p in glob.glob(str(OUT / "v2_page_r" / "aggregate" / "*" / "facts_*.jsonl")) for r in read_jsonl(p)]
    agg = gpu_minutes("aggregate_11254472_*.txt")  # v2_page_r's VLM run, the facts every later version reuses
    r32 = gpu_minutes("reader_32bfp8_11259420_*.txt")
    a32 = [r for p in glob.glob(str(OUT / "reader_qwen3vl32b" / "answers_*.jsonl")) for r in read_jsonl(p)]
    rc32 = gpu_minutes("reader_cot32b_11270424_*.txt")
    c32 = [r for p in glob.glob(str(OUT / "reader_cot_qwen3vl32b" / "answers_*.jsonl")) for r in read_jsonl(p)]
    c8 = [r for p in glob.glob(str(OUT / "reader_cot_qwen3vl8b" / "answers_*.jsonl")) for r in read_jsonl(p)]
    mean = lambda xs: sum(xs) / len(xs) if xs else None
    s = lambda mn: None if mn[0] is None else 60 * mn[0] / mn[1]
    return [
        {"step": "Read the candidate pages for facts", "model": "Qwen3-VL-8B", "unit": "question",
         "seconds": s(agg), "tokens": mean([r["visual_tokens"] for r in facts]),
         "note": f"{mean([r['regions'] for r in facts]):.1f} pages"},
        {"step": "Answer from 5 pages", "model": "Qwen3-VL-32B (FP8)", "unit": "question", "seconds": s(r32),
         "tokens": mean([r["input_tokens"] for r in a32])},
        {"step": "Answer from 5 pages, reasoning first", "model": "Qwen3-VL-8B", "unit": "question",
         "seconds": None, "tokens": mean([r["input_tokens"] for r in c8])},
        {"step": "Answer from 5 pages, reasoning first", "model": "Qwen3-VL-32B (FP8)", "unit": "question",
         "seconds": s(rc32), "tokens": mean([r["input_tokens"] for r in c32])},
    ]


def fmt(v, nd=1):
    return "--" if v is None else (f"{v:.{nd}f}" if isinstance(v, float) else str(v))


def latex(head, rows, keys, caption, label, cols):
    body = [" & ".join(head) + r" \\", r"\midrule"] + [" & ".join(fmt(r.get(k)) for k in keys) + r" \\" for r in rows]
    inner = "\n".join("  " + b for b in body)
    return (f"\\begin{{table}}[t]\n\\centering\n\\small\n\\resizebox{{\\columnwidth}}{{!}}{{%\n"
            f"\\begin{{tabular}}{{{cols}}}\n\\toprule\n{inner}\n\\bottomrule\n\\end{{tabular}}%\n}}%\n"
            f"\\caption{{{caption}}}\n\\label{{{label}}}\n\\end{{table}}\n")


def markdown(head, rows, keys):
    lines = ["| " + " | ".join(h.replace("$", "").replace("\\ ", " ") for h in head) + " |", "|" + "---|" * len(head)]
    clean = lambda x: x.replace("$", "").replace("\\ ", " ").replace("\\_", "_")
    return "\n".join(lines + ["| " + " | ".join(clean(fmt(r.get(k))) for k in keys) + " |" for r in rows])


def main():
    Q = qa()
    TAB.mkdir(parents=True, exist_ok=True)
    md = ["# Tables after the midterm (python tables_post.py)", ""]

    rows, (n_multi, n_dev, n_single) = retrieval(Q)
    keys = ["step", "multi", "dev", "test", "single", "vs top-k", "p"]
    head = ["Selector", "Multi", "Dev", "Test", "Single", "vs.\\ top-$k$", "$p$"]
    cap = (f"Share of questions whose every gold page is among the $k=5$ selected pages, as each step is added. Multi: "
           f"the {n_multi} multi-page questions ({n_dev} on dev documents, {n_multi - n_dev} on test); single: the "
           f"{n_single} single-page questions. W/L against top-$k$ on the multi-page questions, exact McNemar $p$.")
    (TAB / "tab_post_retrieval.tex").write_text(latex(head, rows, keys, cap, "tab:post_retrieval", "lrrrrrr"))
    md += ["## Retrieval steps (complete evidence at k = 5, %)", "", markdown(head, rows, keys), ""]

    rows, forms = missed_by_form(Q)
    keys = ["step"] + forms
    head = ["Selector"] + [f"{f} ({rows[0]['n_' + f]})" for f in forms]
    cap = ("Share of the multi-page questions' gold pages that the $k=5$ pages miss, by the gold page's evidence form "
           "(number of gold pages in brackets), as each retrieval step is added.")
    (TAB / "tab_post_missed_form.tex").write_text(latex(head, rows, keys, cap, "tab:post_missed_form", "lrrrrr"))
    md += ["## Gold pages missed, by evidence form (multi, k = 5, %)", "", markdown(head, rows, keys), ""]

    rows, cols = readers(Q)
    keys, head = ["pages"] + cols, ["Pages"] + cols
    cap = ("Reader accuracy on the multi-page questions with five pages from each selector (v2\\_page\\_fix\\_pt) and "
           "with the gold pages. Answers are scored as in MMLongBench-Doc. The last row compares the best selector "
           "with top-$k$ for each reader.")
    (TAB / "tab_post_readers.tex").write_text(latex(head, rows, keys, cap, "tab:post_readers", "l" + "r" * len(cols)))
    md += ["## Reader accuracy (multi-page, k = 5, %)", "", markdown(head, rows, keys), ""]

    rows = cost(Q)
    for r in rows:
        r["seconds"] = None if r["seconds"] is None else round(r["seconds"], 2)
        r["tokens"] = None if r["tokens"] is None else f"{r['tokens']:,.0f}"
    keys = ["step", "model", "unit", "seconds", "tokens", "note"]
    head = ["Step", "Model", "Per", "GPU s", "Input tokens", "Note"]
    cap = ("Per-question cost of the VLM steps on one NVIDIA L40S, from the job logs. Input tokens are the VLM's "
           "prompt, almost all of it page images.")
    (TAB / "tab_post_cost.tex").write_text(latex(head, rows, keys, cap, "tab:post_cost", "lllrrl"))
    md += ["## Cost", "", markdown(head, rows, keys), ""]
    (TAB / "post.md").write_text("\n".join(md))
    print("\n".join(md))


if __name__ == "__main__":
    main()
