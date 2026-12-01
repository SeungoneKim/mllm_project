"""Write the RQ1 page sets that the readers should answer into out*/rq12_<base>/selections.jsonl (versions.py).

  [IDEA23_BENCH=longdocurl] python rq12/export_reader.py v2_page_tab_nr
"""
import json
import os
import sys
from pathlib import Path

BASE = sys.argv[1]
os.environ["IDEA23_VERSION"] = f"rq12_{BASE}"
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from common import BENCH, VOUT, read_jsonl  # noqa: E402

NAMES = {"fact_rel+fill_q|plain": "rq_ind_plain", "fact_rel+fill_q|full": "rq_ind_full",
         "fact_cov+fill_cov|plain": "rq_cov_plain", "fact_cov+fill_cov|full": "rq_cov_full", "page_rel": "rq_topk"}
src = Path(__file__).resolve().parent / "out" / BENCH / BASE / "selections.jsonl"
rows = [{"qid": r["qid"], "set": r["set"], "method": NAMES[r["method"]], "k": r["k"], "pages": r["pages"]}
        for r in read_jsonl(src) if r["method"] in NAMES and r["k"] == 5]
VOUT.mkdir(parents=True, exist_ok=True)
with (VOUT / "selections.jsonl").open("w") as f:
    for r in rows:
        f.write(json.dumps(r) + "\n")
print(f"wrote {len(rows)} rows to {VOUT / 'selections.jsonl'}")
