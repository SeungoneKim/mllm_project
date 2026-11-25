"""Paper figures (CPU, no dependencies beyond pdflatex): complete-evidence recall against the page budget.

  python figures.py              # writes out/figures/*.tex and compiles them with pdflatex

Two figures, each the curve the results dashboard draws under "All evidence pages selected, by page budget":

  fig_budget_versions   the three pipeline versions against the top-k baseline (v0, v1, v2)
  fig_budget_v2         the v2 controls only (what the VLM reads, and which VLM), with v0 as a reference

Both are produced for the multi-page set and for the single-page control set, as separate PDFs to drop into the
paper with \\includegraphics. Numbers come from out/<version>/retrieval.csv (selection.py), nothing is recomputed.
Drawn in plain TikZ: pgfplots is not installed on this machine.
"""
import csv
import json
import shutil
import subprocess
from pathlib import Path

OUT = Path(__file__).resolve().parent / "out"
FIG = OUT / "figures"

# validated for colour-vision deficiency against a white ground (see the dashboard palette)
TEAL, CLAY, AMBER, INDIGO, GREY = "00897B", "C23B22", "B5820A", "3351A8", "868E8C"

# (label, version, method, colour, mark, dashed)
# The legend carries names only; what each version is belongs in the caption, not inside the plot area.
VERSIONS_FIG = [
    ("top-k", "v0", "topk", GREY, "o", True),
    ("v0", "v0", "coverage", INDIGO, "square", False),
    # v1 is dashed so that v0 shows through: the two curves coincide almost everywhere, which is the point
    ("v1", "v1", "coverage_mod", AMBER, "triangle", True),
    ("v2", "v2", "evidence", TEAL, "diamond", False),
]
V2_FIG = [
    ("v0", "v0", "coverage", GREY, "o", True),
    ("v2", "v2", "evidence", TEAL, "diamond", False),
    ("v2$_\\text{page}$", "v2_page", "evidence", INDIGO, "square", False),
    ("v2$_\\text{page-eq}$", "v2_page_eq", "evidence", AMBER, "triangle", False),
    ("v2$_\\text{32B}$", "v2_32b", "evidence", CLAY, "x", False),
]

# The panels of the three-panel figure, in reading order. `fig_panel_<name>.pdf` is each on its own, at the
# stacked figure's size; fig_budget_column.pdf is the three of them in one file.
PANELS = [
    ("a_versions", VERSIONS_FIG, "multi", "(a) versions, multi-page ($n=310$)"),
    ("b_v2", V2_FIG, "multi", "(b) v2 controls, multi-page ($n=310$)"),
    ("c_versions_single", VERSIONS_FIG, "control", "(c) versions, single-page ($n=453$)"),
]

# The y axis counts QUESTIONS whose every gold page was selected, not a share of pages: "all evidence pages (%)"
# would read as the fraction of evidence pages found, which is a different metric (recall, also in retrieval.csv).
YLABEL = "complete-evidence recall (\\%)"
FORM_ORDER = ["Text", "Layout", "Table", "Chart", "Figure"]

# Geometry. SOLO is a figure on its own; STACK is one panel of the three-panel single-column figure, sized so that
# the whole thing is about 7.9 cm wide, the column width of an ACL/IEEE two-column paper at scale 1.
SOLO = {"w": 7.4, "h": 4.9, "pad_l": 1.25, "pad_b": 1.05, "pad_t": 0.35, "pad_r": 0.55, "legend_gap": 0.44}
STACK = {"w": 6.1, "h": 3.3, "pad_l": 1.2, "pad_b": 0.95, "pad_t": 0.28, "pad_r": 0.5, "legend_gap": 0.36}

# Per panel: the budgets (one equal cell each, not spaced by their value) and the y window. The window is
# truncated because the versions are one to four points apart and a 0-100 axis draws them as one line; `ypad`
# keeps the lowest marker off the axis line without putting an unround number on a tick. The multi-page panels
# have no k = 1 cell: a question needing two pages is incomplete at one page for every method.
PANEL = {"multi": {"ks": [3, 5, 10], "ymin": 40, "ymax": 75, "ystep": 5, "ypad": 1.2},
         "control": {"ks": [1, 3, 5, 10], "ymin": 65, "ymax": 95, "ystep": 5, "ypad": 1.0}}



