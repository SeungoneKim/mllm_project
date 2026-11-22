"""Midterm analysis: gold-page rank within the document for every query variant and proposer, on the full pool.

  python analyze_midterm.py    # reads out/midterm/scores.jsonl, writes out/midterm/{ranks.csv, metrics.json, summary.md,
                               #   failures.csv, fig_midterm_delta.pdf, fig_midterm_pert.pdf, fig_midterm_failures.pdf}

Fusion: z(question) + w * z(other query), z-scores over the pages of the document, w = 1 (no tuning set; the sweep
is reported as a curve). Paired comparisons use a seeded bootstrap of the mean change in reciprocal rank and a
Wilcoxon signed-rank test on ranks (analyze_B.paired).
"""
import json
import os
import re

import numpy as np
import pandas as pd

from analyze_B import paired, rank_of, z
from common import IDEA4, OUT, SEED, page_text

PDIR = IDEA4 / "proposer"
OUTM = OUT / os.environ.get("MIDTERM_DIR", "midterm")  # MIDTERM_DIR=midterm_gme for the second-retriever run
TYPES = ["chart", "table", "text", "figure", "layout"]
SOURCES = {"claude": PDIR / "specs.jsonl", "qwen7b": PDIR / "specs_qwen7b.jsonl"}
SRC_LABEL = {"claude": "Claude Opus 5.5 (upper bound)", "qwen7b": "Qwen2.5-VL-7B (baseline)"}
VAR_LABEL = {"q_text": "Question (text)", "qimg": "Question as image", "oracle": "Oracle crop (real region)",
             "spec_text": "Spec as text", "fuse_spec_text": "Question + spec as text",
             "code_img": "Spec drawn (code)", "fuse_code_img": "Question + code drawing",
             "gen_img": "Spec generated (Qwen-Image)", "fuse_gen_img": "Question + generated image",
             "generic_img": "Generic drawing of type", "fuse_generic_img": "Question + generic drawing",
             "fuse_pert_values": "Q + drawing, other values", "fuse_pert_palette": "Q + drawing, other colours",
             "fuse_pert_subtype": "Q + drawing, other chart type", "fuse_pert_words": "Q + drawing, other words",
             "alt_img": "Other candidate type (same words)", "fuse_alt_img": "Question + other candidate type",
             "fuse_both_max": "Q + both candidates, per-page max", "fuse_both_peak": "Q + more peaked candidate",
             "img": "Real crop (pixels)", "ocr": "Real crop, OCR text", "nowords": "Real crop, words painted out",
             "fuse_img": "Question + real crop", "fuse_ocr": "Question + crop OCR text",
             "fuse_nowords": "Question + crop without words",
             "gen_generic_img": "Generated generic drawing of type", "fuse_gen_generic_img": "Q + generated generic drawing",
             "gen_alt_img": "Generated other candidate type", "fuse_gen_alt_img": "Q + generated other candidate type",
             "gen_pert_words": "Generated image, other words", "fuse_gen_pert_words": "Q + generated image, other words",
             "hyde_text": "HyDE passage as text", "fuse_hyde_text": "Question + HyDE passage as text",
             "hyde_img": "HyDE passage rendered", "fuse_hyde_img": "Question + HyDE passage rendered",
             "gmefuse_code_img": "GME fused query: question + code drawing", "gmefuse_gen_img": "GME fused query: question + generated image",
             "gmefuse_hyde_img": "GME fused query: question + HyDE rendered", "gmefuse_generic_img": "GME fused query: question + generic drawing",
             "gmefuse_hyde_text": "GME fused query: question + HyDE passage (one text)", "gmefuse_spec_text": "GME fused query: question + spec (one text)"}
CROP = ["q_text", "crop:ocr", "crop:img", "crop:nowords", "crop:fuse_ocr", "crop:fuse_img", "crop:fuse_nowords"]
MAIN = ["q_text", "hyde_text", "fuse_hyde_text", "fuse_hyde_img", "spec_text", "fuse_spec_text", "code_img",
        "fuse_code_img", "gen_img", "fuse_gen_img", "fuse_generic_img", "qimg"]
