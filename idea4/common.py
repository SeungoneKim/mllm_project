"""Shared paths, data loading and page rendering for Idea 4 (Parts A and B, midterm, final).

The dataset is chosen once, when this module is imported: `--dataset mmlb|longdocurl` on the command line of any
script, or the environment variable IDEA4_DATASET. The default is mmlb, for which every path is the midterm's.
LongDocURL (final report, training data) lives outside the project folder, under STORE.
"""
import ast
import base64
import os
import re
import sys
from pathlib import Path

import pandas as pd
import pymupdf

ROOT = Path(__file__).resolve().parents[2]
IDEA4 = ROOT / "data_and_modality_analysis" / "idea4"
SEED = 777
DATASETS = ["mmlb", "longdocurl"]
# Large files of the final phase (documents, page images, embeddings, renders, checkpoints).
STORE = Path(os.environ.get("IDEA4_STORE", "/media/ephemeral/dre/mmml_idea4"))
FINAL = IDEA4 / "out" / "final"              # small outputs of the final phase (logs, tables, jsonl)
SPLITS = ROOT / "data" / "final" / "splits"  # doc-id lists and the dedup report (in git)


def _dataset():
    for i, a in enumerate(sys.argv):
        if a == "--dataset" and i + 1 < len(sys.argv):
            return sys.argv[i + 1]
        if a.startswith("--dataset="):
            return a.split("=", 1)[1]
    return os.environ.get("IDEA4_DATASET", "mmlb")


DATASET = _dataset()
assert DATASET in DATASETS, f"unknown dataset {DATASET!r}; choose from {DATASETS}"

MMLB_QA_FILE = ROOT / "data" / "mmlongbench" / "data" / "train-00000-of-00001.parquet"
MMLB_DOC_DIR = ROOT / "data" / "mmlongbench" / "documents"
if DATASET == "mmlb":
    QA_FILE = MMLB_QA_FILE
    DOC_DIR = MMLB_DOC_DIR
    PAGE_CACHE = IDEA4 / "cache" / "pages"
    EMB_CACHE = IDEA4 / "cache" / "colqwen"
    OUT = IDEA4 / "out"
else:
    QA_FILE = STORE / "longdocurl" / "raw" / "LongDocURL_public_with_subtask_category.jsonl"
    DOC_DIR = STORE / "longdocurl" / "documents"   # flat: <doc_no>.pdf (longdocurl.py docs)
    PAGE_CACHE = STORE / "longdocurl" / "pages"
    EMB_CACHE = STORE / "longdocurl" / "colqwen"
    OUT = FINAL / "longdocurl"

# Gold evidence labels -> the names used in the form and the analysis.
SOURCE_TO_TYPE = {
    "Chart": "chart",
    "Table": "table",
    "Figure": "figure",
    "Pure-text (Plain-text)": "text",
    "Generalized-text (Layout)": "layout",
}
TYPES = ["text", "table", "chart", "figure", "layout"]

# LongDocURL evidence_sources are Text, Layout, Figure, Table (and a few "Others"). It has no Chart label: charts
# are labelled Figure. "Others" has no counterpart in TYPES and is dropped.
LDU_SOURCE_TO_TYPE = {"Text": "text", "Layout": "layout", "Table": "table", "Figure": "figure"}

RENDER_DPI = 144
RENDER_MAX_SIDE = 1600
JPEG_QUALITY = 90
MIN_TEXT_WORDS = 20  # pages with fewer words in the text layer need OCR

pymupdf.TOOLS.mupdf_display_errors(False)
pymupdf.TOOLS.mupdf_display_warnings(False)


def parse_list(s):
    """evidence_pages / evidence_sources are strings holding Python lists."""
    if s is None or (isinstance(s, str) and s.strip() == ""):
        return []
    return list(ast.literal_eval(s)) if isinstance(s, str) else list(s)


def page_counts():
    counts = {}
    for p in sorted(DOC_DIR.iterdir()):
        with pymupdf.open(p) as doc:
            counts[p.name] = doc.page_count
    return counts


def load_qa(counts=None):
    """All QA rows with parsed lists, page counts and a qid (row index)."""
    if DATASET == "longdocurl":
        return load_qa_longdocurl(counts)
    df = pd.read_parquet(QA_FILE).reset_index(names="qid")
    counts = counts or page_counts()
    df["ev_pages"] = df["evidence_pages"].map(parse_list)
    df["ev_sources"] = df["evidence_sources"].map(parse_list)
    df["n_pages"] = df["doc_id"].map(counts)
    df["answerable"] = df["answer"] != "Not answerable"
    df["pages_in_pdf"] = [all(1 <= p <= n for p in ps) for ps, n in zip(df["ev_pages"], df["n_pages"])]
    return df


