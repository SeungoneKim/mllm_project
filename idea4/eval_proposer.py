"""Final phase: evaluate a proposer (untrained, or a LoRA checkpoint) on the 304 MMLongBench-Doc test questions.

  CUDA_VISIBLE_DEVICES=0 python eval_proposer.py --name untrained                        # must reproduce .791
  CUDA_VISIBLE_DEVICES=0 python eval_proposer.py --name rsft_v1 --adapter /path/to/checkpoint
  CUDA_VISIBLE_DEVICES=0 python eval_proposer.py --name midterm_specs --from-midterm   # path check: the midterm's
      # own Qwen specs and drawings (proposer/specs_qwen7b.jsonl, renders/qwen7b_code, read only), scored again
      # writes out/final/eval/<name>/{specs.jsonl, scores.jsonl, ranks.csv, summary.md}, renders/final/mmlb/<name>/<pid>.png
  CUDA_VISIBLE_DEVICES=0 python eval_proposer.py --kind hyde --name hyde_rsft_v1 --adapter /path/to/checkpoint
      # trained-HyDE control: greedy passage (hyde.PROMPT, as hyde.py qwen7b), fused as text: z(question) + w * z(passage);
      # midterm row qwen7b:fuse_hyde_text = .7826. Writes passages.jsonl instead of specs.jsonl, no drawings.

Same path as the midterm Qwen row: blind inputs proposer/inputs_all.json (read only), proposer.PROMPT, one item per
prompt, HF transformers greedy decoding with one strict retry and the text fallback (proposer_local.py), the matplotlib
renderer, ColQwen2.5 with the midterm page embeddings (cache/colqwen, read only), and z(question) + w * z(drawing).
Rows: always fused (the midterm row), and fused only when the proposer's own "render" is true (its gate).
MMLongBench-Doc is test only: run this once per trained model, never to choose anything.
"""
import argparse
import json
import re
import time
from pathlib import Path

import numpy as np
import pandas as pd

from analyze_B import rank_of, z
from common import DATASET, FINAL, IDEA4, doc_stem
from proposer import clean_spec
from proposer_local import MODEL, STRICT, extract

PDIR = IDEA4 / "proposer"
MIDTERM_ROW = 0.7906  # out/midterm/ranks.csv, qwen7b:fuse_code_img
MIDTERM_HYDE_ROW = 0.7826  # out/midterm/ranks.csv, qwen7b:fuse_hyde_text


def generate_specs(items, out, adapter, batch, kind="spec"):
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
                                                        attn_implementation="sdpa")
    if adapter:
        from peft import PeftModel
        model = PeftModel.from_pretrained(model, adapter)
    model.eval()
    from rollout import hyde_prompt, parse_hyde, spec_prompt

    def gen(prompts, max_new):
        convs = [[{"role": "user", "content": [{"type": "text", "text": p}]}] for p in prompts]
        inputs = proc.apply_chat_template(convs, tokenize=True, add_generation_prompt=True, return_dict=True,
                                          return_tensors="pt", padding=True).to(model.device)
        with torch.inference_mode():
            g = model.generate(**inputs, max_new_tokens=max_new, do_sample=False)
        return proc.batch_decode(g[:, inputs["input_ids"].shape[1]:], skip_special_tokens=True)

    if kind == "hyde":  # same as hyde.py qwen7b: no retry, fallback = raw text without fences, else the question
        with out.open("a") as f:
            for k in range(0, len(todo), batch):
                chunk = todo[k:k + batch]
                raws = gen([hyde_prompt(x) for x in chunk], 300)
                for x, r in zip(chunk, raws):
                    p = parse_hyde(r)
                    rec = {"pid": x["id"], "passage": p or re.sub(r"```.*?```", "", r, flags=re.S).strip() or x["question"],
                           "parse_ok": p is not None, "raw": r, "model": MODEL, "adapter": adapter or ""}
                    f.write(json.dumps(rec, ensure_ascii=False) + "\n")
                f.flush()
                print(f"{k + len(chunk)}/{len(todo)}", flush=True)
        return
    with out.open("a") as f:
        for k in range(0, len(todo), batch):
            chunk = todo[k:k + batch]
            t0 = time.time()
            raws = gen([spec_prompt(x) for x in chunk], 700)
            parsed = [extract(r, x["id"]) for r, x in zip(raws, chunk)]
            retry = [i for i, p in enumerate(parsed) if p is None]
            if retry:
                for i, r in zip(retry, gen([spec_prompt(chunk[i]) + STRICT for i in retry], 900)):
                    parsed[i], raws[i] = extract(r, chunk[i]["id"]), r
            for x, p, r in zip(chunk, parsed, raws):
                ok = p is not None
                if not ok:
                    p = {"pid": x["id"], "type": "text", "render": False, "spec": clean_spec("text", {"passage": x["question"]})}
                p.update({"parse_ok": ok, "raw": r, "model": MODEL, "adapter": adapter or ""})
                f.write(json.dumps(p, ensure_ascii=False) + "\n")
            f.flush()
            print(f"{k + len(chunk)}/{len(todo)}, retries {len(retry)}, {time.time() - t0:.0f}s", flush=True)