CAND = ["q_text", "fuse_code_img", "fuse_alt_img", "fuse_both_max", "fuse_both_peak"]
GENC = ["q_text", "fuse_gen_img", "fuse_gen_pert_words", "fuse_gen_generic_img", "fuse_gen_alt_img"]
PERT = ["fuse_code_img", "fuse_pert_values", "fuse_pert_palette", "fuse_pert_subtype", "fuse_pert_words"]
C1, C2, C3, C4 = "#2a78d6", "#eb6834", "#1baf7a", "#eda100"
INK, INK2 = "#0b0b0b", "#52514e"


def label(v):
    if ":" in v:
        src, name = v.split(":", 1)
        return f"{VAR_LABEL.get(name, name)} [{src}]"
    return VAR_LABEL.get(v, v)


def load():
    ids = pd.read_csv(PDIR / "id_map.csv").set_index("pid")
    specs = {s: {json.loads(l)["pid"]: json.loads(l) for l in p.open()} for s, p in SOURCES.items() if p.exists()}
    sc = {}
    for path in [OUTM / "scores.jsonl"] + sorted(OUTM.glob("scores_*.jsonl")):  # scores_crop.jsonl from crops.py
        if not path.exists():
            continue
        for line in path.open():
            r = json.loads(line)
            sc[(r["pid"], r["variant"])] = np.array(r["scores"])
    return ids, specs, sc


def build_ranks(ids, specs, sc):
    """One row per (pid, variant). Fused variants are added for every non-question variant of each source."""
    form = set((OUT / "form_items.txt").read_text().split()) if (OUT / "form_items.txt").exists() else set()
    by_pid = {}
    for (p, v), s in sc.items():
        by_pid.setdefault(p, {})[v] = s
    rows = []
    for pid, r in ids.iterrows():
        if pid not in by_pid or "q_text" not in by_pid[pid]:
            continue
        gold = int(r["gold_page"]) - 1
        base = {"pid": pid, "item_id": r["item_id"] if isinstance(r["item_id"], str) else "",
                "gold_type": r["gold_type"], "n_pages": len(by_pid[pid]["q_text"]), "doc_id": r["doc_id"]}
        base["part_a"] = base["item_id"] in form and base["item_id"].startswith("A")
        for src, sp in specs.items():
            s = sp.get(pid)
            base[f"{src}_type"] = s["type"] if s else None
            base[f"{src}_render"] = s["render"] if s else None
            base[f"{src}_parse_ok"] = s.get("parse_ok", True) if s else None
        variants = dict(by_pid[pid])
        zq = z(variants["q_text"])
        for v, s in list(variants.items()):
            if ":" in v:
                src, name = v.split(":", 1)
                variants[f"{src}:fuse_{name}"] = zq + z(s)
        for src in specs:  # two candidate types: per-page max of the two drawings, or the more peaked candidate
            c, alt = variants.get(f"{src}:code_img"), variants.get(f"{src}:alt_img")
            if c is not None and alt is not None:
                zc, za = z(c), z(alt)
                variants[f"{src}:fuse_both_max"] = zq + np.maximum(zc, za)
                variants[f"{src}:fuse_both_peak"] = zq + (zc if zc.max() >= za.max() else za)
        for v, s in variants.items():
            rows.append({**base, "variant": v, "rank": rank_of(s, gold), "top1": int(np.argmax(s)) + 1})
    d = pd.DataFrame(rows)
    d["rr"] = 1 / d["rank"]
    d["r1"] = d["rank"] == 1
    d["r5"] = d["rank"] <= 5
    return d


def table(d, variants):
    out = []
    for v in variants:
        g = d[d["variant"] == v]
        if g.empty:
            continue
        for t in TYPES + ["all"]:
            h = g if t == "all" else g[g["gold_type"] == t]
            if h.empty:
                continue
            out.append({"variant": v, "type": t, "n": len(h), "R@1": h["r1"].mean(), "R@5": h["r5"].mean(),
                        "MRR": h["rr"].mean(), "median_rank": h["rank"].median()})
    return pd.DataFrame(out)