# A figure environment for the paper. Two forms: the single stacked PDF (no extra packages), and three separate
# includegraphics in one column (lets each panel carry its own subcaption).
SNIPPET = r"""% ---------------------------------------------------------------------------
% Option A: the three panels as one file. No extra packages needed.
% ---------------------------------------------------------------------------
\begin{figure}[t]
  \centering
  \includegraphics[width=\columnwidth]{figures/fig_budget_column.pdf}
  \caption{Questions whose every evidence page is selected, against the page budget $k$.
    (a) the three pipeline versions against the top-k baseline on multi-page questions;
    (b) the v2 controls, which change what the VLM reads (element crops, whole pages, whole pages at the crops'
    token budget) or which VLM reads it;
    (c) the three versions on the single-page control set, where a multi-page selector must not do harm.
    v0 is need coverage over page scores, v1 adds the expected-evidence-form discount, v2 runs coverage over the
    facts a VLM reads off the retrieved elements. v1 is drawn dashed because it tracks v0 almost exactly.
    Note the truncated $y$ axis: the versions are one to four points apart.}
  \label{fig:budget}
\end{figure}

% ---------------------------------------------------------------------------
% Option B: the three panels as separate files, assembled here.
% fig_panel_*.pdf are already column width, so no scaling is needed.
% subcaption is only needed if you want (a)/(b)/(c) as real subcaptions; the panels
% already carry their own label in the top-left corner.
% ---------------------------------------------------------------------------
\begin{figure}[t]
  \centering
  \includegraphics[width=\columnwidth]{figures/fig_panel_a_versions.pdf}\\
  \includegraphics[width=\columnwidth]{figures/fig_panel_b_v2.pdf}\\
  \includegraphics[width=\columnwidth]{figures/fig_panel_c_versions_single.pdf}
  \caption{Questions whose every evidence page is selected, against the page budget $k$.
    (a) the three pipeline versions against the top-k baseline on multi-page questions;
    (b) the v2 controls, which change what the VLM reads (element crops, whole pages, whole pages at the crops'
    token budget) or which VLM reads it;
    (c) the three versions on the single-page control set, where a multi-page selector must not do harm.
    v0 is need coverage over page scores, v1 adds the expected-evidence-form discount, v2 runs coverage over the
    facts a VLM reads off the retrieved elements. v1 is drawn dashed because it tracks v0 almost exactly. (a) and (b)
    start at $k=3$: a question needing two pages cannot be complete at one page. Note the truncated $y$ axis.}
  \label{fig:budget}
\end{figure}

% ---------------------------------------------------------------------------
% Failure analysis: three figures, each its own file.
% ---------------------------------------------------------------------------
\begin{figure}[t]\centering
  \includegraphics[width=\columnwidth]{figures/fig_failure.pdf}
  \caption{Where the wrong answers come from, on the 310 multi-page questions at $k=5$. Every question falls in
    exactly one band. Only the third band (red) is a retrieval problem: the evidence was incomplete and the same
    reader answers correctly when handed the gold pages. It is 17 to 25 questions wide for every selector, against
    103 to 112 that are wrong although every evidence page was selected.}
  \label{fig:failure}
\end{figure}

\begin{figure}[t]\centering
  \includegraphics[width=\columnwidth]{figures/fig_reasoning.pdf}
  \caption{Does reasoning help the reader? The same page sets answered by Qwen2.5-VL-7B asked for a short answer
    and by the same model asked to reason first. Reasoning is worth a point on retrieved pages and six on the gold
    pages, so the reader's headroom is largest exactly where the evidence is already right. The ablation was run
    for top-k, v0 and the gold pages only.}
  \label{fig:reasoning}
\end{figure}

\begin{figure}[t]\centering
  \includegraphics[width=\columnwidth]{figures/fig_missed_form.pdf}
  \caption{Which modality each selector drops. Per evidence form, the share of the gold pages of multi-page
    questions that the selector left out at $k=5$; the form of a gold page is the one the reader names for it
    (\texttt{tag\_pages.py}). Tables are missed roughly half again as often as anything else, and that is the only
    form on which the versions separate.}
  \label{fig:missed-form}
\end{figure}

% ---------------------------------------------------------------------------
% Ablation: one figure per component the versions add.
% ---------------------------------------------------------------------------
\begin{figure}[t]\centering
  \includegraphics[width=\columnwidth]{figures/fig_ablation_decompose.pdf}\\
  \includegraphics[width=\columnwidth]{figures/fig_ablation_form.pdf}\\
  \includegraphics[width=\columnwidth]{figures/fig_ablation_granularity.pdf}\\
  \includegraphics[width=\columnwidth]{figures/fig_ablation_vlm.pdf}
  \caption{Each component against the version below it, split by whether the component itself succeeded.
    Decomposition: on the questions it does not split, v0 and top-k select the same five pages (0/0).
    Expected evidence form: the gate moves nothing even where the prediction names the form on every gold page.
    Evidence-level retrieval: the candidate pool is a ceiling, not a gain.
    VLM facts: v2's value is monotone in the VLM's recall, and negative when its facts land on no gold page.
    $n$ and the win/loss counts are under each split.}
  \label{fig:ablation}
\end{figure}
"""

