#!/bin/bash
# Final phase: checkpoint selection on LongDocURL dev (greedy reward; plan Section 6). Never touches MMLongBench-Doc.
# Usage: screen -dmS sel_<kind> ./run_final_select.sh <gpu> <spec|hyde> <run_dir> <ckpt> [<ckpt> ...]
#   <ckpt> = a subfolder of <run_dir> (checkpoint-150, final), an absolute adapter path, or "base" (untrained model).
#   Tag per checkpoint: <kind>_<run name>_<ckpt> (or <kind>_base). One line per checkpoint in rollouts/dev_selection.txt.
# Resumable (rollout.py skips finished questions). Log: out/final/log_select_<kind>.txt
cd "$(dirname "$0")"
export HF_HOME=/media/ephemeral/dre/hf VLLM_USE_FLASHINFER_SAMPLER=0
GPU=$1; KIND=$2; RUN=$3; shift 3
PY=~/anaconda3/envs/cmu/bin/python
LOG=out/final/log_select_$KIND.txt
R="$PY rollout.py --dataset longdocurl"
for CK in "$@"; do
  if [ "$CK" = base ]; then AD=""; TAG=${KIND}_base
  else AD=$([[ $CK = /* ]] && echo $CK || echo $RUN/$CK); TAG=${KIND}_$(basename $RUN)_$(basename $CK); fi
  echo "=== $(date) $TAG adapter=${AD:-none}" >> $LOG
  CUDA_VISIBLE_DEVICES=$GPU $R sample --kind $KIND --split dev --k 0 ${AD:+--adapter $AD} --tag $TAG >> $LOG 2>&1 || exit 1
  [ $KIND = spec ] && { $R render --tag $TAG >> $LOG 2>&1 || exit 1; }
  CUDA_VISIBLE_DEVICES=$GPU $R score --tag $TAG >> $LOG 2>&1 || exit 1
  $R reward --kind $KIND --tag $TAG 2>&1 | tee -a $LOG
done
echo "=== $(date) done" >> $LOG
