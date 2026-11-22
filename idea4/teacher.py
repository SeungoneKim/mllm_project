"""Final phase: Claude as a teacher proposer on LongDocURL (plan 3.3, "teacher candidates"; André, 2026-11-13).

  python teacher.py inputs --dataset longdocurl --split dev [--chunk 90]   # out/final/teacher/<split>/{prompt.txt, inputs_<k>.json}
  (fresh Claude sub-agents, one per chunk: read prompt.txt + inputs_<k>.json, write outputs_<k>.json; nothing else)
  python teacher.py collect --dataset longdocurl --split dev               # -> rollouts/samples_spec_claude_<split>.jsonl
  then, as for a checkpoint:  rollout.py render|score|reward --tag claude_<split>

Same blind input and the same prompt as the Qwen proposer (proposer.PROMPT; items = question, document type, page
count, inventory sentence under the opaque rollout ids R0001...). The sub-agents see no page, answer, gold label,
reward or result, as for the midterm Claude proposer. Rows follow rollout.py: k = 0, parse_ok, spec through clean_spec.
Ids missing from an output (or with an unknown type) get the midterm fallback and parse_ok = false.
"""
import argparse
import json

import numpy as np

from common import FINAL
from proposer import PROMPT, TYPES, clean_spec
from rollout import RDIR, load_ids, load_items

TDIR = FINAL / "teacher"


def make_inputs(split, chunk):
    keep = set(load_ids().query("split == @split")["rid"])
    items = [x for x in load_items() if x["id"] in keep]
    d = TDIR / split
    d.mkdir(parents=True, exist_ok=True)
    (d / "prompt.txt").write_text(PROMPT)
    n = int(np.ceil(len(items) / chunk))
    for k, idx in enumerate(np.array_split(np.arange(len(items)), n)):
        rows = [{key: items[i][key] for key in ["id", "question", "document_type", "pages", "inventory"]} for i in idx]
        (d / f"inputs_{k}.json").write_text(json.dumps(rows, indent=1, ensure_ascii=False))
    print(f"{len(items)} {split} items in {n} chunks -> {d}")


def collect(split, tag):
    d = TDIR / split
    out, bad = [], 0
    for path in sorted(d.glob("inputs_*.json"), key=lambda p: int(p.stem.split("_")[1])):
        want = json.loads(path.read_text())
        o = d / path.name.replace("inputs", "outputs")
        if not o.exists():  # chunk not written yet: skip it (collect again later; scoring is resumable)
            print(f"  {o.name} missing, skipped")
            continue
        try:
            got = {x["id"]: x for x in json.loads(o.read_text())["items"]}
        except (json.JSONDecodeError, KeyError, TypeError):
            got = {}
        if len(got) < len(want):  # still being written (or broken): skip the whole chunk for now
            print(f"  {o.name}: {len(got)} of {len(want)} items, skipped")
            continue
        for x in want:
            y = got.get(x["id"])
            t = str(y.get("type", "")).lower() if y else ""
            if y and t in TYPES and isinstance(y.get("spec"), dict):
                out.append({"rid": x["id"], "k": 0, "type": t, "render": bool(y.get("render")),
                            "spec": clean_spec(t, y["spec"]), "parse_ok": True, "raw": json.dumps(y, ensure_ascii=False)})
            else:
                bad += 1
                out.append({"rid": x["id"], "k": 0, "type": "text", "render": False,
                            "spec": clean_spec("text", {"passage": x["question"]}), "parse_ok": False, "raw": json.dumps(y)})
    path = RDIR / f"samples_spec_{tag or 'claude_' + split}.jsonl"
    with path.open("w") as f:
        for r in out:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    print(f"{len(out)} specs ({bad} missing or invalid) -> {path}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["inputs", "collect"])
    ap.add_argument("--dataset", default="longdocurl")
    ap.add_argument("--split", choices=["train", "dev"], required=True)
    ap.add_argument("--chunk", type=int, default=90)
    ap.add_argument("--tag", default="")
    a = ap.parse_args()
    make_inputs(a.split, a.chunk) if a.cmd == "inputs" else collect(a.split, a.tag)
