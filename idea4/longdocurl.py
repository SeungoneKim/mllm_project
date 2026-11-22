"""Final phase, data: LongDocURL documents, dedup against MMLongBench-Doc, document-level split, Gate 0 counts.

  python longdocurl.py docs     --dataset longdocurl   # flat <doc_no>.pdf links, page counts checked against the release
  python longdocurl.py dedup    --dataset longdocurl   # data/final/splits/dedup_report.md, dedup_pairs.csv, dropped_docs.txt
  python longdocurl.py split    --dataset longdocurl   # data/final/splits/{train,dev}_docs.txt, split_report.md
  python longdocurl.py render   --dataset longdocurl   # page JPEGs of every kept document (CPU, same settings as the midterm)

Release: Hugging Face dataset dengchao/LongDocURL, revision 5c96dbe9055f0382f207228d0f84b77206b6bcb6 (Apache-2.0),
files LongDocURL_public_with_subtask_category.jsonl and pdf_files.tar.gz (extracted to STORE/longdocurl/pdf_extract).

Dedup compares every LongDocURL document with all 135 MMLongBench-Doc documents on three signals:
  text   normalised page-text hashes (pages with at least 30 words)
  image  256-bit difference hashes of the page renders, Hamming distance <= 10 (near-blank pages are skipped)
  title  PDF metadata title (generic titles such as "PowerPoint Presentation" ignored), and the first 1,000
         normalised characters of the first page with text (300 was too short: SEC and HAL cover pages matched)
A document is dropped when one signal matches (thresholds below). Weaker overlaps are listed and kept.
The same signals between LongDocURL documents give duplicate groups, which the split keeps on one side.
Nothing here reads a retrieval result; the split uses document ids, page counts and evidence-source labels only.
"""
import argparse
import difflib
import hashlib
import json
import re
from collections import Counter, defaultdict
from multiprocessing import Pool

import numpy as np
import pandas as pd
import pymupdf
from PIL import Image

import common
from common import (DATASET, DATASETS, DOC_DIR, MMLB_DOC_DIR, OUT, SEED, SPLITS, STORE, build_train_pool, load_qa,
                    render_doc)

MIN_WORDS = 30          # pages with fewer words carry no text hash
HASH_SIDE = 16          # 16 x 16 difference hash = 256 bits
HAMMING_MAX = 10
MIN_BITS = 24           # hashes with fewer set bits (or more than 256 - MIN_BITS) are near-blank pages
SHARED_PAGES_DROP = 3   # drop when at least this many pages match ...
SHARED_SHARE_DROP = 0.10  # ... or this share of the shorter document
TITLE_SIM_DROP = 0.90
FIRST_CHARS = 1000
GENERIC_TITLES = ("powerpoint presentation", "microsoft word", "untitled", "slide 1", "layout 1", "document")
DEV_SHARE = 0.20
COUNTS_FILE = STORE / "longdocurl" / "page_counts.json"

pymupdf.TOOLS.mupdf_display_errors(False)


# ---------- docs ----------

def cmd_docs():
    src = sorted((STORE / "longdocurl" / "pdf_extract").rglob("*.pdf"))
    DOC_DIR.mkdir(parents=True, exist_ok=True)
    for p in src:
        link = DOC_DIR / p.name
        if not link.exists():
            link.symlink_to(p.resolve())
    counts = common.page_counts()
    COUNTS_FILE.write_text(json.dumps(counts))
    qa = pd.read_json(common.QA_FILE, lines=True, dtype={"doc_no": str})
    rel = qa.groupby("doc_no")["total_pages"].first()
    missing = sorted(set(rel.index + ".pdf") - set(counts))
    extra = sorted(set(counts) - set(rel.index + ".pdf"))
    differ = [(d, int(n), counts[d + ".pdf"]) for d, n in rel.items() if d + ".pdf" in counts and counts[d + ".pdf"] != n]
    print(f"{len(src)} PDFs linked; {len(rel)} documents in the QA file; missing PDFs {len(missing)}; "
          f"PDFs without questions {len(extra)}; page count differs from total_pages for {len(differ)}: {differ[:10]}")
    print(f"pages in documents with questions: {sum(counts[d + '.pdf'] for d in rel.index if d + '.pdf' in counts)}")


