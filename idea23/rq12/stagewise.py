"""RQ2 P0.6 (CPU): trace every gold page of the multi-page questions through the pipeline, on both benchmarks with the
same configuration (v2_page_tab_nr, selector evidence_cont_tab0.25, k = 5, Qwen3-VL-8B reasoning reader).

  python rq12/stagewise.py      # writes rq12/out/<bench>/stagewise.jsonl (one row per question) and
                                # rq12/out/stagewise.md

Stages per gold page: raw ColQwen2.5 rank; in the VLM's candidate pages; the VLM states at least one fact citing the
page ("fact on page"; whether the fact is correct is not checked here); selected among the 5 pages. Per question: the
first stage at which a gold page is lost, and whether the reader's answer is right.
"""
import os
import subprocess
import sys
from pathlib import Path

import pandas as pd

HERE = Path(__file__).resolve().parent
IDEA23 = HERE.parent
VERSION, METHOD, K = "v2_page_tab_nr", "evidence_cont_tab0.25", 5
READER = "reader_cot_qwen3vl8b"

def code(VERSION):
    return f"""
import sys, json; sys.path.insert(0, {str(IDEA23)!r})
import pandas as pd
from common import OUT, load_qa, test_questions, read_jsonl, load_elements, answer_scorer
from compare import is_dev
qs = test_questions(load_qa()); qs = qs[qs.set == "multi"].set_index("qid")
cands = {{r["qid"]: set(r["pages"]) for r in read_jsonl(OUT / "{VERSION}" / "candidates.jsonl")}}
us = pd.read_pickle(OUT / "{VERSION}" / "unit_scores.pkl")
sel = {{r["qid"]: set(r["pages"]) for r in read_jsonl(OUT / "{VERSION}" / "selections.jsonl")
       if r["method"] == "{METHOD}" and r["k"] == {K}}}
topk = {{r["qid"]: set(r["pages"]) for r in read_jsonl(OUT / "{VERSION}" / "selections.jsonl")
        if r["method"] == "topk" and r["k"] == {K}}}
raw = pd.read_pickle(OUT / "scores_d3.pkl")["q"]
sc = answer_scorer()
ans = {{}}
for p in sorted((OUT / "{READER}").glob("answers_*.jsonl")):
    for r in read_jsonl(p):
        ans[(r["qid"], tuple(sorted(r["pages"])))] = r.get("pred")
needs = {{r["qid"]: len(r["needs"]) for r in read_jsonl(OUT / "decomp_d3.jsonl")}}
rows = []
for qid, q in qs.iterrows():
    els = load_elements(q.doc_id)
    fp = set()
    f = us.get(qid)
    if f is not None:
        for x in f["facts"]:
            fp |= {{els[i]["page"] for i in x["evidence"] + x["same_as"]}}
    order = list(pd.Series(raw[qid]).rank(ascending=False, method="first").astype(int))
    def correct(pages):
        pred = ans.get((qid, tuple(sorted(pages))))
        return None if pred is None else float(sc.score(q.answer, pred, q.answer_format) > 0)
    g = list(q.gold)
    rows.append(dict(qid=int(qid), doc_id=q.doc_id, split="dev" if is_dev(q.doc_id) else "test", n_gold=len(g),
                     doc_pages=int(q.doc_pages), m=needs.get(qid), combo=q.combo, answer_format=q.answer_format,
                     gold=g, rank=[order[p - 1] for p in g], in_cand=[p in cands[qid] for p in g],
                     fact=[p in fp for p in g], selected=[p in sel[qid] for p in g], topk_sel=[p in topk[qid] for p in g],
                     n_fact_pages=len(fp), has_facts=f is not None,
                     correct=correct(sel[qid]), correct_topk=correct(topk[qid]), correct_gold=correct(g)))
sys.stdout.write(pd.DataFrame(rows).to_json(orient="records", lines=True))
"""


