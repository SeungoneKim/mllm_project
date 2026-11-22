#!/bin/bash
# After the upper-bound proposer wrote proposer/outputs_new_*.json: merge specs, render the new Claude items
# (code, generic, alt, perturbations), generate their Qwen-Image renders, rescore everything, re-analyse.
cd "$(dirname "$0")" && set -e
PY=~/anaconda3/envs/cmu/bin/python
G=${1:-2}
log() { echo "[$(date '+%F %T')] $*"; }
$PY proposer.py collect_new
$PY render.py specs --input proposer/specs.jsonl --out renders/code
$PY render.py generic --input proposer/specs.jsonl --out renders/claude_generic
$PY render.py alt --input proposer/specs.jsonl --out renders/claude_alt
for k in values palette subtype words; do $PY render.py perturb --kind $k --input proposer/specs.jsonl --out renders/claude_pert_$k; done
log "claude renders done"
CUDA_VISIBLE_DEVICES=$G $PY gen_images.py --specs proposer/specs.jsonl --out renders/gen > out/log_gen_claude_new.txt 2>&1
log "generated images: $(ls renders/gen/*.png | wc -l)"
CUDA_VISIBLE_DEVICES=$G $PY retrieve_midterm.py > out/log_midterm_scores2.txt 2>&1
$PY analyze_midterm.py > out/log_midterm_analyze2.txt 2>&1
log "post-claude finished"
