"""RQ1 exploratory tables (CPU), added after the first results (PLAN.md, Deviations): set coverage against stronger
independent rules, split by the number of needs m. Writes rq12/out/rq1_explore.md.

  python rq12/explore_rq1.py
"""
from pathlib import Path

import numpy as np
import pandas as pd

from report_rq1 import RUNS, load, md, paired

HERE = Path(__file__).resolve().parent
SEL = ["page_rel", "need_rel", "need_relmax", "need_cov", "elem_q_rel", "elem_need_rel", "elem_need_relmax",
       "elem_cov_mod"] + [f"fact_{a}+{f}|{s}" for s in ("plain", "full") for a in ("rel", "cov")
                          for f in ("fill_q", "fill_rel", "fill_relmax", "fill_cov")]
PAIRS = [("need_cov", "page_rel"), ("need_cov", "need_relmax"), ("need_relmax", "page_rel"),
         ("elem_cov_mod", "elem_q_rel"), ("elem_cov_mod", "elem_need_relmax"),
         ("fact_cov+fill_cov|plain", "fact_cov+fill_q|plain"), ("fact_cov+fill_cov|plain", "fact_cov+fill_relmax|plain"),
         ("fact_cov+fill_cov|full", "fact_cov+fill_q|full"), ("fact_cov+fill_cov|full", "fact_cov+fill_relmax|full"),
         ("fact_cov+fill_cov|plain", "fact_rel+fill_q|plain"), ("fact_rel+fill_q|plain", "page_rel")]
STRATA = {"all": lambda d: d, "m = 1": lambda d: d[d.m == 1], "m >= 2": lambda d: d[d.m >= 2]}


def table(df, k):
    rows = []
    for m in SEL:
        r = {"selector": m}
        for name, f in STRATA.items():
            g = f(df)
            g = g[(g.method == m) & (g.k == k) & (g.set == "multi")]
            r[f"{name} (n={len(g)})"] = 100 * g.complete.mean()
        g = df[(df.method == m) & (df.k == k) & (df.set == "control")]
        r["single"] = 100 * g.complete.mean()
        rows.append(r)
    return pd.DataFrame(rows)


def main():
    lines = ["# RQ1 exploratory tables (written by rq12/explore_rq1.py)", "",
             "Complete-evidence recall (%) on multi-page questions, split by the number of needs m of the version's "
             "decomposition, and on single-page questions. All rows are exploratory.", ""]
    for bench, version in RUNS:
        df = load(bench, version)
        lines += [f"## {bench} {version}", ""]
        for k in (5, 3):
            lines += [f"### k = {k}", "", md(table(df, k)), ""]
        rows = []
        for a, b in PAIRS:
            for name, f in STRATA.items():
                for k in (5, 3):
                    r = paired(f(df), a, b, k, "multi")
                    rows.append({"stratum": name, "k": k, **{c: r[c] for c in ("a", "b", "n", "a %", "b %", "diff pp",
                                                                              "ci lo", "ci hi", "W", "L", "p",
                                                                              "changed %")}})
        lines += ["### Paired, multi-page", "", md(pd.DataFrame(rows).sort_values(["a", "b", "k", "stratum"]), ".3g"), ""]
    (HERE / "out" / "rq1_explore.md").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
