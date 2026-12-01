"""P1.2 tables (CPU): v2_page_hyb (the VLM reads the hybrid candidates) against v2_page_tab_nr (the element-route
candidates), with the same selectors, budget, VLM, prompt and visual-token budget. Writes rq12/out/p12_<bench>.md.

  IDEA23_CACHE=... [IDEA23_BENCH=longdocurl] python rq12/report_p12.py
"""
import os
import sys
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
sys.path.insert(0, str(HERE))
from common import BENCH, OUT, answer_scorer, load_qa, read_jsonl  # noqa: E402
from compare import is_dev  # noqa: E402
from report_rq1 import boot_ci, mcnemar, md  # noqa: E402

A, B = "v2_page_hyb", "v2_page_tab_nr"
METHODS = ["topk", "coverage", "elem_coverage_mod", "evidence", "evidence_cont", "evidence_cont_tab0.25"]
READERS = {"mmlb": ["reader_qwen3vl8b", "reader_cot_qwen3vl8b", "reader_cot_qwen3vl32b"],
           "longdocurl": ["reader_qwen3vl8b", "reader_cot_qwen3vl8b"]}[BENCH]


def sel(version):
    df = pd.DataFrame(read_jsonl(OUT / version / "selections.jsonl"))
    return df[df.method.isin(METHODS) & df.k.isin([3, 5])]


def agg_stats(version):
    """Visual tokens and questions with facts, from the VLM's rows (the version's base run, reparsed and retried)."""
    model = "Qwen3-VL-8B-Instruct"
    d = OUT / version / "aggregate" / model
    if not d.exists():
        d = OUT / "v2_page_tab" / "aggregate" / model  # v2_page_tab_nr reuses v2_page_tab's VLM run
    rows = {r["qid"]: r for p in sorted(d.glob("facts_*.jsonl")) for r in read_jsonl(p)}
    us = pd.read_pickle(OUT / version / "unit_scores.pkl")
    return np.mean([r["visual_tokens"] for r in rows.values()]), len(us), np.mean([len(u["facts"]) for u in us.values()])


def main():
    qa = load_qa().set_index("qid")
    sa, sb = sel(A), sel(B)
    lines = [f"# P1.2 on {BENCH}: {A} against {B} (written by rq12/report_p12.py)", ""]
    for v in (A, B):
        vt, nq, nf = agg_stats(v)
        lines.append(f"- {v}: {vt:,.0f} visual tokens per question shown to the VLM, {nq} questions with facts, "
                     f"{nf:.1f} facts per question with facts")
    cand = {v: pd.DataFrame(read_jsonl(OUT / ("v2_page_tab" if v == B else v) / "candidates.jsonl")) for v in (A, B)}
    for v, c in cand.items():
        lines.append(f"- {v}: candidate-complete {100 * c[c.set == 'multi'].complete.mean():.1f}% (multi), "
                     f"{100 * c[c.set == 'control'].complete.mean():.1f}% (single)")
    lines += ["", "## Complete-evidence recall, same selector on both candidate sets", ""]
    rows = []
    gold = {q: set(g) for q, g in zip(qa.index, qa.gold)}
    for m in METHODS:
        for k in (5, 3):
            for s in ("multi", "control"):
                x = sa[(sa.method == m) & (sa.k == k) & (sa.set == s)].set_index("qid").sort_index()
                y = sb[(sb.method == m) & (sb.k == k) & (sb.set == s)].set_index("qid").loc[x.index]
                ca = np.array([gold[q] <= set(p) for q, p in zip(x.index, x.pages)], float)
                cb = np.array([gold[q] <= set(p) for q, p in zip(y.index, y.pages)], float)
                d = ca - cb
                w, l = int((d > 0).sum()), int((d < 0).sum())
                docs = qa.loc[x.index].doc_id.values
                lo, hi = boot_ci(d, docs)
                dev = np.array([is_dev(dd) for dd in docs])
                rows.append({"selector": m, "k": k, "set": s, "n": len(x), f"{A} %": 100 * ca.mean(),
                             f"{B} %": 100 * cb.mean(), "diff pp": 100 * d.mean(), "ci lo": lo, "ci hi": hi,
                             "W": w, "L": l, "p": mcnemar(w, l), "dev diff": 100 * d[dev].mean(),
                             "test diff": 100 * d[~dev].mean()})
    lines += [md(pd.DataFrame(rows), ".3g"), ""]
    sc = answer_scorer()
    lines += ["## Reader accuracy on the multi-page questions, k = 5 (cached answers)", ""]
    rows = []
    for name in READERS:
        ans = {(r["qid"], tuple(sorted(r["pages"]))): r.get("pred")
               for p in sorted((OUT / name).glob("answers_*.jsonl")) for r in read_jsonl(p)}
        for m in ("evidence", "evidence_cont_tab0.25"):
            x = sa[(sa.method == m) & (sa.k == 5) & (sa.set == "multi")].set_index("qid").sort_index()
            y = sb[(sb.method == m) & (sb.k == 5) & (sb.set == "multi")].set_index("qid").loc[x.index]
            pa = [ans.get((q, tuple(sorted(p)))) for q, p in zip(x.index, x.pages)]
            pb = [ans.get((q, tuple(sorted(p)))) for q, p in zip(y.index, y.pages)]
            missing = sum(v is None for v in pa + pb)
            if missing:
                rows.append({"reader": name, "selector": m, "note": f"{missing} answers missing"})
                continue
            ra = np.array([sc.score(qa.loc[q].answer, v, qa.loc[q].answer_format) > 0 for q, v in zip(x.index, pa)], float)
            rb = np.array([sc.score(qa.loc[q].answer, v, qa.loc[q].answer_format) > 0 for q, v in zip(y.index, pb)], float)
            w, l = int((ra > rb).sum()), int((ra < rb).sum())
            rows.append({"reader": name, "selector": m, f"{A} %": 100 * ra.mean(), f"{B} %": 100 * rb.mean(),
                         "W": w, "L": l, "p": mcnemar(w, l)})
    lines += [md(pd.DataFrame(rows), ".3g"), ""]
    (HERE / "out" / f"p12_{BENCH}.md").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
