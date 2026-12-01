"""Step 6b (CPU, no dependencies): the method-dependent error analysis as one JSON file.

  python error_export.py      # after export.py; writes out/dashboard/errors.json

export.py writes the result tables; this writes what the versions *disagree* about. It reads only the files export.py
already produced (out/dashboard/questions.json), the per-question tables of each version and the v2 diagnostics
(candidates.jsonl, evidence_choices.jsonl), so it runs with the standard library alone.

Rows are per question at the main budget k = 5, with every version's page set, its retrieval outcome and the reader's
answer, plus three v2 diagnostics that say where a loss happened: was the missed page in the candidates the VLM saw,
did the VLM state a fact on it, and is it adjacent to a gold page that was kept (a continuation page).

Four tables look past the versions at what bounds all of them: `budget` (every version at k = 1, 3, 5),
`distractor` (the same questions read with more pages, paired, so the extra pages are the only difference),
`hard` (the questions no selector solves, against the rest), and `ceiling` (what the reader gets wrong from the gold
pages alone).
"""
import collections
import csv
import importlib.util
import itertools
import json
import math
import re
from pathlib import Path

FORMS = ["Text", "Layout", "Table", "Chart", "Figure"]  # the evidence sources of MMLongBench-Doc (common.FORMS)

OUT = Path(__file__).resolve().parent / "out"
DASH = OUT / "dashboard"
MAIN_K = 5

# the one method of each version, in pipeline order, as the dashboard names them
METHODS = [
    ("topk", "Top-k", "baseline", "ColQwen2.5 page score, top 5 (M3DocRAG)"),
    ("coverage", "Coverage", "v0", "greedy set coverage over the question's needs, page scores"),
    ("coverage_mod", "Coverage + forms", "v1", "coverage with a discount for pages without an expected evidence form"),
    ("evidence", "Evidence facts", "v2", "VLM reads candidate element crops, coverage over its facts"),
    ("evidence_pagevlm", "Page facts", "v2_page", "same, but the VLM reads the candidates' whole pages"),
    ("gold", "Gold pages", "ceiling", "the labelled evidence pages, reader upper bound"),
]
SELECTORS = [m for m, *_ in METHODS if m != "gold"]
# the v2 ladder, read from out/v2/analysis/per_question.csv, to split granularity from the VLM
LADDER = ["topk", "coverage", "coverage_mod", "elem_topk", "elem_coverage", "elem_coverage_mod", "evidence"]

# (version, method, label) for the budget curve; each is read from that version's own per-question table
BUDGET_ROWS = [
    ("v0", "topk", "top-k"),
    ("v0", "coverage", "v0 coverage"),
    ("v1", "coverage_mod", "v1 coverage + forms"),
    ("v2", "elem_coverage_mod", "v2 element coverage + forms"),
    ("v2", "evidence", "v2 facts, VLM reads crops"),
    ("v2_page", "evidence", "v2_page facts, VLM reads pages"),
    ("v2_page_eq", "evidence", "v2_page_eq, pages at the crops' budget"),
    ("v2_32b", "evidence", "v2_32b facts, Qwen3-VL-32B on crops"),
]
BUDGET_KS = [1, 3, 5]
SLICES = [("qtype", lambda c: c["qtype"]), ("format", lambda c: c["format"]),
          ("doc_type", lambda c: c["doc_type"]), ("n_gold", lambda c: str(len(c["gold"]))),
          ("n_needs", lambda c: str(len(c["needs"]))), ("stratum", lambda c: c["stratum"]),
          ("combo", lambda c: c["combo"])]
MIN_SLICE = 15  # a slice smaller than this is not reported


def mcnemar(b, c):
    """Two-sided exact McNemar p-value, as analyze.py computes it."""
    n = b + c
    if n == 0:
        return 1.0
    return min(1.0, 2 * sum(math.comb(n, i) for i in range(0, min(b, c) + 1)) / 2 ** n)


def pages(s):
    return [int(x) for x in str(s).split()] if s else []


def fact_list(s):
    """"p3+4: text | p7: text" -> [{"pages": [3, 4], "text": "..."}]"""
    out = []
    for seg in (s or "").split(" | "):
        m = re.match(r"p([\d+]+):\s*(.*)", seg)
        if m:
            out.append({"pages": [int(x) for x in m.group(1).split("+")], "text": m.group(2)})
    return out


def ladder_outcomes(version="v2", k=MAIN_K):
    """{qid: {method: outcome}} at k for the methods inside one version."""
    out = collections.defaultdict(dict)
    with open(OUT / version / "analysis" / "per_question.csv") as f:
        for r in csv.DictReader(f):
            if int(r["k"]) == k and r["method"] in LADDER:
                out[int(r["qid"])][r["method"]] = r["outcome"]
    return out


