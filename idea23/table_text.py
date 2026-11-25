"""Tables at retrieval: each table element with its heading, header and rows (TODO: tables, retrieval side).

  python table_text.py               (GPU, about 10 minutes) writes out/table_text.jsonl and out/table_text_scores.pkl
  python embed.py tables_head        (GPU) ColQwen2.5 crops of the tables with their headings (table_crops below)

Why: 45 of the 54 table gold pages that evidence_cont_tab0.25 drops at k = 5 never reach the VLM, 37 of them financial
statements behind a ratio question (out/v2_page_fix/table_check.md). Two things are missing from a table element:
  - its heading. The detector often leaves the statement title out of the table's box ("NIKE, INC. CONSOLIDATED
    STATEMENTS OF INCOME" is above the table on page 59 of NIKE_2021_10K.pdf and is no element at all), so neither
    the crop that ColQwen2.5 sees nor the element's text says what the table is.
  - its rows. table_channel (evidence.py) scores the table's whole text with BM25, where one row ("Interest expense")
    is a small part of a long document.
A table's heading is the text lines just above its box (at most HEAD_GAP points above, up to HEAD_WORDS words and no body text after the first line, skipping
the running "Table of Contents" line and lines inside another table, chart or figure). Its rows are the words in its
box grouped by line (pymupdf); the header is the rows before the first one holding a reported value (is_value).
Each row is described as "heading. header. row", and a table scores a query by its best row:
  dense   cosine of Qwen3-Embedding-4B embeddings (the query side with a retrieval instruction)
  bm25    BM25 over the rows of the document's tables
for the question and for the needs of every decomposition present (out/decomp*.jsonl).
out/table_text_scores.pkl = {"tables": {doc: [element index, ...]},
                             "dense" | "bm25": {"q" | "need_<d>": {qid: [T] or [m, T]}}}  (T: the document's tables)
"""
import json
import pickle
import re

import numpy as np
import pymupdf

from common import DOC_DIR, OUT, load_elements, load_qa, read_jsonl, test_questions

MODEL = "Qwen/Qwen3-Embedding-4B"
INSTRUCT = ("Instruct: Given a question about a long document, retrieve the table row that holds the information "
            "needed to answer it\nQuery: ")
HEAD_GAP, HEAD_WORDS, ROW_WORDS, MAX_HEADER = 100, 25, 40, 4
SKIP = re.compile(r"^\s*(table of contents|index to financial statements)\s*$", re.I)
YEAR = re.compile(r"^(19|20)\d\d$")
NUMBER = re.compile(r"\d")


def inside(b, boxes, frac=0.5):
    """b lies mostly inside one of the boxes."""
    area = max((b[2] - b[0]) * (b[3] - b[1]), 1e-6)
    for x in boxes:
        w, h = min(b[2], x[2]) - max(b[0], x[0]), min(b[3], x[3]) - max(b[1], x[1])
        if w > 0 and h > 0 and w * h / area > frac:
            return True
    return False


def page_lines(page):
    """[(bbox, text)] of the page's text lines."""
    out = []
    for block in page.get_text("dict")["blocks"]:
        for line in block.get("lines", []):
            text = " ".join(s["text"] for s in line["spans"]).strip()
            if text:
                out.append((list(line["bbox"]), " ".join(text.split())))
    return out


def heading(table_box, lines, others):
    """The lines just above a table: (text, bbox of those lines or None)."""
    above = [(b, t) for b, t in lines if b[3] <= table_box[1] + 2 and b[1] >= table_box[1] - HEAD_GAP
             and not SKIP.match(t) and not inside(b, others)]
    above.sort(key=lambda x: -x[0][3])
    picked, words = [], 0
    for b, t in above:
        if words >= HEAD_WORDS or (picked and len(t.split()) > 10):  # a line of body text after the title: stop
            break
        picked.append((b, t))
        words += len(t.split())
    if not picked:
        return "", None
    picked.sort(key=lambda x: (x[0][1], x[0][0]))
    box = [min(b[0] for b, _ in picked), min(b[1] for b, _ in picked),
           max(b[2] for b, _ in picked), max(b[3] for b, _ in picked)]
    return " ".join(" ".join(t for _, t in picked).split()[:HEAD_WORDS]), box


def rows_of(page, box):
    """The words inside a table's box grouped into rows, top to bottom."""
    groups = {}
    for w in page.get_text("words", clip=box):
        groups.setdefault(round((w[1] + w[3]) / 8), []).append(w)  # 4-point bins of the line's middle
    return [" ".join(w[4] for w in sorted(g, key=lambda w: w[0])) for _, g in sorted(groups.items())]


def is_value(tok, row):
    """A reported number: not a year, and not a one- or two-digit day ("MAY 31,") unless the row has a $ or %."""
    x = tok.strip("$,()%")
    if not x or not NUMBER.search(x) or YEAR.match(x):
        return False
    return len(x.replace(".", "").replace(",", "")) >= 3 or "." in x or "$" in row or "%" in row


