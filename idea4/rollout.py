"""Final phase: rollouts of the prompted proposer on LongDocURL (the data for rejection-sampling fine-tuning).

  python rollout.py inputs --dataset longdocurl                      # blind inputs + id map (out/final/longdocurl/rollouts)
  CUDA_VISIBLE_DEVICES=1 python rollout.py sample --dataset longdocurl --kind spec   # greedy + K sampled specs
  CUDA_VISIBLE_DEVICES=1 python rollout.py sample --dataset longdocurl --kind hyde   # greedy + K sampled HyDE passages
  python rollout.py render --dataset longdocurl                      # renders/final/longdocurl/spec/<rid>_<k>.png
  CUDA_VISIBLE_DEVICES=0 python rollout.py score --dataset longdocurl  # ColQwen2.5 scores of every query -> scores.jsonl
  CUDA_VISIBLE_DEVICES=1 python rollout.py score --dataset longdocurl --reverse  # optional second scorer (scores.rev.jsonl)
Checkpoint selection on dev (greedy only, LoRA adapter served by vLLM; files get the suffix _<tag>):
  CUDA_VISIBLE_DEVICES=0 python rollout.py sample --dataset longdocurl --split dev --k 0 --adapter CKPT --tag ck50
  python rollout.py render --dataset longdocurl --tag ck50
  CUDA_VISIBLE_DEVICES=0 python rollout.py score --dataset longdocurl --tag ck50
  python rollout.py reward --dataset longdocurl --tag ck50      # mean reward of the greedy specs, parse rate
  (trained HyDE control: the same with --kind hyde for sample and reward; no render step)

Proposer: Qwen2.5-VL-7B-Instruct, text only, vLLM, with the midterm prompt (proposer.PROMPT for specs, hyde.PROMPT for
passages) and one item per prompt. Sample k = 0 is greedy (with one strict retry and the midterm's fallback, as in
proposer_local.py); k = 1..K are sampled at temperature 1.0 with a seed per question. All decoding uses the
checkpoint's repetition penalty (1.05), as HF generate does. The proposer input is blind: question, document type
(doctype.py), page count and inventory sentence. Gold pages and types stay in id_map.csv.

Every stage is resumable (finished questions are skipped). build_train.py turns the scores into rewards and targets.
"""
import argparse
import json
import os
import time
from multiprocessing import Pool

import numpy as np
import pandas as pd

from build_form import vlm_inventory
from common import DATASET, DATASETS, IDEA4, OUT, SEED, STORE, doc_stem
from proposer import PROMPT, clean_spec

RDIR = OUT / "rollouts"
RENDER_DIR = IDEA4 / "renders" / "final" / DATASET   # renders/final -> STORE/renders_final (symlink)
MODEL = "Qwen/Qwen2.5-VL-7B-Instruct"
K = 8
TEMPERATURE = 1.0
STRICT = "\n\nYour previous answer was not valid JSON. Output a single JSON object and nothing else: no markdown fences, no text before or after."


def load_ids():
    return pd.read_csv(RDIR / "id_map.csv", dtype={"doc_id": str})


def load_items():
    return json.loads((RDIR / "inputs.json").read_text())


def done_rids(path):
    return {json.loads(l)["rid"] for l in path.open()} if path.exists() else set()


def make_inputs():
    q = pd.read_json(OUT / "questions.jsonl", lines=True, dtype={"doc_id": str})
    inv = json.loads((OUT / "inventory" / "docs.json").read_text())
    dt = json.loads((OUT / "doc_types.json").read_text())
    q = q.iloc[np.random.default_rng(SEED).permutation(len(q))].reset_index(drop=True)
    q["rid"] = [f"R{i + 1:04d}" for i in range(len(q))]
    RDIR.mkdir(parents=True, exist_ok=True)
    q.to_csv(RDIR / "id_map.csv", index=False)
    items = [{"id": r.rid, "question": r.question, "document_type": dt[r.doc_id]["document_type"],
              "pages": int(r.n_pages), "inventory": vlm_inventory(inv[r.doc_id])} for r in q.itertuples()]
    (RDIR / "inputs.json").write_text(json.dumps(items, indent=1, ensure_ascii=False))
    print(f"{len(items)} items ({q['split'].value_counts().to_dict()})")


def spec_prompt(x):
    item = {k: x[k] for k in ["id", "question", "document_type", "pages", "inventory"]}
    return PROMPT + json.dumps([item], ensure_ascii=False)


def hyde_prompt(x):
    from hyde import PROMPT as HYDE_PROMPT
    item = {k: x[k] for k in ["id", "question", "document_type", "pages"]}
    return HYDE_PROMPT + json.dumps([item], ensure_ascii=False)


