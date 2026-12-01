"""RQ1 tables (CPU): reads rq12/out/<bench>/<version>/selections.jsonl (select_matched.py) for the three runs and
writes rq12/out/rq1_tables.md and rq12/out/rq1_comparisons.csv.

  IDEA23_CACHE=... python rq12/report_rq1.py

Statistics: exact McNemar on paired complete-evidence outcomes, and a 95% interval for the difference in percentage
points from a bootstrap that resamples documents (2,000 resamples, seed 0). Holm correction over the six confirmatory
tests fixed in PLAN.md. Reader accuracy is taken only from cached answers (keyed by question and sorted pages); a
comparison is reported only when both page sets of every question in it are cached.
"""
import os
import subprocess
import sys
from math import comb
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
IDEA23 = HERE.parent
RUNS = [("mmlb", "v2_page_fix_pt"), ("mmlb", "v2_page_tab_nr"), ("longdocurl", "v2_page_tab_nr")]
# P1.2: the same comparison on the facts of the hybrid candidates, once rq12/select_matched.py has run on them
RUNS += [(b, "v2_page_hyb") for b in ("mmlb", "longdocurl") if (HERE / "out" / b / "v2_page_hyb" / "selections.jsonl").exists()]
READERS = {"mmlb": ["reader_qwen3vl8b", "reader_cot_qwen3vl8b", "reader_cot_qwen3vl32b"],
           "longdocurl": ["reader_qwen3vl8b", "reader_cot_qwen3vl8b"]}
CONFIRM = [("fact_cov+fill_cov|plain", "fact_rel+fill_cov|plain"),
           ("fact_cov+fill_cov|plain", "fact_rel+fill_rel|plain"),
           ("need_cov", "need_rel")]
CONFIRM_RUNS = [("mmlb", "v2_page_fix_pt"), ("longdocurl", "v2_page_tab_nr")]
PAIRS = CONFIRM + [
    ("fact_cov+fill_cov|full", "fact_rel+fill_cov|full"),
    ("fact_cov+fill_cov|full", "fact_rel+fill_rel|full"),
    ("fact_cov+fill_cov|plain", "fact_cov+fill_rel|plain"),
    ("fact_cov+fill_cov|full", "fact_cov+fill_rel|full"),
    ("fact_cov+fill_cov|plain", "fact_rel_strict+fill_cov|plain"),
    ("fact_cov+fill_cov|plain", "fact_rel_max+fill_cov|plain"),
    ("fact_rel+fill_cov|plain", "fact_rel+fill_rel|plain"),
    ("need_cov", "decomp_rrf"),
    ("need_rel", "page_rel"),
    ("need_cov", "page_rel"),
    ("elem_cov_mod", "elem_need_rel"),
    ("fact_rel+fill_rel|plain", "page_rel"),
    ("fact_rel+fill_rel|plain", "elem_need_rel"),
    ("fact_cov+fill_cov|plain", "page_rel"),
    ("fact_cov+fill_cov|full", "page_rel"),
    # exploratory (PLAN.md, Deviations): the independent selector that fills by the question score
    ("fact_cov+fill_cov|plain", "fact_rel+fill_q|plain"),
    ("fact_cov+fill_cov|full", "fact_rel+fill_q|full"),
    ("fact_rel+fill_q|plain", "page_rel"),
]
MAIN = ["page_rel", "need_rel", "decomp_rrf", "need_cov", "elem_need_rel", "elem_cov_mod",
        "fact_rel+fill_rel|plain", "fact_rel+fill_cov|plain", "fact_rel_strict+fill_cov|plain",
        "fact_rel_max+fill_cov|plain", "fact_cov+fill_rel|plain", "fact_cov+fill_cov|plain",
        "fact_rel+fill_rel|full", "fact_rel+fill_cov|full", "fact_cov+fill_rel|full", "fact_cov+fill_cov|full"]
ABL = ["fact_cov+fill_cov", "fact_cov_no_same", "fact_cov_no_joint", "fact_cov_no_both", "fact_cov_no_needs"]


def mcnemar(w, l):
    n = w + l
    return 1.0 if n == 0 else min(1.0, 2 * sum(comb(n, i) for i in range(min(w, l) + 1)) / 2 ** n)


