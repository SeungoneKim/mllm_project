"""Final phase: document type for LongDocURL, which has no such field (the proposer input needs one).

  CUDA_VISIBLE_DEVICES=1 python doctype.py run --dataset longdocurl   # writes out/final/longdocurl/doc_types.json
  CUDA_VISIBLE_DEVICES=1 python doctype.py check                      # writes out/final/doctype_check.md

Qwen2.5-VL-7B-Instruct (vLLM, greedy) looks at the first page of a document and picks one of the seven
MMLongBench-Doc document types, so training inputs use the same labels as the test inputs. It sees no question,
no answer and no gold page. André approved this on 2026-11-13.

`check` runs the same prompt once on the 36 MMLongBench-Doc documents that have no question in the 304-question
test pool and compares with their metadata label. It measures how noisy the LongDocURL labels are. The prompt was
fixed before this check and is not changed after it (nothing is tuned on MMLongBench-Doc).
"""
import argparse
import json
import os

import pandas as pd
import pymupdf

from common import FINAL, JPEG_QUALITY, MMLB_DOC_DIR, OUT, build_pool, load_qa, page_image_path, render_page
from inventory import PATCH, model_image

DOC_TYPES = ["Research report / Introduction", "Academic paper", "Guidebook", "Tutorial/Workshop",
             "Financial report", "Brochure", "Administration/Industry file"]
PROMPT = ("This is the first page of a PDF document. Which type of document is it? Choose exactly one of:\n"
          + "\n".join(f"- {t}" for t in DOC_TYPES)
          + '\nAnswer with one JSON object and nothing else: {"document_type": "<one of the types above>"}')


def parse(raw):
    low = raw.lower()
    hits = [t for t in DOC_TYPES if t.lower() in low]
    return hits[0] if len(hits) == 1 else None


def classify(images):
    os.environ.setdefault("VLLM_USE_FLASHINFER_SAMPLER", "0")
    from inventory import VLLMBackend
    backend = VLLMBackend()
    raws = backend.generate(images, [PROMPT] * len(images), 40)
    return raws, [parse(r) for r in raws]


def run():
    """Answers outside the seven labels (e.g. "Annual Report") are asked again once with decoding constrained to the
    seven labels (vLLM structured outputs); those rows keep "parse_ok": false and the first answer in "raw"."""
    docs = (OUT / "all_docs.txt").read_text().split()
    path = OUT / "doc_types.json"
    if path.exists():  # second pass only
        out = json.loads(path.read_text())
    else:
        raws, labels = classify([model_image(page_image_path(d, 1)) for d in docs])
        out = {d: {"document_type": lab, "parse_ok": lab is not None, "raw": r} for d, r, lab in zip(docs, raws, labels)}
    redo = [d for d in docs if not out[d]["parse_ok"] and "constrained" not in out[d]]
    if redo:
        os.environ.setdefault("VLLM_USE_FLASHINFER_SAMPLER", "0")
        from vllm.sampling_params import StructuredOutputsParams
        from inventory import VLLMBackend
        backend = VLLMBackend()
        sp = backend.SamplingParams(temperature=0.0, max_tokens=20, structured_outputs=StructuredOutputsParams(choice=DOC_TYPES))
        msgs = [[{"role": "user", "content": [{"type": "image_pil", "image_pil": model_image(page_image_path(d, 1))},
                                               {"type": "text", "text": PROMPT}]}] for d in redo]
        for d, o in zip(redo, backend.llm.chat(msgs, sp, use_tqdm=False)):
            out[d]["constrained"] = o.outputs[0].text.strip()
            out[d]["document_type"] = out[d]["constrained"] if out[d]["constrained"] in DOC_TYPES else DOC_TYPES[0]
    path.write_text(json.dumps(out, indent=1, ensure_ascii=False))
    counts = pd.Series([v["document_type"] for v in out.values()]).value_counts()
    print(f"{len(docs)} documents, {sum(not v['parse_ok'] for v in out.values())} answered outside the labels and "
          f"asked again with constrained decoding")
    for d in redo:
        print(f"  {d}: {out[d]['raw']} -> {out[d]['document_type']}")
    print(counts.to_string())


def check():
    qa = load_qa()
    pool_docs = set(build_pool(qa)["doc_id"])
    meta = qa.drop_duplicates("doc_id").set_index("doc_id")["doc_type"]
    docs = sorted(d for d in meta.index if d not in pool_docs)
    tmp = FINAL / "doctype_check_pages"   # first pages rendered here, outside the midterm cache
    tmp.mkdir(parents=True, exist_ok=True)
    images = []
    for d in docs:
        path = tmp / f"{d}.jpg"
        if not path.exists():
            with pymupdf.open(MMLB_DOC_DIR / d) as doc:
                render_page(doc[0]).save(path, jpg_quality=JPEG_QUALITY)
        images.append(model_image(path))
    raws, labels = classify(images)
    df = pd.DataFrame({"doc_id": docs, "metadata": [meta[d] for d in docs], "predicted": labels, "raw": raws})
    df.to_csv(FINAL / "doctype_check.csv", index=False)
    acc = (df["metadata"] == df["predicted"]).mean()
    lines = ["# Document-type classifier check", "",
             f"{len(df)} MMLongBench-Doc documents outside the 304-question pool, first page only, prompt fixed "
             f"beforehand. Accuracy against the metadata label: {acc:.3f} ({int(acc * len(df))} of {len(df)}). "
             f"Unparsed: {df['predicted'].isna().sum()}.", "",
             pd.crosstab(df["metadata"], df["predicted"].fillna("unparsed")).to_markdown()]
    (FINAL / "doctype_check.md").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["run", "check"])
    ap.add_argument("--dataset", default="mmlb")
    a = ap.parse_args()
    {"run": run, "check": check}[a.cmd]()
