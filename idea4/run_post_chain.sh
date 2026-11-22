#!/bin/bash
# After the midterm chain (screen "chain") ends: real-crop oracle on the full pool, then the analysis.
cd "$(dirname "$0")"
PY=~/anaconda3/envs/cmu/bin/python
while screen -ls | grep -q -E "\.chain\b"; do sleep 120; done
echo "[$(date '+%F %T')] chain gone; running crops on the pool"
CUDA_VISIBLE_DEVICES=${1:-2} $PY crops.py > out/log_crops_pool.txt 2>&1
$PY analyze_midterm.py > out/log_midterm_analyze.txt 2>&1
echo "[$(date '+%F %T')] post-chain done"
