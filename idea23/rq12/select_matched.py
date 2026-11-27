"""RQ1 P0.2 to P0.4 (CPU): matched-input selector comparison, independent ranking against set coverage.

  IDEA23_CACHE=... [IDEA23_BENCH=longdocurl] python rq12/select_matched.py v2_page_fix_pt
      reads the version's stored inputs (scores, elements, facts) exactly as selection.py does, and writes
      rq12/out/<bench>/<version>/selections.jsonl (one row per question, budget and selector)

See rq12/PLAN.md for the selectors. In short, every selector here uses the same candidates, facts, fact scores,
element scores, page scores, pool and budget; only the rule that turns scores into a page set changes:
  fact stage  fact_cov (existing coverage over facts) | fact_rel | fact_rel_strict | fact_rel_max (independent)
  fill-up     fill_cov (existing coverage from the fact pages) | fill_rel (independent)
  settings    plain (as `evidence`) | full (continuation pages + table bonus 0.25, as `evidence_cont_tab0.25`)
  page level  page_rel (top-k) | need_rel | need_cov (existing `coverage`) | decomp_rrf
  element     elem_need_rel | elem_cov_mod (existing `elem_coverage_mod`)
  relations   fact_cov+fill_cov with no_same | no_joint | no_both | no_needs
The script first checks that the existing selectors are reproduced page for page from the stored selections.
"""
import json
import os
import sys
from pathlib import Path

if len(sys.argv) < 2:
    raise SystemExit(__doc__)
os.environ["IDEA23_VERSION"] = sys.argv[1]
IDEA23 = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(IDEA23))

import numpy as np  # noqa: E402

from common import BENCH, OUT, VERSION, read_jsonl  # noqa: E402
from compare import is_dev  # noqa: E402
from evidence import (GAMMA, add_continuations, continuation, coverage_with_units, need_gates,  # noqa: E402
                      table_channel)
from selection import (LAMBDA_K, POOL, VersionInputs, coverage_greedy, load_inputs, minmax, ranking,  # noqa: E402
                       rrf)
from versions import VERSIONS  # noqa: E402

KS = (3, 5)
TAB_W = 0.25
OUTDIR = Path(__file__).resolve().parent / "out" / BENCH / VERSION


def build_units(f, E, same=True, joint=True, needs=True, gamma=GAMMA):
    """The facts of one question as (options, r_need, r_q), as VersionInputs.units, with relations switchable.
    joint=False: the pages of a multi-page fact become alternatives (any one of them buys it)."""
    if f is None:
        return None
    opts = []
    for fact in f["facts"]:
        ev = [int(E.page[i]) for i in fact["evidence"]]
        o = [set(ev)] if joint else [{p} for p in dict.fromkeys(ev)]
        if same and len(fact["evidence"]) == 1:
            o += [{int(E.page[i])} for i in fact["same_as"]]
        opts.append(o)
    r_need = np.clip(f["r_need"], 0, None).copy()
    if needs:
        for u, fact in enumerate(f["facts"]):
            if fact["needs"]:
                r_need[[j for j in range(len(r_need)) if j not in fact["needs"]], u] *= gamma
    return opts, r_need, np.clip(f["r_q"], 0, None)


def fact_rel(units, k, lam, mode="alloc"):
    """Independent ranking of the fact pages by the objective of a page alone, F({p}).
    alloc   a fact is on every page of every option (joint facts credit each of their pages in full)
    strict  a fact is on p only when one of its options is {p} (exactly F({p}) of coverage_with_units)
    max     page score = the best singleton gain of a fact on the page (facts placed as in alloc)
    -> the top pages with a positive score, at most k, best first (ties: order of first appearance)."""
    opts, r_need, r_q = units
    m = r_need.shape[0]
    on = {}
    for u, o in enumerate(opts):
        pages = set().union(*o) if mode != "strict" else {next(iter(x)) for x in o if len(x) == 1}
        for p in sorted(pages):
            on.setdefault(p, []).append(u)
    score = {}
    for p, us in on.items():
        if mode == "max":
            score[p] = max(r_need[:, u].sum() / m + lam * r_q[u] for u in us)
        else:
            score[p] = r_need[:, us].max(1).sum() / m + lam * r_q[us].sum()
    order = list(on)  # insertion order = first appearance in the facts
    ranked = sorted((p for p in order if score[p] > 0), key=lambda p: (-score[p], order.index(p)))
    return ranked[:k]


