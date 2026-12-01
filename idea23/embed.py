"""Step 2 (GPU): ColQwen2.5 page embeddings, and page scores for every question and every decomposed need.

  python embed.py pages [shard nshards]     # embeds every page of the test documents -> cache/colqwen/<doc>.pt (resumable)
  python embed.py score     # questions + needs of out/decomp.jsonl vs all pages of their document -> out/scores.pkl
  python embed.py elements [shard nshards]   # v2: embeds every element of segment.py -> cache/colqwen_elements/
  python embed.py score_elements             # v2: questions + needs vs all elements -> out/element_scores.pkl
  python embed.py tables_head                # tables: table crops with their headings -> cache/colqwen_tables_head/
  python embed.py score_elements d3 1        # the needs of out/decomp_d3.jsonl, tables by their widened crops
                                             #   -> out/element_scores_d3_tabhead.pkl

out/scores.pkl holds
  q       {qid: float32[N]}       ColQwen2.5 MaxSim score of the question against each of the N pages
  need    {qid: float32[m, N]}    the same for each of the m decomposed needs
  pooled  {doc_id: float32[N, D]} mean-pooled, L2-normalised page embeddings (page-page similarity for MMR)
Pages are rendered as in idea4/idea5 (144 dpi) and resized by the processor to at most 768 visual tokens (as idea4).
An element is embedded from its crop of the same rendering (common.crop), with the same processor.
out/element_scores.pkl holds q {qid: float32[E]} and need {qid: float32[m, E]}, E elements of the document in the
order of cache/elements/<doc>.json.
"""
import sys

import numpy as np
import pandas as pd
import pymupdf
import torch

from common import (BAD_DOCS, CACHE, DOC_DIR, OUT, crop, doc_stem, load_elements, load_qa, read_jsonl, render,
                    test_questions, zoom)

MODEL = "vidore/colqwen2.5-v0.2"
MAX_VISUAL_TOKENS = 768
BATCH = 8
EMB = CACHE / "colqwen"
ELEM_EMB = CACHE / "colqwen_elements"
TAB_HEAD_EMB = CACHE / "colqwen_tables_head"  # tables_head(): table crops widened to take in their headings
ELEM_BATCH = 16


def load_model():
    from colpali_engine.models import ColQwen2_5, ColQwen2_5_Processor
    model = ColQwen2_5.from_pretrained(MODEL, dtype=torch.bfloat16, device_map="cuda",
                                       attn_implementation="sdpa").eval()
    proc = ColQwen2_5_Processor.from_pretrained(MODEL, max_num_visual_tokens=MAX_VISUAL_TOKENS)
    return model, proc


def run(model, batch):
    with torch.inference_mode():
        e = model(**batch)
    mask = batch["attention_mask"].bool()
    return [e[i][mask[i]].to(torch.float16).cpu() for i in range(e.shape[0])]


def embed_doc(model, proc, doc_id):
    out = []
    with pymupdf.open(DOC_DIR / doc_id) as doc:
        for k in range(0, doc.page_count, BATCH):
            imgs = [render(doc[i]) for i in range(k, min(k + BATCH, doc.page_count))]
            out += run(model, proc.process_images(imgs).to(model.device))
    return out


def embed_texts(model, proc, texts):
    out = []
    for k in range(0, len(texts), BATCH):
        out += run(model, proc.process_queries(texts[k:k + BATCH]).to(model.device))
    return out


def pages(shard=0, nshards=1):
    docs = sorted(set(test_questions(load_qa()).doc_id) - BAD_DOCS)[shard::nshards]
    EMB.mkdir(parents=True, exist_ok=True)
    model, proc = load_model()
    for n, d in enumerate(docs, 1):
        f = EMB / f"{doc_stem(d)}.pt"
        if f.exists():
            continue
        emb = embed_doc(model, proc, d)
        torch.save(emb, f)
        print(f"[{n}/{len(docs)}] {d}: {len(emb)} pages, {sum(len(e) for e in emb) / len(emb):.0f} vectors/page",
              flush=True)