def series(version, method, group, ks):
    out = {}
    with open(OUT / version / "retrieval.csv") as f:
        for r in csv.DictReader(f):
            if r["method"] == method and r["group"] == group:
                out[int(r["k"])] = float(r["complete"])
    return [(k, out[k]) for k in ks if k in out]


def mark(kind, x, y, colour):
    """A plot marker, big enough to read at column width and distinct in print."""
    if kind == "o":
        return f"\\fill[c{colour}] ({x:.3f},{y:.3f}) circle (1.5pt);"
    if kind == "square":
        return f"\\fill[c{colour}] ({x - 0.045:.3f},{y - 0.045:.3f}) rectangle ({x + 0.045:.3f},{y + 0.045:.3f});"
    if kind == "triangle":
        return (f"\\fill[c{colour}] ({x:.3f},{y + 0.058:.3f}) -- ({x - 0.055:.3f},{y - 0.04:.3f}) -- "
                f"({x + 0.055:.3f},{y - 0.04:.3f}) -- cycle;")
    if kind == "diamond":
        return (f"\\fill[c{colour}] ({x:.3f},{y + 0.065:.3f}) -- ({x + 0.055:.3f},{y:.3f}) -- "
                f"({x:.3f},{y - 0.065:.3f}) -- ({x - 0.055:.3f},{y:.3f}) -- cycle;")
    return (f"\\draw[c{colour},line width=1.1pt] ({x - 0.05:.3f},{y - 0.05:.3f}) -- ({x + 0.05:.3f},{y + 0.05:.3f}) "
            f"({x - 0.05:.3f},{y + 0.05:.3f}) -- ({x + 0.05:.3f},{y - 0.05:.3f});")


def panel(rows, group, caption, geo, oy=0.0, xlabel=True):
    """One panel: complete-evidence recall (y) against the page budget k (x), drawn `oy` cm above the page floor.
    Several panels share one tikzpicture in the stacked figure, so everything is offset by oy."""
    w, h, pad_l, pad_b, pad_t, pad_r, gap = (geo[key] for key in
                                             ("w", "h", "pad_l", "pad_b", "pad_t", "pad_r", "legend_gap"))
    ks, ymin, ymax, ystep, ypad = (PANEL[group][key] for key in ("ks", "ymin", "ymax", "ystep", "ypad"))
    data = [(label, [(k, y) for k, y in series(v, m, group, ks) if y >= ymin], col, mk, dash)
            for label, v, m, col, mk, dash in rows]
    data = [d for d in data if d[1]]
    ylo = ymin - ypad  # the axis sits a little below the lowest tick so the lowest marker is not clipped
    # The budgets are categories, not a quantity: 1, 3, 5, 10 get equal cells. A linear axis would push the
    # interesting budgets into the left third and spend half the width on the stretch from 5 to 10.
    sx = lambda k: pad_l + w * ks.index(k) / (len(ks) - 1)
    sy = lambda v: oy + pad_b + h * (v - ylo) / (ymax - ylo)
    y0, y1 = oy + pad_b, oy + pad_b + h
    L = []

    # grid, axes, ticks
    v = ymin
    while v <= ymax + 1e-9:
        L.append(f"\\draw[black!10,line width=0.3pt] ({pad_l:.3f},{sy(v):.3f}) -- ({pad_l + w:.3f},{sy(v):.3f});")
        L.append(f"\\node[anchor=east,text=black!55,font=\\scriptsize] at ({pad_l - 0.14:.3f},{sy(v):.3f}) {{{v:g}}};")
        v += ystep
    L.append(f"\\draw[black!45,line width=0.5pt] ({pad_l:.3f},{y0:.3f}) -- ({pad_l + w:.3f},{y0:.3f});")
    L.append(f"\\draw[black!45,line width=0.5pt] ({pad_l:.3f},{y0:.3f}) -- ({pad_l:.3f},{y1:.3f});")
    for k in ks:
        L.append(f"\\draw[black!45,line width=0.5pt] ({sx(k):.3f},{y0:.3f}) -- ({sx(k):.3f},{y0 - 0.07:.3f});")
        L.append(f"\\node[anchor=north,text=black!55,font=\\scriptsize] at ({sx(k):.3f},{y0 - 0.1:.3f}) {{{k}}};")
    if xlabel:
        L.append(f"\\node[anchor=north,font=\\scriptsize] at ({pad_l + w / 2:.3f},{y0 - 0.46:.3f}) "
                 f"{{pages given to the reader ($k$)}};")
    L.append(f"\\node[rotate=90,anchor=south,font=\\scriptsize] at ({pad_l - 0.72:.3f},{(y0 + y1) / 2:.3f}) "
             f"{{{YLABEL}}};")

    # curves
    for label, pts, colour, mk, dash in data:
        path = " -- ".join(f"({sx(k):.3f},{sy(val):.3f})" for k, val in pts)
        style = f"c{colour},line width=1.2pt" + (",dash pattern=on 3pt off 2pt" if dash else "")
        L.append(f"\\draw[{style}] {path};")
        for k, val in pts:
            L.append(mark(mk, sx(k), sy(val), colour))

    # Legend in the empty lower-right corner, with the line sample to the RIGHT of its label so that the block can
    # be right-aligned without measuring text. The curves run lower-left to upper-right, so this corner is free.
    right = pad_l + w - 0.14
    for i, (label, _, colour, mk, dash) in enumerate(data):
        y = y0 + 0.22 + (len(data) - 1 - i) * gap
        style = f"c{colour},line width=1.2pt" + (",dash pattern=on 3pt off 2pt" if dash else "")
        L.append(f"\\draw[{style}] ({right - 0.62:.3f},{y:.3f}) -- ({right - 0.08:.3f},{y:.3f});")
        L.append(mark(mk, right - 0.35, y, colour))
        L.append(f"\\node[anchor=east,font=\\scriptsize] at ({right - 0.72:.3f},{y:.3f}) {{{label}}};")
    if caption:
        L.append(f"\\node[anchor=north west,text=black!55,font=\\scriptsize] "
                 f"at ({pad_l + 0.16:.3f},{y1 - 0.08:.3f}) {{{caption}}};")
    return L