def split_header(rows):
    for i, r in enumerate(rows[:MAX_HEADER]):
        if any(is_value(t, r) for t in r.split()):
            return rows[:i], rows[i:]
    return rows[:min(MAX_HEADER, len(rows) // 2)], rows[min(MAX_HEADER, len(rows) // 2):]


def tables(doc_id):
    """[{"element", "page", "heading", "head_box", "header", "rows"}] for the document's Table elements."""
    els = load_elements(doc_id)
    out = []
    with pymupdf.open(DOC_DIR / doc_id) as doc:
        for p in sorted({e["page"] for e in els if e["form"] == "Table"}):
            page = doc[p - 1]
            lines = page_lines(page)
            on = [(i, e) for i, e in enumerate(els) if e["page"] == p]
            for i, e in on:
                if e["form"] != "Table":
                    continue
                others = [x["bbox"] for j, x in on if j != i and x["form"] in ("Table", "Chart", "Figure")]
                head, hbox = heading(e["bbox"], lines, others)
                header, rows = split_header(rows_of(page, e["bbox"]))
                out.append({"element": i, "page": p, "heading": head, "head_box": hbox,
                            "header": " ".join(" ".join(header).split()[:ROW_WORDS]), "rows": rows})
    return out


def row_texts(t):
    """One description per row (at least one per table, so that a table without a text layer is still scored)."""
    pre = ". ".join(x for x in (t["heading"], t["header"]) if x)
    rows = [" ".join(r.split()[:ROW_WORDS]) for r in t["rows"] if r.strip()] or [""]
    return [(pre + ". " + r if pre and r else pre or r) or "table" for r in rows]


def decompositions():
    out = {}
    for d, name in (("d1", "decomp.jsonl"), ("d2", "decomp_d2.jsonl"), ("d3", "decomp_d3.jsonl")):
        if (OUT / name).exists():
            out[d] = {r["qid"]: r["needs"] for r in read_jsonl(OUT / name)}
    return out


def main():
    import torch
    from transformers import AutoModel, AutoTokenizer
    from evidence import bm25, tokens
    from units import embed
    qs = test_questions(load_qa())
    decomps = decompositions()
    tabs = {d: tables(d) for d in sorted(qs.doc_id.unique())}
    with (OUT / "table_text.jsonl").open("w") as f:
        for d, ts in tabs.items():
            for t in ts:
                f.write(json.dumps({"doc_id": d, **t}, ensure_ascii=False) + "\n")
    n_tab = sum(map(len, tabs.values()))
    print(f"{n_tab} tables, {sum(len(t['rows']) for ts in tabs.values() for t in ts)} rows; "
          f"{sum(bool(t['heading']) for ts in tabs.values() for t in ts)} with a heading; "
          f"decompositions {sorted(decomps)}", flush=True)
    tok = AutoTokenizer.from_pretrained(MODEL, padding_side="left")
    model = AutoModel.from_pretrained(MODEL, dtype=torch.bfloat16, device_map="cuda").eval()
    rows, owner, row_tok = {}, {}, {}
    for d, ts in tabs.items():
        texts, own = [], []
        for j, t in enumerate(ts):
            r = row_texts(t)
            texts += r
            own += [j] * len(r)
        rows[d] = embed(tok, model, texts) if texts else np.zeros((0, 1))
        owner[d], row_tok[d] = np.array(own, int), [tokens(x) for x in texts]
    print("rows embedded", flush=True)

    def best_row(scores, d):
        out = np.full((scores.shape[0], len(tabs[d])), -np.inf)
        for i in range(scores.shape[0]):
            np.maximum.at(out[i], owner[d], scores[i])
        return out

    res = {"tables": {d: [t["element"] for t in ts] for d, ts in tabs.items()},
           "dense": {"q": {}, **{f"need_{v}": {} for v in decomps}},
           "bm25": {"q": {}, **{f"need_{v}": {} for v in decomps}}}
    for r in qs.itertuples():
        if not tabs[r.doc_id]:
            continue
        texts = {"q": [r.question.strip()], **{f"need_{v}": list(dec.get(r.qid, [r.question.strip()]))
                                                 for v, dec in decomps.items()}}
        for key, xs in texts.items():
            dense = best_row(embed(tok, model, [INSTRUCT + x for x in xs]) @ rows[r.doc_id].T, r.doc_id)
            sparse = best_row(np.stack([bm25(x, row_tok[r.doc_id]) for x in xs]), r.doc_id)
            res["dense"][key][r.qid] = dense[0] if key == "q" else dense
            res["bm25"][key][r.qid] = sparse[0] if key == "q" else sparse
    with open(OUT / "table_text_scores.pkl", "wb") as f:
        pickle.dump(res, f)
    print(f"scores for {len(qs)} questions -> {OUT / 'table_text_scores.pkl'}", flush=True)


if __name__ == "__main__":
    main()
