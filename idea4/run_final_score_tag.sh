#!/bin/bash
# Final phase: render + score + dev reward for an existing samples_spec_<tag>.jsonl (e.g. the Claude teacher specs).
# Usage: screen -dmS score_<tag> ./run_final_score_tag.sh <gpu> <tag>      Log: out/final/log_score_<tag>.txt
cd "$(dirname "$0")"
export HF_HOME=/media/ephemeral/dre/hf
R="$HOME/anaconda3/envs/cmu/bin/python rollout.py --dataset longdocurl"
LOG=out/final/log_score_$2.txt
$R render --tag $2 >> $LOG 2>&1 && CUDA_VISIBLE_DEVICES=$1 $R score --tag $2 >> $LOG 2>&1 && $R reward --tag $2 2>&1 | tee -a $LOG
