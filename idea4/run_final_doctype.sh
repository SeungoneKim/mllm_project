#!/bin/bash
# Final phase: document type of every LongDocURL document (first page, Qwen2.5-VL-7B, vLLM), after a one-off check.
# Usage: screen -dmS doctype ./run_final_doctype.sh <gpu>     (check nvidia-smi first)
cd "$(dirname "$0")"
export HF_HOME=/media/ephemeral/dre/hf VLLM_USE_FLASHINFER_SAMPLER=0
PY=~/anaconda3/envs/cmu/bin/python
CUDA_VISIBLE_DEVICES=$1 $PY doctype.py check >> out/final/log_doctype.txt 2>&1
CUDA_VISIBLE_DEVICES=$1 $PY doctype.py run --dataset longdocurl >> out/final/log_doctype.txt 2>&1
