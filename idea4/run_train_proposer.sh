#!/bin/bash
# Final phase: train the proposer (rejection-sampling fine-tuning). DO NOT RUN before André's "let's go".
# Usage: screen -dmS train ./run_train_proposer.sh <gpu> [config] [--set key=value ...]     (check nvidia-smi first)
#   dry run: screen -dmS dryrun ./run_train_proposer.sh 0 configs/train_proposer.yaml \
#              --set run_name=dryrun max_steps=20 n_train=32 n_dev=32 eval_steps=10 save_steps=10 report_to=none
# Resumable: a rerun with the same run_name continues from the last checkpoint.
cd "$(dirname "$0")"
export HF_HOME=/media/ephemeral/dre/hf
GPU=$1; CFG=${2:-configs/train_proposer.yaml}; shift; [ $# -gt 0 ] && shift
NAME=$(grep -oP '(?<=run_name=)\S+' <<< "$*" || grep -oP '^run_name:\s*\K\S+' $CFG)
CUDA_VISIBLE_DEVICES=$GPU ~/anaconda3/envs/cmu/bin/python train_proposer.py --config $CFG "$@" \
  >> out/final/log_train_$NAME.txt 2>&1