def v2_diagnostics(k=MAIN_K):
    """Per question: the pages whose crops the VLM saw, and whether its selection fell back for want of a fact."""
    cand, fell = {}, {}
    for line in open(OUT / "v2" / "candidates.jsonl"):
        d = json.loads(line)
        cand[d["qid"]] = d["pages"]
    for line in open(OUT / "v2" / "evidence_choices.jsonl"):
        d = json.loads(line)
        if d["k"] == k:
            fell[d["qid"]] = d["fallback"]
    return cand, fell


def diagnose(r, cand, fell):
    """Why `evidence` missed a gold page that `coverage` had: the three places a page can be lost."""
    gold, got = set(r["gold"]), set(r["evidence"]["pages"])
    missed = sorted(gold - got)
    if not missed:
        return None
    kept = sorted(gold & got)
    seen = set(cand.get(r["qid"], []))
    stated = {p for f in r["facts"] for p in f["pages"]}
    return {
        "missed": missed,
        "adjacent_to_kept": any(abs(m - kk) == 1 for m in missed for kk in kept),
        "in_candidates": bool(missed) and set(missed) <= seen,
        "stated_by_vlm": sorted(set(missed) & stated),
        "no_fact": fell.get(r["qid"], True),
    }


def tags(r, lad):
    """The disagreement classes a question belongs to; the dashboard filters on these."""
    t = []
    comp = lambda m: r[m]["outcome"] == "complete"
    if comp("coverage") and not comp("evidence"):
        t.append("v2_loss")
    if comp("evidence") and not comp("coverage"):
        t.append("v2_gain")
    if comp("coverage") and not comp("topk"):
        t.append("v0_gain")
    if comp("topk") and not comp("coverage"):
        t.append("v0_loss")
    if r["coverage"]["pages"] != r["coverage_mod"]["pages"]:
        t.append("v1_moves_pages")
    if comp("coverage_mod") != comp("coverage"):
        t.append("v1_changes_outcome")
    if comp("evidence_pagevlm") != comp("evidence"):
        t.append("page_vs_crop")
    if not any(comp(m) for m in SELECTORS):
        t.append("all_miss")
    if all(comp(m) for m in SELECTORS):
        t.append("all_complete")
    if any(comp(m) and r[m]["correct"] == "wrong" for m in SELECTORS):
        t.append("read_fails")
    if r["gold"] and r["gold_method"]["correct"] == "wrong":
        t.append("gold_fails")
    # the v2 ladder: does the element granularity alone explain the change, or the VLM's facts?
    l = lad.get(r["qid"], {})
    if ("v2_gain" in t or "v2_loss" in t) and "elem_coverage_mod" in l:
        same = (l["elem_coverage_mod"] == "complete") == comp("evidence")
        t.append("by_granularity" if same else "by_vlm_facts")
    return t


def cases():
    rows = json.load(open(DASH / "questions.json"))
    lad, (cand, fell) = ladder_outcomes(), v2_diagnostics()
    out = []
    for q in rows:
        r = {"qid": q["qid"], "set": q["set"], "stratum": q["stratum"], "qtype": q["qtype"], "combo": q["combo"],
             "doc_type": q["doc_type"], "doc_id": q["doc_id"], "question": q["question"], "answer": str(q["answer"]),
             "format": q["format"], "gold": pages(q["gold"]), "needs": [n for n in q["needs"].split(" | ") if n],
             "facts": fact_list(q.get("facts")), "facts_page": fact_list(q.get("facts_v2_page")),
             "candidates": sorted(cand.get(q["qid"], []))}
        for m, *_ in METHODS:
            key = "gold_method" if m == "gold" else m
            r[key] = {"pages": pages(q.get(f"{m}_pages")), "outcome": q.get(f"{m}_retrieval"),
                      "pred": str(q.get(f"{m}_pred") or ""), "correct": q.get(f"{m}_correct")}
        r["ladder"] = lad.get(q["qid"], {})
        r["diag"] = diagnose(r, cand, fell)
        r["tags"] = tags(r, lad)
        out.append(r)
    return out


def summary(rows):
    out = []
    for s in ["multi", "control", "same_mod", "cross_multi"]:
        sub = [r for r in rows if r["set"] == s or r["stratum"] == s]
        for m, label, version, _ in METHODS:
            key = "gold_method" if m == "gold" else m
            n_ans = sum(1 for r in sub if r[key]["correct"] in ("right", "wrong"))
            out.append({"group": s, "method": m, "label": label, "version": version, "n": len(sub),
                        "complete": round(100 * sum(1 for r in sub if r[key]["outcome"] == "complete") / len(sub), 1)
                        if m != "gold" else 100.0,
                        "acc": round(100 * sum(1 for r in sub if r[key]["correct"] == "right") / max(n_ans, 1), 1)})
    return out


