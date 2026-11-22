"""Final phase: does the vLLM inventory backend give the same inventory as the midterm's HF backend?

  python check_inventory_backend.py                       # writes out/final/check_vllm/summary.md

Reads the same 50 midterm pages (out/final/check_vllm/pages.csv, seed 777) from three runs:
  midterm   out/inventory/pages.jsonl                 HF transformers, A100, batch 16 (the midterm's files, read only)
  hf_a40    out/final/check_vllm/hf_a40/              HF transformers, A40, batch 16 (rerun: the noise floor)
  vllm      out/final/check_vllm/vllm/                vLLM 0.32, A40
The proposer only sees the per-document counts of pages with each element type, so the page-level set of types
is what has to agree; titles and element counts are reported as well.
"""
import argparse
import json
from itertools import combinations

import pandas as pd

from common import FINAL, IDEA4

CHK = FINAL / "check_vllm"
TYPES = ["chart", "table", "figure", "text"]


def load(path):
    files = [path] if path.suffix == ".jsonl" else sorted(path.glob("pages.shard*.jsonl"))
    return {(r["doc_id"], r["page"]): r for f in files for r in map(json.loads, f.open())}


def types(r):
    return {e["type"] for e in r["parsed"]["elements"]} & set(TYPES) if r["parse_ok"] else set()


def titles(r):
    return {e["title"].strip().lower() for e in r["parsed"]["elements"] if e["title"].strip()} if r["parse_ok"] else set()


def jaccard(a, b):
    return 1.0 if not (a | b) else len(a & b) / len(a | b)


def compare(a, b, keys):
    rows = []
    for k in keys:
        x, y = a[k], b[k]
        row = {"raw_equal": x["raw"] == y["raw"], "parse_ok_a": x["parse_ok"], "parse_ok_b": y["parse_ok"],
               "types_equal": types(x) == types(y), "title_jaccard": jaccard(titles(x), titles(y)),
               "ocr_method_equal": x["ocr_method"] == y["ocr_method"],
               "n_elements_diff": abs(len(x["parsed"]["elements"]) - len(y["parsed"]["elements"]))
               if x["parse_ok"] and y["parse_ok"] else None}
        for t in TYPES:
            row[f"{t}_agree"] = (t in types(x)) == (t in types(y))
        rows.append(row)
    return pd.DataFrame(rows).mean(numeric_only=False).astype(float)


def main():
    ap = argparse.ArgumentParser()
    ap.parse_args()
    sel = pd.read_csv(CHK / "pages.csv")
    keys = list(zip(sel["doc_id"], sel["page"].astype(int)))
    runs = {"midterm (HF, A100)": load(IDEA4 / "out" / "inventory" / "pages.jsonl"),
            "hf_a40 (HF, A40)": load(CHK / "hf_a40"), "vllm (vLLM 0.32, A40)": load(CHK / "vllm")}
    for name, r in runs.items():
        missing = [k for k in keys if k not in r]
        assert not missing, f"{name}: {len(missing)} of {len(keys)} pages missing"
    table = pd.DataFrame({f"{a} vs {b}": compare(runs[a], runs[b], keys) for a, b in combinations(runs, 2)}).round(3)
    counts = pd.DataFrame({name: {t: sum(t in types(r[k]) for k in keys) for t in TYPES} for name, r in runs.items()})
    lines = ["# Inventory backend check", "", f"{len(keys)} midterm pages (seed 777). Each cell is a share of pages, "
             "except n_elements_diff (mean absolute difference in the number of listed elements).", "",
             table.to_markdown(), "", "Pages on which each run lists the type:", "", counts.to_markdown()]
    (CHK / "summary.md").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
