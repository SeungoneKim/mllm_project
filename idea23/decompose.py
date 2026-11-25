"""Step 1 (GPU): decompose every test question into at most 4 atomic information needs with an open LLM.

  python decompose.py [--limit N]        # writes out/decomp.jsonl, one row per question; resumable

The needs are the sub-queries d_1..d_m of the coverage objective (selection.py) and of the decomposition baseline.
The few-shot examples are written by hand and do not come from MMLongBench-Doc, so nothing is fit to the test set.
A reply that does not parse falls back to the question itself (m = 1), and is counted in the log.

  DECOMP=d2 python decompose.py          # the second prompt (TODO.md P1) -> out/decomp_d2.jsonl

The first prompt leaves 56% of the multi-page questions as one need, and on those coverage picks the same pages as
top-k. They are mostly counting and enumeration, implicit formulas (financial ratios) and comparisons. The second
prompt (SYSTEM_D2, EXAMPLES_D2) adds a rule for each of the three, with new hand-written examples that again do not
come from MMLongBench-Doc. It was written after reading the midterm's failure analysis, which is test data, so its
numbers on the test questions are not a clean held-out result.
"""
import argparse
import json
import os
import re

from common import OUT, load_qa, read_jsonl, test_questions

MODEL = os.environ.get("DECOMP_MODEL", "Qwen/Qwen3-8B")
MAX_NEEDS = 4
BATCH = 32

SYSTEM = """You help a search engine find the pages of a long document (a report, paper, slide deck, brochure, \
guidebook or form) that are needed to answer a question. The engine compares one search query at a time with every \
page, using the page's words and its visual content (text, tables, charts, figures, layout).

Break the question into the distinct pieces of information that must be looked up, and write one short search query \
for each piece.
- One query per separate fact, entity, group, time point or quantity that the answer needs. If the question compares, \
combines, lists, counts or computes over several things, each of them gets its own query.
- If one piece is needed to find another (first identify something, then look up a property of it), write a query \
for each step.
- Each query must stand on its own: repeat the names, dates and terms from the question, and use no pronouns.
- Do not answer the question and do not invent names, numbers or facts that are not in the question.
- Use at most 4 queries. If the question needs a single piece of information, return exactly one query.
Reply with JSON only: {"queries": ["...", "..."]}"""

EXAMPLES = [
    ("What is the difference between the revenue of the Asia segment in 2019 and in 2021?",
     ["revenue of the Asia segment in 2019", "revenue of the Asia segment in 2021"]),
    ("Which city is home to the headquarters of the company that acquired Brightline in 2015?",
     ["company that acquired Brightline in 2015", "headquarters city of the company that acquired Brightline"]),
    ("What percentage of respondents aged 18-29 say they use Instagram?",
     ["percentage of respondents aged 18-29 who use Instagram"]),
    ("List the two warning signs shown in the safety section and the colour of the alarm light.",
     ["warning signs in the safety section", "colour of the alarm light"]),
    ("How many bar charts in the report show data from 2010?",
     ["bar charts showing data from 2010"]),
]


SYSTEM_D2 = SYSTEM.replace("- Use at most 4 queries.", """\
- Counting and listing: if the things to count or list are spread over several parts of the document (several \
years, groups, sections, charts or tables), write one query for each part. If the question does not say which parts, \
write one query for the things themselves and one for the section, table or chart that most likely lists them.
- Formulas: if the answer is a ratio, margin, rate, growth, average, per-share value, difference or total that the \
document may not state directly, write one query for each quantity in its formula, using the names they have in \
reports and financial statements (e.g. "net income", "total shareholders' equity", "total current liabilities").
- Comparisons: if the question compares or ranks things, write one query for each thing compared.
- Use at most 4 queries.""")

