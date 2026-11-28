"""P1.2 (CPU): the candidates of version v2_page_hyb, the hybrid_pt route of candidates_offline.py.

  IDEA23_CACHE=... [IDEA23_BENCH=longdocurl] python rq12/make_hybrid_candidates.py
      writes out*/v2_page_hyb/candidates.{jsonl,md} in the format of selection.write_candidates

Pages: round robin of the page text ranking and the existing element route (v2_page_tab's candidates), duplicates
skipped, cut to the number of pages the VLM read for that question in v2_page_tab, so the visual-token budget per
question is unchanged. Elements: a page that the element route proposed keeps its candidate elements; a page added by
the page ranking gets its best element for the question. The VLM reads whole pages (agg_unit page), where each page
stands for its first element, so only the pages and their order matter.
"""
import json
import os
import sys
from pathlib import Path

os.environ["IDEA23_VERSION"] = "v2_page_tab"  # the inputs of the existing candidates (rows bonus included)
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import numpy as np  # noqa: E402

from common import OUT, read_jsonl  # noqa: E402
from selection import VersionInputs, load_inputs, ranking  # noqa: E402

TARGET = "v2_page_hyb"


def main():
    qs, sc, bm25, decomp = load_inputs()
    vin = VersionInputs(qs, sc, decomp, ["elem_coverage_mod"], facts=False)
    stored = {r["qid"]: r for r in read_jsonl(OUT / "v2_page_tab" / "candidates.jsonl")}
    rows = []
    for r in qs.itertuples():
        E = vin.elements(r)
        st = stored[r.qid]
        n = len(st["pages"])
        elem_pages = list(dict.fromkeys(int(E.page[i]) for i in st["elements"]))
        page_rank = [int(p) for p in ranking(sc["q"][r.qid])]
        order = []
        for i in range(max(len(page_rank), len(elem_pages))):
            for lst in (page_rank, elem_pages):
                if i < len(lst) and lst[i] not in order and len(order) < n:
                    order.append(lst[i])
        idx = []
        for p in order:
            mine = [i for i in st["elements"] if int(E.page[i]) == p]
            if not mine:
                on = np.where(E.page == p)[0]
                mine = [int(on[np.argmax(E.q[on])])]
            idx += mine
        pages = sorted(p + 1 for p in order)
        rows.append({"qid": int(r.qid), "set": r.set, "needs": decomp[r.qid], "elements": [int(i) for i in idx],
                     "pages": pages, "complete": set(r.gold) <= set(pages),
                     "page_ceiling": set(r.gold) <= set(ranking(sc["q"][r.qid])[:len(pages)] + 1),
                     "from_elem_route": sum(p in elem_pages for p in order)})
    out = OUT / TARGET
    out.mkdir(parents=True, exist_ok=True)
    with (out / "candidates.jsonl").open("w") as f:
        for row in rows:
            f.write(json.dumps(row) + "\n")
    lines = []
    for s in ("control", "multi"):
        g = [x for x in rows if x["set"] == s]
        lines.append(f"{s}: {len(g)} questions, {np.mean([len(x['pages']) for x in g]):.1f} candidate pages "
                     f"({np.mean([x['from_elem_route'] for x in g]):.1f} also on the element route); all gold pages "
                     f"among them {100 * np.mean([x['complete'] for x in g]):.1f}%, in the page text top-n for the "
                     f"same n {100 * np.mean([x['page_ceiling'] for x in g]):.1f}%")
    (out / "candidates.md").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