def boot_ci(diff, docs, reps=2000, seed=0):
    """95% interval of mean(diff) * 100, resampling documents."""
    rng = np.random.default_rng(seed)
    codes, uniq = pd.factorize(docs)
    s = np.bincount(codes, weights=diff)
    n = np.bincount(codes).astype(float)
    out = np.empty(reps)
    for b in range(reps):
        w = np.bincount(rng.integers(0, len(uniq), len(uniq)), minlength=len(uniq))
        out[b] = (w @ s) / (w @ n)
    return 100 * np.percentile(out, 2.5), 100 * np.percentile(out, 97.5)


def holm(ps):
    order = np.argsort(ps)
    adj, run = np.empty(len(ps)), 0.0
    for i, j in enumerate(order):
        run = max(run, min(1.0, (len(ps) - i) * ps[j]))
        adj[j] = run
    return adj


def load_answers(bench):
    """{reader: {(qid, pages): correct}} from the cached answers, scored as analyze.py does."""
    code = f"""
import sys, json, pickle; sys.path.insert(0, {str(IDEA23)!r})
from common import OUT, load_qa, read_jsonl, answer_scorer
sc = answer_scorer(); qa = load_qa().set_index("qid"); out = {{}}
for name in {READERS[bench]!r}:
    d = {{}}
    for p in sorted((OUT / name).glob("answers_*.jsonl")):
        for r in read_jsonl(p):
            q = qa.loc[r["qid"]]
            if r.get("pred") is not None:
                d[(r["qid"], tuple(sorted(r["pages"])))] = float(sc.score(q.answer, r["pred"], q.answer_format) > 0)
    out[name] = d
pickle.dump(out, sys.stdout.buffer)
"""
    env = {**os.environ, "IDEA23_BENCH": bench}
    res = subprocess.run([sys.executable, "-c", code], env=env, capture_output=True, check=True)
    return pd.read_pickle(__import__("io").BytesIO(res.stdout))


def load(bench, version):
    df = pd.read_json(HERE / "out" / bench / version / "selections.jsonl", lines=True)
    df["key"] = [(q, tuple(sorted(p))) for q, p in zip(df.qid, df.pages)]
    return df


def summary(df, methods):
    rows = []
    for m in methods:
        g = df[df.method == m]
        if g.empty:
            continue
        mu = lambda s, k, col="complete": 100 * g[(g.set == s) & (g.k == k)][col].mean()
        mk = g[(g.set == "multi") & (g.k == 5)]
        rows.append({"selector": m, "multi c@3": mu("multi", 3), "multi c@5": mu("multi", 5),
                     "multi recall@5": mu("multi", 5, "recall"),
                     "dev c@5": 100 * mk[mk.split == "dev"].complete.mean(),
                     "test c@5": 100 * mk[mk.split == "test"].complete.mean(),
                     "single c@3": mu("control", 3), "single c@5": mu("control", 5),
                     "no-fact pages @5": mk.nofact_pages.mean()})
    return pd.DataFrame(rows).round(2)


def paired(df, a, b, k=5, s="multi", answers=None):
    x = df[(df.method == a) & (df.k == k) & (df.set == s)].set_index("qid").sort_index()
    y = df[(df.method == b) & (df.k == k) & (df.set == s)].set_index("qid").loc[x.index]
    d = x.complete.values - y.complete.values
    w, l = int((d > 0).sum()), int((d < 0).sum())
    lo, hi = boot_ci(d, x.doc_id.values)
    out = {"a": a, "b": b, "k": k, "set": s, "n": len(x), "a %": 100 * x.complete.mean(), "b %": 100 * y.complete.mean(),
           "diff pp": 100 * d.mean(), "ci lo": lo, "ci hi": hi, "W": w, "L": l, "p": mcnemar(w, l),
           "changed %": 100 * np.mean([set(p) != set(q) for p, q in zip(x.pages, y.pages)]),
           "dev W/L": f"{int(((d > 0) & (x.split == 'dev')).sum())}/{int(((d < 0) & (x.split == 'dev')).sum())}",
           "test W/L": f"{int(((d > 0) & (x.split == 'test')).sum())}/{int(((d < 0) & (x.split == 'test')).sum())}"}
    for name, ans in (answers or {}).items():
        ka, kb = [ans.get(t) for t in x.key], [ans.get(t) for t in y.key]
        miss = sum(v is None for v in ka) + sum(v is None for v in kb)
        jobs = len({t for t, v in zip(list(x.key) + list(y.key), ka + kb) if v is None})
        if miss == 0:
            da = np.array(ka) - np.array(kb)
            out[f"{name} acc diff"] = round(100 * da.mean(), 1)
            out[f"{name} W/L"] = f"{int((da > 0).sum())}/{int((da < 0).sum())} p={mcnemar(int((da > 0).sum()), int((da < 0).sum())):.3f}"
        else:
            out[f"{name} acc diff"] = None
            out[f"{name} W/L"] = f"{jobs} reader jobs missing"
    return out