def md_table(T, d, variants, base="q_text"):
    L = ["| variant | type | n | R@1 | R@5 | MRR | median rank |", "|---|---|---|---|---|---|---|"]
    for _, r in T.iterrows():
        L.append(f"| {label(r['variant'])} | {r['type']} | {r['n']} | {r['R@1']:.2f} | {r['R@5']:.2f} | "
                 f"{r['MRR']:.3f} | {r['median_rank']:.0f} |")
    L += ["", f"Paired against {label(base)} (all types):", "",
          "| variant | n | change in MRR [95% CI] | better / same / worse | Wilcoxon p |", "|---|---|---|---|---|"]
    for v in variants:
        if v == base:
            continue
        p = paired(d, v, base=base)
        if p:
            L.append(f"| {label(v)} | {p['n']} | {p['d_mrr']:+.3f} [{p['lo']:+.3f}, {p['hi']:+.3f}] | "
                     f"{p['better']} / {p['same']} / {p['worse']} | {p['wilcoxon_p']:.3g} |")
    return L


def proposer_quality(d, specs):
    """Type accuracy and draw rate per gold type, per source; parse failures of the open model."""
    q = d.drop_duplicates("pid")
    out = {}
    for src in specs:
        col = f"{src}_type"
        g = q[q[col].notna()]
        rows = {}
        for t in TYPES + ["all"]:
            h = g if t == "all" else g[g["gold_type"] == t]
            if h.empty:
                continue
            rows[t] = {"n": len(h), "type_acc": float((h[col] == h["gold_type"]).mean()),
                       "render_rate": float(h[f"{src}_render"].mean())}
        conf = pd.crosstab(g["gold_type"], g[col]).reindex(index=TYPES, columns=TYPES, fill_value=0)
        out[src] = {"per_type": rows, "confusion": conf.to_dict(), "n": int(len(g)),
                    "parse_failures": int((g[f"{src}_parse_ok"] == False).sum())}
    return out


def gain_by_type_correct(d, src):
    """Change in MRR of Q + code drawing against the question, split by whether the proposer's type was right."""
    v = f"{src}:fuse_code_img"
    out = {}
    for name, mask in [("type correct", d[f"{src}_type"] == d["gold_type"]),
                       ("type wrong", (d[f"{src}_type"] != d["gold_type"]) & d[f"{src}_type"].notna()),
                       ("proposer drew", d[f"{src}_render"] == True), ("proposer did not draw", d[f"{src}_render"] == False)]:
        p = paired(d[mask], v)
        if p:
            out[name] = p
    return out


def oracle_gate(d, src):
    """Upper bound of a perfect draw-or-not gate: per question the better of the question alone and Q + code drawing."""
    a = d[d["variant"] == "q_text"].set_index("pid")["rank"]
    b = d[d["variant"] == f"{src}:fuse_code_img"].set_index("pid")["rank"]
    common = a.index.intersection(b.index)
    best = np.minimum(a.loc[common], b.loc[common])
    return {"n": int(len(common)), "mrr_question": float((1 / a.loc[common]).mean()),
            "mrr_fuse_code": float((1 / b.loc[common]).mean()), "mrr_oracle_gate": float((1 / best).mean()),
            "share_drawing_hurt": float((b.loc[common] > a.loc[common]).mean())}


def w_curve(d, sc, ids, src, name):
    ws = np.round(np.arange(0, 2.01, 0.25), 2)
    pids = [p for p in d["pid"].unique() if (p, f"{src}:{name}") in sc]
    res = {}
    for w in ws:
        rr = [1 / rank_of(z(sc[(p, "q_text")]) + w * z(sc[(p, f"{src}:{name}")]), int(ids.loc[p, "gold_page"]) - 1)
              for p in pids]
        res[float(w)] = float(np.mean(rr)) if rr else np.nan
    return res


WORD = re.compile(r"[a-z][a-z0-9\-]{2,}")


def words(s):
    return set(WORD.findall(str(s).lower()))


def spec_words(spec):
    out = set()
    for k in ["title", "x_label", "y_label", "caption", "heading", "passage", "description"]:
        out |= words(spec.get(k, ""))
    for k in ["categories", "series", "columns", "rows"]:
        out |= words(" ".join(map(str, spec.get(k, []))))
    return out


def page_types(doc_id, page, inv_pages):
    r = inv_pages.get((doc_id, page))
    return {e["type"] for e in r["parsed"]["elements"]} if r and r["parse_ok"] else set()


