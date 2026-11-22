#!/bin/bash
# Second validation on the 144 assignment-2 questions: the two-candidate-type variant.
cd "$(dirname "$0")" && set -e
PY=~/anaconda3/envs/cmu/bin/python
$PY render.py alt --input proposer/specs.jsonl --out renders/claude_alt
CUDA_VISIBLE_DEVICES=2 $PY retrieve_midterm.py
$PY analyze_midterm.py
echo "dry run 2 finished $(date)"
