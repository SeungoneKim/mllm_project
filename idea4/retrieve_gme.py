"""Second retriever: GME (Alibaba-NLP/gme-Qwen2-VL-2B-Instruct), trained with text, image and fused image+text queries.

  CUDA_VISIBLE_DEVICES=1 python retrieve_gme.py pages     # one vector per page -> cache/gme/<doc>.pt
  CUDA_VISIBLE_DEVICES=1 python retrieve_gme.py queries   # same variants as retrieve_midterm.py -> out/midterm_gme/scores.jsonl
  CUDA_VISIBLE_DEVICES=1 python retrieve_gme.py smoke     # loads the model, embeds 2 documents, checks q_text retrieval

Single-vector embeddings (cosine), so fusion in the analysis is the same z-score sum as for ColQwen. GME also accepts a
fused query (text + image in one forward pass); those are scored as <src>:gmefuse_<render>. Scores are written to a
separate folder so that analyze_midterm.py (MIDTERM_DIR=midterm_gme) never mixes the two retrievers.
"""
import json
import sys
from pathlib import Path

import pandas as pd
import torch
from PIL import Image

from common import IDEA4, OUT, doc_stem, page_image_path
from retrieve import PDIR, RENDERS, oracle_crops, spec_as_text
from retrieve_midterm import PERT, SOURCES, image_variant

MODEL = "Alibaba-NLP/gme-Qwen2-VL-2B-Instruct"
EMB = IDEA4 / "cache" / "gme"
OUTG = OUT / "midterm_gme"
INSTRUCTION = "Find a document that matches the given query."
DEFAULT_SYSTEM = "You are a helpful assistant."
MAX_PIXELS = 768 * 28 * 28
BATCH = 8


class Gme:
    """Minimal GME: Qwen2-VL, last-token hidden state, L2-normalised. Mirrors the model card's gme_inference.py."""

    def __init__(self):
        from transformers import AutoProcessor, Qwen2VLForConditionalGeneration
        self.model = Qwen2VLForConditionalGeneration.from_pretrained(MODEL, dtype=torch.bfloat16, device_map="cuda",
                                                                    attn_implementation="sdpa").eval()
        self.proc = AutoProcessor.from_pretrained(MODEL, min_pixels=28 * 28, max_pixels=MAX_PIXELS)
        self.proc.tokenizer.padding_side = "left"

    def _embed(self, texts, images, instruction):
        """Exactly the reference format: instruction in the system turn, optional image then text in the user turn,
        an <|endoftext|> token after the assistant tag, embedding = hidden state at that last token."""
        msgs, ims = [], []
        for t, im in zip(texts, images):
            s = ""
            if im is not None:
                s += "<|vision_start|><|image_pad|><|vision_end|>"
                ims.append(im)
            s += t or ""
            msgs.append(f"<|im_start|>system\n{instruction}<|im_end|>\n<|im_start|>user\n{s}<|im_end|>\n"
                        f"<|im_start|>assistant\n<|endoftext|>")
        inputs = self.proc(text=msgs, images=ims or None, padding=True, return_tensors="pt").to(self.model.device)
        with torch.inference_mode():
            out = self.model(**inputs, output_hidden_states=True)
        h = out.hidden_states[-1][:, -1]  # left padding: the last position is the <|endoftext|> token of every row
        return torch.nn.functional.normalize(h.float(), dim=-1).cpu()

    def texts(self, texts, instruction=INSTRUCTION):
        out = []
        for k in range(0, len(texts), BATCH):
            chunk = texts[k:k + BATCH]
            out.append(self._embed(chunk, [None] * len(chunk), instruction))
        return torch.cat(out)

    def images(self, images, texts=None, instruction=None):
        """Documents (texts=None): default system prompt, no instruction. Queries: the retrieval instruction, with the
        question text for fused queries or an empty text for image-only queries."""
        out = []
        for k in range(0, len(images), BATCH):
            ims = images[k:k + BATCH]
            if texts is None:
                out.append(self._embed([""] * len(ims), ims, DEFAULT_SYSTEM))
            else:
                out.append(self._embed(texts[k:k + BATCH], ims, instruction or INSTRUCTION))
        return torch.cat(out)


def pages(gme=None, docs=None):
    gme = gme or Gme()
    EMB.mkdir(parents=True, exist_ok=True)
    docs = docs or (OUT / "pool_docs.txt").read_text().split()
    for d in docs:
        path = EMB / f"{doc_stem(d)}.pt"
        if path.exists():
            continue
        files = sorted(page_image_path(d, 1).parent.glob("*.jpg"))
        e = gme.images([Image.open(f).convert("RGB") for f in files])
        torch.save(e, path)  # [n_pages, dim]
        print(d, e.shape[0], flush=True)


