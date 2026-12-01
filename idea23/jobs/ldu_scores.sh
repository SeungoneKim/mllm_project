#!/bin/bash
# LongDocURL (IDEA23_BENCH=longdocurl): every score v2_page_tab needs, after the index jobs (embed.py pages, segment.py,
# embed.py elements, decompose.py, need_forms.py). Run in one GPU job from idea23/, e.g.
#   sbatch -J ldu_scores --time=08:00:00 --export=ALL,IDEA23_BENCH=longdocurl,MODELS="..." jobs/gpu.sbatch bash jobs/ldu_scores.sh
# Each step is skipped when its output exists, so the job can be rerun after a failure.
set -e
export IDEA23_BENCH=longdocurl
O=out_longdocurl
step() { echo "== $* $(date +%T)"; "$@"; }
[ -f $O/scores.pkl ] || step $PY -u embed.py score
[ -f $O/element_scores.pkl ] || step $PY -u embed.py score_elements
[ $(wc -l < $O/decomp_d3.jsonl 2>/dev/null || echo 0) -ge 2267 ] || DECOMP=d3 step $PY -u decompose.py
[ $(wc -l < $O/need_forms_d3.jsonl 2>/dev/null || echo 0) -ge 2267 ] || DECOMP=d3 step $PY -u need_forms.py
[ -f $O/scores_d3.pkl ] || step $PY -u embed.py score d3
step $PY -u embed.py tables_head
[ -f $O/element_scores_d3_tabhead.pkl ] || step $PY -u embed.py score_elements d3 1
[ -f $O/table_text_scores.pkl ] || step $PY -u table_text.py
[ -f $O/page_text_scores.pkl ] || step $PY -u page_text.py
IDEA23_VERSION=v2_page_tab step $PY -u selection.py --candidates
echo "== done $(date +%T)"
