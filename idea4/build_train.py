"""Final phase: rewards of the rollouts, the Gate 1 statistics, and the rejection-sampling training set.

  python build_train.py --dataset longdocurl [--delta 0.05] [--w 1.0]
  python build_train.py --dataset longdocurl --no-gate   # v2 "words only": target = y* with render = true for every
      # question (no do-not-draw targets); writes {rows,sft}_spec_nogate.jsonl only. Added 2026-11-13 after v1's gate
      # collapsed to never-draw (the draw label depends on the question-only rank, which the proposer cannot see).
      # reads out/final/longdocurl/rollouts/{id_map.csv, samples_spec.jsonl, samples_hyde.jsonl, scores.jsonl}
      # writes out/final/longdocurl/rollouts/{rewards.csv, reward_stats.md}
      #        out/final/train/{rows_spec.jsonl, sft_spec.jsonl, rows_hyde.jsonl, sft_hyde.jsonl} and the same in out/final/dev/

Reward (plan, Section 2): fused score z(s(q, x)) + w * z(s(spec, x)) over the pages of the document; r = RR of the
best-ranked gold page with the fused score minus its RR with the question alone. The dense margin is the best gold
fused z-score minus the best non-gold fused z-score. Only the reward uses the gold pages.

Target per question (rejection sampling over the greedy spec and the K samples):
  y* = argmax r (ties: larger margin, then lower k). If r(y*) > delta: target y* with render = true.
  Otherwise render = false, with the best type-correct spec. If no spec has a correct type, y* with the type set from
  the gold label; for a Figure label that is "chart" when the inventory lists a chart but no figure on the gold
  page, else "figure" (André, 2026-11-13: chart or figure both count as correct for a Figure label).
HyDE control (main table row 5): the target is the passage with the largest r (no draw decision).
The prompt of each training row is exactly the prompt the proposer saw (proposer.PROMPT or hyde.PROMPT + the item).
"""
import argparse
import json
from collections import defaultdict

import numpy as np
import pandas as pd

from analyze_B import rank_of, z
from common import DATASET, DATASETS, FINAL, OUT
from rollout import RDIR, RENDER_DIR, hyde_prompt, load_ids, load_items, score_files, spec_prompt

OK_TYPES = {"text": {"text"}, "table": {"table"}, "figure": {"chart", "figure"}, "layout": {"layout"}}
DELTAS = [0.0, 0.02, 0.05, 0.1, 0.2]


def best_rr(scores, gold_pages):
    return 1.0 / min(rank_of(scores, p - 1) for p in gold_pages)


def margin(scores, gold_pages):
    g = [p - 1 for p in gold_pages]
    rest = np.delete(scores, g)
    return float(scores[g].max() - rest.max()) if len(rest) else 0.0


def load_scores():
    sc = defaultdict(dict)
    for path in score_files():
        for line in path.open():
            r = json.loads(line)
            sc[r["rid"]][r["variant"]] = np.array(r["scores"])
    return sc


def gold_figure_type(inv_pages, doc_id, gold_pages):
    types = set()
    for p in gold_pages:
        r = inv_pages.get((doc_id, p))
        if r and r["parse_ok"]:
            types |= {e["type"] for e in r["parsed"]["elements"]}
    return "chart" if "chart" in types and "figure" not in types else "figure"


def item_rewards(ids, sc, samples, variant, w):
    """One row per (rid, k) with rr_q, rr_fused, margin, r."""
    rows = []
    for rid, r in ids.iterrows():
        v = sc.get(rid)
        if not v or "q_text" not in v:
            continue
        gold = r["ev_pages"]
        zq = z(v["q_text"])
        rr_q = best_rr(zq, gold)
        for k, s in samples.get(rid, {}).items():
            key = f"{variant}:{k}"
            if key not in v and k != 0:
                continue
            # a greedy spec the renderer could not draw counts as not drawn (fused = question alone)
            fused = zq + w * z(v[key]) if key in v else zq
            rr_f = best_rr(fused, gold)
            rows.append({"rid": rid, "k": k, "split": r["split"], "gold_type": r["gold_type"],
                         "single_page": r["single_page"], "task_tag": r["task_tag"], "question_type": r["question_type"],
                         "parse_ok": s["parse_ok"], "type": s.get("type"), "render": s.get("render"),
                         "type_ok": bool(set([s.get("type")]) & set().union(*[OK_TYPES[t] for t in r["gold_types"]]))
                         if "type" in s else None,
                         "rr_q": rr_q, "rr_fused": rr_f, "r": rr_f - rr_q, "margin": margin(fused, gold)})
    return pd.DataFrame(rows)


def pick(g):
    return g.sort_values(["r", "margin", "k"], ascending=[False, False, True]).iloc[0]