def parse_hyde(raw):
    import re
    m = re.search(r"\{.*\}", raw, re.S)
    if m:
        try:
            o = json.loads(m.group(0))
            if isinstance(o, dict) and "items" in o and o["items"]:
                o = o["items"][0]
            if isinstance(o, dict) and o.get("passage"):
                return str(o["passage"]).strip()
        except json.JSONDecodeError:
            pass
    return None


def suffix(tag):
    return f"_{tag}" if tag else ""


def sample(kind, batch, n_samples=K, split=None, adapter="", tag=""):
    from proposer_local import extract
    out = RDIR / f"samples_{kind}{suffix(tag)}.jsonl"
    items = load_items()
    if split:
        keep = set(load_ids().query("split == @split")["rid"])
        items = [x for x in items if x["id"] in keep]
    done = done_rids(out)
    todo = [x for x in items if x["id"] not in done]
    print(f"{len(done)} done, {len(todo)} to do", flush=True)
    if not todo:
        return
    from vllm import LLM, SamplingParams
    lora = {}
    if adapter:
        from vllm.lora.request import LoRARequest
        lora = {"lora_request": LoRARequest(tag or "adapter", 1, adapter)}
    llm = LLM(model=MODEL, max_model_len=4096, limit_mm_per_prompt={"image": 0}, gpu_memory_utilization=0.85, seed=0,
              enable_lora=bool(adapter), max_lora_rank=64)
    prompt_of = spec_prompt if kind == "spec" else hyde_prompt
    max_tok = 700 if kind == "spec" else 300

    def chat(prompts, params):
        msgs = [[{"role": "user", "content": p}] for p in prompts]
        return llm.chat(msgs, params, use_tqdm=False, **lora)

    def parse(raw, rid):
        return extract(raw, rid) if kind == "spec" else parse_hyde(raw)

    greedy = SamplingParams(temperature=0.0, max_tokens=max_tok, repetition_penalty=1.05)
    strict = SamplingParams(temperature=0.0, max_tokens=max_tok + 200, repetition_penalty=1.05)
    t0, n = time.time(), 0
    with out.open("a") as f:
        for b in range(0, len(todo), batch):
            chunk = todo[b:b + batch]
            prompts = [prompt_of(x) for x in chunk]
            g_raw = [o.outputs[0].text for o in chat(prompts, greedy)]
            g_par = [parse(r, x["id"]) for r, x in zip(g_raw, chunk)]
            retry = [i for i, p in enumerate(g_par) if p is None]
            if retry:
                for i, o in zip(retry, chat([prompts[i] + STRICT for i in retry], strict)):
                    g_raw[i], g_par[i] = o.outputs[0].text, parse(o.outputs[0].text, chunk[i]["id"])
            samp = [SamplingParams(n=max(n_samples, 1), temperature=TEMPERATURE, top_p=1.0, max_tokens=max_tok, repetition_penalty=1.05,
                                   seed=SEED + int(x["id"][1:])) for x in chunk]
            s_out = chat(prompts, samp) if n_samples else [None] * len(chunk)
            for x, gr, gp, so in zip(chunk, g_raw, g_par, s_out):
                rows = [(0, gr, gp)] + ([(k + 1, o.text, parse(o.text, x["id"])) for k, o in enumerate(so.outputs)]
                                        if so else [])
                for k, raw, p in rows:
                    ok = p is not None
                    if kind == "spec":
                        if not ok:  # midterm fallback for the greedy spec; sampled specs that fail stay invalid
                            p = {"pid": x["id"], "type": "text", "render": False,
                                 "spec": clean_spec("text", {"passage": x["question"]})}
                        rec = {"rid": x["id"], "k": k, "type": p["type"], "render": p["render"], "spec": p["spec"]}
                    else:
                        rec = {"rid": x["id"], "k": k, "passage": p if ok else x["question"]}
                    rec.update({"parse_ok": ok, "raw": raw})
                    f.write(json.dumps(rec, ensure_ascii=False) + "\n")
            f.flush()
            n += len(chunk)
            bad = sum(not (p is not None) for p in g_par)
            print(f"{len(done) + n}/{len(items)}, greedy retries {len(retry)}, greedy failed {bad}, "
                  f"{(time.time() - t0) / n:.2f} s/question", flush=True)


def _render(args):
    """Returns an error message when the midterm renderer fails on a spec (e.g. a pie chart whose values are all
    zero); render.py stays unchanged and the spec gets no drawing."""
    import matplotlib.pyplot as plt
    from render import render_spec
    spec, path, key = args
    if not os.path.exists(path):
        try:
            render_spec(spec, path, key)
        except Exception as e:  # noqa: BLE001
            plt.close("all")
            if os.path.exists(path):
                os.remove(path)
            return f"{key}\t{type(e).__name__}: {e}"
    return None