def picture(bodies, colours, w, h):
    L = [f"\\definecolor{{c{c}}}{{HTML}}{{{c}}}" for c in sorted(colours)]
    L.append("\\begin{tikzpicture}[x=1cm,y=1cm,line join=round,line cap=round]")
    # Pin the bounding box to the page. Without it the picture measures a point or two taller than the paper
    # (text nodes overhang their anchors), TeX breaks the page, and \includegraphics picks up a blank page 1.
    L.append(f"\\useasboundingbox (0,0) rectangle ({w:.2f},{h:.2f});")
    L.append("\\footnotesize")
    L += bodies
    L.append("\\end{tikzpicture}")
    return "\n".join(L)


def document(body, w, h):
    return ("\\documentclass[10pt]{article}\n"
            f"\\usepackage[paperwidth={w:.2f}cm,paperheight={h:.2f}cm,textwidth={w:.2f}cm,"
            f"textheight={h:.2f}cm,margin=0pt,headheight=0pt,headsep=0pt,footskip=0pt]{{geometry}}\n"
            "\\usepackage{tikz}\n\\usepackage{xcolor}\n\\usepackage{amsmath}\n"
            # the page is exactly the drawing: no indent, no leading above the first box, no inter-line glue,
            # or a picture as tall as the page is pushed onto a second one and \includegraphics picks up a blank
            "\\pagestyle{empty}\n"
            "\\setlength{\\parindent}{0pt}\\setlength{\\parskip}{0pt}\n"
            "\\setlength{\\topskip}{0pt}\\setlength{\\lineskip}{0pt}\\setlength{\\lineskiplimit}{0pt}\n"
            "\\begin{document}\\noindent\n" + body + "\n\\end{document}\n")


def compile_pdf(name, body, w, h):
    tex = FIG / f"{name}.tex"
    tex.write_text(document(body, w, h))
    r = subprocess.run(["pdflatex", "-interaction=nonstopmode", "-halt-on-error", tex.name],
                       cwd=FIG, capture_output=True, text=True)
    if r.returncode:
        print(f"  {name}: pdflatex failed\n" + r.stdout[-1500:])
        return
    for ext in (".aux", ".log"):
        (FIG / (name + ext)).unlink(missing_ok=True)
    print(f"  {name}.pdf  ({w:.1f} x {h:.1f} cm)")


def build(name, rows, group, caption, geo=None):
    geo = geo or SOLO
    body = panel(rows, group, caption, geo)
    colours = {c for _, _, _, c, _, _ in rows}
    w = geo["w"] + geo["pad_l"] + geo["pad_r"]
    h = geo["h"] + geo["pad_b"] + geo["pad_t"]
    compile_pdf(name, picture(body, colours, w, h), w, h)


