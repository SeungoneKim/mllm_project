"""A text channel for page retrieval: each page described by its structure, scored against the question and needs.

  python page_text.py            (GPU, a few minutes) writes out/page_text.jsonl and out/page_text_scores.pkl

Why: 45 of the 54 table gold pages that evidence_cont_tab0.25 drops at k = 5 never reach the VLM (out/v2_page_fix/
table_check.md), 37 of them in financial reports. The questions name a ratio ("interest coverage ratio") while the page
that holds its inputs is a statement whose image ColQwen2.5 ranks around 40th. The page's own titles say what it is
("CONSOLIDATED STATEMENTS OF OPERATIONS ... Net revenues ... Interest expense").

A page's description is built from the elements segment.py found on it, in reading order: every heading (Layout), the
first TABLE_WORDS words of each table (its caption and header rows), the first CAPTION_WORDS words of each chart and
figure (its caption), and, when the page has none of these, its first TEXT_WORDS words. Two scores per (query, page):
  dense   cosine of Qwen3-Embedding-4B embeddings, the query side with a page-retrieval instruction
  bm25    BM25 over the descriptions (evidence.bm25)
Queries are the question and its needs under every decomposition present (out/decomp.jsonl, decomp_d2.jsonl,
decomp_d3.jsonl), so that selection.py can fuse the channel with any of them: s(x, p) = minmax(ColQwen) + w * minmax(text), version key `page_text`.
"""
import pickle

import numpy as np

from common import OUT, load_elements, load_qa, page_counts, read_jsonl, test_questions
from evidence import bm25, tokens

MODEL = "Qwen/Qwen3-Embedding-4B"
INSTRUCT = ("Instruct: Given a question about a long document, retrieve the page of the document whose content is "
            "needed to answer it\nQuery: ")
TABLE_WORDS, CAPTION_WORDS, TEXT_WORDS, MAX_WORDS = 40, 25, 40, 200


def first(text, n):
    return " ".join(str(text).split()[:n])


def descriptions(doc_id, n_pages):
    by_page = {p: [] for p in range(1, n_pages + 1)}
    for e in load_elements(doc_id):
        by_page.setdefault(e["page"], []).append(e)
    out = []
    for p in range(1, n_pages + 1):
        parts = []
        for e in by_page[p]:
            if e["form"] == "Layout":
                parts.append(first(e.get("text", ""), 20))
            elif e["form"] == "Table":
                parts.append("Table: " + first(e.get("text", ""), TABLE_WORDS))
            elif e["form"] in ("Chart", "Figure") and e.get("text"):
                parts.append(f"{e['form']}: " + first(e["text"], CAPTION_WORDS))
        if not parts:
            parts = [first(" ".join(str(e.get("text", "")) for e in by_page[p]), TEXT_WORDS)]
        out.append(first(" | ".join(x for x in parts if x), MAX_WORDS))
    return out


def main():
    import torch
    from transformers import AutoModel, AutoTokenizer
    from units import embed
    qs = test_questions(load_qa())
    decomps = {d: {r["qid"]: r["needs"] for r in read_jsonl(OUT / f)}
               for d, f in (("d1", "decomp.jsonl"), ("d2", "decomp_d2.jsonl"), ("d3", "decomp_d3.jsonl"))
               if (OUT / f).exists()}
    counts = page_counts(qs.doc_id.unique())
    desc = {d: descriptions(d, counts[d]) for d in qs.doc_id.unique()}
    with (OUT / "page_text.jsonl").open("w") as f:
        import json
        for d, pages in desc.items():
            for p, t in enumerate(pages, 1):
                f.write(json.dumps({"doc_id": d, "page": p, "text": t}) + "\n")
    tok = AutoTokenizer.from_pretrained(MODEL, padding_side="left")
    model = AutoModel.from_pretrained(MODEL, dtype=torch.bfloat16, device_map="cuda").eval()
    page_emb = {d: embed(tok, model, pages) for d, pages in desc.items()}
    page_tok = {d: [tokens(t) for t in pages] for d, pages in desc.items()}
    print(f"{sum(map(len, desc.values()))} page descriptions embedded", flush=True)
    out = {ch: {"q": {}, **{f"need_{v}": {} for v in decomps}} for ch in ("dense", "bm25")}
    for r in qs.itertuples():
        texts = {"q": [r.question.strip()], **{f"need_{v}": list(dec[r.qid]) for v, dec in decomps.items()}}
        for key, xs in texts.items():
            e = embed(tok, model, [INSTRUCT + x for x in xs])
            dense = e @ page_emb[r.doc_id].T
            sparse = np.stack([bm25(x, page_tok[r.doc_id]) for x in xs])
            out["dense"][key][r.qid] = dense[0] if key == "q" else dense
            out["bm25"][key][r.qid] = sparse[0] if key == "q" else sparse
    with open(OUT / "page_text_scores.pkl", "wb") as f:
        pickle.dump(out, f)
    print(f"scores for {len(qs)} questions -> {OUT / 'page_text_scores.pkl'}", flush=True)


if __name__ == "__main__":
    main()
