"""Midterm: ColQwen2.5 scores for every query variant of every proposer, on the full pool.

  CUDA_VISIBLE_DEVICES=0 python retrieve_midterm.py            # writes out/midterm/scores.jsonl (overwrites)

Page embeddings come from cache/colqwen (retrieve.py pages --docs pool). Variants:
  q_text, qimg, oracle                             shared (question as text, question as image, gold crop on Part A items)
  <src>:spec_text|code_img|gen_img|generic_img|alt_img   per proposer source (alt = the other candidate type, same words) (claude = assignment 2 specs, qwen7b = open model)
  <src>:pert_values|pert_palette|pert_subtype|pert_words   perturbed code drawings (chart and table specs)
  <src>:hyde_text|hyde_img                         HyDE passage of the same proposer, as text and as a rendered text block
A variant is skipped for a question when its render does not exist (e.g. gen_img of the claude source beyond Q144).
"""
import json

import pandas as pd
import torch
from PIL import Image

from common import IDEA4, OUT, doc_stem
from retrieve import EMB, PDIR, RENDERS, embed_images, embed_texts, load_model, maxsim, oracle_crops, spec_as_text

OUTM = OUT / "midterm"
SOURCES = {
    "claude": {"specs": PDIR / "specs.jsonl", "code": RENDERS / "code", "gen": RENDERS / "gen",
               "generic": RENDERS / "claude_generic", "alt": RENDERS / "claude_alt", "pert": RENDERS / "claude_pert_{kind}",
               "gen_generic": RENDERS / "claude_gen_generic", "gen_alt": RENDERS / "claude_gen_alt",
               "gen_pert_words": RENDERS / "claude_gen_pert_words"},
    "qwen7b": {"specs": PDIR / "specs_qwen7b.jsonl", "code": RENDERS / "qwen7b_code", "gen": RENDERS / "qwen7b_gen",
               "generic": RENDERS / "qwen7b_generic", "alt": RENDERS / "qwen7b_alt", "pert": RENDERS / "qwen7b_pert_{kind}",
               "gen_generic": RENDERS / "qwen7b_gen_generic", "gen_alt": RENDERS / "qwen7b_gen_alt",
               "gen_pert_words": RENDERS / "qwen7b_gen_pert_words"},
}
PERT = ["values", "palette", "subtype", "words"]


def image_variant(d, pids):
    files = {p: d / f"{p}.png" for p in pids}
    return {p: Image.open(f).convert("RGB") for p, f in files.items() if f.exists()}


def main():
    model, proc = load_model()
    ids = pd.read_csv(PDIR / "id_map.csv")
    pids = ids["pid"].tolist()
    variants = {"q_text": ("text", dict(zip(pids, ids["question"]))),
                "qimg": ("image", image_variant(RENDERS / "question", pids))}
    pid_of = dict(zip(ids["item_id"], ids["pid"]))
    variants["oracle"] = ("image", {pid_of[i]: c for i, c in oracle_crops(ids).items()})
    for src, cfg in SOURCES.items():
        if not cfg["specs"].exists():
            print(src, "no specs, skipped")
            continue
        specs = {json.loads(l)["pid"]: json.loads(l) for l in cfg["specs"].open()}
        variants[f"{src}:spec_text"] = ("text", {p: spec_as_text(s["spec"]) for p, s in specs.items()})
        for name, key in [("code_img", "code"), ("gen_img", "gen"), ("generic_img", "generic"), ("alt_img", "alt"),
                          ("gen_generic_img", "gen_generic"), ("gen_alt_img", "gen_alt"), ("gen_pert_words", "gen_pert_words")]:
            variants[f"{src}:{name}"] = ("image", image_variant(cfg[key], list(specs)))
        for kind in PERT:
            variants[f"{src}:pert_{kind}"] = ("image", image_variant(cfg["pert"].parent / cfg["pert"].name.format(kind=kind), list(specs)))
        hyde = PDIR / f"hyde_{src}.jsonl"  # HyDE passages written blind by the same proposer (hyde.py)
        if hyde.exists():
            passages = {json.loads(l)["pid"]: json.loads(l)["passage"] for l in hyde.open()}
            variants[f"{src}:hyde_text"] = ("text", passages)
            variants[f"{src}:hyde_img"] = ("image", image_variant(RENDERS / f"{src}_hyde", list(passages)))

    row = ids.set_index("pid")
    doc_emb = {}
    OUTM.mkdir(parents=True, exist_ok=True)
    with (OUTM / "scores.jsonl").open("w") as f:
        for name, (kind, data) in variants.items():
            keys = list(data)
            if not keys:
                print(name, "no queries, skipped", flush=True)
                continue
            embs = embed_texts(model, proc, [data[k] for k in keys]) if kind == "text" else \
                embed_images(model, proc, [data[k] for k in keys])
            for pid, q in zip(keys, embs):
                doc = row.loc[pid, "doc_id"]
                if doc not in doc_emb:
                    doc_emb[doc] = torch.load(EMB / f"{doc_stem(doc)}.pt")
                f.write(json.dumps({"pid": pid, "variant": name, "scores": maxsim(q, doc_emb[doc])}) + "\n")
            print(name, len(keys), flush=True)


if __name__ == "__main__":
    main()