def build_stack(name, panels, geo=None):
    """Several panels in one column, stacked bottom to top; only the lowest carries the x-axis title."""
    geo = geo or STACK
    unit = geo["h"] + geo["pad_b"] + geo["pad_t"]
    bodies, colours = [], set()
    for i, (rows, group, caption) in enumerate(reversed(panels)):  # i = 0 is the bottom panel
        bodies += panel(rows, group, caption, geo, oy=i * unit, xlabel=(i == 0))
        colours |= {c for _, _, _, c, _, _ in rows}
    w, h = geo["w"] + geo["pad_l"] + geo["pad_r"], len(panels) * unit
    compile_pdf(name, picture(bodies, colours, w, h), w, h)


# ---------------------------------------------------------------------------
# Failure analysis figures, drawn from out/dashboard/errors.json (error_export.py).
# ---------------------------------------------------------------------------

LIGHT = "C9CEC9"   # the "nothing can be done" segment: present, but not competing for attention
BAR = {"w": 6.1, "pad_l": 1.65, "pad_r": 0.35, "pad_t": 0.3, "legend_gap": 0.4}
# the four selectors, in pipeline order, with the colours the budget figures already give them
SELECTOR_ROWS = [("top-k", "topk", GREY), ("v0", "coverage", INDIGO),
                 ("v1", "coverage_mod", AMBER), ("v2", "evidence", TEAL)]


def errors_json():
    return json.loads((OUT / "dashboard" / "errors.json").read_text())


def legend_below(L, entries, x, y, gap=0.42, swatch=0.26, inline=0.0):
    """A legend under the plot: colour chip then label. One entry per line, or in a row when `inline` gives the
    horizontal step between entries."""
    x0 = x
    for i, (colour, label) in enumerate(entries):
        if inline:
            x, yy = x0 + i * inline, y
        else:
            yy = y - i * gap
        L.append(f"\\fill[c{colour}] ({x:.3f},{yy - swatch / 2:.3f}) rectangle "
                 f"({x + swatch:.3f},{yy + swatch / 2:.3f});")
        L.append(f"\\node[anchor=west,font=\\scriptsize] at ({x + swatch + 0.14:.3f},{yy:.3f}) {{{label}}};")


def fig_failure(name="fig_failure", group="multi"):
    """Where the wrong answers come from, one stacked bar per selector over all of its questions."""
    data = [r for r in errors_json()["failure_split"] if r["group"] == group]
    by = {r["method"]: r for r in data}
    seg = [("right", TEAL, "answered right"),
           ("wrong_gold_right", CLAY, "wrong, right with gold pages"),
           ("wrong_gold_wrong", LIGHT, "wrong even with gold pages")]
    rows = [(lab, by[m]) for lab, m, _ in SELECTOR_ROWS if m in by]
    total = rows[0][1]["n"]
    w, pad_l, pad_r, pad_t, gap = (BAR[k] for k in ("w", "pad_l", "pad_r", "pad_t", "legend_gap"))
    bar_h, bar_gap = 0.46, 0.36  # the gap holds the count of a segment too narrow to label inside
    legend_h = len(seg) * gap + 0.3
    plot_h = len(rows) * (bar_h + bar_gap)
    pad_b = legend_h + 0.55
    L = []
    for i, (lab, r) in enumerate(rows):
        y = pad_b + plot_h - (i + 0.5) * (bar_h + bar_gap)
        L.append(f"\\node[anchor=east,font=\\scriptsize] at ({pad_l - 0.12:.3f},{y:.3f}) {{{lab}}};")
        x = pad_l
        for key, colour, _ in seg:
            dx = w * r[key] / total
            if dx <= 0:
                continue
            L.append(f"\\fill[c{colour}] ({x:.3f},{y - bar_h / 2:.3f}) rectangle "
                     f"({x + dx:.3f},{y + bar_h / 2:.3f});")
            if dx > 0.52:
                ink = "white" if colour in (TEAL, CLAY) else "black"
                L.append(f"\\node[font=\\scriptsize,text={ink}] at ({x + dx / 2:.3f},{y:.3f}) {{{r[key]}}};")
            else:  # too narrow for a label inside: put it above, in the segment's own colour
                L.append(f"\\node[font=\\tiny,text=c{colour},anchor=south] "
                         f"at ({x + dx / 2:.3f},{y + bar_h / 2 + 0.01:.3f}) {{{r[key]}}};")
            x += dx
    axis_y = pad_b + plot_h + 0.1
    L.append(f"\\node[anchor=north west,text=black!55,font=\\scriptsize] at ({pad_l:.3f},{pad_b - 0.3:.3f}) "
             f"{{{total} {'multi-page' if group == 'multi' else 'single-page'} questions, $k=5$}};")
    legend_below(L, [(c, lab) for _, c, lab in seg], pad_l, pad_b - 0.78, gap)
    h = pad_b + plot_h + pad_t + 0.12
    colours = {c for _, c, _ in seg}
    compile_pdf(name, picture(L, colours, pad_l + w + pad_r, h), pad_l + w + pad_r, h)


