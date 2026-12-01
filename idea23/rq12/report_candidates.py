"""RQ2 P0.7 tables (CPU): candidate routes at the same number of unique pages, from candidates_offline.py.
Writes rq12/out/candidates_tables.md and rq12/out/candidates_comparisons.csv.

  python rq12/report_candidates.py

Evidence forms come from out*/page_tags.jsonl (one form per gold page). LongDocURL has no Chart label, so the
harmonised columns count MMLongBench-Doc's Chart pages as Figure; the native columns keep Chart.
"""
from pathlib import Path

import numpy as np
import pandas as pd

from report_rq1 import boot_ci, mcnemar, md

HERE = Path(__file__).resolve().parent
ROUTES = ["colqwen", "colqwen_need_rrf", "pagetext", "pagetext_need_rrf", "elem", "hybrid", "hybrid_pt", "hybrid3_pt"]
NS = ["5", "10", "n", "20"]
PAIRS = [("elem", "pagetext"), ("elem", "colqwen"), ("pagetext", "colqwen"), ("hybrid_pt", "pagetext"),
         ("hybrid_pt", "elem"), ("hybrid", "colqwen"), ("hybrid3_pt", "pagetext"), ("pagetext_need_rrf", "pagetext"),
         ("colqwen_need_rrf", "colqwen")]


def load(bench):
    df = pd.read_json(HERE / "out" / bench / "candidates" / "routes.jsonl", lines=True)
    df["bench"] = bench
    return df


def per_page(df):
    """One row per gold page of a multi-page question."""
    m = df[df.set == "multi"]
    out = m[["bench", "qid", "route", "N", "gold_forms", "gold_hit", "gold_colqwen_rank"]].explode(
        ["gold_forms", "gold_hit", "gold_colqwen_rank"])
    out["form"] = out.gold_forms.fillna("untagged")
    out["form_h"] = out.form.replace({"Chart": "Figure"})
    out["gold_hit"] = out.gold_hit.astype(float)
    return out


def main():
    lines = ["# Candidate routes at matched page counts (written by rq12/report_candidates.py)", "",
             "Every route is cut to the same number of unique pages per question: N = 5, 10, 20, or n = the number of "
             "pages the VLM read for that question. Inputs are v2_page_tab's (d3 needs, page text channel, table "
             "heading crops and rows bonus). No VLM call is involved.", ""]
    comps = []
    for bench in ("mmlb", "longdocurl"):
        df = load(bench)
        pp = per_page(df)
        mq = df[(df.set == "multi") & (df.route == "colqwen") & (df.N == "5")]
        lines += [f"## {bench}", "",
                  f"Multi-page questions {len(mq)}, single-page {int(((df.set == 'control') & (df.route == 'colqwen') & (df.N == '5')).sum())}; "
                  f"mean n = {mq.n_cand.mean():.1f} pages; median document length {mq.doc_pages.median():.0f} pages.", ""]
        rows = []
        for r in ROUTES:
            row = {"route": r}
            for N in NS:
                g = df[(df.route == r) & (df.N == N)]
                row[f"multi complete N={N}"] = 100 * g[g.set == "multi"].complete.mean()
            for N in ("10", "n"):
                row[f"gold pages N={N}"] = 100 * pp[(pp.route == r) & (pp.N == N)].gold_hit.mean()
                g = df[(df.route == r) & (df.N == N) & (df.set == "control")]
                row[f"single N={N}"] = 100 * g.complete.mean()
            rows.append(row)
        lines += ["### Candidate-complete recall (%), gold-page recall (%), single-page recall (%)", "",
                  md(pd.DataFrame(rows)), ""]
        for N in ("n", "10"):
            sub = pp[pp.N == N]
            t = sub.pivot_table(index="route", columns="form", values="gold_hit", aggfunc="mean").mul(100).loc[ROUTES]
            t.columns = [f"{c} (n={int((sub[(sub.route == 'colqwen')].form == c).sum())})" for c in t.columns]
            lines += [f"### Gold-page recall by native evidence form (%), N = {N}", "", t.round(1).to_markdown(), ""]
            m = df[(df.set == "multi") & (df.N == N)].copy()
            m["n_gold_b"] = m.n_gold.clip(upper=4).map({2: "2", 3: "3", 4: "4-5"})
            t = m.pivot_table(index="route", columns="n_gold_b", values="complete", aggfunc="mean").mul(100).loc[ROUTES]
            t.columns = [f"{c} gold (n={int(((m.route == 'colqwen') & (m.n_gold_b == c)).sum())})" for c in t.columns]
            lines += [f"### Candidate-complete recall by number of gold pages (%), N = {N}", "", t.round(1).to_markdown(), ""]
        for a, b in PAIRS:
            for N in NS:
                for s in ("multi", "control"):
                    x = df[(df.route == a) & (df.N == N) & (df.set == s)].set_index("qid").sort_index()
                    y = df[(df.route == b) & (df.N == N) & (df.set == s)].set_index("qid").loc[x.index]
                    d = x.complete.values - y.complete.values
                    w, l = int((d > 0).sum()), int((d < 0).sum())
                    lo, hi = boot_ci(d, x.doc_id.values)
                    comps.append({"bench": bench, "a": a, "b": b, "N": N, "set": s, "n": len(x),
                                  "a %": 100 * x.complete.mean(), "b %": 100 * y.complete.mean(),
                                  "diff pp": 100 * d.mean(), "ci lo": lo, "ci hi": hi, "W": w, "L": l,
                                  "p": mcnemar(w, l),
                                  "dev diff": 100 * d[(x.split == "dev").values].mean(),
                                  "test diff": 100 * d[(x.split == "test").values].mean()})
        c = pd.DataFrame([r for r in comps if r["bench"] == bench and r["set"] == "multi" and r["N"] in ("n", "10")])
        lines += ["### Paired, multi-page candidate-complete recall", "", md(c.drop(columns=["bench", "set"]), ".3g"), ""]
    pd.DataFrame(comps).to_csv(HERE / "out" / "candidates_comparisons.csv", index=False)
    (HERE / "out" / "candidates_tables.md").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
