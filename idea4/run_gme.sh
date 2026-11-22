#!/bin/bash
# Second-retriever run (GME): index every pool page, score every query variant, analyse into out/midterm_gme.
# Usage: ./run_gme.sh <gpu>   (resumable: pages already indexed are skipped)
cd "$(dirname "$0")" && set -e
PY=~/anaconda3/envs/cmu/bin/python
G=${1:-1}
log() { echo "[$(date '+%F %T')] $*"; }
log "GME pages on GPU $G"
CUDA_VISIBLE_DEVICES=$G $PY retrieve_gme.py pages > out/log_gme_pages.txt 2>&1
log "GME pages done: $(ls cache/gme/*.pt | wc -l) documents"
CUDA_VISIBLE_DEVICES=$G $PY retrieve_gme.py queries > out/log_gme_queries.txt 2>&1
log "GME queries done"
MIDTERM_DIR=midterm_gme $PY analyze_midterm.py > out/log_gme_analyze.txt 2>&1
log "GME analysis done: out/midterm_gme/summary.md"