def grouped_bars(name, groups, series, ymax, ystep, ylabel, caption, note=None, geo=None, group_sub=None,
                 legend_inline=0.0, caption_pos="nw"):
    """Vertical grouped bars: `groups` are the x categories, `series` is [(label, colour, {group: value})]."""
    geo = geo or BAR
    w, pad_l, pad_r, pad_t, gap = (geo[k] for k in ("w", "pad_l", "pad_r", "pad_t", "legend_gap"))
    h = 3.5
    pad_b = (0.35 if legend_inline else len(series) * gap) + (1.6 if group_sub else 0.95)
    cell = w / len(groups)
    bw = min(0.42, cell / (len(series) + 1.1))
    L = []
    v = 0
    while v <= ymax + 1e-9:
        yy = pad_b + h * v / ymax
        L.append(f"\\draw[black!10,line width=0.3pt] ({pad_l:.3f},{yy:.3f}) -- ({pad_l + w:.3f},{yy:.3f});")
        L.append(f"\\node[anchor=east,text=black!55,font=\\scriptsize] at ({pad_l - 0.12:.3f},{yy:.3f}) {{{v:g}}};")
        v += ystep
    L.append(f"\\draw[black!45,line width=0.5pt] ({pad_l:.3f},{pad_b:.3f}) -- ({pad_l + w:.3f},{pad_b:.3f});")
    L.append(f"\\draw[black!45,line width=0.5pt] ({pad_l:.3f},{pad_b:.3f}) -- ({pad_l:.3f},{pad_b + h:.3f});")
    L.append(f"\\node[rotate=90,anchor=south,font=\\scriptsize] at ({pad_l - 0.68:.3f},{pad_b + h / 2:.3f}) "
             f"{{{ylabel}}};")
    for gi, gname in enumerate(groups):
        cx = pad_l + (gi + 0.5) * cell
        gfont = "\\scriptsize" if cell > 1.45 else "\\tiny"
        L.append(f"\\node[anchor=north,font={gfont}] at ({cx:.3f},{pad_b - 0.1:.3f}) {{{gname}}};")
        if group_sub and gname in group_sub:
            L.append(f"\\node[anchor=north,align=center,font=\\tiny,text=black!55] "
                     f"at ({cx:.3f},{pad_b - 0.4:.3f}) {{{group_sub[gname]}}};")
        span = len(series) * bw
        for si, (label, colour, values) in enumerate(series):
            val = values.get(gname)
            if val is None:
                continue
            x = cx - span / 2 + si * bw
            yy = pad_b + h * val / ymax
            L.append(f"\\fill[c{colour}] ({x + 0.02:.3f},{pad_b:.3f}) rectangle ({x + bw - 0.02:.3f},{yy:.3f});")
            spin = ",rotate=90,anchor=west" if bw < 0.38 else ""
            L.append(f"\\node[anchor=south,font=\\tiny,text=black!60{spin}] "
                     f"at ({x + bw / 2:.3f},{yy + 0.04:.3f}) {{{val:g}}};")
    legend_below(L, [(c, lab) for lab, c, _ in series], pad_l, pad_b - (1.1 if group_sub else 0.62), gap,
                 inline=legend_inline)
    if caption:
        cx = pad_l + 0.1 if caption_pos == "nw" else pad_l + w - 0.1
        L.append(f"\\node[anchor=north {'west' if caption_pos == 'nw' else 'east'},text=black!55,"
                 f"font=\\scriptsize] at ({cx:.3f},{pad_b + h - 0.05:.3f}) {{{caption}}};")
    if note:
        L.append(f"\\node[anchor=north east,text=black!55,font=\\scriptsize] "
                 f"at ({pad_l + w:.3f},{pad_b - 0.44:.3f}) {{{note}}};")
    total_h = pad_b + h + pad_t
    colours = {c for _, c, _ in series}
    compile_pdf(name, picture(L, colours, pad_l + w + pad_r, total_h), pad_l + w + pad_r, total_h)


def fig_reasoning(name="fig_reasoning"):
    """Does reasoning before answering help the reader? Same page sets, two readers."""
    data = errors_json()["reasoning"]
    label = {"topk": "top-k", "coverage": "v0", "gold": "gold pages"}
    groups = [label[r["method"]] for r in data]
    short = {label[r["method"]]: r["short"] for r in data}
    reason = {label[r["method"]]: r["reasoning"] for r in data}
    sub = {label[r["method"]]: f"+{r['wins']} / $-${r['losses']}\\\\$p={r['p']:.2f}$" for r in data}
    grouped_bars(name, groups,
                 [("short answer", INDIGO, short), ("reason, then answer", TEAL, reason)],
                 ymax=45, ystep=10, ylabel="reader accuracy (\\%)",
                 caption="multi-page questions, $k=5$", group_sub=sub)