def failures(d, ids, specs, src):
    """Questions where Q + code drawing ranks the gold page lower than the question alone, with the likely cause."""
    inv_pages = {}
    inv_file = OUT / "inventory" / "pages.jsonl"
    if inv_file.exists():
        for line in inv_file.open():
            r = json.loads(line)
            inv_pages[(r["doc_id"], r["page"])] = r
    a = d[d["variant"] == "q_text"].set_index("pid")
    b = d[d["variant"] == f"{src}:fuse_code_img"].set_index("pid")
    common = a.index.intersection(b.index)
    rows = []
    for pid in common:
        if b.loc[pid, "rank"] <= a.loc[pid, "rank"]:
            continue
        r = ids.loc[pid]
        s = specs[src][pid]
        gold, winner = int(r["gold_page"]), int(b.loc[pid, "top1"])
        sw = spec_words(s["spec"]) - words(r["question"])
        gold_text, win_text = words(page_text(r["doc_id"], gold)), words(page_text(r["doc_id"], winner))
        gt, wt = page_types(r["doc_id"], gold, inv_pages), page_types(r["doc_id"], winner, inv_pages)
        causes = []
        if re.search(r"\bpage\s*\d+", str(r["question"]), re.I):
            causes.append("question names a page number")
        if s["type"] != r["gold_type"]:
            causes.append("type wrong")
        if r["gold_type"] in ("text", "figure", "layout"):
            causes.append("non-chart/table question")
        if s["type"] in wt and winner != gold:
            causes.append("look-alike page of the drawn type")
        if sw and len(sw & win_text) > len(sw & gold_text):
            causes.append("added words match the winner more")
        rows.append({"pid": pid, "gold_type": r["gold_type"], "prop_type": s["type"], "render": s["render"],
                     "rank_question": int(a.loc[pid, "rank"]), "rank_fuse_code": int(b.loc[pid, "rank"]),
                     "gold_page": gold, "winner_page": winner, "winner_types": ",".join(sorted(wt)),
                     "gold_types": ",".join(sorted(gt)), "added_words": len(sw),
                     "added_on_gold": len(sw & gold_text), "added_on_winner": len(sw & win_text),
                     "causes": "; ".join(causes) or "unclear", "question": r["question"]})
    return pd.DataFrame(rows)


def fig_delta(d, specs, path):
    import matplotlib
    matplotlib.use("pdf")
    import matplotlib.pyplot as plt
    plt.rcParams.update({"font.size": 8, "legend.fontsize": 7, "pdf.fonttype": 42, "axes.edgecolor": INK2,
                         "xtick.color": INK2, "ytick.color": INK2, "text.color": INK, "axes.labelcolor": INK})
    order = ["spec_text", "code_img", "gen_img", "qimg", "fuse_spec_text", "fuse_code_img", "fuse_gen_img",
             "fuse_generic_img"]
    srcs = [s for s in ["qwen7b", "claude"] if s in specs]
    fig, axs = plt.subplots(1, len(srcs), figsize=(3.3 * len(srcs), 2.6), layout="constrained", sharey=True,
                            squeeze=False)
    for ax, src in zip(axs[0], srcs):
        for i, v in enumerate(order):
            name = v if v == "qimg" else f"{src}:{v}"
            p = paired(d, name)
            if not p:
                continue
            ax.errorbar(p["d_mrr"], i, xerr=[[p["d_mrr"] - p["lo"]], [p["hi"] - p["d_mrr"]]], fmt="o", color=INK,
                        ms=4, elinewidth=1, capsize=2, zorder=3, label="All (95% CI)" if i == 0 else None)
            for t, c, mk in [("chart", C1, "^"), ("table", C2, "s"), ("text", C3, "D"), ("figure", C4, "v")]:
                pt = paired(d[d["gold_type"] == t], name)
                if pt:
                    ax.plot(pt["d_mrr"], i + 0.28, mk, color=c, ms=3.5, zorder=2, label=t.capitalize() if i == 0 else None)
        ax.axvline(0, color=INK2, lw=0.8, ls="--")
        ax.axhline(3.5, color="#d0d0cc", lw=0.6)
        ax.set_yticks(range(len(order)), [VAR_LABEL[v].replace("Question + ", "Q + ") for v in order])
        ax.invert_yaxis()
        ax.set_xlabel("Change in MRR vs. question as text")
        ax.set_title(SRC_LABEL[src], fontsize=8)
        ax.spines[["top", "right"]].set_visible(False)
    axs[0, 0].legend(frameon=False, ncols=5, loc="lower left", bbox_to_anchor=(-0.7, 1.08), handletextpad=0.3,
                     columnspacing=0.8)
    fig.savefig(path)
    plt.close(fig)


