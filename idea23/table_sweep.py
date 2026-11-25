"""Offline sweep of the table retrieval changes, before any VLM rerun (TODO: tables, retrieval side).

  python table_sweep.py      writes out/table_sweep.md

Every setting rebuilds what the VLM is shown (selection.write_candidates: anchor pages, then per-form element
retrieval) and elem_coverage_mod's pages, both with the page text channel as in v2_page_fix_pt (dense, w = 0.25), and
changes one or more of
  needs    d1 (out/decomp.jsonl) or d3 (decompose.py: the statement a reported quantity is in is named in its query)
  crop     the table elements' ColQwen2.5 scores from their crop, or from the crop widened to take in their heading
           (embed.py tables_head)
  rows     a text bonus on table elements, w * minmax over the document's tables of the best row's score
           (table_text.py: "heading. header. row", dense or BM25), added to s~ of the question and of every need;
           "whole" is the earlier table_channel (BM25 of the table's whole text)
Reported, multi-page questions: the share of table gold pages among the VLM's candidate pages (the stage where 45 of
54 dropped table pages were lost), all gold pages among the candidates, and elem_coverage_mod complete@5, on dev and
test; single-page complete@5 of elem_coverage_mod to check nothing breaks there. Settings are chosen on dev.
"""
import pickle
from itertools import product

import numpy as np
import pandas as pd

from common import OUT, load_elements, load_qa, read_jsonl, test_questions
from compare import is_dev
from evidence import ANCHOR_PAGES, Elements, bm25, minmax, need_gates, tokens
from selection import LAMBDA_K, POOL, coverage_greedy

K = 5
PT_W = 0.25


def page_scores(d):
    sc = pd.read_pickle(OUT / ("scores.pkl" if d == "d1" else f"scores_{d}.pkl"))
    t = pickle.load(open(OUT / "page_text_scores.pkl", "rb"))["dense"]
    q = {qid: minmax(s) + PT_W * minmax(t["q"][qid]) for qid, s in sc["q"].items()}
    n = {qid: np.stack([minmax(a) + PT_W * minmax(b) for a, b in
                        zip(np.atleast_2d(sc["need"][qid]), np.atleast_2d(t[f"need_{d}"][qid]))]) for qid in q}
    return q, n


def forms_of(d):
    f = OUT / ("need_forms.jsonl" if d == "d1" else f"need_forms_{d}.jsonl")
    return {r["qid"]: r["forms"] for r in read_jsonl(f)} if f.exists() else {}


def bonus(E, r, tt, ch, d, w, tables):
    """[1 + m, U] the text bonus of the question and each need on the table elements."""
    m = E.need.shape[0]
    out = np.zeros((1 + m, len(E.els)))
    if ch == "whole":
        docs = [tokens(e.get("text", "")) for e in E.els]
        is_tab = np.array([f == "Table" for f in E.form], float)
        return w * np.stack([minmax(bm25(x, docs)) * is_tab for x in [r.question] + list(r.needs)])
    idx = tables.get(r.doc_id, [])
    if not idx or r.qid not in tt[ch]["q"]:
        return out
    rows = [tt[ch]["q"][r.qid]] + list(np.atleast_2d(tt[ch][f"need_{d}"][r.qid]))
    for i, s in enumerate(rows[:1 + m]):
        s = np.asarray(s, float)
        fin = np.isfinite(s)
        out[i, idx] = w * minmax(np.where(fin, s, s[fin].min() if fin.any() else 0))
    return out


