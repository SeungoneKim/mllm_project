#!/bin/bash
# HyDE arm: after proposer/hyde_qwen7b.jsonl and proposer/hyde_claude.jsonl exist, render the passages as text blocks,
# rescore every variant and re-analyse. Usage: ./run_hyde.sh <gpu>
cd "$(dirname "$0")" && set -e
PY=~/anaconda3/envs/cmu/bin/python
log() { echo "[$(date '+%F %T')] $*"; }
$PY hyde.py specs
for src in claude qwen7b; do $PY render.py specs --input proposer/hyde_${src}_specs.jsonl --out renders/${src}_hyde; done
CUDA_VISIBLE_DEVICES=${1:-2} $PY retrieve_midterm.py > out/log_midterm_scores4.txt 2>&1
$PY analyze_midterm.py > out/log_midterm_analyze4.txt 2>&1
log "hyde arm finished"
