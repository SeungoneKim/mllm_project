"""v2 step (GPU): a VLM reads the retrieved evidence elements of each question and merges them into atomic facts.

  python aggregate.py [--shard i --nshards n] [--limit N] [--sets multi]
      reads out/<v>/candidates.jsonl (selection.py --candidates), writes out/<v>/aggregate/<model>/facts_<i>.jsonl
      the VLM is the version's agg_model (versions.py), or AGG_MODEL

Each question's candidates are at most 16 elements found by modality-decomposed retrieval (evidence.Elements.
candidates): the best elements of each form for the question and for each need. The VLM sees their crops, each
labelled with an id, its page and its form, and lists the facts that help answer the question:
  {"fact": short statement with the exact values, "evidence": [ids it is read from], "same_as": [ids of regions that
   repeat it], "needs": [numbers of the needs it serves]}
A fact with several evidence ids can only be read from those regions together (jointly necessary evidence); same_as
marks redundant copies. "missing" lists needed information that no region holds. The facts select pages only; the
reader never sees them. The prompt is written by hand; nothing is tuned on the test questions.

What the VLM sees is the version's agg_unit (versions.py):
  element      the candidate crops (v2)
  page         the candidates' whole pages, each standing for its first candidate element (v2_page, v2_page_eq)
  page_boxes   whole pages with the candidate elements boxed in red, so the VLM sees the page and where to look (v3a)
  element_ctx  the crops of v2, each labelled with its page heading and the nearest text (PDF text layer) (v3b)
  page_crops   each candidate page whole at low resolution, followed by its candidate crops (v3c)
Every row records the visual tokens shown, so versions can be compared at equal cost.

Replies cut off at the token limit used to count as unparsed (18 of 310 multi-page questions in v2). parse() now
keeps every fact that was complete before the cut (`salvaged` in the row). Two extra passes work on an earlier run
of the same candidates (the version's agg_base) instead of a new one:
  --reparse   re-reads the base run's raw replies with the current parser (CPU)
  --retry     asks once more, with a simpler prompt, for the questions that still have no fact (GPU)
"""
import argparse
import json
import os
import re
from pathlib import Path

from common import DOC_DIR, OUT, VERSION, VOUT, crop, fit, load_elements, load_qa, read_jsonl, render, zoom
from versions import VERSIONS

MODEL = os.environ.get("AGG_MODEL") or VERSIONS[VERSION].get("agg_model", "Qwen/Qwen3-VL-8B-Instruct")
UNIT = VERSIONS[VERSION].get("agg_unit", "element")  # "page": the control that shows whole candidate pages
AGG = Path(os.environ.get("AGG_OUT", VOUT / "aggregate" / Path(MODEL).name))  # AGG_OUT: smoke tests
PATCH = 32          # Qwen3-VL: one visual token per 32 x 32 pixels
TOKENS_PER_ELEMENT = 640
TOKENS_PER_PAGE = VERSIONS[VERSION].get("page_tokens", 1024)  # page controls: 1,024 as the reader, or the crops' budget
TOKENS_PER_THUMB = VERSIONS[VERSION].get("thumb_tokens", 256)  # page_crops: the low-resolution whole page
TOKENS_PER_ELEMENT = VERSIONS[VERSION].get("element_tokens", TOKENS_PER_ELEMENT)
BATCH = 1 if UNIT.startswith("page") else 2  # whole pages: about 11k visual tokens per question
MAX_NEW = VERSIONS[VERSION].get("max_new", 768)  # v2 runs: 768, which cut off 2-6% of the replies
BASE = VERSIONS[VERSION].get("agg_base")  # --reparse / --retry: the version whose run they build on
CONTEXT_WORDS = (15, 30)  # element_ctx: words of the page heading and of the nearest text
FORM_NAME = {"Text": "text", "Layout": "heading or title", "Table": "table", "Chart": "chart", "Figure": "figure",
             "Page": "whole page", "Thumb": "whole page at low resolution"}
