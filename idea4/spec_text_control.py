"""Final phase control: does a proposer's gain come through the drawing or through the words of its spec?

  CUDA_VISIBLE_DEVICES=0 python spec_text_control.py untrained distill_v3_ck100 select_v4_ck100 rsft_spec_v1_ck100

For each finished test evaluation (out/final/eval/<name>/, MMLongBench-Doc, 304 questions) the same greedy specs are
embedded as text with retrieve.spec_as_text (the midterm's "spec as text" query) and fused like the drawing:
z(question) + z(spec text). No new generation, no new drawing: the drawing scores are read from scores.jsonl.
Writes out/final/eval/<name>/scores_spec_text.jsonl and out/final/eval/spec_text_control.md.
"""
import json
import sys

import numpy as np
import pandas as pd

from analyze_B import rank_of, z
from common import DATASET, FINAL, IDEA4, doc_stem

assert DATASET == "mmlb"
ids = pd.read_csv(IDEA4 / "proposer" / "id_map.csv").set_index("pid")


def score_text(name):
    out = FINAL / "eval" / name / "scores_spec_text.jsonl"
    if out.exists():
        return
    import torch
    from retrieve import EMB, embed_texts, load_model, maxsim, spec_as_text
    specs = {json.loads(l)["pid"]: json.loads(l) for l in (FINAL / "eval" / name / "specs.jsonl").open()}
    model, proc = load_model()
    pids = [p for p in ids.index if p in specs]
    te = embed_texts(model, proc, [spec_as_text(specs[p]["spec"]) for p in pids])
    with out.open("w") as f:
        for pid, t in zip(pids, te):
            pages = torch.load(EMB / f"{doc_stem(ids.loc[pid, 'doc_id'])}.pt")
            f.write(json.dumps({"pid": pid, "spec_text": maxsim(t, pages)}) + "\n")
    del model
    torch.cuda.empty_cache()


def ranks(name):
    img = {json.loads(l)["pid"]: json.loads(l) for l in (FINAL / "eval" / name / "scores.jsonl").open()}
    txt = {json.loads(l)["pid"]: json.loads(l) for l in (FINAL / "eval" / name / "scores_spec_text.jsonl").open()}
    rows = []
    for pid, r in img.items():
        gold = int(ids.loc[pid, "gold_page"]) - 1
        zq = z(r["q_text"])
        rows.append({"pid": pid, "rr_q": 1 / rank_of(zq, gold), "rr_img": 1 / rank_of(zq + z(r["code_img"]), gold),
                     "rr_text": 1 / rank_of(zq + z(txt[pid]["spec_text"]), gold)})
    return pd.DataFrame(rows).set_index("pid")


def ci(x, rng):
    x = np.asarray(x)
    b = [x[rng.integers(0, len(x), len(x))].mean() for _ in range(10000)]
    return f"{x.mean():+.4f} [{np.percentile(b, 2.5):+.4f}, {np.percentile(b, 97.5):+.4f}]"


def main():
    names = sys.argv[1:]
    for n in names:
        score_text(n)
    rng = np.random.default_rng(0)
    lines = ["# Spec drawn vs spec as text (MMLongBench-Doc test, 304 questions, ColQwen2.5, MRR)", "",
             "Same greedy specs; drawing = matplotlib render (scores.jsonl), text = retrieve.spec_as_text. "
             "Both fused with the question as z(q) + z(query). Paired bootstrap, 10,000 resamples.", "",
             "| proposer | question alone | + spec as text | + spec drawn | drawn − text (95% CI) |",
             "|---|---|---|---|---|"]
    for n in names:
        d = ranks(n)
        lines.append(f"| {n} | {d.rr_q.mean():.4f} | {d.rr_text.mean():.4f} | {d.rr_img.mean():.4f} | "
                     f"{ci(d.rr_img - d.rr_text, rng)} |")
    m = pd.read_csv(IDEA4 / "out" / "midterm" / "ranks.csv")
    for src in ["claude", "qwen7b"]:
        g = {v: m[m.variant == v].set_index("pid").rr for v in [f"{src}:fuse_spec_text", f"{src}:fuse_code_img"]}
        x = (g[f"{src}:fuse_code_img"] - g[f"{src}:fuse_spec_text"]).dropna()
        lines.append(f"| midterm {src} (A100) | {m[m.variant == 'q_text'].rr.mean():.4f} | "
                     f"{g[f'{src}:fuse_spec_text'].mean():.4f} | {g[f'{src}:fuse_code_img'].mean():.4f} | "
                     f"{ci(x, rng)} |")
    text = "\n".join(lines) + "\n"
    (FINAL / "eval" / "spec_text_control.md").write_text(text)
    print(text)


if __name__ == "__main__":
    main()
