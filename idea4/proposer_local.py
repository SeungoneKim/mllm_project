"""Midterm baseline proposer: an open-weight model (Qwen2.5-VL-7B-Instruct, text only) writes the specification.

  CUDA_VISIBLE_DEVICES=0 python proposer_local.py --inputs proposer/inputs_all.json --out proposer/specs_qwen7b.jsonl

Same blind input as the Claude proposer of assignment 2 (question, document type, page count, inventory sentence),
same prompt (proposer.PROMPT), one item per prompt, greedy decoding. Output rows have the format of specs.jsonl plus
"parse_ok" and "raw". Items whose JSON cannot be parsed after one strict retry get a text spec holding the question.
"""
import argparse
import json
import re
import time
from pathlib import Path

from proposer import PROMPT, TYPES, clean_spec

MODEL = "Qwen/Qwen2.5-VL-7B-Instruct"
STRICT = "\n\nYour previous answer was not valid JSON. Output a single JSON object and nothing else: no markdown fences, no text before or after."


def extract(raw, pid):
    m = re.search(r"\{.*\}", raw, re.S)
    if not m:
        return None
    try:
        obj = json.loads(m.group(0))
    except json.JSONDecodeError:
        return None
    if isinstance(obj, dict) and "items" in obj and obj["items"]:
        obj = obj["items"][0]
    if not isinstance(obj, dict) or str(obj.get("type", "")).lower() not in TYPES or not isinstance(obj.get("spec"), dict):
        return None
    t = str(obj["type"]).lower()
    return {"pid": pid, "type": t, "render": bool(obj.get("render", t != "text")), "spec": clean_spec(t, obj["spec"])}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--inputs", default="proposer/inputs_all.json")
    ap.add_argument("--out", default="proposer/specs_qwen7b.jsonl")
    ap.add_argument("--batch", type=int, default=16)
    args = ap.parse_args()
    items = json.loads(Path(args.inputs).read_text())
    out = Path(args.out)
    done = {json.loads(l)["pid"] for l in out.open()} if out.exists() else set()
    todo = [x for x in items if x["id"] not in done]
    print(f"{len(done)} done, {len(todo)} to do", flush=True)
    if not todo:
        return

    import torch
    from transformers import AutoModelForImageTextToText, AutoProcessor
    proc = AutoProcessor.from_pretrained(MODEL)
    proc.tokenizer.padding_side = "left"
    model = AutoModelForImageTextToText.from_pretrained(MODEL, dtype=torch.bfloat16, device_map="cuda",
                                                        attn_implementation="sdpa").eval()

    def generate(prompts, max_new):
        convs = [[{"role": "user", "content": [{"type": "text", "text": p}]}] for p in prompts]
        inputs = proc.apply_chat_template(convs, tokenize=True, add_generation_prompt=True, return_dict=True,
                                          return_tensors="pt", padding=True).to(model.device)
        with torch.inference_mode():
            gen = model.generate(**inputs, max_new_tokens=max_new, do_sample=False)
        return proc.batch_decode(gen[:, inputs["input_ids"].shape[1]:], skip_special_tokens=True)

    def prompt_for(x):
        item = {k: x[k] for k in ["id", "question", "document_type", "pages", "inventory"]}
        return PROMPT + json.dumps([item], ensure_ascii=False)

    with out.open("a") as f:
        for k in range(0, len(todo), args.batch):
            chunk = todo[k:k + args.batch]
            t0 = time.time()
            raws = generate([prompt_for(x) for x in chunk], 700)
            parsed = [extract(r, x["id"]) for r, x in zip(raws, chunk)]
            retry = [i for i, p in enumerate(parsed) if p is None]
            if retry:
                outs = generate([prompt_for(chunk[i]) + STRICT for i in retry], 900)
                for i, r in zip(retry, outs):
                    parsed[i] = extract(r, chunk[i]["id"])
                    raws[i] = r
            for x, p, r in zip(chunk, parsed, raws):
                ok = p is not None
                if not ok:
                    p = {"pid": x["id"], "type": "text", "render": False,
                         "spec": clean_spec("text", {"passage": x["question"]})}
                p.update({"parse_ok": ok, "raw": r, "model": MODEL})
                f.write(json.dumps(p, ensure_ascii=False) + "\n")
            f.flush()
            print(f"{k + len(chunk)}/{len(todo)}, retries {len(retry)}, "
                  f"failed {sum(p is None for p in parsed)}, {time.time() - t0:.0f}s", flush=True)


if __name__ == "__main__":
    main()
