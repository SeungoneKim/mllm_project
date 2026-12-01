"""Offline sweep of the page text channel (page_text.py) fused into ColQwen2.5 page scores, before any VLM rerun.

  python page_text_sweep.py      writes out/page_text_sweep.md

s(x, p) = minmax(ColQwen) + w * minmax(text), for x the question and each need (decomposition d1 or d2), channel dense
or bm25. Reported per setting: complete@5 of page top-k and page coverage (multi-page, dev / test), the pool ceiling
(all gold pages among the POOL pages the element selectors and the VLM's candidates draw from), single-page
complete@5 of top-k, and the share of table gold pages top-k misses. Settings are chosen on dev only.
"""
import pickle

import numpy as np
import pandas as pd

from common import OUT, load_qa, read_jsonl, test_questions
from compare import is_dev
from selection import LAMBDA_K, POOL, coverage_greedy, minmax, ranking

K = 5


def main():
    qs = test_questions(load_qa())
    tags = {(r["qid"], r["page"]): r["form"] for r in read_jsonl(OUT / "page_tags.jsonl")}
    cq = {"d1": pd.read_pickle(OUT / "scores.pkl"), "d2": pd.read_pickle(OUT / "scores_d2.pkl")}
    pt = pickle.load(open(OUT / "page_text_scores.pkl", "rb"))
    settings = [("none", 0, "d1"), ("none", 0, "d2")] + [(ch, w, d) for ch in ("dense", "bm25")
                                                         for w in (0.25, 0.5, 1.0) for d in ("d1", "d2")]
    rows = []
    for ch, w, d in settings:
        for r in qs.itertuples():
            sq = minmax(cq[d]["q"][r.qid])
            sn = np.stack([minmax(s) for s in np.atleast_2d(cq[d]["need"][r.qid])])
            if ch != "none":
                sq = sq + w * minmax(pt[ch]["q"][r.qid])
                sn = sn + w * np.stack([minmax(s) for s in np.atleast_2d(pt[ch][f"need_{d}"][r.qid])])
            cand = list(ranking(sq)[:POOL])
            g = set(r.gold)
            top = set(ranking(sq)[:K] + 1)
            cov = {p + 1 for p in coverage_greedy(sn, sq, K, cand, LAMBDA_K / K)}
            tab = [p for p in g if tags.get((r.qid, p)) == "Table"]
            rows.append({"setting": f"{ch} w={w:g} {d}" if ch != "none" else f"ColQwen only {d}", "set": r.set,
                         "split": "dev" if is_dev(r.doc_id) else "test", "topk": g <= top, "coverage": g <= cov,
                         "pool": g <= {p + 1 for p in cand}, "tab": len(tab), "tab_missed": sum(p not in top for p in tab)})
    df = pd.DataFrame(rows)
    out = []
    for s, d in df.groupby("setting", sort=False):
        m, c = d[d.set == "multi"], d[d.set == "control"]
        f = lambda col, sp: 100 * m[m.split == sp][col].mean()
        out.append({"setting": s, "topk dev": f("topk", "dev"), "topk test": f("topk", "test"),
                    "coverage dev": f("coverage", "dev"), "coverage test": f("coverage", "test"),
                    "pool dev": f("pool", "dev"), "pool test": f("pool", "test"),
                    "topk all": 100 * m.topk.mean(), "coverage all": 100 * m.coverage.mean(),
                    "pool all": 100 * m.pool.mean(), "single topk": 100 * c.topk.mean(),
                    "tables missed (topk)": 100 * m.tab_missed.sum() / m.tab.sum()})
    t = pd.DataFrame(out).round(1)
    text = t.to_markdown(index=False)
    (OUT / "page_text_sweep.md").write_text(text + "\n")
    print(text)


if __name__ == "__main__":
    main()
