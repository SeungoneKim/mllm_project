"""Report figures for Research Idea 4, one per column (3.25 in wide, exact size, no rescaling in LaTeX).

  python make_report_figure.py   # writes out/fig_idea4_partA.pdf and out/fig_idea4_partB.pdf
"""
import json

import matplotlib
matplotlib.use("pdf")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

from analyze_B import paired  # noqa: E402
from common import OUT  # noqa: E402

# Reference palette, categorical slots 1-4 in fixed order; text in ink colours.
BLUE, ORANGE, AQUA, YELLOW = "#2a78d6", "#eb6834", "#1baf7a", "#eda100"
INK, INK2, GRID = "#0b0b0b", "#52514e", "#e6e6e3"

plt.rcParams.update({
    "font.size": 8, "axes.labelsize": 8, "xtick.labelsize": 7.5, "ytick.labelsize": 7.5, "legend.fontsize": 7.5,
    "pdf.fonttype": 42, "font.family": "sans-serif", "axes.edgecolor": INK2, "axes.linewidth": 0.6,
    "xtick.color": INK2, "ytick.color": INK2, "xtick.major.width": 0.6, "ytick.major.width": 0.6,
    "text.color": INK, "axes.labelcolor": INK, "legend.frameon": False,
})


def panel_a(ax):
    m = json.loads((OUT / "partA" / "metrics.json").read_text())
    cats = ["chart", "table", "figure", "text", "all"]
    names = ["Chart", "Table", "Figure", "Text", "All"]
    x = np.arange(len(cats))
    w = 0.36
    for j, (step, col, lab) in enumerate([("step1", BLUE, "Question only"), ("step2", ORANGE, "With inventory")]):
        a = m[f"accuracy_{step}"]
        y = np.array([a[c]["acc"] for c in cats])
        lo = np.array([a[c]["acc"] - a[c]["lo"] for c in cats])
        hi = np.array([a[c]["hi"] - a[c]["acc"] for c in cats])
        xs = x + (j - 0.5) * w
        ax.bar(xs, y, w * 0.92, color=col, label=lab, zorder=2)
        ax.errorbar(xs, y, yerr=[lo, hi], fmt="none", ecolor=INK2, elinewidth=0.7, capsize=1.8, zorder=3)
    base = m["majority_baseline"]["acc"]
    ax.axhline(base, color=INK, ls=(0, (4, 2)), lw=0.8, zorder=4, label=f"Majority ({base:.2f})")
    n = [m["accuracy_step1"][c]["n"] for c in cats]
    ax.set_xticks(x, [f"{nm}\n$n$={k}" for nm, k in zip(names, n)])
    ax.set_xlim(-0.6, len(cats) - 0.4)
    ax.set_ylim(0, 1)
    ax.set_yticks(np.arange(0, 1.01, 0.2))
    ax.set_ylabel("Evidence-type accuracy")
    ax.yaxis.grid(True, color=GRID, lw=0.5, zorder=0)
    ax.spines[["top", "right"]].set_visible(False)
    ax.tick_params(axis="x", length=0)
    ax.figure.legend(loc="outside upper center", ncols=3, handlelength=1.4, handletextpad=0.4, columnspacing=0.9)


def panel_b(ax):
    d = pd.read_csv(OUT / "partB" / "ranks.csv")
    rows = [("spec_text", "Spec as text"), ("code_img", "Code drawing"), ("gen_img", "Generated image"),
            ("qimg", "Question as image"), ("fuse_spec_text", "Q + spec as text"),
            ("fuse_code", "Q + code drawing"), ("fuse_gen", "Q + generated")]
    types = [("chart", BLUE, "^", "Chart"), ("table", ORANGE, "s", "Table"), ("text", AQUA, "D", "Text"),
             ("figure", YELLOW, "o", "Figure")]
    offsets = np.linspace(-0.27, 0.27, len(types))
    vals = []
    for i, (v, _) in enumerate(rows):
        p = paired(d, v)
        ax.plot([p["lo"], p["hi"]], [i, i], color=INK, lw=1.1, zorder=3, solid_capstyle="butt")
        ax.plot(p["d_mrr"], i, "o", color=INK, ms=4.5, zorder=4, label="All, 95% CI" if i == 0 else None)
        vals += [p["lo"], p["hi"]]
        for (t, col, mk, lab), off in zip(types, offsets):
            pt = paired(d[d["gold_type"] == t], v)
            ax.plot(pt["d_mrr"], i + off, mk, color=col, ms=4.2, mec="white", mew=0.4, zorder=2,
                    label=lab if i == 0 else None)
            vals.append(pt["d_mrr"])
    lim = np.ceil((max(abs(min(vals)), abs(max(vals))) + 0.015) * 20) / 20  # round up to 0.05
    ax.set_xlim(-lim, lim)
    ticks = np.arange(-lim, lim + 1e-9, 0.1 if lim > 0.12 else 0.05)
    ax.set_xticks(ticks, [f"{t:+.1f}" if abs(t) > 1e-9 else "0" for t in ticks])
    ax.axvline(0, color=INK2, lw=0.7, ls=(0, (4, 2)), zorder=1)
    ax.axhline(3.5, color=GRID, lw=0.8, zorder=0)
    ax.set_yticks(range(len(rows)), [r[1] for r in rows])
    ax.set_ylim(len(rows) - 0.5, -0.5)
    ax.set_xlabel("Change in MRR vs. question as text")
    ax.xaxis.grid(True, color=GRID, lw=0.5, zorder=0)
    ax.spines[["top", "right", "left"]].set_visible(False)
    ax.tick_params(axis="y", length=0)
    ax.figure.legend(loc="outside upper center", ncols=5, handlelength=0.8, handletextpad=0.3, columnspacing=0.8,
                     markerscale=1.25)


def main():
    for name, fn, h in [("fig_idea4_partA.pdf", panel_a, 2.2), ("fig_idea4_partB.pdf", panel_b, 2.45)]:
        fig, ax = plt.subplots(figsize=(3.25, h), layout="constrained")
        fn(ax)
        fig.savefig(OUT / name)  # exact 3.25 in width; constrained layout keeps labels and legend inside
        plt.close(fig)
        print("wrote", OUT / name)


if __name__ == "__main__":
    main()
