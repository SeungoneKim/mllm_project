"""Final phase: training sets that use the Claude teacher specs (teacher.py) on LongDocURL.

  python build_teacher.py --dataset longdocurl --mode distill   # target = Claude's spec for every question
  python build_teacher.py --dataset longdocurl --mode select    # target = the better of Qwen greedy and Claude by reward
      # writes out/final/{train,dev}/sft_spec_<mode>.jsonl (+ rows_spec_<mode>.jsonl) and prints the target mix

Both modes set render = true for every target: v1 showed that the proposer cannot learn the gate (it collapsed to the
22% prior, AUC .58 on dev), and on dev a question-margin gate did not beat always drawing, so these runs train the
words only and the drawing is always fused. Inputs and prompt are the blind ones (rollout.spec_prompt).
select: r is computed as in build_train.py (ColQwen, w = 1, best-ranked gold page), each candidate against the
question-alone score of its own scoring run; ties go to the larger dense margin, then to Qwen. Only the target
choice uses gold, as in v1.
"""
import argparse
import json
from collections import defaultdict

import numpy as np

from build_train import best_rr, dump, margin
from analyze_B import z
from rollout import RDIR, load_ids, load_items, score_files, spec_prompt


def load_specs(name):
    out = {}
    for line in (RDIR / f"samples_spec{name}.jsonl").open():
        r = json.loads(line)
        if r["k"] == 0:
            out[r["rid"]] = r
    return out


def load_sc(tag):
    sc = defaultdict(dict)
    for path in score_files(tag):
        for line in path.open():
            r = json.loads(line)
            sc[r["rid"]][r["variant"]] = np.array(r["scores"])
    return sc


def reward(sc, rid, gold):
    v = sc.get(rid, {})
    if "q_text" not in v:
        return None
    zq = z(v["q_text"])
    fused = zq + z(v["spec_img:0"]) if "spec_img:0" in v else zq
    return best_rr(fused, gold) - best_rr(zq, gold), margin(fused, gold)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dataset", default="longdocurl")
    ap.add_argument("--mode", choices=["distill", "select"], required=True)
    a = ap.parse_args()
    ids = load_ids().set_index("rid")
    items = {x["id"]: x for x in load_items()}
    qwen = load_specs("")
    claude = {**load_specs("_claude_train"), **load_specs("_claude_dev")}
    sc_q = load_sc("")
    sc_c = {**load_sc("claude_train"), **load_sc("claude_dev")}
    out, mix = {"train": [], "dev": []}, defaultdict(int)
    for rid, r in ids.iterrows():
        if rid not in claude:
            continue
        c, src = claude[rid], "claude"
        if a.mode == "select":
            gold = json.loads(r["ev_pages"])
            rq, rc = reward(sc_q, rid, gold), reward(sc_c, rid, gold)
            if rc is None or (rq is not None and rq >= rc):
                c, src = qwen[rid], "qwen"
        if not c["parse_ok"]:
            c, src = qwen[rid], "qwen"
        mix[(r["split"], src)] += 1
        target = {"items": [{"id": rid, "type": c["type"], "render": True, "spec": c["spec"]}]}
        out[r["split"]].append({"rid": rid, "source": src, "target": target, "prompt": spec_prompt(items[rid]),
                                "completion": json.dumps(target, ensure_ascii=False)})
    dump(out, f"spec_{a.mode}")
    print("target source:", dict(mix))


if __name__ == "__main__":
    main()
