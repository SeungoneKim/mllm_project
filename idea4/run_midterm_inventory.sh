#!/bin/bash
# Midterm: inventory over every document of the 304-question pool (resumable; done pages are skipped).
# Usage: ./run_midterm_inventory.sh <gpu> <shard> <nshards>
cd "$(dirname "$0")"
CUDA_VISIBLE_DEVICES=$1 ~/anaconda3/envs/cmu/bin/python inventory.py run --docs pool --shard $2 --nshards $3 --batch 16 \
  > out/inventory/log_pool_shard$2.txt 2>&1