def pairs(rows):
    """Every pair of selectors: how often they pick different pages, and who wins where they differ."""
    out = []
    for s in ["multi", "control"]:
        sub = [r for r in rows if r["set"] == s]
        for i, a in enumerate(SELECTORS):
            for b in SELECTORS[i + 1:]:
                comp = lambda r, m: r[m]["outcome"] == "complete"
                right = lambda r, m: r[m]["correct"] == "right"
                flips = [r for r in sub if right(r, a) != right(r, b)]
                out.append({"group": s, "a": a, "b": b, "n": len(sub),
                            "differ": sum(1 for r in sub if r[a]["pages"] != r[b]["pages"]),
                            "a_ret": sum(1 for r in sub if comp(r, a) and not comp(r, b)),
                            "b_ret": sum(1 for r in sub if comp(r, b) and not comp(r, a)),
                            "a_acc": sum(1 for r in flips if right(r, a)),
                            "b_acc": sum(1 for r in flips if right(r, b)),
                            "flips_same_outcome": sum(1 for r in flips if r[a]["outcome"] == r[b]["outcome"])})
    return out


def funnel(rows):
    """Where a gold page is lost along v2's chain, as a recall at each stage (multi and control separately)."""
    out = []
    for s in ["multi", "control"]:
        sub = [r for r in rows if r["set"] == s]
        gold = sum(len(r["gold"]) for r in sub)
        in_pool = sum(len(set(r["gold"]) & set(r["candidates"])) for r in sub)
        for key, field in [("v2", "facts"), ("v2_page", "facts_page")]:
            stated = sum(len({p for f in r[field] for p in f["pages"]} & set(r["gold"])) for r in sub)
            seen_and_stated = sum(len({p for f in r[field] for p in f["pages"]} & set(r["gold"]) & set(r["candidates"]))
                                  for r in sub)
            out.append({"group": s, "vlm": key, "gold": gold, "in_candidates": in_pool, "stated": stated,
                        "stated_of_seen": seen_and_stated,
                        "selected": sum(len(set(r["gold"]) & set(r["evidence" if key == "v2" else "evidence_pagevlm"]["pages"]))
                                        for r in sub)})
    return out


def read_ceiling(rows):
    """Of the wrong answers a method gives with complete evidence, how many the gold pages also get wrong."""
    out = []
    for s in ["multi", "control"]:
        sub = [r for r in rows if r["set"] == s]
        for m in SELECTORS:
            comp = [r for r in sub if r[m]["outcome"] == "complete"]
            wrong = [r for r in comp if r[m]["correct"] == "wrong"]
            out.append({"group": s, "method": m, "complete": len(comp), "wrong": len(wrong),
                        "gold_also_wrong": sum(1 for r in wrong if r["gold_method"]["correct"] == "wrong")})
    return out


def load_pq(version):
    """{(qid, method, k): row} of one version's per-question table."""
    out = {}
    with open(OUT / version / "analysis" / "per_question.csv") as f:
        for r in csv.DictReader(f):
            out[(int(r["qid"]), r["method"], int(r["k"]))] = r
    return out


def right(r):
    return bool(r) and bool(r["correct"]) and float(r["correct"]) > 0


def answered(r):
    return bool(r) and bool(r["correct"])


def budget(rows, pq):
    """Every version's own method at k = 1, 3, 5 on both sets. The reader ran at each k, so accuracy is comparable
    across budgets, and the gold pages sit under all of them (k = 0)."""
    sets = {c["qid"]: c["set"] for c in rows}
    out = []
    for version, method, label in BUDGET_ROWS:
        try:
            table = pq[version]
        except KeyError:
            continue
        for group in ["multi", "control"]:
            for k in BUDGET_KS:
                sel = [r for (q, m, kk), r in table.items() if m == method and kk == k and sets.get(q) == group]
                ans = [r for r in sel if answered(r)]
                if not sel:
                    continue
                out.append({"group": group, "version": version, "method": method, "label": label, "k": k,
                            "n": len(sel),
                            "complete": round(100 * sum(1 for r in sel if r["outcome"] == "complete") / len(sel), 1),
                            "acc": round(100 * sum(1 for r in ans if right(r)) / len(ans), 1) if ans else None})
    for group in ["multi", "control"]:
        g = {q: r for (q, m, k), r in pq["v0"].items() if m == "gold" and sets.get(q) == group and answered(r)}
        out.append({"group": group, "version": "gold", "method": "gold", "label": "gold pages only", "k": 0,
                    "n": len(g), "complete": 100.0,
                    "acc": round(100 * sum(1 for r in g.values() if right(r)) / len(g), 1)})
    return out