def queries(gme=None):
    gme = gme or Gme()
    ids = pd.read_csv(PDIR / "id_map.csv")
    pids = ids["pid"].tolist()
    question = dict(zip(pids, ids["question"]))
    variants = {"q_text": ("text", question), "qimg": ("image", image_variant(RENDERS / "question", pids))}
    pid_of = dict(zip(ids["item_id"], ids["pid"]))
    variants["oracle"] = ("image", {pid_of[i]: c for i, c in oracle_crops(ids).items()})
    for src, cfg in SOURCES.items():
        if not cfg["specs"].exists():
            continue
        specs = {json.loads(l)["pid"]: json.loads(l) for l in cfg["specs"].open()}
        variants[f"{src}:spec_text"] = ("text", {p: spec_as_text(s["spec"]) for p, s in specs.items()})
        for name, key in [("code_img", "code"), ("gen_img", "gen"), ("generic_img", "generic"), ("alt_img", "alt")]:
            variants[f"{src}:{name}"] = ("image", image_variant(cfg[key], list(specs)))
        for kind in PERT:
            variants[f"{src}:pert_{kind}"] = ("image", image_variant(cfg["pert"].parent / cfg["pert"].name.format(kind=kind), list(specs)))
        hyde = PDIR / f"hyde_{src}.jsonl"
        if hyde.exists():
            passages = {json.loads(l)["pid"]: json.loads(l)["passage"] for l in hyde.open()}
            variants[f"{src}:hyde_text"] = ("text", passages)
            variants[f"{src}:hyde_img"] = ("image", image_variant(RENDERS / f"{src}_hyde", list(passages)))
        # GME-native fused queries: question text and render image in one forward pass ...
        for name in ["code_img", "gen_img", "generic_img", "hyde_img"]:
            imgs = variants.get(f"{src}:{name}", (None, {}))[1]
            if imgs:
                variants[f"{src}:gmefuse_{name}"] = ("fused", imgs)
        # ... and the text counterpart: question and hypothetical text in one text query, so HyDE gets the same mode
        for name in ["spec_text", "hyde_text"]:
            txt = variants.get(f"{src}:{name}", (None, {}))[1]
            if txt:
                variants[f"{src}:gmefuse_{name}"] = ("text", {p: f"{question[p]}\n{t}" for p, t in txt.items()})

    # Real-crop oracle under GME: the same crops, OCR texts and painted-out crops as crops.py, plus a native fused query.
    try:
        from crops import build as crop_build
        _, crop_variants = crop_build()
        variants.update(crop_variants)
        variants["crop:gmefuse_img"] = ("fused", crop_variants["crop:img"][1])
    except Exception as e:  # the oracle is optional; never block the main run on it
        print("crop oracle skipped:", repr(e)[:200], flush=True)

    row = ids.set_index("pid")
    doc_emb = {}
    OUTG.mkdir(parents=True, exist_ok=True)
    with (OUTG / "scores.jsonl").open("w") as f:
        for name, (kind, data) in variants.items():
            keys = list(data)
            if not keys:
                print(name, "no queries, skipped", flush=True)
                continue
            if kind == "text":
                embs = gme.texts([data[k] for k in keys])
            elif kind == "image":
                embs = gme.images([data[k] for k in keys], texts=[""] * len(keys))  # image query with the instruction
            else:
                embs = gme.images([data[k] for k in keys], texts=[question[k] for k in keys])
            for pid, q in zip(keys, embs):
                doc = row.loc[pid, "doc_id"]
                if doc not in doc_emb:
                    doc_emb[doc] = torch.load(EMB / f"{doc_stem(doc)}.pt")
                scores = (doc_emb[doc] @ q).tolist()
                f.write(json.dumps({"pid": pid, "variant": name, "scores": scores}) + "\n")
            print(name, len(keys), flush=True)


def smoke():
    gme = Gme()
    ids = pd.read_csv(PDIR / "id_map.csv")
    docs = ids["doc_id"].value_counts().index[:2].tolist()
    pages(gme, docs)
    rr = []
    for _, r in ids[ids["doc_id"].isin(docs)].iterrows():
        e = torch.load(EMB / f"{doc_stem(r['doc_id'])}.pt")
        q = gme.texts([r["question"]])[0]
        s = e @ q
        rank = int(1 + (s > s[int(r["gold_page"]) - 1]).sum())
        rr.append(1 / rank)
    print(f"smoke: {len(rr)} questions in 2 docs, q_text MRR {sum(rr) / len(rr):.3f} (ColQwen is about 0.8 on the pool)")
    print(f"peak memory {torch.cuda.max_memory_allocated() / 1e9:.1f} GB")


if __name__ == "__main__":
    {"pages": pages, "queries": queries, "smoke": smoke}[sys.argv[1]]()