def md(df, floatfmt=".1f"):
    return df.to_markdown(index=False, floatfmt=floatfmt)


def main():
    lines, comps = ["# RQ1 tables (written by rq12/report_rq1.py)", ""], []
    for bench, version in RUNS:
        df = load(bench, version)
        answers = load_answers(bench)
        lines += [f"## {bench} {version}", "", "### Selectors (complete-evidence recall %, no-fact pages = mean count "
                  "of selected pages with no VLM fact)", "", md(summary(df, MAIN)), ""]
        lines += ["### Relation ablations on fact_cov+fill_cov", ""]
        ab = []
        for setting in ("plain", "full"):
            ref = df[(df.method == f"fact_cov+fill_cov|{setting}")].set_index(["qid", "k"]).pages
            for m in ABL:
                name = f"{m}|{setting}"
                g = df[df.method == name]
                pg = g.set_index(["qid", "k"]).pages
                changed = np.mean([set(a) != set(b) for a, b in zip(pg, ref.loc[pg.index])])
                mk = g[(g.set == "multi")]
                ab.append({"variant": name, "multi c@3": 100 * mk[mk.k == 3].complete.mean(),
                           "multi c@5": 100 * mk[mk.k == 5].complete.mean(),
                           "single c@5": 100 * g[(g.set == "control") & (g.k == 5)].complete.mean(),
                           "page sets changed % (all q, k=3,5)": 100 * changed})
        lines += [md(pd.DataFrame(ab)), ""]
        rows = []
        for a, b in PAIRS:
            for k in (5, 3):
                for s in ("multi", "control"):
                    r = paired(df, a, b, k, s, answers if (k == 5 and s == "multi") else None)
                    r.update(bench=bench, version=version,
                             confirmatory=(bench, version) in CONFIRM_RUNS and (a, b) in CONFIRM and k == 5 and s == "multi")
                    rows.append(r)
        comps += rows
    cdf = pd.DataFrame(comps)
    conf = cdf.confirmatory
    cdf.loc[conf, "holm p"] = holm(cdf.loc[conf, "p"].values)
    cdf.to_csv(HERE / "out" / "rq1_comparisons.csv", index=False)
    cols = ["bench", "version", "a", "b", "n", "a %", "b %", "diff pp", "ci lo", "ci hi", "W", "L", "p", "changed %",
            "dev W/L", "test W/L"]
    lines += ["## Confirmatory tests (multi-page complete@5, plain setting, Holm over six)", "",
              md(cdf[conf][cols + ["holm p"]], ".3g"), ""]
    for (bench, version) in RUNS:
        sub = cdf[(cdf.bench == bench) & (cdf.version == version)]
        acc_cols = [c for c in sub.columns if c.endswith(" W/L") and c.startswith("reader")]
        lines += [f"## Paired comparisons, {bench} {version}", "", "### multi-page, k = 5", "",
                  md(sub[(sub.k == 5) & (sub.set == "multi")][cols[2:]], ".3g"), "",
                  "### multi-page, k = 5, reader answers from the cache (accuracy difference a - b, W/L, McNemar)", "",
                  md(sub[(sub.k == 5) & (sub.set == "multi")][["a", "b"] + [c for c in sub.columns if c.endswith("acc diff")] + acc_cols], ".3g"), "",
                  "### multi-page, k = 3", "", md(sub[(sub.k == 3) & (sub.set == "multi")][cols[2:]], ".3g"), "",
                  "### single-page control, k = 5", "", md(sub[(sub.k == 5) & (sub.set == "control")][cols[2:]], ".3g"), ""]
    (HERE / "out" / "rq1_tables.md").write_text("\n".join(lines) + "\n")
    print("\n".join(lines[:400]))


if __name__ == "__main__":
    main()