def counts():
    return json.loads(COUNTS_FILE.read_text())


# ---------- dedup ----------

def norm(text):
    return re.sub(r"[^a-z0-9]+", " ", (text or "").lower()).strip()


def dhash(page):
    """256-bit difference hash of a page render, as 4 uint64."""
    r = page.rect
    zoom = 256 / max(r.width, r.height)
    pix = page.get_pixmap(matrix=pymupdf.Matrix(zoom, zoom), colorspace=pymupdf.csGRAY, alpha=False)
    img = Image.frombytes("L", (pix.width, pix.height), pix.samples).resize((HASH_SIDE + 1, HASH_SIDE), Image.LANCZOS)
    a = np.asarray(img, dtype=np.int16)
    bits = (a[:, 1:] > a[:, :-1]).flatten()
    return np.packbits(bits).view(">u8").astype(np.uint64)


def doc_features(path):
    feats = {"doc": path.name, "text": [], "img": [], "first": "", "title": ""}
    try:
        with pymupdf.open(path) as doc:
            feats["title"] = norm((doc.metadata or {}).get("title") or "")
            for i, page in enumerate(doc):
                t = norm(page.get_text())
                if len(t.split()) >= MIN_WORDS:
                    feats["text"].append((i + 1, hashlib.md5(t.encode()).hexdigest()))
                    if not feats["first"]:
                        feats["first"] = t[:FIRST_CHARS]
                h = dhash(page)
                nbits = int(np.bitwise_count(h).sum())
                if MIN_BITS <= nbits <= 256 - MIN_BITS:
                    feats["img"].append((i + 1, h))
            feats["n_pages"] = doc.page_count
    except Exception as e:  # a broken PDF is reported, not hidden
        feats["error"] = repr(e)
        feats.setdefault("n_pages", 0)
    return feats


def features(paths, tag):
    cache = STORE / "longdocurl" / f"dedup_features_{tag}.npy"
    if cache.exists():
        return list(np.load(cache, allow_pickle=True))
    with Pool(40) as pool:
        feats = pool.map(doc_features, paths, chunksize=2)
    np.save(cache, np.array(feats, dtype=object), allow_pickle=True)
    return feats


def image_pairs(fa, fb, same):
    """Count page pairs within HAMMING_MAX between every document of fa and of fb. Each page of a counts once."""
    def stack(fs):
        owner = np.array([i for i, f in enumerate(fs) for _ in f["img"]])
        h = np.stack([h for f in fs for _, h in f["img"]]) if len(owner) else np.zeros((0, 4), np.uint64)
        return owner, h
    oa, ha = stack(fa)
    ob, hb = stack(fb)
    pairs = Counter()
    for k in range(0, len(ha), 256):
        d = np.zeros((len(ha[k:k + 256]), len(hb)), np.uint16)
        for j in range(4):
            d += np.bitwise_count(ha[k:k + 256, j, None] ^ hb[None, :, j])
        hit_a, hit_b = np.nonzero(d <= HAMMING_MAX)
        seen = set()
        for x, y in zip(hit_a + k, hit_b):
            a, b = int(oa[x]), int(ob[y])
            if same and a >= b:
                continue
            if (x, b) not in seen:
                seen.add((x, b))
                pairs[(a, b)] += 1
    return pairs


def text_pairs(fa, fb, same):
    index = defaultdict(set)
    for j, f in enumerate(fb):
        for _, h in f["text"]:
            index[h].add(j)
    pairs = Counter()
    for i, f in enumerate(fa):
        for h in {h for _, h in f["text"]}:
            for j in index.get(h, ()):
                if not (same and i >= j):
                    pairs[(i, j)] += 1
    return pairs