def render_specs(specs, rdir):
    from render import render_spec
    rdir.mkdir(parents=True, exist_ok=True)
    for pid, s in specs.items():
        path = rdir / f"{pid}.png"
        if not path.exists():
            render_spec(s["spec"], path, pid)


def score(ids, rdir, out, passages=None):
    if out.exists():
        return
    import torch
    from PIL import Image
    from retrieve import EMB, embed_images, embed_texts, load_model, maxsim
    model, proc = load_model()
    pids = ids.index.tolist()
    qe = embed_texts(model, proc, ids["question"].tolist())
    if passages is not None:
        ie, key = embed_texts(model, proc, [passages[p]["passage"] for p in pids]), "hyde_text"
    else:
        ie, key = embed_images(model, proc, [Image.open(rdir / f"{p}.png").convert("RGB") for p in pids]), "code_img"
    with out.open("w") as f:
        for pid, q, im in zip(pids, qe, ie):
            pages = torch.load(EMB / f"{doc_stem(ids.loc[pid, 'doc_id'])}.pt")
            f.write(json.dumps({"pid": pid, "q_text": maxsim(q, pages), key: maxsim(im, pages)}) + "\n")


def metrics(ids, specs, out_dir, w):
    rows = []
    for line in (out_dir / "scores.jsonl").open():
        r = json.loads(line)
        gold = int(ids.loc[r["pid"], "gold_page"]) - 1
        zq, zc = z(r["q_text"]), z(r["code_img"])
        s = specs[r["pid"]]
        rows.append({"pid": r["pid"], "gold_type": ids.loc[r["pid"], "gold_type"], "type": s["type"],
                     "render": s["render"], "parse_ok": s["parse_ok"],
                     "rr_q": 1 / rank_of(zq, gold), "rr_always": 1 / rank_of(zq + w * zc, gold),
                     "rr_own_gate": 1 / rank_of(zq + (w * zc if s["render"] else 0), gold)})
    d = pd.DataFrame(rows)
    d.to_csv(out_dir / "ranks.csv", index=False)
    t = d.groupby("gold_type")[["rr_q", "rr_always", "rr_own_gate"]].mean()
    t.loc["all"] = d[["rr_q", "rr_always", "rr_own_gate"]].mean()
    t["n"] = d.groupby("gold_type").size().reindex(t.index).fillna(len(d)).astype(int)
    return d, t.round(4)


def metrics_hyde(ids, passages, out_dir, w):
    rows = []
    for line in (out_dir / "scores.jsonl").open():
        r = json.loads(line)
        gold = int(ids.loc[r["pid"], "gold_page"]) - 1
        zq, zh = z(r["q_text"]), z(r["hyde_text"])
        rows.append({"pid": r["pid"], "gold_type": ids.loc[r["pid"], "gold_type"], "parse_ok": passages[r["pid"]]["parse_ok"],
                     "rr_q": 1 / rank_of(zq, gold), "rr_hyde": 1 / rank_of(zq + w * zh, gold)})
    d = pd.DataFrame(rows)
    d.to_csv(out_dir / "ranks.csv", index=False)
    t = d.groupby("gold_type")[["rr_q", "rr_hyde"]].mean()
    t.loc["all"] = d[["rr_q", "rr_hyde"]].mean()
    t["n"] = d.groupby("gold_type").size().reindex(t.index).fillna(len(d)).astype(int)
    return d, t.round(4)