def fill_rel(sn, sq, k, cand, lam, init=()):
    """Independent fill-up: the remaining pool pages by sum_j (1/m) s(d_j, p) + lam s(q, p), with no reference to
    the pages already chosen (ties: pool order)."""
    sel = list(init)
    val = sn.mean(0) + lam * sq
    for c in sorted([c for c in cand if c not in sel], key=lambda c: (-val[c], cand.index(c))):
        if len(sel) >= k:
            break
        sel.append(c)
    return sel


def fill_q(sn, sq, k, cand, lam, init=()):
    """Exploratory (added after the first results, PLAN.md Deviations): independent fill-up by the question score
    alone."""
    return fill_rel(np.zeros_like(sn), sq, k, cand, 1.0, init)


def fill_relmax(sn, sq, k, cand, lam, init=()):
    """Exploratory: independent fill-up by the best need score, max_j s(d_j, p) + lam s(q, p)."""
    return fill_rel(sn.max(0, keepdims=True), sq, k, cand, lam, init)


FILLS = {"fill_cov": coverage_greedy, "fill_rel": fill_rel, "fill_q": fill_q, "fill_relmax": fill_relmax}


def main():
    qs, sc, bm25, decomp = load_inputs()
    methods = VERSIONS[VERSION]["methods"]
    vin = VersionInputs(qs, sc, decomp, methods)
    assert vin.facts is not None and vin.cont and vin.tab, "needs a version with facts, continuation and tables"
    stored = {(r["qid"], r["method"], r["k"]): r["pages"] for r in read_jsonl(OUT / VERSION / "selections.jsonl")
              if r["method"] in ("evidence", "evidence_cont_tab0.25", "coverage", "topk", "elem_coverage_mod")}
    check = {"evidence": "fact_cov+fill_cov|plain", "evidence_cont_tab0.25": "fact_cov+fill_cov|full",
             "coverage": "need_cov", "topk": "page_rel", "elem_coverage_mod": "elem_cov_mod"}
    mismatch = {m: 0 for m in check}
    rows = []
    for r in qs.itertuples():
        E = vin.elements(r)
        sn_raw = sc["need"][r.qid]
        forms = vin.need_forms(r.qid, len(sn_raw))
        egates = need_gates(forms, E.form)
        cand = E.pool(POOL)
        pq, pn = E.page_max(E.q)[0], E.page_max(egates * E.need)
        tab = table_channel(E, [r.question] + list(decomp[r.qid]), w=1.0)
        pq_t, pn_t = E.page_max(E.q + TAB_W * tab[0])[0], E.page_max(egates * E.need + TAB_W * tab[1:])
        cont = continuation(E.els, vin.heights[r.doc_id])
        f = vin.facts.get(r.qid)
        fact_pages = set()
        if f is not None:
            for fact in f["facts"]:
                fact_pages |= {int(E.page[i]) for i in fact["evidence"] + fact["same_as"]}
        variants = {"rel_full": {}, "no_same": {"same": False}, "no_joint": {"joint": False},
                    "no_both": {"same": False, "joint": False}, "no_needs": {"needs": False}}
        units = {v: build_units(f, E, **kw) for v, kw in variants.items()}
        sq = minmax(sc["q"][r.qid])
        sn = np.stack([minmax(s) for s in np.atleast_2d(sn_raw)])
        pcand = list(ranking(sc["q"][r.qid])[:POOL])
        base = {"qid": int(r.qid), "doc_id": r.doc_id, "set": r.set, "split": "dev" if is_dev(r.doc_id) else "test",
                "gold": [int(g) for g in r.gold], "n_gold": len(r.gold), "m": int(sn.shape[0]),
                "n_fact_pages": len(fact_pages), "doc_type": getattr(r, "doc_type", None), "combo": r.combo}
        for k in KS:
            lam = LAMBDA_K / k
            sel = {"page_rel": list(ranking(sc["q"][r.qid])[:k]),
                   "need_rel": fill_rel(sn, sq, k, pcand, lam),
                   "need_cov": coverage_greedy(sn, sq, k, pcand, lam),
                   "decomp_rrf": list(ranking(rrf([sc["q"][r.qid], *np.atleast_2d(sn_raw)], cand=pcand))[:k]),
                   "need_relmax": fill_relmax(sn, sq, k, pcand, lam),
                   "elem_need_rel": fill_rel(pn, pq, k, cand, lam),
                   "elem_need_relmax": fill_relmax(pn, pq, k, cand, lam),
                   "elem_q_rel": fill_q(pn, pq, k, cand, lam),
                   "elem_cov_mod": coverage_greedy(pn, pq, k, cand, lam)}
            u0 = units["rel_full"]
            has = u0 is not None and bool(u0[0])
            fact_sel = {"fact_cov": coverage_with_units(*u0, k, lam)[0] if has else [],
                        "fact_rel": fact_rel(u0, k, lam) if has else [],
                        "fact_rel_strict": fact_rel(u0, k, lam, "strict") if has else [],
                        "fact_rel_max": fact_rel(u0, k, lam, "max") if has else []}
            for v in ("no_same", "no_joint", "no_both", "no_needs"):
                u = units[v]
                fact_sel[f"fact_cov_{v}"] = coverage_with_units(*u, k, lam)[0] if has else []
            for fs, pages in fact_sel.items():
                for setting in ("plain", "full"):
                    init = pages if setting == "plain" else add_continuations(pages, cont, k, set(cand))
                    fn, fq = (pn, pq) if setting == "plain" else (pn_t, pq_t)
                    fills = (("fill_cov",) if fs.startswith("fact_cov_") else
                             tuple(FILLS) if fs in ("fact_cov", "fact_rel") else ("fill_cov", "fill_rel"))
                    for fl in fills:
                        fill = FILLS[fl]
                        name = f"{fs}+{fl}|{setting}"
                        if fs.startswith("fact_cov_"):  # relation ablations: fact_cov_<v>+fill_cov|setting
                            name = f"{fs}|{setting}"
                        sel[name] = fill(fn, fq, k, cand, lam, init=init)
            for old, new in check.items():
                if (r.qid, old, k) in stored and sorted(stored[(r.qid, old, k)]) != sorted(int(p) + 1 for p in sel[new]):
                    mismatch[old] += 1
            for name, pages in sel.items():
                pages = [int(p) + 1 for p in pages]
                g = set(r.gold)
                rows.append({**base, "k": k, "method": name, "pages": pages,
                             "complete": float(g <= set(pages)), "recall": len(g & set(pages)) / len(g),
                             "nofact_pages": sum(p - 1 not in fact_pages for p in pages)})
    print("reproduction check (questions x budgets that differ from the stored selections):", mismatch)
    if any(mismatch.values()):
        raise SystemExit("the existing selectors are not reproduced; nothing written")
    OUTDIR.mkdir(parents=True, exist_ok=True)
    with (OUTDIR / "selections.jsonl").open("w") as fo:
        for row in rows:
            fo.write(json.dumps(row) + "\n")
    print(f"wrote {len(rows)} rows to {OUTDIR / 'selections.jsonl'}")


if __name__ == "__main__":
    main()
