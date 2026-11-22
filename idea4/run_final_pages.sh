#!/bin/bash
# Final phase: ColQwen2.5 page embeddings for every LongDocURL document (cached per document, resumable).
# Usage: screen -dmS pages ./run_final_pages.sh <gpu>     (check nvidia-smi first)
cd "$(dirname "$0")"
export HF_HOME=/media/ephemeral/dre/hf
CUDA_VISIBLE_DEVICES=$1 ~/anaconda3/envs/cmu/bin/python retrieve.py pages --dataset longdocurl --docs all \
  >> out/final/log_colqwen_pages.txt 2>&1