def distractor(rows, pq):
    """What the extra pages cost the reader, paired. Each comparison keeps only questions whose evidence is complete
    at both budgets, so the gold pages are in both page sets and the added pages are the only difference."""
    by_q = {c["qid"]: c for c in rows}
    table = pq["v0"]
    out = []

    def run(group, lo, hi, slice_name=None, slice_fn=None):
        sub = [q for q, c in by_q.items() if c["set"] == group
               and all(table.get((q, "topk", k)) and table[(q, "topk", k)]["outcome"] == "complete"
                       and answered(table[(q, "topk", k)]) for k in (lo, hi))]
        groups = {"all": sub} if slice_fn is None else collections.defaultdict(list)
        if slice_fn is not None:
            for q in sub:
                groups[slice_fn(by_q[q])].append(q)
        for name, qs in sorted(groups.items(), key=lambda x: -len(x[1])):
            if not qs or (slice_fn is not None and len(qs) < MIN_SLICE):
                continue
            w = sum(1 for q in qs if right(table[(q, "topk", lo)]) and not right(table[(q, "topk", hi)]))
            l = sum(1 for q in qs if right(table[(q, "topk", hi)]) and not right(table[(q, "topk", lo)]))
            out.append({"group": group, "lo": lo, "hi": hi, "slice": slice_name or "all", "value": name,
                        "n": len(qs),
                        "acc_lo": round(100 * sum(1 for q in qs if right(table[(q, "topk", lo)])) / len(qs), 1),
                        "acc_hi": round(100 * sum(1 for q in qs if right(table[(q, "topk", hi)])) / len(qs), 1),
                        "lo_only": w, "hi_only": l, "p": round(mcnemar(w, l), 5)})

    run("control", 1, 5)
    run("control", 1, 3)
    run("control", 3, 5)
    run("multi", 3, 5)
    for name, fn in SLICES[:3]:
        run("control", 1, 5, name, fn)
    return out