WHAT = {"element": "regions cut from the pages", "page": "pages", "element_ctx": "regions cut from the pages",
        "page_boxes": "pages", "page_crops": "pages and regions cut from them"}
HINT = {"page_boxes": "Red boxes mark the parts of each page the search engine matched best; read the whole page, \
not only the boxes.\n\n",
        "page_crops": "Each page is shown whole at low resolution, followed by close-ups of its most relevant parts; \
an id may refer to a whole page or to a close-up.\n\n",
        "element_ctx": "Each region is labelled with the heading of its page and the text next to it, to show where \
it comes from.\n\n"}

TASK = """Above are {n} {what} of a long document, found by a search engine for the question below. They may be \
relevant or not, and some may repeat each other.

{hint}Question: {question}
Information the question needs:
{needs}

List the facts in these regions that help answer the question.
- A fact is one short statement taken from a region, with its exact numbers, names and units, e.g. "Asia segment \
revenue in 2019: $4.2 billion".
- "evidence": the ids of the regions the fact is read from. Give one id when one region states the fact. Give several \
ids only when the fact can be read only by combining them, e.g. a chart and the separate legend or note that says what \
it shows.
- "same_as": ids of other regions that state the same fact again, or [].
- "needs": the numbers of the needed information that the fact helps with.
- Leave out regions that do not help. Do not answer the question, do not compute, and do not invent facts.
- "missing": needed information that no region provides, as short search queries, or [].
Reply with JSON only: {{"facts": [{{"fact": "...", "evidence": ["R1"], "same_as": [], "needs": [1]}}], "missing": []}}"""

RETRY = """Above are {n} {what} of a long document, found by a search engine for the question below.

{hint}Question: {question}
Information the question needs:
{needs}

Which of these hold any part of the information the question needs, even if they do not answer it alone? For each \
one, say in a few words what it holds, with exact values where there are any, and which needed information it helps \
with. Leave out the ones that do not help. Do not answer the question.
Reply with JSON only: {{"relevant": [{{"id": "R1", "holds": "...", "needs": [1]}}]}}"""


def conversation(question, needs, regions, task=TASK):
    """regions: [(label, page, form, image, element id, context)]"""
    content = []
    for label, page, form, img, _, ctx in regions:
        content += [{"type": "text", "text": f"[{label}] page {page}, {FORM_NAME[form]}{ctx}:"},
                    {"type": "image", "image": img}]
    content.append({"type": "text", "text": task.format(n=len(regions), what=WHAT[UNIT], hint=HINT.get(UNIT, ""),
                                                        question=question.strip(),
                                                        needs="\n".join(f"{j}. {d}" for j, d in enumerate(needs, 1)))})
    return [{"role": "user", "content": content}]


