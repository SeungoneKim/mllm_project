#!/bin/bash
# Midterm chain, run in screen. Waits for the inventory shards (screens inv0, inv1) and the page embeddings (pages),
# then: aggregate inventory -> pool ids -> open-model proposer -> renders -> Qwen-Image (2 GPUs) -> scores -> analysis.
cd "$(dirname "$0")"
PY=~/anaconda3/envs/cmu/bin/python
G0=${1:-2}; G1=${2:-3}
log() { echo "[$(date '+%F %T')] $*"; }

while screen -ls | grep -q -E "\.(inv0|inv1|pages|dryrun)\b"; do sleep 60; done
log "inventory and page embeddings finished"

$PY inventory.py aggregate --docs pool || exit 1
$PY proposer.py inputs_pool || exit 1
log "pool ids written: $(wc -l < proposer/id_map.csv) rows"

CUDA_VISIBLE_DEVICES=$G0 $PY proposer_local.py --inputs proposer/inputs_all.json --out proposer/specs_qwen7b.jsonl || exit 1
log "open-model proposer done"

$PY render.py specs --input proposer/specs_qwen7b.jsonl --out renders/qwen7b_code
$PY render.py generic --input proposer/specs_qwen7b.jsonl --out renders/qwen7b_generic
$PY render.py alt --input proposer/specs_qwen7b.jsonl --out renders/qwen7b_alt
for k in values palette subtype words; do $PY render.py perturb --kind $k --input proposer/specs_qwen7b.jsonl --out renders/qwen7b_pert_$k; done
$PY render.py questions
log "code renders done"

# Qwen-Image for the open-model specs, two shards (resumable), while the GPUs are free of the inventory.
CUDA_VISIBLE_DEVICES=$G0 $PY gen_images.py --specs proposer/specs_qwen7b.jsonl --out renders/qwen7b_gen --shard 0 --nshards 2 > out/log_gen_qwen7b_shard0.txt 2>&1 &
CUDA_VISIBLE_DEVICES=$G1 $PY gen_images.py --specs proposer/specs_qwen7b.jsonl --out renders/qwen7b_gen --shard 1 --nshards 2 > out/log_gen_qwen7b_shard1.txt 2>&1 &
wait
log "generated images: $(ls renders/qwen7b_gen/*.png 2>/dev/null | wc -l)"

CUDA_VISIBLE_DEVICES=$G0 $PY retrieve_midterm.py > out/log_midterm_scores.txt 2>&1 || exit 1
$PY analyze_midterm.py > out/log_midterm_analyze.txt 2>&1
log "chain finished"