def fig_missed_form(name="fig_missed_form"):
    """Which evidence modality each selector drops, over the gold pages of multi-page questions."""
    data = [r for r in errors_json()["missed_by_form"] if r["group"] == "multi"]
    forms = [f for f in FORM_ORDER if any(r["form"] == f for r in data)]
    counts = {r["form"]: r["pages"] for r in data}
    groups = [f"{f}" for f in forms]
    series = []
    for lab, m, colour in SELECTOR_ROWS:
        vals = {f: r["missed_pct"] for r in data if r["method"] == m for f in [r["form"]]}
        series.append((lab, colour, vals))
    grouped_bars(name, groups, series, ymax=58, ystep=10,
                 ylabel="gold pages missed (\\%)",
                 caption=None,
                 group_sub={f: f"$n={counts[f]}$" for f in forms}, legend_inline=1.32)


# One small panel per component of the ablation: the version below it against the version that adds it, inside
# each split of whether that component did its job (error_export.component_ablation).
ABLATION_FIGS = [
    ("decomposition", "fig_ablation_decompose", "did the question split into several needs?",
     "top-k", "v0", INDIGO, [("one need", "one need, no split"), ("$\\geq 2$ needs", "two or more needs")]),
    ("expected form", "fig_ablation_form", "did the prediction match the form actually on each gold page?",
     "v0", "v1", AMBER, [("none right", "predicts the form of no evidence page"), ("some right", "predicts the form of some evidence pages"),
                         ("all right", "predicts the form of every evidence page")]),
    ("granularity", "fig_ablation_granularity", "did every evidence page reach the VLM in the candidates?",
     "v0", "v2", TEAL, [("one missing", "an evidence page never reaches the VLM"),
                        ("all reach it", "every evidence page reaches the VLM")]),
    ("vlm facts", "fig_ablation_vlm", "what did the VLM state, and where?",
     "v0", "v2", TEAL, [("no fact", "no fact at all"), ("none", "facts, none on a gold page"),
                        ("some", "facts on some gold pages"), ("all", "facts on every gold page")]),
]


def fig_ablation():
    data = errors_json()["ablation"]
    for component, name, question, base_lab, new_lab, colour, splits in ABLATION_FIGS:
        rows = {r["split"]: r for r in data if r["component"] == component and r["question"] == question}
        groups = [short for short, full in splits if full in rows]
        base = {short: rows[full]["base_complete"] for short, full in splits if full in rows}
        new = {short: rows[full]["new_complete"] for short, full in splits if full in rows}
        sub = {short: f"$n={rows[full]['n']}$\\\\+{rows[full]['wins']} / $-${rows[full]['losses']}"
               for short, full in splits if full in rows}
        grouped_bars(name, groups, [(base_lab, GREY, base), (new_lab, colour, new)],
                     ymax=100, ystep=20, ylabel="questions with all evidence (\\%)",
                     caption=None, group_sub=sub, legend_inline=1.32)


def hbars(name, rows, series, xmax, xstep, xlabel, geo=None, legend_inline=3.2):
    """Horizontal grouped bars. The right form when the category names are long enough that vertical tick labels
    would collide, which is the case for the selector names."""
    geo = geo or BAR
    pad_r, pad_t = geo["pad_r"], geo["pad_t"]
    pad_l, w = 2.78, 4.95
    bar_h, row_gap = 0.2, 0.2
    row_h = len(series) * bar_h + row_gap
    pad_b = 1.3
    plot_h = len(rows) * row_h
    L = []
    v = 0
    while v <= xmax + 1e-9:
        x = pad_l + w * v / xmax
        L.append(f"\\draw[black!10,line width=0.3pt] ({x:.3f},{pad_b:.3f}) -- ({x:.3f},{pad_b + plot_h:.3f});")
        L.append(f"\\node[anchor=north,text=black!55,font=\\scriptsize] at ({x:.3f},{pad_b - 0.08:.3f}) {{{v:g}}};")
        v += xstep
    L.append(f"\\draw[black!45,line width=0.5pt] ({pad_l:.3f},{pad_b:.3f}) -- ({pad_l:.3f},{pad_b + plot_h:.3f});")
    L.append(f"\\node[anchor=north,font=\\scriptsize] at ({pad_l + w / 2:.3f},{pad_b - 0.38:.3f}) {{{xlabel}}};")
    for ri, (label, values) in enumerate(rows):
        top = pad_b + plot_h - ri * row_h
        L.append(f"\\node[anchor=east,font=\\scriptsize] at ({pad_l - 0.12:.3f},{top - row_h / 2 + 0.05:.3f}) "
                 f"{{{label}}};")
        for si, (slabel, colour, _) in enumerate(series):
            val = values.get(slabel)
            if val is None:
                continue
            y = top - row_gap / 2 - (si + 0.5) * bar_h
            dx = w * val / xmax
            L.append(f"\\fill[c{colour}] ({pad_l:.3f},{y - bar_h / 2 + 0.02:.3f}) rectangle "
                     f"({pad_l + dx:.3f},{y + bar_h / 2 - 0.02:.3f});")
            L.append(f"\\node[anchor=west,font=\\tiny,text=black!60] at ({pad_l + dx + 0.06:.3f},{y:.3f}) "
                     f"{{{val:g}}};")
    legend_below(L, [(c, lab) for lab, c, _ in series], pad_l, pad_b - 1.05, inline=legend_inline)
    h = pad_b + plot_h + pad_t
    colours = {c for _, c, _ in series}
    compile_pdf(name, picture(L, colours, pad_l + w + pad_r + 0.3, h), pad_l + w + pad_r + 0.3, h)