def visual_tokens(regions, patch=PATCH):
    return sum((r[3].width // patch) * (r[3].height // patch) for r in regions)


def extract_json(text):
    """The first JSON object of a reply, by brace counting that respects strings (as idea3_data_analysis/src/llm.py);
    a reply cut off before the object closes is returned as it is, for salvage()."""
    text = re.sub(r"<think>.*?</think>", "", text, flags=re.S).strip()
    fence = re.search(r"```(?:json)?\s*(.*?)(```|$)", text, re.S)
    if fence:
        text = fence.group(1)
    i = text.find("{")
    if i < 0:
        return None
    depth, in_str, esc = 0, False, False
    for j in range(i, len(text)):
        c = text[j]
        if in_str:
            if esc:
                esc = False
            elif c == "\\":
                esc = True
            elif c == '"':
                in_str = False
            continue
        if c == '"':
            in_str = True
        elif c == "{":
            depth += 1
        elif c == "}":
            depth -= 1
            if depth == 0:
                return text[i:j + 1]
    return text[i:]


def loads(text, key):
    """-> (object, salvaged). A cut-off reply keeps the complete objects of its `key` list: the text is cut after
    the last object that closed at the list's depth and the brackets are closed."""
    if text is None:
        return None, False
    for t in (text, re.sub(r",\s*([}\]])", r"\1", text)):
        try:
            return json.loads(t), False
        except ValueError:
            pass
    start = re.search(r'"%s"\s*:\s*\[' % key, text)
    if not start:
        return None, False
    depth, in_str, esc, last = 0, False, False, None
    for j in range(start.end(), len(text)):
        c = text[j]
        if in_str:
            if esc:
                esc = False
            elif c == "\\":
                esc = True
            elif c == '"':
                in_str = False
            continue
        if c == '"':
            in_str = True
        elif c in "{[":
            depth += 1
        elif c in "}]":
            depth -= 1
            if depth == 0 and c == "}":
                last = j
            if depth < 0:
                break
    if last is None:
        return {key: []}, True
    try:
        return json.loads(text[:last + 1] + "]}"), True
    except ValueError:
        return None, False


def parse(reply, labels, m, retry=False):
    """-> (facts with region indices, missing, ok, salvaged). Unknown ids and needs are dropped; a fact without
    evidence too. With `retry` the reply is the RETRY prompt's, whose relevant regions become one fact each."""
    obj, salvaged = loads(extract_json(reply), "relevant" if retry else "facts")
    if not isinstance(obj, dict):
        return [], [], False, False
    if retry:
        obj = {"facts": [{"fact": r.get("holds", ""), "evidence": [r.get("id")], "same_as": [], "needs": r.get("needs", [])}
                         for r in obj.get("relevant", []) if isinstance(r, dict)], "missing": []}
    ids = {l: i for i, l in enumerate(labels)}

    def to_idx(xs):
        out = []
        for x in xs if isinstance(xs, list) else [xs]:
            x = str(x).strip().strip("[]")
            if x in ids and ids[x] not in out:
                out.append(ids[x])
        return out

    facts = []
    for f in obj.get("facts", []) if isinstance(obj, dict) else []:
        if not isinstance(f, dict):
            continue
        ev = to_idx(f.get("evidence", []))
        if not ev:
            continue
        same = [i for i in to_idx(f.get("same_as", [])) if i not in ev]
        needs = []
        for j in f.get("needs", []) if isinstance(f.get("needs"), list) else []:
            try:
                if 1 <= int(j) <= m and int(j) - 1 not in needs:
                    needs.append(int(j) - 1)
            except (TypeError, ValueError):
                pass
        facts.append({"fact": str(f.get("fact", "")).strip(), "evidence": ev, "same_as": same, "needs": needs})
    missing = [str(x) for x in obj.get("missing", [])] if isinstance(obj.get("missing"), list) else []
    return facts, missing, True, salvaged


class VLM:
    def __init__(self):
        import torch
        from transformers import AutoModelForImageTextToText, AutoProcessor
        self.torch = torch
        self.proc = AutoProcessor.from_pretrained(MODEL)
        self.proc.tokenizer.padding_side = "left"
        self.model = AutoModelForImageTextToText.from_pretrained(MODEL, dtype=torch.bfloat16, device_map="auto",
                                                                 attn_implementation="sdpa").eval()

    def generate(self, convs, max_tokens=MAX_NEW):
        inputs = self.proc.apply_chat_template(convs, tokenize=True, add_generation_prompt=True, return_dict=True,
                                               return_tensors="pt", padding=True).to(self.model.device)
        with self.torch.inference_mode():
            out = self.model.generate(**inputs, max_new_tokens=max_tokens, do_sample=False)
        return [t.strip() for t in self.proc.batch_decode(out[:, inputs["input_ids"].shape[1]:],
                                                          skip_special_tokens=True)]


def words(text, n):
    w = " ".join(str(text).split()).split(" ")
    return " ".join(w[:n]) + (" ..." if len(w) > n else "") if w != [""] else ""


def context(els, i):
    """element_ctx: the heading of element i's page (the nearest Layout element above it, else the page's first) and
    the nearest Text element above or below it, from the PDF text layer; "" for scans."""
    e, page = els[i], [x for x in els if x["page"] == els[i]["page"] and x is not els[i]]
    heads = [x for x in page if x["form"] == "Layout" and x.get("text", "").strip()]
    above = [x for x in heads if x["bbox"][3] <= e["bbox"][1] + 2]
    head = max(above, key=lambda x: x["bbox"][3]) if above else (heads[0] if heads else None)
    near = [x for x in page if x["form"] == "Text" and x.get("text", "").strip()]
    gap = lambda x: max(e["bbox"][1] - x["bbox"][3], x["bbox"][1] - e["bbox"][3], 0)
    nxt = min(near, key=gap) if near and e["form"] != "Text" else None
    out = ""
    if head is not None:
        out += f'. Page heading: "{words(head["text"], CONTEXT_WORDS[0])}"'
    if nxt is not None:
        out += f'. Nearby text: "{words(nxt["text"], CONTEXT_WORDS[1])}"'
    return out


def boxed(img, z, boxes, width=3):
    from PIL import ImageDraw
    img = img.copy()
    d = ImageDraw.Draw(img)
    for b in boxes:
        d.rectangle([b[0] * z - 4, b[1] * z - 4, b[2] * z + 4, b[3] * z + 4], outline=(220, 0, 0), width=width)
    return img


def regions_of(doc_id, idx):
    """What the VLM sees for the given candidate elements, labelled R1, R2, ...:
    [(label, page, form, image, element id, context text)]. A whole-page region stands for its first candidate
    element; pages come in order of first appearance."""
    import pymupdf
    els = load_elements(doc_id)
    first = {}
    for i in idx:
        first.setdefault(els[i]["page"], i)
    out = []
    with pymupdf.open(DOC_DIR / doc_id) as doc:
        if UNIT in ("page", "page_boxes"):
            for p in first:
                img = render(doc[p - 1])
                if UNIT == "page_boxes":
                    img = boxed(img, zoom(doc[p - 1]), [els[i]["bbox"] for i in idx if els[i]["page"] == p
                                                        and els[i]["form"] != "Page"])
                out.append((p, "Page", fit(img, TOKENS_PER_PAGE, PATCH), first[p], ""))
        elif UNIT == "page_crops":
            for p in first:
                page = doc[p - 1]
                img, z = render(page), zoom(page)
                out.append((p, "Thumb", fit(img, TOKENS_PER_THUMB, PATCH), first[p], ""))
                out += [(p, els[i]["form"], fit(crop(img, els[i]["bbox"], z), TOKENS_PER_ELEMENT, PATCH), i, "")
                        for i in idx if els[i]["page"] == p and els[i]["form"] != "Page"]
        else:
            crops = {}
            for p in sorted(first):
                page = doc[p - 1]
                img, z = render(page), zoom(page)
                for i in idx:
                    if els[i]["page"] == p:
                        crops[i] = fit(crop(img, els[i]["bbox"], z), TOKENS_PER_ELEMENT, PATCH)
            out = [(els[i]["page"], els[i]["form"], crops[i], i, context(els, i) if UNIT == "element_ctx" else "")
                   for i in idx]
    return [(f"R{n}", *r) for n, r in enumerate(out, 1)]


def to_elements(facts, rg):
    """Region indices -> element ids of the document (a fact read off a page and a crop of it keeps the element
    once)."""
    for fact in facts:
        fact["evidence"] = list(dict.fromkeys(rg[i][4] for i in fact["evidence"]))
        fact["same_as"] = [e for e in dict.fromkeys(rg[i][4] for i in fact["same_as"]) if e not in fact["evidence"]]
    return facts


def reparse():
    """--reparse: the base version's replies, read again with the current parser, into this version's folder.
    Region labels are rebuilt from the stored element order (R1 is the first element of `elements`)."""
    base = OUT / BASE / "aggregate" / Path(MODEL).name
    AGG.mkdir(parents=True, exist_ok=True)
    rows = [r for p in sorted(base.glob("facts_*.jsonl")) for r in read_jsonl(p)]
    m = {r["qid"]: len(r["needs"]) for r in read_jsonl(OUT / BASE / "candidates.jsonl")}  # what the replies saw
    n_fixed = 0
    with (AGG / "facts_reparsed.jsonl").open("w") as f:
        for r in rows:
            labels = [f"R{n}" for n in range(1, len(r["elements"]) + 1)]
            facts, missing, ok, salvaged = parse(r["raw"], labels, m[r["qid"]])
            for fact in facts:
                fact["evidence"] = [r["elements"][i] for i in fact["evidence"]]
                fact["same_as"] = [r["elements"][i] for i in fact["same_as"]]
            n_fixed += ok and not r["parsed"]
            f.write(json.dumps({**r, "facts": facts, "missing": missing, "parsed": ok, "salvaged": salvaged},
                               ensure_ascii=False) + "\n")
    print(f"reparsed {len(rows)} replies of {base}: {n_fixed} that did not parse now do", flush=True)


def main(shard, nshards, sets, limit, retry=False):
    """Aggregate the candidates of every question of the shard; with `retry`, only the questions whose reparsed
    reply has no fact, with the RETRY prompt (written to retry_<shard>.jsonl)."""
    AGG.mkdir(parents=True, exist_ok=True)
    qa = load_qa().set_index("qid")
    cands = [r for r in read_jsonl(VOUT / "candidates.jsonl") if r["set"] in sets]
    todo = [r for i, r in enumerate(sorted(cands, key=lambda r: r["qid"])) if i % nshards == shard]
    prefix = "retry" if retry else "facts"
    done = {r["qid"] for p in AGG.glob(f"{prefix}_*.jsonl") for r in read_jsonl(p)}
    if retry:
        empty = {r["qid"] for r in read_jsonl(AGG / "facts_reparsed.jsonl") if not r["facts"]}
        todo = [r for r in todo if r["qid"] in empty]
    todo = [r for r in todo if r["qid"] not in done][: limit or None]
    print(f"shard {shard}/{nshards}: {len(todo)} questions to {'retry' if retry else 'aggregate'} with {MODEL} "
          f"({UNIT})", flush=True)
    if not todo:
        return
    vlm = VLM()
    with (AGG / f"{prefix}_{shard}.jsonl").open("a") as f:
        for k in range(0, len(todo), BATCH):
            batch = todo[k:k + BATCH]
            convs, regs = [], []
            for r in batch:
                q = qa.loc[r["qid"]]
                rg = regions_of(q.doc_id, r["elements"])
                regs.append(rg)
                convs.append(conversation(q.question, r["needs"], rg, RETRY if retry else TASK))
            for r, rg, reply in zip(batch, regs, vlm.generate(convs)):
                facts, missing, ok, salvaged = parse(reply, [x[0] for x in rg], len(r["needs"]), retry)
                f.write(json.dumps({"qid": r["qid"], "elements": [x[4] for x in rg], "facts": to_elements(facts, rg),
                                    "missing": missing, "parsed": ok, "salvaged": salvaged,
                                    "visual_tokens": visual_tokens(rg), "regions": len(rg), "raw": reply},
                                   ensure_ascii=False) + "\n")
            f.flush()
            print(f"{prefix} {k + len(batch)}/{len(todo)}", flush=True)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--shard", type=int, default=0)
    ap.add_argument("--nshards", type=int, default=1)
    ap.add_argument("--sets", default=VERSIONS[VERSION].get("agg_sets", "multi,control"),
                    help="question sets to aggregate (default: the version's agg_sets)")
    ap.add_argument("--limit", type=int, default=0, help="first N questions of the shard only (smoke test)")
    ap.add_argument("--reparse", action="store_true", help="re-read the agg_base version's replies (CPU)")
    ap.add_argument("--retry", action="store_true", help="ask again for the questions with no fact after --reparse")
    a = ap.parse_args()
    if a.reparse:
        reparse()
    else:
        main(a.shard, a.nshards, a.sets.split(","), a.limit, a.retry)