def main_hyde(a, items, ids, out_dir):
    generate_specs(items, out_dir / "passages.jsonl", a.adapter, a.batch, kind="hyde")
    passages = {json.loads(l)["pid"]: json.loads(l) for l in (out_dir / "passages.jsonl").open()}
    score(ids, None, out_dir / "scores.jsonl", passages)
    d, t = metrics_hyde(ids, passages, out_dir, a.w)
    lines = [f"# HyDE proposer evaluation: {a.name}", "",
             f"Adapter: {a.adapter or 'none (untrained Qwen2.5-VL-7B-Instruct)'}. w = {a.w}. {len(d)} questions; "
             f"parse ok {d['parse_ok'].mean():.3f}.", "", "MRR of the gold page (ColQwen2.5), question + passage as text:", "",
             t.to_markdown(), "", f"Midterm HyDE row (qwen7b:fuse_hyde_text): {MIDTERM_HYDE_ROW:.4f}; this run: "
             f"{t.loc['all', 'rr_hyde']:.4f}."]
    mid = PDIR / "hyde_qwen7b.jsonl"
    if not a.adapter and mid.exists():
        old = {json.loads(l)["pid"]: json.loads(l)["passage"] for l in mid.open()}
        lines += [f"Passages identical to the midterm's on {np.mean([old[p] == passages[p]['passage'] for p in passages]):.3f} "
                  f"of the questions."]
    (out_dir / "summary.md").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--name", required=True)
    ap.add_argument("--adapter", default="", help="LoRA checkpoint directory; empty = the untrained model")
    ap.add_argument("--w", type=float, default=1.0)
    ap.add_argument("--batch", type=int, default=16)
    ap.add_argument("--kind", choices=["spec", "hyde"], default="spec")
    ap.add_argument("--from-midterm", action="store_true", help="score the midterm's Qwen specs and drawings")
    a = ap.parse_args()
    assert DATASET == "mmlb", "the test set is MMLongBench-Doc (do not pass --dataset)"
    out_dir = FINAL / "eval" / a.name
    out_dir.mkdir(parents=True, exist_ok=True)
    rdir = IDEA4 / "renders" / "final" / "mmlb" / a.name
    items = json.loads((PDIR / "inputs_all.json").read_text())
    ids = pd.read_csv(PDIR / "id_map.csv").set_index("pid")
    if a.kind == "hyde":
        return main_hyde(a, items, ids, out_dir)
    if a.from_midterm:
        rdir = IDEA4 / "renders" / "qwen7b_code"
        specs = {json.loads(l)["pid"]: json.loads(l) for l in (PDIR / "specs_qwen7b.jsonl").open()}
    else:
        generate_specs(items, out_dir / "specs.jsonl", a.adapter, a.batch)
        specs = {json.loads(l)["pid"]: json.loads(l) for l in (out_dir / "specs.jsonl").open()}
        render_specs(specs, rdir)
    score(ids, rdir, out_dir / "scores.jsonl")
    d, t = metrics(ids, specs, out_dir, a.w)
    lines = [f"# Proposer evaluation: {a.name}", "",
             f"Adapter: {a.adapter or 'none (untrained Qwen2.5-VL-7B-Instruct)'}. w = {a.w}. {len(d)} questions; "
             f"parse ok {d['parse_ok'].mean():.3f}; draw rate (own render flag) {d['render'].mean():.3f}; "
             f"type accuracy {(d['type'] == d['gold_type']).mean():.3f}.", "",
             "MRR of the gold page (ColQwen2.5):", "", t.to_markdown(), ""]
    mid = PDIR / "specs_qwen7b.jsonl"
    if a.from_midterm:
        old = {}
        for line in (IDEA4 / "out" / "midterm" / "scores.jsonl").open():
            r = json.loads(line)
            if r["variant"] in ("q_text", "qwen7b:code_img"):
                old[(r["pid"], r["variant"])] = np.array(r["scores"])
        new = {json.loads(l)["pid"]: json.loads(l) for l in (out_dir / "scores.jsonl").open()}
        dq = np.mean([np.abs(np.array(new[p]["q_text"]) - old[(p, "q_text")]).max() for p in new])
        dc = np.mean([np.abs(np.array(new[p]["code_img"]) - old[(p, "qwen7b:code_img")]).max() for p in new])
        top = np.mean([np.argmax(new[p]["q_text"]) == np.argmax(old[(p, "q_text")]) for p in new])
        lines += [f"Midterm Qwen row: {MIDTERM_ROW:.4f}; same specs and drawings scored again here: "
                  f"{t.loc['all', 'rr_always']:.4f}. Mean over questions of the largest absolute score difference "
                  f"against out/midterm/scores.jsonl: question {dq:.3f}, drawing {dc:.3f}; same top-1 page for the "
                  f"question on {top:.3f} of the questions."]
    elif not a.adapter and mid.exists():
        old = {json.loads(l)["pid"]: json.loads(l) for l in mid.open()}
        same = np.mean([old[p]["spec"] == specs[p]["spec"] and old[p]["type"] == specs[p]["type"] for p in specs])
        lines += [f"Midterm Qwen row (always fused): {MIDTERM_ROW:.4f}; this run: {t.loc['all', 'rr_always']:.4f}. "
                  f"Specs identical to the midterm's on {same:.3f} of the questions."]
    (out_dir / "summary.md").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