def score(variant=None):
    """variant (e.g. "d2"): score only the needs of out/decomp_<variant>.jsonl into out/scores_<variant>.pkl, with the
    question scores and pooled page vectors copied from out/scores.pkl, so that only the needs differ."""
    qs = test_questions(load_qa())
    src = OUT / (f"decomp_{variant}.jsonl" if variant else "decomp.jsonl")
    decomp = {r["qid"]: r["needs"] for r in read_jsonl(src)}
    missing = set(qs.qid) - set(decomp)
    if missing:
        print(f"warning: {len(missing)} questions have no decomposition yet; their needs are left out", flush=True)
    model, proc = load_model()
    res = {"q": {}, "need": {}, "pooled": {}}
    for n, (d, g) in enumerate(qs.groupby("doc_id"), 1):
        emb = torch.load(EMB / f"{doc_stem(d)}.pt")
        pooled = torch.stack([torch.nn.functional.normalize(e.float().mean(0), dim=0) for e in emb])
        res["pooled"][d] = pooled.numpy()
        texts, keys = [], []
        for r in g.itertuples():
            texts.append(r.question); keys.append((r.qid, None))
            for j, need in enumerate(decomp.get(r.qid, [])):
                texts.append(need); keys.append((r.qid, j))
        s = proc.score_multi_vector(embed_texts(model, proc, texts), emb, device=model.device).float().numpy()
        for (qid, j), row in zip(keys, s):
            if j is None:
                res["q"][qid] = row
        for r in g.itertuples():
            rows = [row for (qid, j), row in zip(keys, s) if qid == r.qid and j is not None]
            if rows:
                res["need"][r.qid] = np.stack(rows)
        print(f"[{n}/{qs.doc_id.nunique()}] {d}: {len(g)} questions, {len(texts)} queries", flush=True)
    dst = OUT / (f"scores_{variant}.pkl" if variant else "scores.pkl")
    if variant:  # the question side as in the midterm run; the fresh one is kept to check the rebuild
        old = pd.read_pickle(OUT / "scores.pkl")
        drift = [float(np.abs(res["q"][q] - old["q"][q]).max()) for q in res["q"] if q in old["q"]]
        print(f"question scores against out/scores.pkl: max abs difference {max(drift):.4f}", flush=True)
        res["q_rebuilt"], res["q"], res["pooled"] = res["q"], old["q"], old["pooled"]
    pd.to_pickle(res, dst)
    print("wrote", dst, flush=True)


def element_crops(doc_id):
    """Crops of every element of a document, in element order."""
    els = load_elements(doc_id)
    out = []
    with pymupdf.open(DOC_DIR / doc_id) as doc:
        for p in sorted({e["page"] for e in els}):
            page = doc[p - 1]
            img, z = render(page), zoom(page)
            out += [crop(img, e["bbox"], z) for e in els if e["page"] == p]
    return out


def elements(shard=0, nshards=1, reverse=0):
    docs = sorted(set(test_questions(load_qa()).doc_id) - BAD_DOCS)[shard::nshards]
    ELEM_EMB.mkdir(parents=True, exist_ok=True)
    todo = [d for d in docs if not (ELEM_EMB / f"{doc_stem(d)}.pt").exists()]
    if reverse:  # a second worker on the same shard starts from the other end
        todo = todo[::-1]
    print(f"shard {shard}/{nshards}: {len(todo)} of {len(docs)} documents to embed", flush=True)
    if not todo:
        return
    model, proc = load_model()
    for n, d in enumerate(todo, 1):
        if (ELEM_EMB / f"{doc_stem(d)}.pt").exists():  # done by the other worker meanwhile
            continue
        crops, emb = element_crops(d), []
        for k in range(0, len(crops), ELEM_BATCH):
            emb += run(model, proc.process_images(crops[k:k + ELEM_BATCH]).to(model.device))
        torch.save(emb, ELEM_EMB / f"{doc_stem(d)}.pt")
        print(f"[{n}/{len(todo)}] {d}: {len(emb)} elements, {sum(len(e) for e in emb) / len(emb):.0f} vectors each",
              flush=True)


