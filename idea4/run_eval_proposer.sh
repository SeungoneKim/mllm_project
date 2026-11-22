#!/bin/bash
# Final phase: test evaluation of a proposer on the 304 MMLongBench-Doc questions (once per model; nothing is tuned on it).
# Usage: screen -dmS eval ./run_eval_proposer.sh <gpu> <name> [adapter_dir|""] [spec|hyde]     (check nvidia-smi first)
cd "$(dirname "$0")"
export HF_HOME=/media/ephemeral/dre/hf
CUDA_VISIBLE_DEVICES=$1 ~/anaconda3/envs/cmu/bin/python eval_proposer.py --name $2 ${3:+--adapter $3} --kind ${4:-spec} \
  >> out/final/log_eval_$2.txt 2>&1