def render(tag=""):
    """Every parsed spec is drawn (the draw decision is applied later, at scoring time). Text, figure and layout specs
    are drawn as a text block, as at the midterm."""
    d = RENDER_DIR / f"spec{suffix(tag)}"
    d.mkdir(parents=True, exist_ok=True)
    jobs = []
    for line in (RDIR / f"samples_spec{suffix(tag)}.jsonl").open():
        r = json.loads(line)
        if r["parse_ok"] or r["k"] == 0:
            jobs.append((r["spec"], str(d / f"{r['rid']}_{r['k']}.png"), f"{r['rid']}_{r['k']}"))
    t0 = time.time()
    failed = []
    with Pool(40) as pool:
        for i, err in enumerate(pool.imap_unordered(_render, jobs, chunksize=16)):
            if err:
                failed.append(err)
            if (i + 1) % 2000 == 0:
                print(f"{i + 1}/{len(jobs)} renders, {time.time() - t0:.0f}s", flush=True)
    (RDIR / f"render_failures{suffix(tag)}.txt").write_text("".join(f + "\n" for f in sorted(failed)))
    print(f"{len(jobs) - len(failed)} renders in {d}; {len(failed)} specs the renderer could not draw "
          f"(render_failures{suffix(tag)}.txt)", flush=True)


def score_files(tag=""):
    """scores<_tag>.jsonl, plus scores<_tag>.rev.jsonl from a second scorer that runs the list from the end."""
    return [p for p in [RDIR / f"scores{suffix(tag)}.jsonl", RDIR / f"scores{suffix(tag)}.rev.jsonl"] if p.exists()]


def score(tag="", reverse=False):
    """One row per (rid, variant): q_text, spec_img:<k> (code drawing), hyde_text:<k> (HyDE passage as text). Scores are
    ColQwen2.5 MaxSim over every page of the document, rounded to 4 decimals."""
    import torch
    from PIL import Image
    from retrieve import EMB, embed_images, embed_texts, load_model, maxsim

    out = RDIR / f"scores{suffix(tag)}{'.rev' if reverse else ''}.jsonl"
    ids = load_ids().set_index("rid")
    done = set().union(*[done_rids(p) for p in score_files(tag)])
    specs, hyde = {}, {}
    spath = RDIR / f"samples_spec{suffix(tag)}.jsonl"
    for line in (spath.open() if spath.exists() else []):
        r = json.loads(line)
        path = RENDER_DIR / f"spec{suffix(tag)}" / f"{r['rid']}_{r['k']}.png"
        if path.exists():
            specs.setdefault(r["rid"], []).append((r["k"], path))
    hpath = RDIR / f"samples_hyde{suffix(tag)}.jsonl"
    if hpath.exists():
        for line in hpath.open():
            r = json.loads(line)
            if r["parse_ok"] or r["k"] == 0:
                hyde.setdefault(r["rid"], []).append((r["k"], r["passage"]))
    wanted = set(done_rids(spath)) if spath.exists() else set(done_rids(hpath))  # a HyDE-only tag has no spec file
    todo = [rid for rid in ids.index if rid in wanted and rid not in done and (rid in hyde or not hpath.exists())]
    if reverse:
        todo = todo[::-1]
    if not todo:
        return
    print(f"{len(done)} done, {len(todo)} to do (hyde {'on' if hpath.exists() else 'off'})", flush=True)
    model, proc = load_model()
    t0 = time.time()
    with out.open("a") as f:
        for b in range(0, len(todo), 32):
            chunk = todo[b:b + 32]
            texts, text_keys, imgs, img_keys = [], [], [], []
            for rid in chunk:
                texts.append(ids.loc[rid, "question"]); text_keys.append((rid, "q_text"))
                for k, p in hyde.get(rid, []):
                    texts.append(p); text_keys.append((rid, f"hyde_text:{k}"))
                for k, path in specs.get(rid, []):
                    imgs.append(Image.open(path).convert("RGB")); img_keys.append((rid, f"spec_img:{k}"))
            embs = dict(zip(text_keys, embed_texts(model, proc, texts)))
            embs.update(zip(img_keys, embed_images(model, proc, imgs)))
            doc_emb = {}
            for (rid, v), q in embs.items():
                doc = ids.loc[rid, "doc_id"]
                if doc not in doc_emb:
                    doc_emb[doc] = torch.load(EMB / f"{doc_stem(doc)}.pt")
                f.write(json.dumps({"rid": rid, "variant": v,
                                    "scores": [round(s, 4) for s in maxsim(q, doc_emb[doc])]}) + "\n")
            f.flush()
            print(f"{len(done) + b + len(chunk)}/{len(done) + len(todo)} questions, {(time.time() - t0) / (b + len(chunk)):.2f} s/question",
                  flush=True)