def hard(rows):
    """The multi-page questions no selector solves, profiled against the ones at least one solves, and
    complete-evidence recall by how many needs the decomposer found and how many pages the question needs."""
    multi = [c for c in rows if c["set"] == "multi"]
    miss = [c for c in multi if "all_miss" in c["tags"]]
    rest = [c for c in multi if "all_miss" not in c["tags"]]
    profile = []
    for name, fn in SLICES:
        keys = {fn(c) for c in multi}
        for key in keys:
            a = sum(1 for c in miss if fn(c) == key)
            b = sum(1 for c in rest if fn(c) == key)
            if a + b < MIN_SLICE:
                continue
            profile.append({"slice": name, "value": key, "miss": a, "rest": b,
                            "miss_pct": round(100 * a / len(miss), 1), "rest_pct": round(100 * b / len(rest), 1),
                            "share_missed": round(100 * a / (a + b), 1)})
    recall = []
    for name, fn in [("n_needs", lambda c: str(len(c["needs"]))), ("n_gold", lambda c: str(len(c["gold"])))]:
        buckets = collections.defaultdict(list)
        for c in multi:
            buckets[fn(c)].append(c)
        for key, g in sorted(buckets.items()):
            if len(g) < 10:
                continue
            row = {"slice": name, "value": key, "n": len(g)}
            for m in SELECTORS:
                row[m] = round(100 * sum(1 for c in g if c[m]["outcome"] == "complete") / len(g), 1)
            recall.append(row)
    overlap = [max((len(set(c["gold"]) & set(c[m]["pages"])) / len(c["gold"]) for m in SELECTORS), default=0)
               for c in miss]
    spans = sorted(max(c["gold"]) - min(c["gold"]) for c in miss)
    spans_rest = sorted(max(c["gold"]) - min(c["gold"]) for c in rest)
    summary = {"n_miss": len(miss), "n_multi": len(multi),
               "mean_best_recall": round(100 * sum(overlap) / len(overlap), 1),
               "zero_overlap": sum(1 for o in overlap if o == 0),
               "median_span": spans[len(spans) // 2], "median_span_rest": spans_rest[len(spans_rest) // 2]}
    return {"profile": profile, "recall": recall, "summary": summary}



LADDER_LABELS = [("topk", "top-k"), ("coverage", "v0 coverage"), ("coverage_mod", "v1 + forms"),
                 ("elem_topk", "element top-k"), ("elem_coverage", "element coverage"),
                 ("elem_coverage_mod", "elem. cov. + forms"), ("evidence", "v2 facts")]


def ladder(rows, version="v2", k=MAIN_K):
    """Every rung inside v2, so that scoring granularity, the form gate and the VLM's facts can be read apart."""
    sets = {c["qid"]: c["set"] for c in rows}
    out = []
    with open(OUT / version / "analysis" / "per_question.csv") as f:
        table = [r for r in csv.DictReader(f) if int(r["k"]) == k]
    for group in ["multi", "control"]:
        for method, label in LADDER_LABELS:
            sel = [r for r in table if r["method"] == method and sets.get(int(r["qid"])) == group]
            ans = [r for r in sel if r["correct"]]
            if not sel:
                continue
            out.append({"group": group, "method": method, "label": label, "n": len(sel),
                        "complete": round(100 * sum(1 for r in sel if r["outcome"] == "complete") / len(sel), 1),
                        "acc": round(100 * sum(1 for r in ans if float(r["correct"]) > 0) / len(ans), 1)
                        if ans else None})
    return out


def baselines(rows, version="v0", k=MAIN_K):
    """The published baselines v0 is compared with, all from the same ColQwen scores."""
    sets = {c["qid"]: c["set"] for c in rows}
    order = [("topk", "top-k"), ("bm25", "BM25"), ("hybrid", "hybrid"), ("mmr", "MMR"),
             ("decomp_rrf", "decompose + RRF"), ("coverage", "v0 coverage")]
    with open(OUT / version / "analysis" / "per_question.csv") as f:
        table = [r for r in csv.DictReader(f) if int(r["k"]) == k]
    # bm25 is scored but never read (versions.py keeps it out of `reader`), so it is absent from per_question.csv
    retrieval = {(r["group"], r["method"]): float(r["complete"])
                 for r in csv.DictReader(open(OUT / version / "retrieval.csv")) if int(r["k"]) == k}
    out = []
    for group in ["multi", "control"]:
        for method, label in order:
            sel = [r for r in table if r["method"] == method and sets.get(int(r["qid"])) == group]
            ans = [r for r in sel if r["correct"]]
            if not sel:
                if (group, method) in retrieval:
                    out.append({"group": group, "method": method, "label": label, "n": None,
                                "complete": retrieval[(group, method)], "acc": None,
                                "wins": None, "losses": None, "p": None})
                continue
            base = {int(r["qid"]): r for r in table if r["method"] == "topk" and sets.get(int(r["qid"])) == group}
            comp = lambda r: r["outcome"] == "complete"
            w = sum(1 for r in sel if comp(r) and not comp(base[int(r["qid"])]))
            l = sum(1 for r in sel if comp(base[int(r["qid"])]) and not comp(r))
            out.append({"group": group, "method": method, "label": label, "n": len(sel),
                        "complete": round(100 * sum(1 for r in sel if comp(r)) / len(sel), 1),
                        "acc": round(100 * sum(1 for r in ans if float(r["correct"]) > 0) / len(ans), 1)
                        if ans else None,
                        "wins": w, "losses": l, "p": round(mcnemar(w, l), 4) if method != "topk" else None})
    return out


def component_quality(rows):
    """How well each added component does its own job, before asking whether the selector can use it. The layout
    detector is the one component with no entry: MMLongBench-Doc has no layout annotation, and the proxy (agreement
    with the per-page forms of page_tags.jsonl) needs the element index segment.py writes outside the repository."""
    read = lambda p: [json.loads(l) for l in open(p)] if p.exists() else []
    multi = [c for c in rows if c["set"] == "multi"]
    nf = {r["qid"]: r for r in read(OUT / "need_forms.jsonl")}
    tags = collections.defaultdict(dict)
    for t in read(OUT / "page_tags.jsonl"):
        tags[t["qid"]][t["page"]] = t["form"]
    pred = lambda c: {x for fj in nf[c["qid"]]["forms"] for x in fj if x != "any"} if c["qid"] in nf else set()
    lab = lambda c: set(c["combo"].split(" + "))

    # expected evidence form, per form, against the benchmark's question-level evidence-source labels
    per_form = []
    for form in FORMS:
        tp = sum(1 for c in multi if form in pred(c) and form in lab(c))
        fp = sum(1 for c in multi if form in pred(c) and form not in lab(c))
        fn = sum(1 for c in multi if form not in pred(c) and form in lab(c))
        prec = tp / (tp + fp) if tp + fp else 0.0
        rec = tp / (tp + fn) if tp + fn else 0.0
        seen = [(c, p) for c in multi for p in c["gold"] if tags.get(c["qid"], {}).get(p) == form]
        per_form.append({"form": form, "labelled": tp + fn, "predicted": tp + fp,
                         "precision": round(100 * prec, 1), "recall": round(100 * rec, 1),
                         "f1": round(100 * 2 * prec * rec / (prec + rec), 1) if prec + rec else 0.0,
                         "gold_pages": len(seen),
                         "page_hit": round(100 * sum(1 for c, _ in seen if form in pred(c)) / len(seen), 1)
                         if seen else None})
    tp_all = sum(len(pred(c) & lab(c)) for c in multi)
    p_all, l_all = sum(len(pred(c)) for c in multi), sum(len(lab(c)) for c in multi)
    # What a predictor that never looks at the question would score. It is held to the same budget as the real
    # one, at most two forms (need_forms.MAX_FORMS): "all five" would win on recall alone and mean nothing.
    const = max((set(a) for n in (1, 2) for a in itertools.combinations(FORMS, n)),
                key=lambda k: 2 * sum(len(k & lab(c)) for c in multi) / (len(k) * len(multi) + l_all))
    const_f1 = 2 * sum(len(const & lab(c)) for c in multi) / (len(const) * len(multi) + l_all)
    page_rows = [(c, p) for c in multi for p in c["gold"] if tags.get(c["qid"], {}).get(p) in FORMS]

    cand = {}
    for line in open(OUT / "v2" / "candidates.jsonl"):
        d = json.loads(line)
        cand[d["qid"]] = set(d["pages"])
    seen_gold = sum(len(set(c["gold"]) & cand.get(c["qid"], set())) for c in multi)
    gold_total = sum(len(c["gold"]) for c in multi)
    stated = lambda field: sum(len({p for f in c[field] for p in f["pages"]} & set(c["gold"]) & cand.get(c["qid"], set()))
                               for c in multi)

    return {
        # Decomposition has no reference decomposition to score against, so the quality figure is functional:
        # do the sub-queries actually rank the evidence first? analyze.decomposition_diagnostics computes it.
        "decomposition": {
            "model": "Qwen3-8B", "n": len(multi),
            "needs_hist": dict(collections.Counter(len(c["needs"]) for c in multi)),
            "single_need_pct": round(100 * sum(1 for c in multi if len(c["needs"]) <= 1) / len(multi), 1),
            **{k: v for k, v in json.loads((OUT / "v0" / "analysis" / "metrics.json").read_text())
               .get("decomposition", {}).items()
               if k in ("gold_pages_ranked_first_by_some_need_pct", "all_gold_ranked_first_by_needs_pct",
                        "question_top1_in_gold_pct")},
        },
        "expected_form": {
            "model": "Qwen3-8B", "n": len(multi),
            "unparsed": sum(1 for c in multi if c["qid"] in nf and not nf[c["qid"]]["parsed"]),
            "any_pct": round(100 * sum(1 for c in multi if not pred(c)) / len(multi), 1),
            "exact_set_pct": round(100 * sum(1 for c in multi if pred(c) == lab(c)) / len(multi), 1),
            "hits_a_label_pct": round(100 * sum(1 for c in multi if pred(c) & lab(c)) / len(multi), 1),
            "covers_all_labels_pct": round(100 * sum(1 for c in multi if lab(c) <= pred(c)) / len(multi), 1),
            "micro_precision": round(100 * tp_all / p_all, 1), "micro_recall": round(100 * tp_all / l_all, 1),
            "micro_f1": round(100 * 2 * tp_all / (p_all + l_all), 1),
            "constant_baseline": " + ".join(sorted(const)), "constant_baseline_f1": round(100 * const_f1, 1),
            "gold_page_form_predicted_pct": round(
                100 * sum(1 for c, p in page_rows if tags[c["qid"]][p] in pred(c)) / len(page_rows), 1)
            if page_rows else None,
            "per_form": per_form,
        },
        "form_detection": {"model": "PP-DocLayoutV3 + Docling figure classifier", "measured": False,
                           "why": "no layout ground truth in MMLongBench-Doc; the page-level proxy needs the "
                                  "element index from $IDEA23_CACHE, which is not in the repository"},
        "granularity": {"model": "ColQwen2.5 on element crops",
                        "gold_pages_in_candidate_pool_pct": round(100 * seen_gold / gold_total, 1),
                        "all_gold_in_pool_pct": round(
                            100 * sum(1 for c in multi if set(c["gold"]) <= cand.get(c["qid"], set())) / len(multi), 1)},
        "vlm_facts": {"model": "Qwen3-VL-8B",
                      "no_fact_pct": round(100 * sum(1 for c in multi if not c["facts"]) / len(multi), 1),
                      "facts_per_question": round(sum(len(c["facts"]) for c in multi) / len(multi), 2),
                      "fact_recall_of_seen_gold_pct": round(100 * stated("facts") / seen_gold, 1),
                      "fact_recall_whole_pages_pct": round(100 * stated("facts_page") / seen_gold, 1)},
    }


def failure_split(rows):
    """Where a method's wrong answers come from. The split is by what the same reader does with the gold pages,
    which is the line between a question some retriever could still win and one the reader simply cannot answer:

        answered right
        wrong, right with gold pages    the reachable ones; split again by whether the selector had the evidence
                                        (so the extra pages are what broke it) or missed it
        wrong even with gold pages      perfect retrieval would change nothing

    The three add up to the question count."""
    out = []
    for group in ["multi", "control"]:
        sub = [c for c in rows if c["set"] == group and c["gold_method"]["correct"]]
        for m in SELECTORS:
            ok = [c for c in sub if c[m]["correct"] == "right"]
            wrong = [c for c in sub if c[m]["correct"] == "wrong"]
            fixable = [c for c in wrong if c["gold_method"]["correct"] == "right"]
            out.append({"group": group, "method": m, "n": len(sub),
                        "right": len(ok),
                        "wrong_gold_right": len(fixable),
                        "wrong_gold_right_had_evidence": sum(1 for c in fixable if c[m]["outcome"] == "complete"),
                        "wrong_gold_right_missed_evidence": sum(1 for c in fixable
                                                                if c[m]["outcome"] != "complete"),
                        "wrong_gold_wrong": len(wrong) - len(fixable)})
    return out


def missed_by_form(rows):
    """Which evidence modality each selector drops. One row per (method, form): the gold pages of that form on
    multi-page questions and how many the method missed. The form of a gold page comes from tag_pages.py
    (out/page_tags.jsonl), where the reader names the modality the evidence takes on that page."""
    tags = collections.defaultdict(dict)
    if not (OUT / "page_tags.jsonl").exists():
        return []
    for t in (json.loads(l) for l in open(OUT / "page_tags.jsonl")):
        tags[t["qid"]][t["page"]] = t["form"]
    out = []
    for group in ["multi"]:
        sub = [c for c in rows if c["set"] == group]
        for m in SELECTORS:
            for form in FORMS:
                pages = [(c, p) for c in sub for p in c["gold"]
                         if tags.get(c["qid"], {}).get(p) == form]
                if len(pages) < 20:
                    continue
                missed = sum(1 for c, p in pages if p not in c[m]["pages"])
                out.append({"group": group, "method": m, "form": form, "pages": len(pages), "missed": missed,
                            "missed_pct": round(100 * missed / len(pages), 1)})
    return out


def reasoning(rows):
    """The reasoning-reader ablation: the same page sets answered by a reader that reasons before answering
    (out/reader_cot, step 4b). It was run for top-k, v0 coverage and the gold pages only, so v1 and v2 are absent:
    their page sets are mostly not in that cache (v1 289 of 310, v2 108), and scoring the covered part would be
    scoring the subset where they agree with v0."""
    cot_dir = OUT / "reader_cot"
    if not cot_dir.exists():
        return []
    spec = importlib.util.spec_from_file_location("idea5_score", OUT.parent.parent / "idea5" / "score.py")
    scorer = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(scorer)
    cot = {}
    for p in sorted(cot_dir.glob("answers_*.jsonl")):
        for r in (json.loads(l) for l in open(p)):
            cot[(r["qid"], tuple(sorted(r["pages"])))] = r["pred"]
    out = []
    for m in ["topk", "coverage", "gold_method"]:
        paired = []
        for c in rows:
            if c["set"] != "multi" or not c[m]["correct"]:
                continue
            key = (c["qid"], tuple(sorted(c["gold"] if m == "gold_method" else c[m]["pages"])))
            if key not in cot:
                continue
            got = scorer.score(c["answer"], cot[key], c["format"]) > 0  # score(gt, pred, fmt)
            paired.append((c[m]["correct"] == "right", got))
        if len(paired) < 100:  # the cache does not hold this method's page sets
            continue
        w = sum(1 for short, reason in paired if reason and not short)
        l = sum(1 for short, reason in paired if short and not reason)
        out.append({"method": "gold" if m == "gold_method" else m, "n": len(paired),
                    "short": round(100 * sum(1 for s, _ in paired if s) / len(paired), 1),
                    "reasoning": round(100 * sum(1 for _, r in paired if r) / len(paired), 1),
                    "wins": w, "losses": l, "p": round(mcnemar(w, l), 4)})
    return out


def component_ablation(rows):
    """Does a component's own failure explain the failure of the version that adds it?

    Each version adds one input to the selector (the rows of the pipeline-comparison table). For each of them the
    questions are split by whether that input did its job, and the version is compared with the version below it
    inside each split. A component that matters shows a large delta where it worked and none where it did not.
    The quality of the layout detector cannot be split on here: it needs the element index, which segment.py writes
    to $IDEA23_CACHE and which is not in the repository.
    """
    read = lambda p: [json.loads(l) for l in open(p)] if p.exists() else []
    forms = {r["qid"]: r for r in read(OUT / "need_forms.jsonl")}
    tags = collections.defaultdict(dict)
    for t in read(OUT / "page_tags.jsonl"):
        tags[t["qid"]][t["page"]] = t["form"]
    multi = [c for c in rows if c["set"] == "multi"]

    def predicted(c):
        f = forms.get(c["qid"])
        return {x for fj in f["forms"] for x in fj if x != "any"} if f else set()

    def labelled(c):
        return set(c["combo"].split(" + "))

    def gold_page_forms(c):
        g = [tags[c["qid"]][p] for p in c["gold"] if p in tags.get(c["qid"], {}) and tags[c["qid"]][p] in FORMS]
        return None if not g else sum(1 for f in g if f in predicted(c)) / len(g)

    def fact_pages(c):
        return {p for f in c["facts"] for p in f["pages"]}

    def outcome(c, method):
        return (c[method]["outcome"] if method in c else c["ladder"].get(method)) == "complete"

    out = []

    def add(component, question, base, new, splits, level="page"):
        for label, group in splits:
            if not group:
                continue
            w = sum(1 for c in group if outcome(c, new) and not outcome(c, base))
            l = sum(1 for c in group if outcome(c, base) and not outcome(c, new))
            out.append({"component": component, "question": question, "base": base, "new": new, "level": level,
                        "split": label, "n": len(group),
                        "base_complete": round(100 * sum(1 for c in group if outcome(c, base)) / len(group), 1),
                        "new_complete": round(100 * sum(1 for c in group if outcome(c, new)) / len(group), 1),
                        "wins": w, "losses": l, "p": round(mcnemar(w, l), 4)})

    add("decomposition", "did the question split into several needs?", "topk", "coverage",
        [("one need, no split", [c for c in multi if len(c["needs"]) <= 1]),
         ("two or more needs", [c for c in multi if len(c["needs"]) >= 2])])

    add("expected form", "did the predicted forms match the labelled evidence sources?", "coverage", "coverage_mod",
        [("no labelled source predicted", [c for c in multi if not (predicted(c) & labelled(c))]),
         ("some predicted", [c for c in multi if (predicted(c) & labelled(c)) and not labelled(c) <= predicted(c)]),
         ("every labelled source predicted", [c for c in multi if labelled(c) <= predicted(c)])])

    add("expected form", "did the prediction match the form actually on each gold page?", "coverage", "coverage_mod",
        [("predicts the form of no evidence page", [c for c in multi if gold_page_forms(c) == 0]),
         ("predicts the form of some evidence pages", [c for c in multi if gold_page_forms(c) not in (None, 0, 1)]),
         ("predicts the form of every evidence page", [c for c in multi if gold_page_forms(c) == 1])])

    # The one split Idea 3 predicts: the gate should pay off where the evidence spans modalities. The stratum is
    # a benchmark label, so unlike the VLM's own output it is decided before any version runs.
    add("modality", "does the gate help where the evidence spans modalities?", "coverage", "coverage_mod",
        [("evidence in one modality", [c for c in multi if c["stratum"] == "same_mod"]),
         ("evidence across modalities", [c for c in multi if c["stratum"] == "cross_multi"])])

    add("expected form", "the same gate one level down, over elements", "elem_coverage", "elem_coverage_mod",
        [("all multi-page questions", multi),
         ("every labelled source predicted", [c for c in multi if labelled(c) <= predicted(c)])], level="element")

    add("granularity", "element scores alone, no forms and no VLM", "coverage", "elem_coverage",
        [("all multi-page questions", multi)], level="element")

    add("granularity", "did every evidence page reach the VLM in the candidates?", "coverage", "evidence",
        [("an evidence page never reaches the VLM",
          [c for c in multi if not set(c["gold"]) <= set(c["candidates"])]),
         ("every evidence page reaches the VLM",
          [c for c in multi if set(c["gold"]) <= set(c["candidates"])])],
        level="element")

    add("vlm facts", "what did the VLM state, and where?", "coverage", "evidence",
        [("no fact at all", [c for c in multi if not c["facts"]]),
         ("facts, none on a gold page", [c for c in multi if c["facts"] and not fact_pages(c) & set(c["gold"])]),
         ("facts on some gold pages", [c for c in multi if c["facts"] and (fact_pages(c) & set(c["gold"]))
                                       and not set(c["gold"]) <= fact_pages(c)]),
         ("facts on every gold page", [c for c in multi if c["facts"] and set(c["gold"]) <= fact_pages(c)])],
        level="element")
    return out


def ceiling(rows):
    """What the reader gets right from the gold pages alone, by slice: the headroom no selector can reach."""
    out = []
    for group in ["multi", "control"]:
        sub = [c for c in rows if c["set"] == group and c["gold_method"]["correct"]]
        out.append({"group": group, "slice": "all", "value": "every question", "n": len(sub),
                    "acc": round(100 * sum(1 for c in sub if c["gold_method"]["correct"] == "right") / len(sub), 1)})
        for name, fn in SLICES:
            buckets = collections.defaultdict(list)
            for c in sub:
                buckets[fn(c)].append(c)
            for key, g in buckets.items():
                if len(g) < MIN_SLICE:
                    continue
                out.append({"group": group, "slice": name, "value": key, "n": len(g),
                            "acc": round(100 * sum(1 for c in g if c["gold_method"]["correct"] == "right") / len(g), 1)})
    return out


def main():
    rows = cases()
    pq = {v: load_pq(v) for v in ["v0", "v1", "v2", "v2_page", "v2_page_eq", "v2_32b"]
          if (OUT / v / "analysis" / "per_question.csv").exists()}
    data = {"meta": {"k": MAIN_K, "n": len(rows), "methods": [dict(zip(["id", "label", "version", "rule"], m))
                                                              for m in METHODS]},
            "summary": summary(rows), "pairs": pairs(rows), "funnel": funnel(rows),
            "read_ceiling": read_ceiling(rows), "budget": budget(rows, pq), "distractor": distractor(rows, pq),
            "hard": hard(rows), "ceiling": ceiling(rows), "ablation": component_ablation(rows),
            "failure_split": failure_split(rows), "missed_by_form": missed_by_form(rows),
            "reasoning": reasoning(rows), "ladder": ladder(rows), "baselines": baselines(rows),
            "component_quality": component_quality(rows), "cases": rows}
    DASH.mkdir(parents=True, exist_ok=True)
    (DASH / "errors.json").write_text(json.dumps(data, ensure_ascii=False))
    counts = collections.Counter(t for r in rows for t in r["tags"])
    print(f"errors.json: {len(rows)} questions; " + ", ".join(f"{k} {v}" for k, v in counts.most_common()))


if __name__ == "__main__":
    main()
