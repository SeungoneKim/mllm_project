"""Final phase: score the Qwen-Image drawings of the distilled test specs (run_gen_distill.sh) and compare with matplotlib.

  CUDA_VISIBLE_DEVICES=0 python score_gen_distill.py            # embeds every seed found, then writes the tables

Rows (fixed before looking at results; all fused with the question as z(q) + z(drawing), w = 1):
  - matplotlib: the distilled drawing (out/final/eval/distill_v3_ck100/scores.jsonl)
  - Qwen-Image, 1 candidate (seed 777, the midterm seed)
  - Qwen-Image, 4 candidates, per-page max of the candidates' z-scores (midterm 8.3: the retriever keeps the best one)
  - hybrid over all 304: Qwen-Image (4 candidates) when the distilled spec's own type is chart/figure/table,
    matplotlib for text/layout. The routing uses only the proposer's type, never the gold label.
Writes out/final/eval/gen_distill_v3/{scores_seed<k>.jsonl, summary.md} and project-delivery/results/T8_*.md.
"""
import json

import numpy as np
import pandas as pd

from analyze_B import rank_of, z
from common import DATASET, FINAL, IDEA4, doc_stem

assert DATASET == "mmlb"
GEN = __import__("pathlib").Path("/media/general_storage6/drestorage/mmml_idea4/gen_distill_v3")
OUT = FINAL / "eval" / "gen_distill_v3"
SEEDS = [777, 778, 779, 780]
ids = pd.read_csv(IDEA4 / "proposer" / "id_map.csv").set_index("pid")
RNG = np.random.default_rng(0)


def embed_seed(seed):
    out = OUT / f"scores_seed{seed}.jsonl"
    pngs = sorted((GEN / f"seed{seed}").glob("*.png"))
    done = {json.loads(l)["pid"] for l in out.open()} if out.exists() else set()
    todo = [p for p in pngs if p.stem not in done]
    if not todo:
        return
    import torch
    from PIL import Image
    from retrieve import EMB, embed_images, load_model, maxsim
    model, proc = load_model()
    ie = embed_images(model, proc, [Image.open(p).convert("RGB") for p in todo])
    with out.open("a") as f:
        for p, e in zip(todo, ie):
            pages = torch.load(EMB / f"{doc_stem(ids.loc[p.stem, 'doc_id'])}.pt")
            f.write(json.dumps({"pid": p.stem, "gen_img": maxsim(e, pages)}) + "\n")
    del model
    torch.cuda.empty_cache()


def ci(d):
    d = np.asarray(d)
    b = [d[RNG.integers(0, len(d), len(d))].mean() for _ in range(10000)]
    return f"{d.mean():+.4f} [{np.percentile(b, 2.5):+.4f}, {np.percentile(b, 97.5):+.4f}]"


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for s in SEEDS:
        embed_seed(s)
    base = {json.loads(l)["pid"]: json.loads(l) for l in (FINAL / "eval" / "distill_v3_ck100" / "scores.jsonl").open()}
    specs = {json.loads(l)["pid"]: json.loads(l) for l in (FINAL / "eval" / "distill_v3_ck100" / "specs.jsonl").open()}
    gen = {s: {json.loads(l)["pid"]: np.array(json.loads(l)["gen_img"]) for l in (OUT / f"scores_seed{s}.jsonl").open()}
           for s in SEEDS if (OUT / f"scores_seed{s}.jsonl").exists()}
    vis = [p for p in base if specs[p]["type"] in ("chart", "figure", "table")]
    complete = [p for p in vis if all(p in gen[s] for s in gen)]
    rows = []
    for pid, r in base.items():
        gold = int(ids.loc[pid, "gold_page"]) - 1
        zq, zm = z(np.array(r["q_text"])), z(np.array(r["code_img"]))
        row = {"pid": pid, "gold_type": ids.loc[pid, "gold_type"], "spec_type": specs[pid]["type"],
               "rr_q": 1 / rank_of(zq, gold), "rr_matplotlib": 1 / rank_of(zq + zm, gold)}
        if pid in complete:
            zs = [z(gen[s][pid]) for s in sorted(gen)]
            row["rr_gen1"] = 1 / rank_of(zq + zs[0], gold)
            row["rr_genK"] = 1 / rank_of(zq + np.max(zs, axis=0), gold)
        row["rr_hybrid"] = row.get("rr_genK", row["rr_matplotlib"])
        rows.append(row)
    d = pd.DataFrame(rows).set_index("pid")
    d.to_csv(OUT / "ranks.csv")
    v = d.loc[complete]
    lines = [f"# Qwen-Image drawings of the distilled specs (MMLongBench-Doc test, ColQwen2.5, MRR)", "",
             f"Seeds scored: {sorted(gen)}. Visual specs (own type chart/figure/table): {len(vis)}; with every seed: "
             f"{len(complete)}. Paired bootstrap 95% CI, 10,000 resamples.", "",
             f"## On the {len(v)} visual specs", "", "| row | MRR |", "|---|---|",
             f"| question alone | {v.rr_q.mean():.4f} |", f"| + matplotlib drawing | {v.rr_matplotlib.mean():.4f} |",
             f"| + Qwen-Image, 1 candidate | {v.rr_gen1.mean():.4f} |",
             f"| + Qwen-Image, {len(gen)} candidates (per-page max) | {v.rr_genK.mean():.4f} |", "",
             f"Qwen-Image 1 − matplotlib: {ci(v.rr_gen1 - v.rr_matplotlib)}  ",
             f"Qwen-Image {len(gen)} − matplotlib: {ci(v.rr_genK - v.rr_matplotlib)}  ",
             f"Qwen-Image {len(gen)} − 1: {ci(v.rr_genK - v.rr_gen1)}", "",
             f"## All 304 questions", "", "| row | MRR |", "|---|---|",
             f"| question alone | {d.rr_q.mean():.4f} |", f"| + distilled, matplotlib everywhere | {d.rr_matplotlib.mean():.4f} |",
             f"| + distilled, hybrid (Qwen-Image for visual specs) | {d.rr_hybrid.mean():.4f} |", "",
             f"hybrid − matplotlib: {ci(d.rr_hybrid - d.rr_matplotlib)}  ", f"hybrid − question alone: {ci(d.rr_hybrid - d.rr_q)}", "",
             "## By gold type, visual specs only", "",
             v.groupby("gold_type")[["rr_q", "rr_matplotlib", "rr_gen1", "rr_genK"]].mean().assign(
                 n=v.groupby("gold_type").size()).round(4).to_markdown()]
    text = "\n".join(lines) + "\n"
    (OUT / "summary.md").write_text(text)
    (IDEA4.parents[1] / "project-delivery" / "results" / "T8_test_qwen_image_distilled.md").write_text(text)
    print(text)


if __name__ == "__main__":
    main()