def reward(tag, w=1.0, kind="spec"):
    """Model selection on dev (plan, Section 6): mean reward of the greedy specs, always drawn and with the own gate.
    --kind hyde: mean reward of the greedy HyDE passage (always fused as text, no gate)."""
    from analyze_B import rank_of, z
    ids = load_ids().set_index("rid")
    sc = {}
    for path in score_files(tag):
        for line in path.open():
            r = json.loads(line)
            sc[(r["rid"], r["variant"])] = np.array(r["scores"])
    if kind == "hyde":
        return reward_hyde(tag, w, ids, sc)
    specs = {json.loads(l)["rid"]: json.loads(l) for l in (RDIR / f"samples_spec{suffix(tag)}.jsonl").open()
             if json.loads(l)["k"] == 0}
    rows = []
    for rid, s in specs.items():
        if (rid, "q_text") not in sc:
            continue
        gold = [p - 1 for p in json.loads(ids.loc[rid, "ev_pages"])]
        zq = z(sc[(rid, "q_text")])
        # a spec the renderer could not draw counts as not drawn
        zs = z(sc[(rid, "spec_img:0")]) if (rid, "spec_img:0") in sc else np.zeros_like(zq)
        rr = lambda v: 1 / min(rank_of(v, g) for g in gold)
        rows.append({"rr_q": rr(zq), "rr_always": rr(zq + w * zs), "rr_gate": rr(zq + (w * zs if s["render"] else 0)),
                     "parse_ok": s["parse_ok"], "render": s["render"]})
    d = pd.DataFrame(rows)
    line = (f"{tag or 'untrained'}: {len(d)} questions, parse {d['parse_ok'].mean():.3f}, draw rate {d['render'].mean():.3f}, "
            f"MRR q {d['rr_q'].mean():.4f}, always {d['rr_always'].mean():.4f} (r {(d['rr_always'] - d['rr_q']).mean():+.4f}), "
            f"own gate {d['rr_gate'].mean():.4f} (r {(d['rr_gate'] - d['rr_q']).mean():+.4f})")
    with (RDIR / "dev_selection.txt").open("a") as f:
        f.write(line + "\n")
    print(line)


def reward_hyde(tag, w, ids, sc):
    from analyze_B import rank_of, z
    hy = {json.loads(l)["rid"]: json.loads(l) for l in (RDIR / f"samples_hyde{suffix(tag)}.jsonl").open()
          if json.loads(l)["k"] == 0}
    rows = []
    for rid, h in hy.items():
        if (rid, "q_text") not in sc or (rid, "hyde_text:0") not in sc:
            continue
        gold = [p - 1 for p in json.loads(ids.loc[rid, "ev_pages"])]
        zq, zh = z(sc[(rid, "q_text")]), z(sc[(rid, "hyde_text:0")])
        rr = lambda v: 1 / min(rank_of(v, g) for g in gold)
        rows.append({"rr_q": rr(zq), "rr_hyde": rr(zq + w * zh), "parse_ok": h["parse_ok"]})
    d = pd.DataFrame(rows)
    line = (f"hyde {tag or 'untrained'}: {len(d)} questions, parse {d['parse_ok'].mean():.3f}, MRR q {d['rr_q'].mean():.4f}, "
            f"q + passage {d['rr_hyde'].mean():.4f} (r {(d['rr_hyde'] - d['rr_q']).mean():+.4f})")
    with (RDIR / "dev_selection.txt").open("a") as f:
        f.write(line + "\n")
    print(line)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["inputs", "sample", "render", "score", "reward"])
    ap.add_argument("--dataset", choices=DATASETS, default=DATASET, help="read by common.py at import")
    ap.add_argument("--kind", choices=["spec", "hyde"], default="spec")
    ap.add_argument("--batch", type=int, default=64)
    ap.add_argument("--k", type=int, default=K, help="sampled outputs per question besides the greedy one")
    ap.add_argument("--split", choices=["train", "dev"], help="only this split (default: both)")
    ap.add_argument("--adapter", default="", help="LoRA checkpoint served by vLLM")
    ap.add_argument("--tag", default="", help="suffix of the output files (checkpoint selection runs)")
    ap.add_argument("--reverse", action="store_true", help="score: second scorer, from the end of the list")
    a = ap.parse_args()
    if a.cmd == "inputs":
        make_inputs()
    elif a.cmd == "sample":
        sample(a.kind, a.batch, a.k, a.split, a.adapter, a.tag)
    elif a.cmd == "render":
        render(a.tag)
    elif a.cmd == "score":
        score(a.tag, a.reverse)
    else:
        reward(a.tag, kind=a.kind)
