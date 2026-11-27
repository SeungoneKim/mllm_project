"""RQ2 P0.7 (CPU): candidate routes compared at the same number of unique pages, with no VLM call.

  IDEA23_CACHE=... [IDEA23_BENCH=longdocurl] python rq12/candidates_offline.py
      writes rq12/out/<bench>/candidates/routes.jsonl (one row per question, route and budget)

All routes use the inputs of v2_page_tab, the version whose candidate pages v2_page_tab_nr (the configuration run on
both benchmarks) reuses: the d3 needs, the page text channel (dense, w = 0.25), heading crops and the table rows bonus
in the element scores. Each route gives a page ranking, deduplicated, and is cut to N pages:
  colqwen            the question's raw ColQwen2.5 page scores
  colqwen_need_rrf   reciprocal-rank fusion (c = 60) of the question's and every need's raw ColQwen2.5 rankings
  pagetext           the question's fused page score, minmax(ColQwen2.5) + 0.25 minmax(page text)
  pagetext_need_rrf  reciprocal-rank fusion of the fused rankings of the question and every need
  elem               the existing element route (Elements.candidates, the pages of its elements in order of first
                     appearance), then the remaining pages by their best element score once it runs out (it holds
                     about 10 to 12 pages)
  hybrid             round robin of colqwen and elem, duplicates skipped
  hybrid_pt          round robin of pagetext and elem
  hybrid3_pt         round robin of pagetext, pagetext_need_rrf and elem
N is 5, 10, 20, and "n" = the number of candidate pages the VLM actually read for that question (about 10.6 on
MMLongBench-Doc and 12.2 on LongDocURL). The script checks that elem at "n" is exactly the stored candidate pages.
"""
import json
import os
import sys
from pathlib import Path

os.environ["IDEA23_VERSION"] = "v2_page_tab"
IDEA23 = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(IDEA23))

import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

from common import BENCH, OUT, read_jsonl  # noqa: E402
from compare import is_dev  # noqa: E402
from evidence import ANCHOR_PAGES, need_gates  # noqa: E402
from selection import LAMBDA_K, POOL, VersionInputs, coverage_greedy, load_inputs, ranking, rrf  # noqa: E402

NS = (5, 10, 20)
OUTDIR = Path(__file__).resolve().parent / "out" / BENCH / "candidates"


def dedupe(seq):
    return list(dict.fromkeys(int(p) for p in seq))


def round_robin(*lists):
    out = []
    for i in range(max(map(len, lists))):
        for l in lists:
            if i < len(l) and l[i] not in out:
                out.append(l[i])
    return out


def main():
    qs, sc, bm25, decomp = load_inputs()  # sc: fused page scores (page text channel), d3 needs
    raw = pd.read_pickle(OUT / "scores_d3.pkl")
    vin = VersionInputs(qs, sc, decomp, ["elem_coverage_mod", "evidence_cont_tab0.25"], facts=False)
    stored = {r["qid"]: r for r in read_jsonl(OUT / "v2_page_tab" / "candidates.jsonl")}
    tags = {(r["qid"], r["page"]): r["form"] for r in read_jsonl(OUT / "page_tags.jsonl")}
    rows, bad = [], 0
    for r in qs.itertuples():
        E = vin.elements(r)
        forms = vin.need_forms(r.qid, len(decomp[r.qid]))
        gates = need_gates(forms, E.form)
        anchor = coverage_greedy(E.page_max(gates * E.need), E.page_max(E.q)[0], ANCHOR_PAGES, E.pool(POOL),
                                 LAMBDA_K / 5)
        idx = E.candidates(forms, anchor)
        elem_pages = dedupe(E.page[i] for i in idx)
        st = stored[r.qid]
        bad += sorted(p + 1 for p in elem_pages) != sorted(st["pages"])
        n_i = len(st["pages"])
        elem = dedupe(elem_pages + list(np.argsort(-E.page_max(E.q)[0], kind="stable")))
        q_raw, n_raw = raw["q"][r.qid], np.atleast_2d(raw["need"][r.qid])
        q_pt, n_pt = sc["q"][r.qid], np.atleast_2d(sc["need"][r.qid])
        routes = {"colqwen": dedupe(ranking(q_raw)),
                  "colqwen_need_rrf": dedupe(ranking(rrf([q_raw, *n_raw]))),
                  "pagetext": dedupe(ranking(q_pt)),
                  "pagetext_need_rrf": dedupe(ranking(rrf([q_pt, *n_pt]))),
                  "elem": elem}
        routes["hybrid"] = round_robin(routes["colqwen"], elem)
        routes["hybrid_pt"] = round_robin(routes["pagetext"], elem)
        routes["hybrid3_pt"] = round_robin(routes["pagetext"], routes["pagetext_need_rrf"], elem)
        g = set(r.gold)
        rank_raw = {int(p) + 1: i + 1 for i, p in enumerate(routes["colqwen"])}
        base = {"qid": int(r.qid), "doc_id": r.doc_id, "set": r.set, "split": "dev" if is_dev(r.doc_id) else "test",
                "gold": sorted(g), "n_gold": len(g), "doc_pages": int(r.doc_pages), "n_cand": n_i,
                "gold_forms": [tags.get((int(r.qid), p)) for p in sorted(g)],
                "gold_colqwen_rank": [rank_raw[p] for p in sorted(g)]}
        for name, lst in routes.items():
            for N in NS + ("n",):
                pages = {p + 1 for p in lst[: (n_i if N == "n" else N)]}
                rows.append({**base, "route": name, "N": str(N), "pages": sorted(pages),
                             "complete": float(g <= pages), "gold_hit": [int(p in pages) for p in sorted(g)]})
    print(f"elem route at n differs from the stored candidate pages for {bad} questions")
    if bad:
        raise SystemExit("element route not reproduced; nothing written")
    OUTDIR.mkdir(parents=True, exist_ok=True)
    with (OUTDIR / "routes.jsonl").open("w") as f:
        for row in rows:
            f.write(json.dumps(row) + "\n")
    print(f"wrote {len(rows)} rows to {OUTDIR / 'routes.jsonl'}")


if __name__ == "__main__":
    main()