def load_qa_longdocurl(counts=None):
    """LongDocURL rows with the column names of load_qa. qid is the release's question_id, doc_id is <doc_no>.pdf,
    n_pages is counted from the PDF (not the release's total_pages), gold_types are the distinct mapped sources."""
    df = pd.read_json(QA_FILE, lines=True, dtype={"doc_no": str})
    df = df.drop(columns=["images", "pdf_path"]).rename(columns={"question_id": "qid"})
    df["doc_id"] = df["doc_no"] + ".pdf"
    counts = counts or page_counts()
    df["ev_pages"] = df["evidence_pages"].map(lambda ps: sorted({int(p) for p in ps}))
    df["ev_sources"] = df["evidence_sources"].map(lambda ss: sorted(set(ss)))
    df["gold_types"] = df["ev_sources"].map(lambda ss: sorted({LDU_SOURCE_TO_TYPE[s] for s in ss if s in LDU_SOURCE_TO_TYPE}))
    df["n_pages"] = df["doc_id"].map(counts)
    df["answerable"] = df["answer"].astype(str).str.strip().str.lower() != "not answerable"
    df["pages_in_pdf"] = [len(ps) > 0 and all(1 <= p <= n for p in ps) for ps, n in zip(df["ev_pages"], df["n_pages"])]
    return df


def build_train_pool(df):
    """LongDocURL questions usable for training: answerable, evidence pages inside the PDF, at least one known
    evidence type. Several gold pages and several types are allowed (the reward takes the best-ranked gold page)."""
    m = df["answerable"] & df["pages_in_pdf"] & (df["gold_types"].map(len) > 0)
    pool = df[m].copy()
    pool["single_page"] = pool["ev_pages"].map(len) == 1
    pool["gold_type"] = pool["gold_types"].map(lambda ts: ts[0] if len(ts) == 1 else "several")
    return pool


def build_pool(df):
    """Part A candidate pool: answerable, 1 page, 1 source, <= 80 pages, page inside the PDF."""
    m = (
        df["answerable"]
        & (df["ev_pages"].map(len) == 1)
        & (df["ev_sources"].map(len) == 1)
        & (df["n_pages"] <= 80)
        & df["pages_in_pdf"]
    )
    pool = df[m].copy()
    pool["gold_page"] = pool["ev_pages"].str[0].astype(int)
    pool["gold_source"] = pool["ev_sources"].str[0]
    pool["gold_type"] = pool["gold_source"].map(SOURCE_TO_TYPE)
    return pool


def doc_stem(doc_id):
    return Path(doc_id).stem


def page_image_path(doc_id, page):
    """page is 1-indexed."""
    return PAGE_CACHE / doc_stem(doc_id) / f"{page:04d}.jpg"


def render_page(pdf_page):
    """One rendering for every step: 144 dpi, long side <= 1600 px. Returns a pymupdf Pixmap."""
    r = pdf_page.rect
    zoom = min(RENDER_DPI / 72, RENDER_MAX_SIDE / max(r.width, r.height))
    return pdf_page.get_pixmap(matrix=pymupdf.Matrix(zoom, zoom), alpha=False)


def render_doc(doc_id, overwrite=False):
    """Render every page of a document to the cache. Returns the number of pages written."""
    out_dir = PAGE_CACHE / doc_stem(doc_id)
    out_dir.mkdir(parents=True, exist_ok=True)
    written = 0
    with pymupdf.open(DOC_DIR / doc_id) as doc:
        for i, page in enumerate(doc):
            path = out_dir / f"{i + 1:04d}.jpg"
            if path.exists() and not overwrite:
                continue
            render_page(page).save(path, jpg_quality=JPEG_QUALITY)
            written += 1
    return written


def page_text(doc_id, page):
    """PDF text layer of a 1-indexed page."""
    with pymupdf.open(DOC_DIR / doc_id) as doc:
        return doc[page - 1].get_text()


def doc_texts(doc_id):
    """Text layer of every page, as a list indexed by page - 1."""
    with pymupdf.open(DOC_DIR / doc_id) as doc:
        return [p.get_text() for p in doc]


def n_words(text):
    return len(re.findall(r"\w+", text or ""))


def b64(s):
    return base64.b64encode(str(s).encode("utf-8")).decode("ascii")


def unb64(s):
    return base64.b64decode(s.encode("ascii")).decode("utf-8")
