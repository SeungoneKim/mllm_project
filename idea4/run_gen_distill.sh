#!/bin/bash
# Final phase: Qwen-Image-2.1 drawings of the distilled (distill_v3 ck100) test specs, for spec types chart/figure/table,
# 4 candidates (seeds 777-780). Meant for an A100 host (midterm: 19 s per image there); 179 specs x 4 = 716 images.
# Usage (on the A100 host):  screen -dmS gendistill ./run_gen_distill.sh <gpu> [<seed> ...]     (check nvidia-smi first)
#   two GPUs:  ./run_gen_distill.sh 0 777 778  and  ./run_gen_distill.sh 1 779 780  in two screens
# Uses only shared storage (home + general_storage6). Resumable: existing PNGs are skipped.
# Images: $OUT/seed<k>/<pid>.png; prompts and timings: $OUT/seed<k>/prompts_shard0.jsonl. Log: $OUT/log_gpu<gpu>.txt
# Scoring is done afterwards on cavado (ColQwen page embeddings live there).
cd "$(dirname "$0")"
export HF_HOME=/media/general_storage6/drestorage/HuggingFace   # Qwen-Image-2.1 rev d26bb61, 31 GB
GPU=$1; shift
SEEDS=${@:-777 778 779 780}
OUT=/media/general_storage6/drestorage/mmml_idea4/gen_distill_v3
mkdir -p $OUT
echo "=== $(date) $(hostname) gpu $GPU seeds $SEEDS" >> $OUT/log_gpu$GPU.txt
for S in $SEEDS; do
  CUDA_VISIBLE_DEVICES=$GPU ~/anaconda3/envs/cmu/bin/python gen_images.py \
    --specs out/final/eval/distill_v3_ck100/specs.jsonl --types chart,figure,table \
    --seed $S --out $OUT/seed$S >> $OUT/log_gpu$GPU.txt 2>&1 || exit 1
done
echo "=== $(date) done" >> $OUT/log_gpu$GPU.txt
