#!/bin/bash
# Validation of the midterm scoring on the 144 assignment-2 questions (claude source only): controls, scores, analysis.
cd "$(dirname "$0")"
PY=~/anaconda3/envs/cmu/bin/python
$PY render.py generic --input proposer/specs.jsonl --out renders/claude_generic
for k in values palette subtype words; do $PY render.py perturb --kind $k --input proposer/specs.jsonl --out renders/claude_pert_$k; done
CUDA_VISIBLE_DEVICES=2 $PY retrieve_midterm.py
$PY analyze_midterm.py
echo "dry run finished $(date)"