def stats_lines(R, name, delta, samples, ids):
    """Unparsed samples have no score and are not in R, so the sampled parse rate is read from the samples."""
    parse_rate = {sp: np.mean([x["parse_ok"] for rid, ks in samples.items() if ids.loc[rid, "split"] == sp
                               for k, x in ks.items() if k > 0]) for sp in ["train", "dev"]}
    lines = [f"## {name}", ""]
    for split in ["train", "dev"]:
        S = R[R["split"] == split]
        if S.empty:
            continue
        valid = S[S["parse_ok"] | (S["k"] == 0)]
        greedy = S[S["k"] == 0].set_index("rid")
        best = valid.groupby("rid").apply(pick, include_groups=False)
        n = len(greedy)
        lines += [f"### {split} ({n} questions)", "",
                  f"- MRR question alone: {greedy['rr_q'].mean():.3f}",
                  f"- MRR question + greedy (prompted Qwen, always fused, w as given): {greedy['rr_fused'].mean():.3f} "
                  f"(mean r {greedy['r'].mean():+.3f}; up {int((greedy['r'] > 0).sum())}, same {int((greedy['r'] == 0).sum())}, "
                  f"down {int((greedy['r'] < 0).sum())})",
                  f"- MRR question + best of greedy and K samples (selected with gold, an upper bound): "
                  f"{best['rr_fused'].mean():.3f}",
                  f"- Mean gain of best-of-K over greedy, in r: {(best['r'] - greedy.loc[best.index, 'r']).mean():+.3f}; "
                  f"best-of-K beats greedy on {int((best['r'] > greedy.loc[best.index, 'r']).sum())} of {n} questions",
                  f"- Mean r over all parsed samples: {valid['r'].mean():+.3f}; parse rate of sampled outputs "
                  f"{parse_rate[split]:.3f}; greedy parse rate {greedy['parse_ok'].mean():.3f}", ""]
        if "type_ok" in S and S["type_ok"].notna().any():
            lines.append(f"- Type accuracy: greedy {greedy['type_ok'].mean():.3f}; share of questions where some spec "
                         f"has a correct type {valid.groupby('rid')['type_ok'].any().mean():.3f}")
            lines.append("")
        lines += ["| delta | share r(y*) > delta (draw) | share d = 0 |", "|---|---|---|"]
        for d in DELTAS:
            share = (best["r"] > d).mean()
            lines.append(f"| {d}{' (used)' if d == delta else ''} | {share:.3f} | {1 - share:.3f} |")
        by = pd.DataFrame({"q": greedy["rr_q"], "greedy": greedy["rr_fused"], "best": best["rr_fused"],
                           "draw": best["r"] > delta, "gold_type": greedy["gold_type"]})
        t = by.groupby("gold_type").agg(n=("q", "size"), mrr_q=("q", "mean"), mrr_greedy=("greedy", "mean"),
                                        mrr_best=("best", "mean"), draw_share=("draw", "mean")).round(3)
        lines += ["", "Per gold type:", "", t.to_markdown(), ""]
        sp = greedy[greedy["single_page"] & (greedy["gold_type"] != "several")]
        lines += [f"Single page, one type ({len(sp)} questions, the midterm's setting): MRR question {sp['rr_q'].mean():.3f}, "
                  f"question + greedy {sp['rr_fused'].mean():.3f}.", ""]
    return lines


def write_spec_rows(ids, items, specs, R, inv_pages, delta, gate=True):
    out = {"train": [], "dev": []}
    for rid, g in R.groupby("rid"):
        r = ids.loc[rid]
        valid = g[g["parse_ok"] | (g["k"] == 0)]
        ystar = pick(valid)
        draw = bool(ystar["r"] > delta) or not gate
        chosen, type_from_gold = ystar, False
        if not draw and not ystar["type_ok"]:
            ok = valid[valid["type_ok"].astype(bool)]
            if len(ok):
                chosen = pick(ok)
            else:
                type_from_gold = True
        s = specs[rid][int(chosen["k"])]
        t, spec = s["type"], dict(s["spec"])
        if type_from_gold:
            gt = r["gold_types"][0]
            t = gold_figure_type(inv_pages, r["doc_id"], r["ev_pages"]) if gt == "figure" else gt
            spec["element"] = t
        target = {"items": [{"id": rid, "type": t, "render": draw, "spec": spec}]}
        samples = [{"k": int(x.k), "type": x.type, "render": bool(x.render), "spec": specs[rid][int(x.k)]["spec"],
                    "parse_ok": bool(x.parse_ok), "render_path": str(RENDER_DIR / "spec" / f"{rid}_{int(x.k)}.png"),
                    "rr_fused": x.rr_fused, "rr_q": x.rr_q, "margin": x.margin, "r": x.r} for x in g.itertuples()]
        out[r["split"]].append({
            "qid": r["qid"], "rid": rid, "source": "longdocurl", "doc_id": r["doc_id"], "gold_pages": r["ev_pages"],
            "gold_type": r["gold_type"], "gold_types": r["gold_types"], "task_tag": r["task_tag"],
            "question_type": r["question_type"], "input": items[rid], "samples": samples,
            "target": target, "d_target": int(draw), "target_k": int(chosen["k"]), "type_from_gold": type_from_gold,
            "prompt": spec_prompt(items[rid]), "completion": json.dumps(target, ensure_ascii=False)})
    return out


