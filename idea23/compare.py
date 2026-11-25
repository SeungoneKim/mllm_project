"""Retrieval of any (version, method) pairs side by side, for the post-midterm runs (TODO.md P0-P2).

  python compare.py v2_page:evidence v3a:evidence v3b:evidence --ref v2_page_fix:evidence [--out out/compare_p0.md]

For each pair: complete-evidence recall at k = 3 and 5 on the multi-page and single-page sets, the share of table gold
pages it drops at k = 5 (forms from out/page_tags.jsonl), and wins / losses against the reference on multi-page
complete evidence at k = 5 with an exact McNemar test. Every number is also given on a dev / test split by document
(a third of the documents are dev, by a hash of the file name), so that choices among the new variants can be made
on dev and reported on test. The split was fixed before any of these runs.
"""
import argparse
import hashlib
import json
from math import comb

import pandas as pd

from common import OUT, read_jsonl

DEV_SHARE = 3  # one document in three is dev


def is_dev(doc_id):
    return int(hashlib.md5(doc_id.encode()).hexdigest(), 16) % DEV_SHARE == 0


def mcnemar(w, l):
    n = w + l
    return 1.0 if n == 0 else min(1.0, 2 * sum(comb(n, i) for i in range(min(w, l) + 1)) / 2 ** n)


def load(pair):
    version, method = pair.split(":")
    rows = [r for r in read_jsonl(OUT / version / "selections.jsonl") if r["method"] in (method, "gold")]
    if not rows:
        raise SystemExit(f"no selections for {pair}")
    gold = {r["qid"]: set(r["pages"]) for r in rows if r["method"] == "gold"}
    sel = {(r["qid"], r["k"]): set(r["pages"]) for r in rows if r["method"] == method}
    meta = {r["qid"]: r["set"] for r in rows}
    return gold, sel, meta


def main(pairs, ref, out):
    from common import load_qa
    qa = load_qa().set_index("qid")
    tags = {(r["qid"], r["page"]): r["form"] for r in read_jsonl(OUT / "page_tags.jsonl")}
    loaded = {p: load(p) for p in dict.fromkeys(pairs + ([ref] if ref else []))}
    rows, done = [], {}
    for p in loaded:  # the reference too, when it is not among the pairs shown
        gold, sel, meta = loaded[p]
        for qid, g in gold.items():
            for k in (3, 5):
                if (qid, k) in sel:
                    s = sel[(qid, k)]
                    tab = [pg for pg in g if tags.get((qid, pg)) == "Table"]
                    rows.append({"pair": p, "qid": qid, "set": meta[qid], "k": k, "complete": g <= s,
                                 "split": "dev" if is_dev(qa.loc[qid].doc_id) else "test",
                                 "tab_gold": len(tab), "tab_missed": sum(pg not in s for pg in tab)})
    df = pd.DataFrame(rows)
    lines = ["| pair | multi c@3 | multi c@5 | single c@3 | single c@5 | tables missed @5 (multi) "
             "| multi c@5 dev / test | vs ref @5 (W/L, p) dev | test |", "|---|" + "---|" * 8]
    for p in pairs:
        d = df[df.pair == p]
        c = lambda s, k, sp=None: 100 * d[(d.set == s) & (d.k == k) & ((d.split == sp) if sp else True)].complete.mean()
        m5 = d[(d.set == "multi") & (d.k == 5)]
        tab = 100 * m5.tab_missed.sum() / max(1, m5.tab_gold.sum())
        cells = [f"{c('multi', 3):.1f}", f"{c('multi', 5):.1f}", f"{c('control', 3):.1f}", f"{c('control', 5):.1f}",
                 f"{tab:.1f}", f"{c('multi', 5, 'dev'):.1f} / {c('multi', 5, 'test'):.1f}"]
        for sp in ("dev", "test"):
            if ref and p != ref:
                r = df[(df.pair == ref) & (df.set == "multi") & (df.k == 5) & (df.split == sp)].set_index("qid").complete
                x = m5[m5.split == sp].set_index("qid").complete
                both = x.index.intersection(r.index)
                w, l = int((x[both] & ~r[both]).sum()), int((~x[both] & r[both]).sum())
                cells.append(f"{w}/{l}, p={mcnemar(w, l):.2f}")
            else:
                cells.append("ref" if p == ref else "")
        lines.append(f"| {p} | " + " | ".join(cells) + " |")
    n = df[df.pair == pairs[0]].drop_duplicates("qid")
    lines += ["", f"multi-page questions: {(n.set == 'multi').sum()} ({((n.set == 'multi') & (n.split == 'dev')).sum()} "
              f"dev), single-page: {(n.set == 'control').sum()}"]
    text = "\n".join(lines)
    print(text)
    if out:
        with open(out, "w") as f:
            f.write(text + "\n")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("pairs", nargs="+", help="version:method")
    ap.add_argument("--ref", default=None)
    ap.add_argument("--out", default=None)
    a = ap.parse_args()
    main(a.pairs, a.ref, a.out)
