"""Step 6e (CPU): assemble the paper's Ideas 2 + 3 section as a tree to drop into the Overleaf project.

  python paper.py          # writes out/paper/{idea2.tex, figures/idea2/*.pdf, tables/idea2/*.tex}

Run `python error_export.py && python figures.py && python tables.py` first; this only copies and writes the
skeleton. `idea2.tex` carries the section structure and the floats, and no prose: the body paragraphs are written
by hand in Overleaf.
"""
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "out"
PAPER = OUT / "paper"
FIG_DST = PAPER / "figures" / "idea2"
TAB_DST = PAPER / "tables" / "idea2"

# Every float, in the order the section uses them. Figures and tables that show the same numbers are both
# shipped; the skeleton activates the table and leaves the figure commented out next to it, so the choice is a
# one-line edit in Overleaf rather than a regeneration here.
SKELETON = r"""% =====================================================================
% Ideas 2 + 3: complementarity- and modality-aware evidence selection
% Floats only: which table and which figure belongs under each paragraph.
%   figures  figures/idea2/*.pdf      (python figures.py)
%   tables   tables/idea2/*.tex       (python tables.py)
% Requires: graphicx, booktabs, amsmath.  Nothing else.
% =====================================================================

\paragraph{Setup}
\label{sec:idea2:setup}
% what the three versions change: Table~\ref{tab:idea2_pipeline_versions}
\input{tables/idea2/tab_versions}

\subsection{Results and Discussion}

% ---------------------------------------------------------------------
\paragraph{Main results}
\label{sec:idea2:main}
% (1a) v0 against the published baselines: Table~\ref{tab:idea2_baselines}
\input{tables/idea2/tab_baselines}
% (1b) how much the reader has left to give: Table~\ref{tab:idea2_reasoning}
\input{tables/idea2/tab_reasoning}
% (2)  v0 vs v1 vs v2: Table~\ref{tab:idea2_main}  (the v2 variants live in Ablation 1)
\input{tables/idea2/tab_main}

\begin{figure}[t]
  \centering
  \includegraphics[width=\columnwidth]{figures/idea2/fig_panel_a_versions.pdf}\\
  \includegraphics[width=\columnwidth]{figures/idea2/fig_panel_c_versions_single.pdf}
  \caption{Questions whose every evidence page is selected, against the page budget $k$, on the multi-page
    questions (top) and the single-page control set (bottom). v1 is drawn dashed because it tracks v0 almost
    exactly. The multi-page panel starts at $k=3$: a question needing two pages cannot be complete at one page.
    Note the truncated $y$ axis.}
  \label{fig:idea2_budget}
\end{figure}

% alternatives, if the tables above are cut for space:
% figures/idea2/fig_baselines.pdf        the baseline table as a figure
% figures/idea2/fig_reasoning.pdf        the reasoning table as a figure
% figures/idea2/fig_budget_versions.pdf  the multi-page panel on its own, full size
% figures/idea2/fig_budget_column.pdf    all three budget panels in one file

% ---------------------------------------------------------------------
\paragraph{Failure analysis}
\label{sec:idea2:failure}
% where the wrong answers come from: Table~\ref{tab:idea2_failure}, Figure~\ref{fig:idea2_failure}
\input{tables/idea2/tab_failure}

\begin{figure}[t]\centering
  \includegraphics[width=\columnwidth]{figures/idea2/fig_failure.pdf}
  \caption{Every multi-page question in exactly one band at $k=5$, divided by what the \emph{same} reader does
    when handed the labelled evidence pages instead of the selected ones. Only the middle band is reachable by a
    better selector; the last is four to six times larger and no version moves it.}
  \label{fig:idea2_failure}
\end{figure}

% by modality: Table~\ref{tab:idea2_missed_form}, Figure~\ref{fig:idea2_missed_form}
\input{tables/idea2/tab_missed_form}

\begin{figure}[t]\centering
  \includegraphics[width=\columnwidth]{figures/idea2/fig_missed_form.pdf}
  \caption{Share of the gold pages of each evidence form that each selector left out, multi-page questions at
    $k=5$. Tables are the hard modality for every version and the only form on which the versions separate.}
  \label{fig:idea2_missed_form}
\end{figure}

% ---------------------------------------------------------------------
\paragraph{Ablation 1: why does v2 work?}
\label{sec:idea2:ablation_v2}
% one table: components removed one at a time, then the controls that swap what the VLM reads or which VLM.
% Table~\ref{tab:idea2_ladder}
\input{tables/idea2/tab_ladder}

\begin{figure}[t]\centering
  \includegraphics[width=\columnwidth]{figures/idea2/fig_panel_b_v2.pdf}
  \caption{The v2 controls, which change what the VLM reads (element crops, whole pages, whole pages at the
    crops' token budget) or which VLM reads it. Multi-page questions; note the truncated $y$ axis.}
  \label{fig:idea2_v2_controls}
\end{figure}

% alternative: figures/idea2/fig_v2_ladder.pdf   the ladder table as a figure

% ---------------------------------------------------------------------
\paragraph{Ablation 2: is each added component good, and does the selector use it?}
\label{sec:idea2:ablation_components}
% each component's own quality, with a reference point per row: Table~\ref{tab:idea2_component_quality}
\input{tables/idea2/tab_component_quality}
% whether the selector converts it: Table~\ref{tab:idea2_ablation}, Figure~\ref{fig:idea2_ablation}
\input{tables/idea2/tab_ablation}

\begin{figure*}[t]
  \centering
  \includegraphics[width=0.48\textwidth]{figures/idea2/fig_ablation_decompose.pdf}\hfill
  \includegraphics[width=0.48\textwidth]{figures/idea2/fig_ablation_form.pdf}\\[4pt]
  \includegraphics[width=0.48\textwidth]{figures/idea2/fig_ablation_granularity.pdf}\hfill
  \includegraphics[width=0.48\textwidth]{figures/idea2/fig_ablation_vlm.pdf}
  \caption{Each component against the version below it, with the multi-page questions split by whether that
    component did its job. Top left: decomposition. Top right: the expected evidence form. Bottom left:
    element-level retrieval, split by whether the candidate pool held the gold pages. Bottom right: the VLM's
    facts, split by where they landed. $n$ and the win/loss counts are under each split.}
  \label{fig:idea2_ablation}
\end{figure*}

% ---------------------------------------------------------------------
% Appendix material: the form predictor broken down per form. One row of
% tab_component_quality covers it in the main text; move this where it fits.
% \input{tables/idea2/tab_form_accuracy}
% or as a figure: figures/idea2/fig_form_accuracy.pdf
"""


def main():
    missing = [p for p in (OUT / "figures", OUT / "tables") if not p.exists()]
    if missing:
        raise SystemExit(f"run figures.py and tables.py first (missing {', '.join(map(str, missing))})")
    for d in (FIG_DST, TAB_DST):
        shutil.rmtree(d, ignore_errors=True)
        d.mkdir(parents=True, exist_ok=True)
    figs = sorted((OUT / "figures").glob("*.pdf"))
    for p in figs:
        shutil.copy2(p, FIG_DST / p.name)
    tabs = sorted((OUT / "tables").glob("*.tex"))
    for p in tabs:
        shutil.copy2(p, TAB_DST / p.name)
    (PAPER / "idea2.tex").write_text(SKELETON)
    print(f"paper tree in {PAPER}")
    print(f"  idea2.tex")
    print(f"  figures/idea2/  {len(figs)} pdf")
    print(f"  tables/idea2/   {len(tabs)} tex")


if __name__ == "__main__":
    main()