def write_hyde_rows(ids, items, passages, R):
    out = {"train": [], "dev": []}
    for rid, g in R.groupby("rid"):
        r = ids.loc[rid]
        best = pick(g[g["parse_ok"] | (g["k"] == 0)])
        target = {"items": [{"id": rid, "passage": passages[rid][int(best["k"])]["passage"]}]}
        out[r["split"]].append({
            "qid": r["qid"], "rid": rid, "source": "longdocurl", "doc_id": r["doc_id"], "gold_pages": r["ev_pages"],
            "gold_type": r["gold_type"], "input": items[rid], "target": target, "target_k": int(best["k"]),
            "target_r": best["r"], "samples": [{"k": int(x.k), "passage": passages[rid][int(x.k)]["passage"],
                                                "rr_fused": x.rr_fused, "rr_q": x.rr_q, "margin": x.margin, "r": x.r}
                                               for x in g.itertuples()],
            "prompt": hyde_prompt(items[rid]), "completion": json.dumps(target, ensure_ascii=False)})
    return out


def dump(rows_by_split, name):
    for split, rows in rows_by_split.items():
        d = FINAL / split
        d.mkdir(parents=True, exist_ok=True)
        with (d / f"rows_{name}.jsonl").open("w") as f:
            for x in rows:
                f.write(json.dumps(x, ensure_ascii=False) + "\n")
        with (d / f"sft_{name}.jsonl").open("w") as f:
            for x in rows:
                f.write(json.dumps({"rid": x["rid"], "prompt": x["prompt"], "completion": x["completion"]},
                                   ensure_ascii=False) + "\n")
        print(f"{split}: {len(rows)} rows -> {d}/rows_{name}.jsonl, sft_{name}.jsonl")


def load_samples(name):
    path = RDIR / f"samples_{name}.jsonl"
    out = defaultdict(dict)
    if path.exists():
        for line in path.open():
            r = json.loads(line)
            out[r["rid"]][r["k"]] = r
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dataset", choices=DATASETS, default=DATASET, help="read by common.py at import")
    ap.add_argument("--delta", type=float, default=0.05)
    ap.add_argument("--w", type=float, default=1.0)
    ap.add_argument("--no-gate", action="store_true", help="words-only targets: y*, render = true, for every question")
    a = ap.parse_args()
    ids = load_ids()
    for c in ["ev_pages", "gold_types"]:
        ids[c] = ids[c].map(lambda s: json.loads(s.replace("'", '"')) if isinstance(s, str) else s)
    ids = ids.set_index("rid")
    items = {x["id"]: x for x in load_items()}
    sc = load_scores()
    specs, passages = load_samples("spec"), load_samples("hyde")
    Rs = item_rewards(ids, sc, specs, "spec_img", a.w)
    if a.no_gate:
        inv_pages = {(r["doc_id"], r["page"]): r for r in map(json.loads, (OUT / "inventory" / "pages.jsonl").open())}
        dump(write_spec_rows(ids, items, specs, Rs, inv_pages, a.delta, gate=False), "spec_nogate")
        return
    Rs.to_csv(RDIR / "rewards_spec.csv", index=False)
    lines = [f"# Reward statistics (w = {a.w}, delta = {a.delta}, K = {max(max(v) for v in specs.values())} + greedy)", "",
             "Measured on LongDocURL train and dev with ColQwen2.5. r = RR(gold) with question + query minus RR(gold) "
             "with the question alone; the best-ranked gold page counts.", ""]
    lines += stats_lines(Rs, "Code drawing of the spec (proposer.PROMPT)", a.delta, specs, ids)
    inv_pages = {(r["doc_id"], r["page"]): r for r in map(json.loads, (OUT / "inventory" / "pages.jsonl").open())}
    dump(write_spec_rows(ids, items, specs, Rs, inv_pages, a.delta), "spec")
    if passages:
        Rh = item_rewards(ids, sc, passages, "hyde_text", a.w)
        Rh.to_csv(RDIR / "rewards_hyde.csv", index=False)
        lines += stats_lines(Rh, "HyDE passage as text (hyde.PROMPT; control)", a.delta, passages, ids)
        dump(write_hyde_rows(ids, items, passages, Rh), "hyde")
    (RDIR / "reward_stats.md").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
