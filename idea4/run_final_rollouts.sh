#!/bin/bash
# Final phase: rollouts of the prompted proposer on LongDocURL (resumable), then renders, scores and the training set.
# Usage: screen -dmS rollouts ./run_final_rollouts.sh <gpu>     (check nvidia-smi first)
# Scoring waits until the ColQwen2.5 page embeddings of every document exist (run_final_pages.sh).
cd "$(dirname "$0")"
export HF_HOME=/media/ephemeral/dre/hf VLLM_USE_FLASHINFER_SAMPLER=0
PY=~/anaconda3/envs/cmu/bin/python
LOG=out/final/log_rollouts.txt
EMB=/media/ephemeral/dre/mmml_idea4/longdocurl/colqwen
for kind in spec hyde; do
  echo "$(date '+%F %T') sample $kind" >> $LOG
  CUDA_VISIBLE_DEVICES=$1 $PY rollout.py sample --dataset longdocurl --kind $kind >> $LOG 2>&1 || exit 1
done
echo "$(date '+%F %T') render" >> $LOG
$PY rollout.py render --dataset longdocurl >> $LOG 2>&1 || exit 1
until [ "$(ls $EMB | wc -l)" -ge "$(wc -w < out/final/longdocurl/all_docs.txt)" ] && ! pgrep -f "retrieve.py pages" > /dev/null; do
  echo "$(date '+%F %T') waiting for page embeddings ($(ls $EMB | wc -l) docs)" >> $LOG; sleep 300
done
echo "$(date '+%F %T') score" >> $LOG
CUDA_VISIBLE_DEVICES=$1 $PY rollout.py score --dataset longdocurl >> $LOG 2>&1 || exit 1
echo "$(date '+%F %T') build" >> $LOG
$PY build_train.py --dataset longdocurl >> $LOG 2>&1
echo "$(date '+%F %T') done" >> $LOG
