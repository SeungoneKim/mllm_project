#!/bin/bash
# Midterm: ColQwen2.5 page embeddings for every pool document (cached per document). Usage: ./run_midterm_pages.sh <gpu>
cd "$(dirname "$0")"
CUDA_VISIBLE_DEVICES=$1 ~/anaconda3/envs/cmu/bin/python retrieve.py pages --docs pool > out/log_colqwen_pages_pool.txt 2>&1