def fig_pert(d, specs, path):
    """MRR of Q + code drawing and its perturbations, chart and table questions, per source."""
    import matplotlib
    matplotlib.use("pdf")
    import matplotlib.pyplot as plt
    srcs = [s for s in ["qwen7b", "claude"] if s in specs]
    fig, axs = plt.subplots(1, len(srcs), figsize=(3.3 * len(srcs), 2.2), layout="constrained", sharey=True,
                            squeeze=False)
    for ax, src in zip(axs[0], srcs):
        for j, (t, c) in enumerate([("chart", C1), ("table", C2)]):
            g = d[d["gold_type"] == t]
            base = g[g["variant"] == "q_text"].set_index("pid")["rr"]
            xs, ys, los, his = [], [], [], []
            for i, v in enumerate(PERT):
                h = g[g["variant"] == f"{src}:{v}"].set_index("pid")["rr"]
                common = h.index.intersection(base.index)
                if len(common) < 3:
                    continue
                diff = (h.loc[common] - base.loc[common]).values
                rng = np.random.default_rng(SEED)
                boots = [rng.choice(diff, len(diff)).mean() for _ in range(2000)]
                xs.append(i + (j - 0.5) * 0.3); ys.append(diff.mean())
                los.append(diff.mean() - np.percentile(boots, 2.5)); his.append(np.percentile(boots, 97.5) - diff.mean())
            ax.errorbar(xs, ys, yerr=[los, his], fmt="o", color=c, ms=4, capsize=2, label=t.capitalize())
        ax.axhline(0, color=INK2, lw=0.8, ls="--")
        ax.set_xticks(range(len(PERT)), ["as proposed", "other values", "other colours", "other chart type",
                                         "other words"], rotation=20, ha="right")
        ax.set_ylabel("Change in MRR vs. question")
        ax.set_title(SRC_LABEL[src], fontsize=8)
        ax.spines[["top", "right"]].set_visible(False)
    axs[0, 0].legend(frameon=False)
    fig.savefig(path)
    plt.close(fig)


def fig_failures(F, ids, src, path, n=3):
    """Question, code drawing, gold page and the page that beat it, for the largest rank losses."""
    import textwrap
    import matplotlib
    matplotlib.use("pdf")
    import matplotlib.pyplot as plt
    from PIL import Image
    from common import page_image_path
    code_dir = IDEA4 / "renders" / ("code" if src == "claude" else f"{src}_code")
    F = F.assign(loss=F["rank_fuse_code"] - F["rank_question"]).sort_values("loss", ascending=False).head(n)
    if F.empty:
        return
    fig, axs = plt.subplots(len(F), 4, figsize=(6.75, 1.8 * len(F)), layout="constrained", squeeze=False)
    for i, (_, r) in enumerate(F.iterrows()):
        doc = ids.loc[r["pid"], "doc_id"]
        cells = [None, code_dir / f"{r['pid']}.png", page_image_path(doc, r["gold_page"]),
                 page_image_path(doc, r["winner_page"])]
        for j, c in enumerate(cells):
            ax = axs[i, j]
            ax.axis("off")
            if c is None:
                txt = textwrap.fill(r["question"], 34) + f"\n\ngold {r['gold_type']}, drew {r['prop_type']}\n" \
                      f"rank {r['rank_question']} -> {r['rank_fuse_code']}\n{textwrap.fill(r['causes'], 34)}"
                ax.text(0, 1, txt, va="top", fontsize=6.5, transform=ax.transAxes)
            elif c.exists():
                ax.imshow(Image.open(c).convert("RGB"))
            if i == 0:
                ax.set_title(["Question", "Code drawing", "Gold page", "Page ranked first"][j], fontsize=8)
    fig.savefig(path)
    plt.close(fig)


