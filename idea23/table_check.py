"""Where are table gold pages lost? (TODO: tables, the hand check.)

  IDEA23_VERSION=v2_page_fix python table_check.py [--method evidence_cont_tab0.25] [--k 5]
      writes out/<version>/table_check.md: every multi-page table gold page the method drops at k, the stage it is
      lost at, and the question, needs, facts and the page's table text for the financial-report cases to read.

Stages, in pipeline order (the first that fails):
  no_table      no Table element was detected on the gold page (segmentation)
  not_shown     the page was not among the candidate pages the VLM read (ColQwen2.5 retrieval)
  no_fact       the VLM read the page but cited no fact on it
  dropped       a fact cites the page, but the selector left it out of the k pages
"""
import argparse
import pickle

import numpy as np

from common import OUT, VOUT, load_elements, load_qa, read_jsonl, test_questions
from versions import VERSIONS
from common import VERSION


def facts_by_qid():
    """The facts the selector used: the base aggregation, with retry rows for questions that had none."""
    base = VERSIONS[VERSION].get("agg_base", VERSION)
    rows = {}
    for d in (OUT / base / "aggregate").glob("*/facts_*.jsonl"):
        for r in read_jsonl(d):
            rows[r["qid"]] = r
    for d in (OUT / VERSION / "aggregate").glob("*/retry_*.jsonl"):
        for r in read_jsonl(d):
            if r["facts"] and not rows.get(r["qid"], {}).get("facts"):
                rows[r["qid"]] = r
    return rows


def main(method, k):
    qa = test_questions(load_qa()).set_index("qid")
    tags = {(r["qid"], r["page"]): r["form"] for r in read_jsonl(OUT / "page_tags.jsonl")}
    sel = {r["qid"]: r["pages"] for r in read_jsonl(VOUT / "selections.jsonl") if r["method"] == method and r["k"] == k}
    cands = {r["qid"]: r for r in read_jsonl(VOUT / "candidates.jsonl")}
    facts = facts_by_qid()
    sq = pickle.load(open(OUT / "scores.pkl", "rb"))["q"]
    out, cases = [], []
    for qid, pages in sel.items():
        r = qa.loc[qid]
        if r.set != "multi":
            continue
        els = load_elements(r.doc_id)
        rank = np.argsort(-np.asarray(sq[qid])).tolist()
        fr = facts.get(qid, {"facts": []})
        cited = {els[i]["page"] for f in fr["facts"] for i in f.get("evidence", []) if i < len(els)}
        for g in r.gold:
            if tags.get((qid, g)) != "Table" or g in pages:
                continue
            tab = [e for e in els if e["page"] == g and e["form"] == "Table"]
            stage = ("no_table" if not tab else "not_shown" if g not in cands[qid]["pages"]
                     else "no_fact" if g not in cited else "dropped")
            row = {"qid": int(qid), "page": int(g), "doc_type": r.doc_type, "stage": stage,
                   "colqwen_rank": rank.index(g - 1) + 1, "doc_pages": len(rank),
                   "other_gold_found": sorted(set(r.gold) & set(pages))}
            out.append(row)
            if r.doc_type == "Financial report":
                cases.append((row, r, cands[qid]["needs"], fr["facts"], tab, els))
    return out, cases


def report(out, cases, method, k):
    import pandas as pd
    df = pd.DataFrame(out)
    lines = [f"# Table gold pages dropped by {method} at k = {k} ({VERSION}, multi-page questions)", "",
             f"{len(df)} table gold pages dropped, in {df.qid.nunique()} questions.", "",
             "## Stage where they are lost", "", df.stage.value_counts().rename("pages").to_frame().to_markdown(), "",
             "## By document type", "", pd.crosstab(df.doc_type, df.stage, margins=True).to_markdown(), "",
             "## ColQwen2.5 rank of the dropped page (question score)", "",
             df.groupby("stage").colqwen_rank.describe()[["count", "50%", "min", "max"]].to_markdown(), "",
             "## Financial-report cases", ""]
    for row, r, needs, facts, tab, els in cases:
        lines += [f"### qid {row['qid']}, page {row['page']} ({row['stage']}, ColQwen rank {row['colqwen_rank']} "
                  f"of {row['doc_pages']})", "",
                  f"- doc: {r.doc_id}; gold pages {list(r.gold)}; found {row['other_gold_found']}",
                  f"- question: {r.question}", f"- answer: {r.answer}", f"- needs: {needs}",
                  f"- facts: {[f['fact'] for f in facts][:4]}"]
        for e in tab[:2]:
            lines.append(f"- table text: {' '.join(str(e.get('text', '')).split())[:500]}")
        lines.append("")
    (VOUT / "table_check.md").write_text("\n".join(lines))
    print("\n".join(lines[:40]))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--method", default="evidence_cont_tab0.25")
    ap.add_argument("--k", type=int, default=5)
    a = ap.parse_args()
    report(*main(a.method, a.k), a.method, a.k)