def two_metric_hbars(name, data):
    """complete-evidence recall and reader accuracy, one row per method."""
    rows = [(r["label"], {"all evidence selected": r["complete"], "reader correct": r["acc"]}) for r in data]
    hbars(name, rows,
          [("all evidence selected", INDIGO, None), ("reader correct", TEAL, None)],
          xmax=90, xstep=15, xlabel="\\% of multi-page questions ($k=5$)")


def fig_baselines(name="fig_baselines", group="multi"):
    """Section 1: v0 against the published baselines, all on the same ColQwen page scores."""
    two_metric_hbars(name, [r for r in errors_json()["baselines"] if r["group"] == group])


def fig_v2_ladder(name="fig_v2_ladder", group="multi"):
    """Section 3: v2 with its components removed one at a time, down to the top-k baseline."""
    by = {r["method"]: r for r in errors_json()["ladder"] if r["group"] == group}
    chain = [("evidence", "v2 (full)"), ("elem_coverage_mod", "$-$ VLM facts"),
             ("elem_coverage", "$-$ form discount"), ("elem_topk", "$-$ set coverage"),
             ("topk", "$-$ element scoring")]
    two_metric_hbars(name, [{**by[m], "label": lab} for m, lab in chain if m in by])


def fig_form_accuracy(name="fig_form_accuracy"):
    """Section 4: how good the expected-evidence-form predictor is, per form."""
    per = errors_json()["component_quality"]["expected_form"]["per_form"]
    groups = [r["form"] for r in per]
    grouped_bars(name, groups,
                 [("precision", INDIGO, {r["form"]: r["precision"] for r in per}),
                  ("recall", AMBER, {r["form"]: r["recall"] for r in per}),
                  ("form on the gold page predicted", TEAL, {r["form"]: r["page_hit"] for r in per})],
                 ymax=100, ystep=20, ylabel="\\%", caption=None,
                 group_sub={r["form"]: f"$n={r['labelled']}$" for r in per}, legend_inline=1.75)


def main():
    if not shutil.which("pdflatex"):
        raise SystemExit("pdflatex not found")
    FIG.mkdir(parents=True, exist_ok=True)
    print("figures in", FIG)
    # Standalone figures: one per column, full size.
    build("fig_budget_versions", VERSIONS_FIG, "multi", "multi-page questions ($n=310$)")
    build("fig_budget_v2", V2_FIG, "multi", "multi-page questions ($n=310$)")
    build("fig_budget_versions_single", VERSIONS_FIG, "control", "single-page questions ($n=453$)")
    build("fig_budget_v2_single", V2_FIG, "control", "single-page questions ($n=453$)")
    # The same panels at the stacked figure's size, one file each, for assembling the figure in LaTeX. Every panel
    # carries its own x-axis title, so they also stand on their own.
    for name, rows, group, _ in PANELS:
        build(f"fig_panel_{name}", rows, group, "", geo=STACK)
    # And the three of them already stacked, for anyone who wants one file.
    build_stack("fig_budget_column", [(rows, group, caption) for _, rows, group, caption in PANELS])
    # failure analysis
    fig_failure()
    fig_reasoning()
    fig_missed_form()
    fig_baselines()
    fig_v2_ladder()
    fig_form_accuracy()
    fig_ablation()
    (FIG / "figure_column.tex").write_text(SNIPPET)
    print("  figure_column.tex  (paste-able figure environment)")


if __name__ == "__main__":
    main()