EXAMPLES_D2 = EXAMPLES + [
    ("What is the company's return on equity for fiscal year 2022? Round to two decimals.",
     ["net income for fiscal year 2022", "total shareholders' equity for fiscal year 2022"]),
    ("What is the quick ratio of the firm at the end of 2020?",
     ["cash and cash equivalents and accounts receivable at the end of 2020",
      "inventories at the end of 2020", "total current liabilities at the end of 2020"]),
    ("Which of the three regions grew its sales fastest between 2017 and 2019?",
     ["sales by region in 2017", "sales by region in 2019"]),
    ("How many students from each faculty took part in the exchange programme in 2016 and 2017 in total?",
     ["exchange programme participants by faculty in 2016", "exchange programme participants by faculty in 2017"]),
    ("List all the awards the museum has received.",
     ["awards received by the museum", "section of the report listing the museum's awards and recognition"]),
]
# d3 (tables, retrieval side): d2, and each query for a reported quantity also names the statement or table that
# reports it. 37 of the 45 table gold pages that never reach the VLM are financial statements behind a ratio question
# (out/v2_page_fix/table_check.md); the pages are titled by their statement ("CONSOLIDATED BALANCE SHEETS"), which the
# page text channel and the page image can match. The examples are again written by hand.
SYSTEM_D3 = SYSTEM_D2.replace("- Comparisons:", """\
- Where it is reported: if a quantity is normally reported in a financial statement or a standard table, add its \
name to the query (e.g. "net income in the consolidated statements of income", "total assets in the consolidated \
balance sheets", "depreciation and amortization in the consolidated statements of cash flows").
- Comparisons:""")
EXAMPLES_D3 = EXAMPLES + [
    ("What is the company's return on equity for fiscal year 2022? Round to two decimals.",
     ["net income for fiscal year 2022 in the consolidated statements of income",
      "total shareholders' equity for fiscal year 2022 in the consolidated balance sheets"]),
    ("What is the quick ratio of the firm at the end of 2020?",
     ["cash and cash equivalents and accounts receivable at the end of 2020 in the consolidated balance sheets",
      "inventories at the end of 2020 in the consolidated balance sheets",
      "total current liabilities at the end of 2020 in the consolidated balance sheets"]),
    ("What was the free cash flow of the group in 2018?",
     ["net cash provided by operating activities in 2018 in the consolidated statements of cash flows",
      "capital expenditures (purchases of property and equipment) in 2018 in the consolidated statements of cash "
      "flows"]),
    ("Which of the three regions grew its sales fastest between 2017 and 2019?",
     ["sales by region in 2017", "sales by region in 2019"]),
    ("How many students from each faculty took part in the exchange programme in 2016 and 2017 in total?",
     ["exchange programme participants by faculty in 2016", "exchange programme participants by faculty in 2017"]),
    ("List all the awards the museum has received.",
     ["awards received by the museum", "section of the report listing the museum's awards and recognition"]),
]
PROMPTS = {"d1": (SYSTEM, EXAMPLES), "d2": (SYSTEM_D2, EXAMPLES_D2), "d3": (SYSTEM_D3, EXAMPLES_D3)}
VARIANT = os.environ.get("DECOMP", "d1")
OUT_FILE = OUT / ("decomp.jsonl" if VARIANT == "d1" else f"decomp_{VARIANT}.jsonl")


def messages(question):
    system, examples = PROMPTS[VARIANT]
    msgs = [{"role": "system", "content": system}]
    for q, needs in examples:
        msgs += [{"role": "user", "content": f"Question: {q}"},
                 {"role": "assistant", "content": json.dumps({"queries": needs})}]
    msgs.append({"role": "user", "content": f"Question: {question.strip()}"})
    return msgs


def parse(reply, question):
    """-> (needs, ok). Strips a thinking block if the model wrote one."""
    text = re.sub(r"<think>.*?</think>", "", reply, flags=re.S).strip()
    m = re.search(r"\{.*\}", text, re.S)
    try:
        needs = json.loads(m.group())["queries"]
        needs = [str(n).strip() for n in needs if str(n).strip()]
        if needs:
            return needs[:MAX_NEEDS], True
    except (AttributeError, ValueError, KeyError, TypeError):
        pass
    return [question.strip()], False


def main(limit):
    import torch
    from transformers import AutoModelForCausalLM, AutoTokenizer

    qs = test_questions(load_qa())
    out_file = OUT_FILE
    done = {r["qid"] for r in read_jsonl(out_file)}
    todo = qs[~qs.qid.isin(done)].head(limit or None)
    print(f"{len(qs)} test questions, {len(done)} done, {len(todo)} to go", flush=True)
    if todo.empty:
        return

    tok = AutoTokenizer.from_pretrained(MODEL, padding_side="left")
    model = AutoModelForCausalLM.from_pretrained(MODEL, dtype=torch.bfloat16, device_map="cuda").eval()
    OUT.mkdir(parents=True, exist_ok=True)
    failed = 0
    with out_file.open("a") as f:
        rows = list(todo.itertuples())
        for k in range(0, len(rows), BATCH):
            batch = rows[k:k + BATCH]
            prompts = [tok.apply_chat_template(messages(r.question), tokenize=False, add_generation_prompt=True,
                                               enable_thinking=False) for r in batch]
            enc = tok(prompts, return_tensors="pt", padding=True).to(model.device)
            with torch.inference_mode():
                gen = model.generate(**enc, max_new_tokens=200, do_sample=False)
            replies = tok.batch_decode(gen[:, enc["input_ids"].shape[1]:], skip_special_tokens=True)
            for r, reply in zip(batch, replies):
                needs, ok = parse(reply, r.question)
                failed += not ok
                f.write(json.dumps({"qid": int(r.qid), "question": r.question, "needs": needs, "parsed": ok,
                                    "raw": reply}, ensure_ascii=False) + "\n")
            f.flush()
            print(f"decomposed {k + len(batch)}/{len(rows)} (unparsed so far: {failed})", flush=True)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--limit", type=int, default=0, help="first N questions only (smoke test)")
    main(ap.parse_args().limit)