def tables_head():
    """Every table crop widened to take in its heading (table_text.tables), embedded: {element index: embedding} per
    document, for the tables that have a heading above their box (the others keep their crop)."""
    from table_text import tables
    docs = sorted(set(test_questions(load_qa()).doc_id) - BAD_DOCS)
    TAB_HEAD_EMB.mkdir(parents=True, exist_ok=True)
    todo = [d for d in docs if not (TAB_HEAD_EMB / f"{doc_stem(d)}.pt").exists()]
    print(f"{len(todo)} of {len(docs)} documents to embed", flush=True)
    if not todo:
        return
    model, proc = load_model()
    for n, d in enumerate(todo, 1):
        ts = [t for t in tables(d) if t["head_box"]]
        els, crops = load_elements(d), []
        with pymupdf.open(DOC_DIR / d) as doc:
            for t in ts:
                page = doc[t["page"] - 1]
                b, h = els[t["element"]]["bbox"], t["head_box"]
                box = [min(b[0], h[0]), min(b[1], h[1]), max(b[2], h[2]), max(b[3], h[3])]
                crops.append(crop(render(page), box, zoom(page)))
        emb = []
        for k in range(0, len(crops), ELEM_BATCH):
            emb += run(model, proc.process_images(crops[k:k + ELEM_BATCH]).to(model.device))
        torch.save({t["element"]: e for t, e in zip(ts, emb)}, TAB_HEAD_EMB / f"{doc_stem(d)}.pt")
        print(f"[{n}/{len(todo)}] {d}: {len(ts)} tables with a heading", flush=True)


def score_elements(variant="d1", tabhead=0):
    """Element scores of the question and the needs of out/decomp_<variant>.jsonl (d1: out/decomp.jsonl) ->
    out/element_scores[_<variant>][_tabhead].pkl; with tabhead, each table with a heading is scored by its widened
    crop (tables_head)."""
    qs = test_questions(load_qa())
    src = OUT / ("decomp.jsonl" if variant == "d1" else f"decomp_{variant}.jsonl")
    decomp = {r["qid"]: r["needs"] for r in read_jsonl(src)}
    model, proc = load_model()
    res = {"q": {}, "need": {}}
    for n, (d, g) in enumerate(qs.groupby("doc_id"), 1):
        emb = torch.load(ELEM_EMB / f"{doc_stem(d)}.pt")
        if tabhead:
            for i, e in torch.load(TAB_HEAD_EMB / f"{doc_stem(d)}.pt").items():
                emb[i] = e
        texts, keys = [], []
        for r in g.itertuples():
            texts.append(r.question); keys.append((r.qid, None))
            for j, need in enumerate(decomp.get(r.qid, [])):
                texts.append(need); keys.append((r.qid, j))
        s = proc.score_multi_vector(embed_texts(model, proc, texts), emb, device=model.device).float().numpy()
        for r in g.itertuples():
            res["q"][r.qid] = s[keys.index((r.qid, None))]
            rows = [row for (qid, j), row in zip(keys, s) if qid == r.qid and j is not None]
            if rows:
                res["need"][r.qid] = np.stack(rows)
        print(f"[{n}/{qs.doc_id.nunique()}] {d}: {len(g)} questions, {len(emb)} elements", flush=True)
    dst = OUT / ("element_scores" + ("" if variant == "d1" else f"_{variant}") + ("_tabhead" if tabhead else "") + ".pkl")
    pd.to_pickle(res, dst)
    print("wrote", dst, flush=True)


if __name__ == "__main__":
    args = [int(a) if a.isdigit() else a for a in sys.argv[2:]]
    {"pages": pages, "score": score, "elements": elements, "score_elements": score_elements,
     "tables_head": tables_head}[sys.argv[1]](*args)