def title_pairs(fa, fb, same):
    out = {}
    for i, a in enumerate(fa):
        for j, b in enumerate(fb):
            if same and i >= j:
                continue
            why = []
            if len(a["title"]) >= 15 and a["title"] == b["title"] and not a["title"].startswith(GENERIC_TITLES):
                why.append("same metadata title")
            if a["first"] and b["first"]:
                sm = difflib.SequenceMatcher(None, a["first"], b["first"], autojunk=False)
                if sm.real_quick_ratio() >= TITLE_SIM_DROP and sm.quick_ratio() >= TITLE_SIM_DROP and sm.ratio() >= TITLE_SIM_DROP:
                    why.append(f"first-page text similarity {sm.ratio():.2f}")
            if why:
                out[(i, j)] = "; ".join(why)
    return out


def match_table(fa, fb, same):
    tp, ip, tt = text_pairs(fa, fb, same), image_pairs(fa, fb, same), title_pairs(fa, fb, same)
    rows = []
    for (i, j) in sorted(set(tp) | set(ip) | set(tt)):
        short = max(1, min(fa[i]["n_pages"], fb[j]["n_pages"]))
        nt, ni = tp.get((i, j), 0), ip.get((i, j), 0)
        strong = (nt >= SHARED_PAGES_DROP or nt / short >= SHARED_SHARE_DROP or ni >= SHARED_PAGES_DROP
                  or ni / short >= SHARED_SHARE_DROP or (i, j) in tt)
        rows.append({"doc_a": fa[i]["doc"], "pages_a": fa[i]["n_pages"], "doc_b": fb[j]["doc"], "pages_b": fb[j]["n_pages"],
                     "shared_text_pages": nt, "shared_image_pages": ni, "title": tt.get((i, j), ""),
                     "match": bool(strong)})
    df = pd.DataFrame(rows, columns=["doc_a", "pages_a", "doc_b", "pages_b", "shared_text_pages",
                                     "shared_image_pages", "title", "match"])
    return df.astype({"match": bool})


def cmd_dedup():
    SPLITS.mkdir(parents=True, exist_ok=True)
    ldu = features(sorted(DOC_DIR.glob("*.pdf")), "longdocurl")
    mmlb = features(sorted(MMLB_DOC_DIR.iterdir()), "mmlb")
    errors = [(f["doc"], f["error"]) for f in ldu + mmlb if "error" in f]
    cross = match_table(ldu, mmlb, same=False)
    within = match_table(ldu, ldu, same=True)
    cross.to_csv(SPLITS / "dedup_pairs_vs_mmlongbench.csv", index=False)
    within.to_csv(SPLITS / "dedup_pairs_within_longdocurl.csv", index=False)
    dropped = sorted(set(cross[cross["match"]]["doc_a"]))
    (SPLITS / "dropped_docs.txt").write_text("".join(d + "\n" for d in dropped))

    def stats(fs):
        return (f"{len(fs)} documents, {sum(f['n_pages'] for f in fs)} pages, {sum(len(f['text']) for f in fs)} text hashes, "
                f"{sum(len(f['img']) for f in fs)} image hashes")
    lines = ["# Dedup report: LongDocURL against MMLongBench-Doc", "",
             f"Written by `longdocurl.py dedup`. LongDocURL: {stats(ldu)}. MMLongBench-Doc: {stats(mmlb)}.",
             f"Unreadable PDFs: {errors if errors else 'none'}.", "",
             f"Signals: text = md5 of the normalised page text (pages with at least {MIN_WORDS} words); image = 256-bit "
             f"difference hash of the page render, Hamming distance at most {HAMMING_MAX}, near-blank pages skipped; "
             f"title = equal PDF metadata title (15+ characters, generic titles ignored) or similarity of at least "
             f"{TITLE_SIM_DROP} between the first {FIRST_CHARS} characters of the first page with text.",
             f"A pair is a match when it shares at least {SHARED_PAGES_DROP} pages or {SHARED_SHARE_DROP:.0%} of the shorter "
             "document on text or on image, or when the title signal fires.", "",
             "## LongDocURL documents matching an MMLongBench-Doc document (dropped)", ""]
    m = cross[cross["match"]]
    lines += [m.to_markdown(index=False) if len(m) else "None.", "",
              "## Weaker overlaps with MMLongBench-Doc (kept, listed for inspection)", ""]
    w = cross[~cross["match"]]
    lines += [w.to_markdown(index=False) if len(w) else "None.", "",
              "## Duplicate groups inside LongDocURL (kept; the split keeps each group on one side)", ""]
    m = within[within["match"]]
    lines += [m.to_markdown(index=False) if len(m) else "None.", "",
              f"Weaker overlaps inside LongDocURL: {int((~within['match']).sum())} pairs "
              "(see `dedup_pairs_within_longdocurl.csv`)."]
    (SPLITS / "dedup_report.md").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))