def run(qs, tags, d, crop, ch, w, cache):
    key = (d, crop)
    if key not in cache:
        es = pd.read_pickle(OUT / ("element_scores" + ("" if d == "d1" else f"_{d}") +
                                   ("_tabhead" if crop == "heading" else "") + ".pkl"))
        cache[key] = (es, *page_scores(d), forms_of(d),
                      {r["qid"]: r["needs"] for r in read_jsonl(OUT / ("decomp.jsonl" if d == "d1"
                                                                        else f"decomp_{d}.jsonl"))})
    es, sq, sn, forms, decomp = cache[key]
    tt = cache["tt"]
    out = []
    for r in qs.itertuples():
        els = cache["els"][r.doc_id]
        E = Elements(els, r.doc_pages, es["q"][r.qid], es["need"][r.qid], sq[r.qid], sn[r.qid])
        r = r._replace(needs=decomp[r.qid])
        if ch != "none":
            b = bonus(E, r, tt, ch, d, w, tt["tables"])
            E.q, E.need = E.q + b[0], E.need + b[1:]
        f = forms.get(r.qid)
        f = f if f is not None and len(f) == E.need.shape[0] else [["any"]] * E.need.shape[0]
        gates = need_gates(f, E.form)
        cand = E.pool(POOL)
        pn_mod, pq = E.page_max(gates * E.need), E.page_max(E.q)[0]
        anchor = coverage_greedy(pn_mod, pq, ANCHOR_PAGES, cand, LAMBDA_K / 5)
        shown = {int(E.page[i]) + 1 for i in E.candidates(f, anchor)}
        ecm = {p + 1 for p in coverage_greedy(pn_mod, pq, K, cand, LAMBDA_K / K)}
        g = set(r.gold)
        tab = [p for p in g if tags.get((r.qid, p)) == "Table"]
        out.append({"set": r.set, "split": "dev" if is_dev(r.doc_id) else "test", "shown": g <= shown,
                    "ecm": g <= ecm, "tab": len(tab), "tab_shown": sum(p in shown for p in tab),
                    "tab_ecm": sum(p in ecm for p in tab), "n_shown": len(shown)})
    return pd.DataFrame(out)


def main():
    qs = test_questions(load_qa())
    qs = qs.assign(needs=[[] for _ in range(len(qs))])
    tags = {(r["qid"], r["page"]): r["form"] for r in read_jsonl(OUT / "page_tags.jsonl")}
    cache = {"els": {d: load_elements(d) for d in qs.doc_id.unique()},
             "tt": pickle.load(open(OUT / "table_text_scores.pkl", "rb"))}
    have_d3 = (OUT / "scores_d3.pkl").exists() and (OUT / "element_scores_d3.pkl").exists()
    settings = [(d, c, "none", 0) for d in (["d1", "d3"] if have_d3 else ["d1"]) for c in ("crop", "heading")]
    settings += [(d, c, ch, w) for d, c in product(["d1", "d3"] if have_d3 else ["d1"], ("crop", "heading"))
                 for ch in ("whole", "bm25", "dense") for w in (0.25, 0.5)]
    rows = []
    for d, c, ch, w in settings:
        df = run(qs, tags, d, c, ch, w, cache)
        m, s = df[df.set == "multi"], df[df.set == "control"]
        row = {"needs": d, "crop": c, "rows": ch if ch != "none" else "-", "w": w}
        for sp in ("dev", "test"):
            x = m[m.split == sp]
            row[f"tables shown {sp}"] = 100 * x.tab_shown.sum() / x.tab.sum()
            row[f"all shown {sp}"] = 100 * x.shown.mean()
            row[f"ecm c@5 {sp}"] = 100 * x.ecm.mean()
        row["tables shown all"] = f"{m.tab_shown.sum()}/{m.tab.sum()}"
        row["ecm c@5 all"] = 100 * m.ecm.mean()
        row["single ecm"] = 100 * s.ecm.mean()
        row["pages shown"] = m.n_shown.mean()
        rows.append(row)
        print(row, flush=True)
    t = pd.DataFrame(rows).round(1)
    text = t.to_markdown(index=False)
    (OUT / "table_sweep.md").write_text("# Table retrieval sweep (multi-page questions; page text channel on)\n\n"
                                        + text + "\n")
    print(text)


if __name__ == "__main__":
    main()