def load(bench, version=VERSION):
    env = {**os.environ, "IDEA23_BENCH": bench}
    res = subprocess.run([sys.executable, "-c", code(version)], env=env, capture_output=True, text=True)
    if res.returncode:
        raise SystemExit(res.stderr[-3000:])
    df = pd.read_json(__import__("io").StringIO(res.stdout), lines=True)
    (HERE / "out" / bench).mkdir(parents=True, exist_ok=True)
    name = "stagewise.jsonl" if version == VERSION else f"stagewise_{version}.jsonl"
    df.to_json(HERE / "out" / bench / name, orient="records", lines=True)
    return df


def stage(r):
    if all(r.selected):
        return "complete"
    if not all(r.in_cand):
        return "a gold page never reaches the candidates"
    if not all(r.fact):
        return "all in candidates, a gold page gets no fact"
    return "every gold page has a fact, one is not selected"


def main():
    lines = ["# Stage-wise trace of gold evidence (written by rq12/stagewise.py)", "",
             f"Configuration on both benchmarks: {VERSION}, selector {METHOD}, k = {K}, reader Qwen3-VL-8B reasoning "
             f"first ({READER}). Multi-page questions only. 'Fact on page' means the VLM cites the page in at least one "
             "fact; whether that fact is correct is not checked here.", ""]
    rows, fail = [], []
    runs = [(b, VERSION) for b in ("mmlb", "longdocurl")]
    runs += [(b, "v2_page_hyb") for b in ("mmlb", "longdocurl")
             if (IDEA23 / ("out" if b == "mmlb" else f"out_{b}") / "v2_page_hyb" / "unit_scores.pkl").exists()]
    for bench, version in runs:
        df = load(bench, version)
        pg = df[["qid", "rank", "in_cand", "fact", "selected", "topk_sel"]].explode(
            ["rank", "in_cand", "fact", "selected", "topk_sel"])
        for c in ("in_cand", "fact", "selected", "topk_sel"):
            pg[c] = pg[c].astype(bool)
        pg["rank"] = pg["rank"].astype(int)
        cc = df.in_cand.map(all)
        comp = df.selected.map(all)
        fact_all = df.fact.map(all)
        df["stage"] = df.apply(stage, axis=1)
        known = df.correct.notna()
        rows.append({
            "benchmark": f"{bench} {version}", "questions": len(df), "gold pages": len(pg),
            "median doc pages": df.doc_pages.median(),
            "gold pages, median raw ColQwen rank": pg["rank"].median(),
            "gold pages ranked > 20 (%)": 100 * (pg["rank"] > 20).mean(),
            "top-k complete@5 (%)": 100 * df.topk_sel.map(all).mean(),
            "candidate-complete (%)": 100 * cc.mean(),
            "gold pages in candidates (%)": 100 * pg.in_cand.mean(),
            "fact on gold page | in candidates (%)": 100 * pg[pg.in_cand].fact.mean(),
            "all gold pages have a fact | candidate-complete (%)": 100 * fact_all[cc].mean(),
            "facts on non-gold candidate pages per question": (df.n_fact_pages - df.fact.map(sum)).mean(),
            "selected | fact on gold page (%)": 100 * pg[pg.fact].selected.mean(),
            "selected | in candidates, no fact (%)": 100 * pg[pg.in_cand & ~pg.fact].selected.mean(),
            "complete@5 | candidate-complete (%)": 100 * comp[cc].mean(),
            "complete@5 (%)": 100 * comp.mean(),
            "reader answers cached": int(known.sum()),
            "accuracy | complete (%)": 100 * df[known & comp].correct.mean(),
            "accuracy | incomplete (%)": 100 * df[known & ~comp].correct.mean(),
            "accuracy, gold pages (%)": 100 * df.correct_gold.mean(),
        })
        f = df.stage.value_counts(normalize=True).mul(100).round(1)
        wrong_complete = 100 * (comp & known & (df.correct == 0)).sum() / len(df)
        fail.append({"benchmark": f"{bench} {version}", **f.to_dict(), "complete but wrong answer (% of all)": round(wrong_complete, 1)})
    t = pd.DataFrame(rows).set_index("benchmark").T
    lines += ["## Stages", "", t.to_markdown(floatfmt=".1f"), "", "## Where each question is lost (% of multi-page questions)",
              "", pd.DataFrame(fail).set_index("benchmark").T.to_markdown(floatfmt=".1f"), ""]
    (HERE / "out" / "stagewise.md").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
