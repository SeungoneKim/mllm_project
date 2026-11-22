#!/bin/bash
# Generated-image controls for both proposers: Qwen-Image drawings of the words-swapped, generic and other-candidate
# specs. Waits for the post-Claude rerun (screen postclaude), uses both GPUs, then rescores and re-analyses.
cd "$(dirname "$0")"
PY=~/anaconda3/envs/cmu/bin/python
G0=${1:-2}; G1=${2:-3}
log() { echo "[$(date '+%F %T')] $*"; }
while screen -ls | grep -q -E "\.postclaude\b"; do sleep 60; done
log "post-claude rerun finished; dumping control specs"
set -e
for src in claude qwen7b; do
  in=proposer/specs.jsonl; [ $src = qwen7b ] && in=proposer/specs_qwen7b.jsonl
  $PY render.py dump --control perturb --kind words --input $in --out proposer/controls/${src}_pert_words.jsonl
  $PY render.py dump --control generic --input $in --out proposer/controls/${src}_generic.jsonl
  $PY render.py dump --control alt --input $in --out proposer/controls/${src}_alt.jsonl
done
set +e
gen() {  # gen <gpu> <src> <control>
  CUDA_VISIBLE_DEVICES=$1 $PY gen_images.py --specs proposer/controls/$2_$3.jsonl --out renders/$2_gen_$3 > out/log_gen_$2_$3.txt 2>&1
  log "$2 $3: $(ls renders/$2_gen_$3/*.png 2>/dev/null | wc -l) images"
}
# GPU 0 takes the claude controls, GPU 1 the qwen7b controls; the two sequences run in parallel.
( gen $G0 claude pert_words; gen $G0 claude generic; gen $G0 claude alt ) &
( gen $G1 qwen7b pert_words; gen $G1 qwen7b generic; gen $G1 qwen7b alt ) &
wait
log "generation done"
CUDA_VISIBLE_DEVICES=$G0 $PY retrieve_midterm.py > out/log_midterm_scores3.txt 2>&1 || exit 1
$PY analyze_midterm.py > out/log_midterm_analyze3.txt 2>&1
log "gen controls finished"
