#!/bin/bash
# Final phase: the overnight chain on one GPU (resumable: every stage skips what is already done).
# Usage: screen -dmS night0 ./run_final_night.sh 0 0 2 pages      inventory shard 0 of 2, then ColQwen page embeddings, then sync
#        screen -dmS night1 ./run_final_night.sh 1 1 2            inventory shard 1 of 2 only
# Before each stage it waits until the GPU is idle (under 500 MiB in use), so it never takes a GPU someone else is using.
cd "$(dirname "$0")"
LOG=out/final/log_night_gpu$1.txt
wait_gpu() {
  until [ "$(nvidia-smi -i $1 --query-gpu=memory.used --format=csv,noheader,nounits)" -lt 500 ]; do
    echo "$(date '+%F %T') GPU $1 busy, waiting" >> $LOG; sleep 300
  done
}
wait_gpu $1; echo "$(date '+%F %T') inventory shard $2 of $3 starts" >> $LOG
./run_final_inventory.sh $1 $2 $3; echo "$(date '+%F %T') inventory shard $2 ended, exit $?" >> $LOG
if [ "$4" = pages ]; then
  sleep 60; wait_gpu $1; echo "$(date '+%F %T') ColQwen page embeddings start" >> $LOG
  ./run_final_pages.sh $1; echo "$(date '+%F %T') ColQwen page embeddings ended, exit $?" >> $LOG
  # durable copy on shared storage (the working store on /media/ephemeral is local to cavado)
  rsync -a /media/ephemeral/dre/mmml_idea4/ /media/general_storage6/drestorage/mmml_idea4/ >> out/final/log_sync_store.txt 2>&1
  echo "$(date '+%F %T') sync to general_storage6 ended, exit $?" >> $LOG
fi
