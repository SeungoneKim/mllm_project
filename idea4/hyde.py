"""HyDE baseline for Idea 4: a hypothetical passage per question, written blind by a proposer.

  CUDA_VISIBLE_DEVICES=0 python hyde.py qwen7b          # Qwen2.5-VL-7B text-only -> proposer/hyde_qwen7b.jsonl
  python hyde.py inputs                                # proposer/inputs_hyde_<k>.json for the upper-bound proposer (3 chunks)
  python hyde.py collect                               # proposer/outputs_hyde_<k>.json -> proposer/hyde_claude.jsonl
  python hyde.py specs                                 # proposer/hyde_<src>_specs.jsonl (element text) for render.py specs

Rows: {"pid", "passage"}. The passage is used as a text query (hyde_text) and rendered as a text block (hyde_img).
"""
import json
import re
import sys
import time
from pathlib import Path

import numpy as np

from common import IDEA4

PDIR = IDEA4 / "proposer"
N_CHUNKS = 3
PROMPT = """You are a retrieval assistant. A user asks a question about one long PDF document. Before the system looks at
any page, write the passage that would appear in the document and answer the question: two to four sentences, in the
register of the document, stating the answer as the page would print it. Invent any numbers, names or dates you need;
the passage is only used to find the page. Do not explain, do not hedge, do not mention that it is hypothetical.

For each item you get the question, the document type and the page count.
Answer with one JSON object and nothing else: {"items": [{"id": "Q001", "passage": "..."}, ...]}, one entry per item,
in the same order.

ITEMS:
"""


def items():
    return json.loads((PDIR / "inputs_all.json").read_text())


def make_inputs():
    rows = [{"id": x["id"], "question": x["question"], "document_type": x["document_type"], "pages": x["pages"]} for x in items()]
    (PDIR / "prompt_hyde.txt").write_text(PROMPT)
    for k, chunk in enumerate(np.array_split(np.arange(len(rows)), N_CHUNKS)):
        (PDIR / f"inputs_hyde_{k}.json").write_text(json.dumps([rows[i] for i in chunk], indent=1, ensure_ascii=False))
    print(f"{len(rows)} items in {N_CHUNKS} chunks")


def collect():
    got = {}
    for k in range(N_CHUNKS):
        data = json.loads((PDIR / f"outputs_hyde_{k}.json").read_text())
        want = [x["id"] for x in json.loads((PDIR / f"inputs_hyde_{k}.json").read_text())]
        assert [x["id"] for x in data["items"]] == want, f"chunk {k}: ids differ"
        for x in data["items"]:
            got[x["id"]] = str(x["passage"]).strip()
    ids = [x["id"] for x in items()]
    assert sorted(got) == sorted(ids)
    with (PDIR / "hyde_claude.jsonl").open("w") as f:
        for pid in ids:
            f.write(json.dumps({"pid": pid, "passage": got[pid]}, ensure_ascii=False) + "\n")
    print(f"wrote {len(got)} passages")


def qwen7b(batch=16):
    out = PDIR / "hyde_qwen7b.jsonl"
    done = {json.loads(l)["pid"] for l in out.open()} if out.exists() else set()
    todo = [x for x in items() if x["id"] not in done]
    print(f"{len(done)} done, {len(todo)} to do", flush=True)
    if not todo:
        return
    import torch
    from transformers import AutoModelForImageTextToText, AutoProcessor
    MODEL = "Qwen/Qwen2.5-VL-7B-Instruct"
    proc = AutoProcessor.from_pretrained(MODEL)
    proc.tokenizer.padding_side = "left"
    model = AutoModelForImageTextToText.from_pretrained(MODEL, dtype=torch.bfloat16, device_map="cuda",
                                                        attn_implementation="sdpa").eval()

    def gen(prompts, max_new=300):
        convs = [[{"role": "user", "content": [{"type": "text", "text": p}]}] for p in prompts]
        inputs = proc.apply_chat_template(convs, tokenize=True, add_generation_prompt=True, return_dict=True,
                                          return_tensors="pt", padding=True).to(model.device)
        with torch.inference_mode():
            g = model.generate(**inputs, max_new_tokens=max_new, do_sample=False)
        return proc.batch_decode(g[:, inputs["input_ids"].shape[1]:], skip_special_tokens=True)

    def extract(raw):
        m = re.search(r"\{.*\}", raw, re.S)
        if m:
            try:
                o = json.loads(m.group(0))
                if "items" in o and o["items"]:
                    o = o["items"][0]
                if isinstance(o, dict) and o.get("passage"):
                    return str(o["passage"]).strip()
            except json.JSONDecodeError:
                pass
        return None

    with out.open("a") as f:
        for k in range(0, len(todo), batch):
            chunk = todo[k:k + batch]
            t0 = time.time()
            prompts = [PROMPT + json.dumps([{"id": x["id"], "question": x["question"], "document_type": x["document_type"],
                                             "pages": x["pages"]}], ensure_ascii=False) for x in chunk]
            raws = gen(prompts)
            n_fail = 0
            for x, r in zip(chunk, raws):
                p = extract(r)
                if p is None:  # fall back to the raw text without fences
                    p = re.sub(r"```.*?```", "", r, flags=re.S).strip() or x["question"]
                    n_fail += 1
                f.write(json.dumps({"pid": x["id"], "passage": p, "parse_ok": p is not None and not n_fail}, ensure_ascii=False) + "\n")
            f.flush()
            print(f"{k + len(chunk)}/{len(todo)}, unparsed {n_fail}, {time.time() - t0:.0f}s", flush=True)


def specs():
    for src in ["claude", "qwen7b"]:
        f = PDIR / f"hyde_{src}.jsonl"
        if not f.exists():
            continue
        rows = [json.loads(l) for l in f.open()]
        with (PDIR / f"hyde_{src}_specs.jsonl").open("w") as g:
            for r in rows:
                g.write(json.dumps({"pid": r["pid"], "type": "text", "render": True,
                                    "spec": {"element": "text", "heading": "", "passage": r["passage"]}}, ensure_ascii=False) + "\n")
        print(src, len(rows), "specs")


if __name__ == "__main__":
    {"inputs": make_inputs, "collect": collect, "qwen7b": qwen7b, "specs": specs}[sys.argv[1]]()
