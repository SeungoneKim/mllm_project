"""Midterm: real evidence crops as queries, at scale, from the inventory boxes.

  CUDA_VISIBLE_DEVICES=3 python crops.py          # writes out/midterm/scores_crop.jsonl, out/midterm/crops_meta.csv,
                                                  #   renders/crop/<pid>.png, renders/crop_nowords/<pid>.png

For every pool question whose gold page has an inventory element of the gold evidence type, the element is cropped
from the page image (oracle: uses the gold page, never the labels of other pages). Three queries are built from the
same region, so that pixels and words can be compared on equal footing:
  crop:img       the crop as an image
  crop:ocr       the Tesseract text of the crop, as a text query
  crop:nowords   the crop with every OCR word box painted in the background colour (structure without words)
The element is chosen by overlap between its inventory title and the question words, then by area. Crops covering
more than 85% of the page are dropped (they would match the page trivially). analyze_midterm.py reads the scores
next to scores.jsonl, so the chain's retrieval run does not overwrite them.
"""
import json
import re
from collections import Counter

import pandas as pd
import pytesseract
import torch
from PIL import Image, ImageDraw

from common import OUT, doc_stem, page_image_path
from retrieve import EMB, PDIR, RENDERS, embed_images, embed_texts, load_model, maxsim

OUTM = OUT / "midterm"
INV = OUT / "inventory" / "pages.jsonl"
MARGIN = 0.01
MAX_AREA = 0.85
WORD = re.compile(r"[a-z][a-z0-9\-]{2,}")


def words(s):
    return set(WORD.findall(str(s).lower()))


def load_inventory():
    inv = {}
    for line in INV.open():
        r = json.loads(line)
        inv[(r["doc_id"], r["page"])] = r
    return inv


def pick_element(rec, gold_type, question):
    if not rec or not rec.get("parse_ok") or not rec.get("parsed"):
        return None
    cands = [e for e in rec["parsed"]["elements"] if e["type"] == gold_type and e.get("bbox")]
    if not cands:
        return None
    qw = words(question)

    def key(e):
        x0, y0, x1, y1 = e["bbox"]
        return (len(qw & words(e["title"])), (x1 - x0) * (y1 - y0))

    return max(cands, key=key)


def crop_box(img, bbox):
    w, h = img.size
    x0, y0, x1, y1 = bbox
    x0, y0 = max(0.0, x0 - MARGIN), max(0.0, y0 - MARGIN)
    x1, y1 = min(1.0, x1 + MARGIN), min(1.0, y1 + MARGIN)
    return img.crop((int(x0 * w), int(y0 * h), int(x1 * w), int(y1 * h))), (x1 - x0) * (y1 - y0)


def background(img):
    small = img.copy()
    small.thumbnail((160, 160))
    return Counter(small.getdata()).most_common(1)[0][0]


def ocr(img):
    """Returns (text, word boxes in crop pixels). Small crops are upscaled for Tesseract."""
    scale = 2 if img.width < 800 else 1
    big = img.resize((img.width * scale, img.height * scale), Image.BICUBIC) if scale > 1 else img
    d = pytesseract.image_to_data(big, output_type=pytesseract.Output.DICT)
    boxes, toks = [], []
    for t, c, x, y, w, h in zip(d["text"], d["conf"], d["left"], d["top"], d["width"], d["height"]):
        if t.strip() and float(c) >= 0:
            toks.append(t.strip())
            boxes.append((x // scale, y // scale, (x + w) // scale, (y + h) // scale))
    return " ".join(toks), boxes


def paint_out(img, boxes):
    out = img.copy()
    draw = ImageDraw.Draw(out)
    bg = background(img)
    for x0, y0, x1, y1 in boxes:
        draw.rectangle((x0 - 1, y0 - 1, x1 + 1, y1 + 1), fill=bg)
    return out


def build():
    ids = pd.read_csv(PDIR / "id_map.csv")
    inv = load_inventory()
    (RENDERS / "crop").mkdir(parents=True, exist_ok=True)
    (RENDERS / "crop_nowords").mkdir(parents=True, exist_ok=True)
    imgs, ocrs, nowords, meta = {}, {}, {}, []
    for r in ids.itertuples():
        rec = inv.get((r.doc_id, int(r.gold_page)))
        row = {"pid": r.pid, "gold_type": r.gold_type, "in_inventory": rec is not None, "element": None,
               "area_frac": None, "ocr_words": None, "status": ""}
        e = pick_element(rec, r.gold_type, r.question)
        if e is None:
            row["status"] = "no element of gold type" if rec else "page not in inventory"
            meta.append(row)
            continue
        page = Image.open(page_image_path(r.doc_id, int(r.gold_page))).convert("RGB")
        crop, area = crop_box(page, e["bbox"])
        row.update(element=e["title"][:80], area_frac=round(area, 3))
        if area > MAX_AREA:
            row["status"] = "crop covers the page"
            meta.append(row)
            continue
        text, boxes = ocr(crop)
        row["ocr_words"] = len(text.split())
        row["status"] = "ok"
        imgs[r.pid] = crop
        nowords[r.pid] = paint_out(crop, boxes)
        if row["ocr_words"] >= 1:
            ocrs[r.pid] = text
        crop.save(RENDERS / "crop" / f"{r.pid}.png")
        nowords[r.pid].save(RENDERS / "crop_nowords" / f"{r.pid}.png")
        meta.append(row)
    M = pd.DataFrame(meta)
    OUTM.mkdir(parents=True, exist_ok=True)
    M.to_csv(OUTM / "crops_meta.csv", index=False)
    print(M["status"].value_counts().to_string())
    print(M[M["status"] == "ok"].groupby("gold_type").size().to_string())
    return ids, {"crop:img": ("image", imgs), "crop:ocr": ("text", ocrs), "crop:nowords": ("image", nowords)}


def main():
    ids, variants = build()
    model, proc = load_model()
    row = ids.set_index("pid")
    doc_emb = {}
    with (OUTM / "scores_crop.jsonl").open("w") as f:
        for name, (kind, data) in variants.items():
            keys = list(data)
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