# ---------- split ----------

def groups_of(docs):
    """Union-find over the within-LongDocURL matches: duplicate documents form one unit."""
    parent = {d: d for d in docs}

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x
    within = pd.read_csv(SPLITS / "dedup_pairs_within_longdocurl.csv")
    for r in within[within["match"]].itertuples():
        if r.doc_a in parent and r.doc_b in parent:
            parent[find(r.doc_a)] = find(r.doc_b)
    return {d: find(d) for d in docs}


def type_table(pool):
    """Questions per evidence type and split. 'several' = more than one mapped source."""
    order = ["text", "table", "figure", "layout", "several"]
    rows = []
    for name, g in [("all usable", pool), ("single page", pool[pool["single_page"]]),
                    ("single page, one type", pool[pool["single_page"] & (pool["gold_type"] != "several")])]:
        for split in ["train", "dev"]:
            s = g[g["split"] == split]
            c = s["gold_type"].value_counts()
            rows.append({"questions": name, "split": split, "n": len(s), **{t: int(c.get(t, 0)) for t in order},
                         "any table": int(s["gold_types"].map(lambda ts: "table" in ts).sum()),
                         "any figure": int(s["gold_types"].map(lambda ts: "figure" in ts).sum())})
    return pd.DataFrame(rows)


def cmd_split():
    cnt = counts()
    qa = load_qa(cnt)
    dropped = set((SPLITS / "dropped_docs.txt").read_text().split())
    pool = build_train_pool(qa)
    reasons = {"questions in the release": len(qa),
               "not answerable": int((~qa["answerable"]).sum()),
               "no evidence page, or a page outside the PDF": int((qa["answerable"] & ~qa["pages_in_pdf"]).sum()),
               "no known evidence type (Others only)": int((qa["answerable"] & qa["pages_in_pdf"] & (qa["gold_types"].map(len) == 0)).sum()),
               "document dropped by dedup": int(pool["doc_id"].isin(dropped).sum())}
    pool = pool[~pool["doc_id"].isin(dropped)].copy()
    docs = sorted(set(qa["doc_id"]) - dropped)

    grp = groups_of(docs)
    per_doc = pd.DataFrame({"doc_id": docs})
    per_doc["group"] = per_doc["doc_id"].map(grp)
    per_doc["n_pages"] = per_doc["doc_id"].map(cnt)
    g = pool.groupby("doc_id")
    per_doc["n_q"] = per_doc["doc_id"].map(g.size()).fillna(0).astype(int)
    vis = g["gold_types"].apply(lambda col: np.mean([("table" in ts) or ("figure" in ts) for ts in col]))
    per_doc["visual_share"] = per_doc["doc_id"].map(vis).fillna(0.0)
    # Strata: page count (at or below the median, above) x tercile of the share of table or figure questions.
    # The release has no document-type field, so the plan's stratification by document type is not possible here.
    units = per_doc.groupby("group").agg(n_pages=("n_pages", "mean"), visual_share=("visual_share", "mean")).reset_index()
    units["long"] = (units["n_pages"] > units["n_pages"].median()).astype(int)
    units["vis"] = pd.qcut(units["visual_share"].rank(method="first"), 3, labels=False)
    rng = np.random.default_rng(SEED)
    dev_groups = set()
    for _, s in units.sort_values("group").groupby(["long", "vis"]):
        ids = s["group"].to_numpy()[rng.permutation(len(s))]
        dev_groups.update(ids[:int(round(DEV_SHARE * len(ids)))])
    per_doc["split"] = np.where(per_doc["group"].isin(dev_groups), "dev", "train")
    assert not set(per_doc[per_doc.split == "dev"]["group"]) & set(per_doc[per_doc.split == "train"]["group"])
    for split in ["train", "dev"]:
        (SPLITS / f"{split}_docs.txt").write_text("".join(d + "\n" for d in per_doc[per_doc.split == split]["doc_id"]))
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "all_docs.txt").write_text("".join(d + "\n" for d in docs))
    pool["split"] = pool["doc_id"].map(dict(zip(per_doc["doc_id"], per_doc["split"])))
    cols = ["qid", "doc_id", "split", "question", "ev_pages", "gold_types", "gold_type", "single_page", "task_tag",
            "question_type", "n_pages"]
    pool[cols].to_json(OUT / "questions.jsonl", orient="records", lines=True, force_ascii=False)

    q = lambda s: s.quantile([0, .25, .5, .75, 1]).astype(int).tolist()  # noqa: E731
    lines = ["# Split report: LongDocURL, document level", "",
             f"Written by `longdocurl.py split` (seed {SEED}, dev share {DEV_SHARE:.0%} per stratum). Strata: page count "
             "(at or below the median, above) x tercile of the share of questions with a Table or Figure source. "
             "The release has no document-type field, so document type is not a stratum.", "",
             "## Filter", ""] + [f"- {k}: {v}" for k, v in reasons.items()] + [f"- questions kept: {len(pool)}", "",
             "## Documents and pages", "",
             "| split | documents | pages | pages per document (min, q25, median, q75, max) | over 80 pages | questions | single page |",
             "|---|---|---|---|---|---|---|"]
    for split in ["train", "dev"]:
        d = per_doc[per_doc.split == split]
        s = pool[pool.split == split]
        lines.append(f"| {split} | {len(d)} | {int(d.n_pages.sum())} | {q(d.n_pages)} | {int((d.n_pages > 80).sum())} | "
                     f"{len(s)} | {int(s.single_page.sum())} |")
    lines += ["", "## Questions per evidence type", "",
              "LongDocURL labels charts as Figure, so there is no chart column. 'several': more than one source type.", "",
              type_table(pool).to_markdown(index=False), "", "## Questions per task tag", "",
              pool.groupby(["split", "task_tag"]).size().unstack(fill_value=0).to_markdown(), "",
              "## Gold pages per question", "",
              pool.groupby("split")["ev_pages"].apply(lambda c: c.map(len).clip(upper=5).value_counts().sort_index().to_dict()).to_string()]
    (SPLITS / "split_report.md").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))


# ---------- render ----------

def cmd_render():
    docs = (OUT / "all_docs.txt").read_text().split()
    with Pool(40) as pool:
        written = pool.map(render_doc, docs, chunksize=1)
    print(f"{len(docs)} documents, {sum(written)} pages written to {common.PAGE_CACHE}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["docs", "dedup", "split", "render"])
    ap.add_argument("--dataset", choices=DATASETS, default=DATASET, help="read by common.py at import")
    args = ap.parse_args()
    assert DATASET == "longdocurl", "run with --dataset longdocurl"
    {"docs": cmd_docs, "dedup": cmd_dedup, "split": cmd_split, "render": cmd_render}[args.cmd]()