def crops_section(d, specs):
    """Real evidence crops (crops.py): pixels against words of the same region, on the questions that have a crop."""
    have = set(d.loc[d["variant"] == "crop:img", "pid"])
    if not have:
        return [], {}
    sub = d[d["pid"].isin(have)]
    variants = CROP + [f"{src}:fuse_code_img" for src in specs]
    T = table(sub, variants)
    s = {"n": len(have), "types": sub.drop_duplicates("pid")["gold_type"].value_counts().to_dict(),
         "table": T.to_dict("records"), "head_to_head": {}, "hard": {}}
    L = ["## Real evidence crops (inventory boxes, gold page)", "",
         f"{len(have)} questions whose gold page has an inventory element of the gold type ({s['types']}). The same "
         "region gives three queries: its pixels, its OCR text, and its pixels with the words painted out.", ""]
    L += md_table(T, sub, variants) + [""]
    pairs = [("crop:img", "crop:ocr"), ("crop:fuse_img", "crop:fuse_ocr"), ("crop:nowords", "q_text"),
             ("crop:img", "q_text"), ("crop:ocr", "q_text")] + \
            [(f"{src}:fuse_code_img", "crop:fuse_img") for src in specs]
    L += ["Head to head on these questions (first minus second):", "",
          "| comparison | type | n | change in MRR [95% CI] | better / same / worse | Wilcoxon p |", "|---|---|---|---|---|---|"]
    for a, b in pairs:
        for t in TYPES + ["all"]:
            g = sub if t == "all" else sub[sub["gold_type"] == t]
            p = paired(g, a, base=b)
            if p and (t == "all" or (a, b) == ("crop:img", "crop:ocr")):
                s["head_to_head"][f"{a} vs {b}|{t}"] = p
                L.append(f"| {label(a)} vs {label(b)} | {t} | {p['n']} | {p['d_mrr']:+.3f} [{p['lo']:+.3f}, {p['hi']:+.3f}] | "
                         f"{p['better']} / {p['same']} / {p['worse']} | {p['wilcoxon_p']:.3g} |")
    hard_pids = set(sub[(sub["variant"] == "q_text") & (sub["rank"] > 1)]["pid"])
    h = sub[sub["pid"].isin(hard_pids)]
    L += ["", f"Hard subset: the {len(hard_pids)} of these questions where the question alone does not rank the gold page first.", "",
          "| variant | n | MRR | R@1 | R@5 |", "|---|---|---|---|---|"]
    for v in variants:
        g = h[h["variant"] == v]
        if len(g):
            s["hard"][v] = {"n": len(g), "mrr": float(g["rr"].mean()), "r1": float(g["r1"].mean()), "r5": float(g["r5"].mean())}
            L.append(f"| {label(v)} | {len(g)} | {g['rr'].mean():.3f} | {g['r1'].mean():.2f} | {g['r5'].mean():.2f} |")
    L.append("")
    return L, s


