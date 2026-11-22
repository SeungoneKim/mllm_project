#!/bin/bash
# Final phase: inventory over every LongDocURL document (vLLM backend; resumable, done pages are skipped).
# Usage: screen -dmS inv0 ./run_final_inventory.sh <gpu> <shard> <nshards>     (check nvidia-smi first)
cd "$(dirname "$0")"
export HF_HOME=/media/ephemeral/dre/hf        # local copy of Qwen2.5-VL-7B (NFS loading takes 10+ minutes)
export VLLM_USE_FLASHINFER_SAMPLER=0          # the FlashInfer sampler needs a compiler that cavado lacks
CUDA_VISIBLE_DEVICES=$1 ~/anaconda3/envs/cmu/bin/python inventory.py run --dataset longdocurl --docs all --backend vllm \
  --shard $2 --nshards $3 --batch 64 >> out/final/log_inventory_shard$2.txt 2>&1
