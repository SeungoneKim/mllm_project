"""Final phase: fusion-weight sweep, z(question) + w * z(drawing), from saved ColQwen scores (no GPU, no new runs).

  python w_sweep.py --dataset longdocurl     # dev curve (LongDocURL dev, 441 q.): this is where w is chosen
  python w_sweep.py                          # test curve (MMLongBench-Doc, 304 q.): reported, never used to choose

Proposers: untrained Qwen (greedy), v3 distill_v3 checkpoint-100, v4 select_v4 checkpoint-100 (dev tags from
rollout.py; test runs from eval_proposer.py). Writes out/final/w_sweep_<dataset>.csv and prints a table.
"""
import argparse
import json

import numpy as np
import pandas as pd

from analyze_B import rank_of, z
from common import DATASET, FINAL, IDEA4

WS = [0.0, 0.25, 0.5, 0.75, 1.0, 1.25, 1.5, 2.0, 3.0]
DEV = {"untrained": "spec_base", "v3_distill": "spec_distill_v3_checkpoint-100", "v4_select": "spec_select_v4_checkpoint-100"}
TEST = {"untrained": "untrained", "v3_distill": "distill_v3_ck100", "v4_select": "select_v4_ck100"}


def best_rr(fused, gold):
    return max(1 / rank_of(fused, g) for g in gold)


def dev_pairs(tag):
    from rollout import load_ids, score_files
    ids = load_ids().set_index("rid")
    sc = {}
    for path in score_files(tag):
        for line in path.open():
            r = json.loads(line)
            sc.setdefault(r["rid"], {})[r["variant"]] = np.array(r["scores"])
    out = []
    for rid, v in sc.items():
        if ids.loc[rid, "split"] != "dev" or "q_text" not in v:
            continue
        gold = [g - 1 for g in json.loads(ids.loc[rid, "ev_pages"])]
        out.append((z(v["q_text"]), z(v["spec_img:0"]) if "spec_img:0" in v else None, gold))
    return out


def test_pairs(name):
    ids = pd.read_csv(IDEA4 / "proposer" / "id_map.csv").set_index("pid")
    out = []
    for line in (FINAL / "eval" / name / "scores.jsonl").open():
        r = json.loads(line)
        out.append((z(np.array(r["q_text"])), z(np.array(r["code_img"])), [int(ids.loc[r["pid"], "gold_page"]) - 1]))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dataset", default=DATASET, help="read by common.py at import")
    ap.parse_args()
    dev = DATASET == "longdocurl"
    rows = []
    for name, tag in (DEV if dev else TEST).items():
        pairs = dev_pairs(tag) if dev else test_pairs(tag)
        for w in WS:
            rr = [best_rr(zq + (w * zc if zc is not None else 0), g) for zq, zc, g in pairs]
            rows.append({"proposer": name, "w": w, "mrr": np.mean(rr), "n": len(rr)})
    d = pd.DataFrame(rows)
    d.to_csv(FINAL / f"w_sweep_{DATASET}.csv", index=False)
    print(d.pivot(index="w", columns="proposer", values="mrr").round(4).to_markdown())
    print("n per proposer:", d.groupby("proposer").n.first().to_dict())


if __name__ == "__main__":
    main()