def main():
    ids, specs, sc = load()
    d = build_ranks(ids, specs, sc)
    OUTM.mkdir(parents=True, exist_ok=True)
    d.to_csv(OUTM / "ranks.csv", index=False)
    q = d.drop_duplicates("pid")
    m = {"n_questions": int(len(q)), "types": q["gold_type"].value_counts().to_dict(),
         "median_pages": float(q["n_pages"].median()),
         "random_mrr": float(np.mean([np.mean(1 / np.arange(1, n + 1)) for n in q["n_pages"]])),
         "proposer": proposer_quality(d, specs), "sources": {}}
    L = ["# Midterm summary: Idea 4 baseline on the full pool", "",
         f"{m['n_questions']} questions ({m['types']}), retrieval within the document (median {m['median_pages']:.0f} "
         f"pages). Random-ranking MRR: {m['random_mrr']:.3f}. Retriever: ColQwen2.5. Fusion: z(question) + z(other), w = 1.",
         ""]
    L += ["## Proposer quality (type accuracy and draw rate per gold type)", "",
          "| proposer | type | n | type accuracy | draw rate |", "|---|---|---|---|---|"]
    for src, pq in m["proposer"].items():
        for t, r in pq["per_type"].items():
            L.append(f"| {SRC_LABEL[src]} | {t} | {r['n']} | {r['type_acc']:.2f} | {r['render_rate']:.2f} |")
        L.append(f"| {SRC_LABEL[src]} | parse failures | {pq['parse_failures']} | | |")
    L.append("")
    for src in specs:
        variants = [v if v == "q_text" or v == "qimg" else f"{src}:{v}" for v in MAIN]
        variants += sorted({v for (_, v) in sc if v.startswith(f"{src}:gmefuse_")})  # retriever-native fused queries
        d_src = d[d["pid"].isin(set(specs[src]))]  # the questions this proposer covers
        T = table(d_src, variants)
        s = {"table": T.to_dict("records"), "paired": {v: paired(d, v) for v in variants if v != "q_text"},
             "gain_split": gain_by_type_correct(d, src), "oracle_gate": oracle_gate(d, src),
             "pert": {}, "head_to_head": {}, "w_curve": {}}
        ct = d[d["gold_type"].isin(["chart", "table"])]
        for v in PERT:
            for t in ["chart", "table", "all"]:
                g = ct if t == "all" else ct[ct["gold_type"] == t]
                p = paired(g, f"{src}:{v}")
                if p:
                    s["pert"][f"{v}|{t}"] = p
                if v != "fuse_code_img":
                    p2 = paired(g, f"{src}:{v}", base=f"{src}:fuse_code_img")
                    if p2:
                        s["pert"][f"{v} vs fuse_code_img|{t}"] = p2
        for a, b in [("fuse_code_img", "fuse_spec_text"), ("fuse_gen_img", "fuse_code_img"),
                     ("fuse_code_img", "fuse_generic_img"), ("code_img", "spec_text"),
                     ("fuse_spec_text", "fuse_hyde_text"), ("fuse_code_img", "fuse_hyde_text"), ("fuse_hyde_img", "fuse_hyde_text")]:
            p = paired(d, f"{src}:{a}", base=f"{src}:{b}")
            if p:
                s["head_to_head"][f"{a} vs {b}"] = p
        for name in ["code_img", "gen_img", "spec_text"]:
            if any(v == f"{src}:{name}" for (_, v) in sc):
                s["w_curve"][name] = w_curve(d, sc, ids, src, name)
        F = failures(d, ids, specs, src)
        F.to_csv(OUTM / f"failures_{src}.csv", index=False)
        s["failure_causes"] = F["causes"].value_counts().to_dict() if not F.empty else {}
        m["sources"][src] = s

        L += [f"## {SRC_LABEL[src]} (n = {d_src['pid'].nunique()})", ""] + md_table(T, d_src, variants) + [""]
        genc = [v if v == "q_text" else f"{src}:{v}" for v in GENC]
        dct = d[d["gold_type"].isin(["chart", "table"])]
        if any(v == f"{src}:gen_pert_words" for (_, v) in sc):
            Tg = table(dct, genc)
            s["gen_controls"] = {"table": Tg.to_dict("records"),
                                 "vs_gen_img": {v: paired(dct, f"{src}:{v}", base=f"{src}:fuse_gen_img") for v in GENC[2:]}}
            L += ["Generated-image controls (chart and table questions; Qwen-Image drawings of the transformed specs):", ""] + \
                 md_table(Tg, dct, genc) + ["", "Head to head against Q + generated image as proposed:", "",
                 "| variant | n | change in MRR [95% CI] | better / same / worse | Wilcoxon p |", "|---|---|---|---|---|"]
            for v, p in s["gen_controls"]["vs_gen_img"].items():
                if p:
                    L.append(f"| {VAR_LABEL[v]} | {p['n']} | {p['d_mrr']:+.3f} [{p['lo']:+.3f}, {p['hi']:+.3f}] | "
                             f"{p['better']} / {p['same']} / {p['worse']} | {p['wilcoxon_p']:.3g} |")
            L.append("")
        cand = [v if v == "q_text" else f"{src}:{v}" for v in CAND]
        Tc = table(d[d["gold_type"].isin(["chart", "table"])], cand)
        if len(Tc):
            s["candidates"] = Tc.to_dict("records")
            L += ["Two candidate types (chart and table questions only):", ""] + \
                 md_table(Tc, d[d["gold_type"].isin(["chart", "table"])], cand) + [""]
        L += ["Change in MRR of Q + code drawing, split by the proposer's decision:", "",
              "| subset | n | change in MRR [95% CI] | better / same / worse |", "|---|---|---|---|"]
        for k, p in s["gain_split"].items():
            L.append(f"| {k} | {p['n']} | {p['d_mrr']:+.3f} [{p['lo']:+.3f}, {p['hi']:+.3f}] | "
                     f"{p['better']} / {p['same']} / {p['worse']} |")
        og = s["oracle_gate"]
        L += ["", f"Oracle draw-or-not gate (n = {og['n']}): question {og['mrr_question']:.3f}, Q + code drawing "
              f"{og['mrr_fuse_code']:.3f}, best of the two per question {og['mrr_oracle_gate']:.3f}; the drawing hurt "
              f"on {og['share_drawing_hurt']:.1%} of questions.", ""]
        L += ["Perturbations of the code drawing (chart and table questions; change in MRR vs. question):", "",
              "| variant | type | n | change in MRR [95% CI] | vs. drawing as proposed |", "|---|---|---|---|---|"]
        for v in PERT:
            for t in ["chart", "table", "all"]:
                p = s["pert"].get(f"{v}|{t}")
                if not p:
                    continue
                p2 = s["pert"].get(f"{v} vs fuse_code_img|{t}")
                vs = f"{p2['d_mrr']:+.3f} [{p2['lo']:+.3f}, {p2['hi']:+.3f}]" if p2 else ""
                L.append(f"| {VAR_LABEL[v]} | {t} | {p['n']} | {p['d_mrr']:+.3f} [{p['lo']:+.3f}, {p['hi']:+.3f}] | {vs} |")
        L += ["", "Head to head (change in MRR of the first minus the second):", "",
              "| comparison | n | change in MRR [95% CI] | better / same / worse | Wilcoxon p |", "|---|---|---|---|---|"]
        for k, p in s["head_to_head"].items():
            a, b = k.split(" vs ")
            L.append(f"| {VAR_LABEL[a]} vs {VAR_LABEL[b]} | {p['n']} | {p['d_mrr']:+.3f} [{p['lo']:+.3f}, {p['hi']:+.3f}] "
                     f"| {p['better']} / {p['same']} / {p['worse']} | {p['wilcoxon_p']:.3g} |")
        L += ["", "Fusion weight curve (MRR):", ""]
        for name, c in s["w_curve"].items():
            L.append(f"- {VAR_LABEL[name]}: " + ", ".join(f"w={w:g}: {v:.3f}" for w, v in c.items()))
        L += ["", f"Failures of Q + code drawing (gold page ranked lower than with the question): {len(F)}; causes: "
              f"{s['failure_causes']} (see failures_{src}.csv)", ""]
        fig_failures(F, ids, src, OUTM / f"fig_midterm_failures_{src}.pdf")

    if "claude" in specs and "qwen7b" in specs:
        p = paired(d, "claude:fuse_code_img", base="qwen7b:fuse_code_img")
        m["claude_vs_qwen7b_fuse_code"] = p
        if p:
            L += ["## Proposers head to head", "", f"Q + code drawing, Claude minus Qwen2.5-VL-7B on the {p['n']} common "
                  f"questions: {p['d_mrr']:+.3f} [{p['lo']:+.3f}, {p['hi']:+.3f}], better / same / worse "
                  f"{p['better']} / {p['same']} / {p['worse']}, Wilcoxon p = {p['wilcoxon_p']:.3g}.", ""]
    Lc, m["crops"] = crops_section(d, specs)
    L += Lc
    oracle = d[d["variant"] == "oracle"]
    if not oracle.empty:
        L += ["## Oracle crop (Part A items)", "", f"n = {len(oracle)}, R@1 = {oracle['r1'].mean():.2f}, "
              f"MRR = {oracle['rr'].mean():.3f}", ""]
    (OUTM / "metrics.json").write_text(json.dumps(m, indent=1, default=float))
    (OUTM / "summary.md").write_text("\n".join(L) + "\n")
    fig_delta(d, specs, OUTM / "fig_midterm_delta.pdf")
    fig_pert(d, specs, OUTM / "fig_midterm_pert.pdf")
    print("\n".join(L))


if __name__ == "__main__":
    main()
