# Idea 4, Part A: human simulation of the proposer

All commands run from this folder with the conda env `cmu`:

```
PY=~/anaconda3/envs/cmu/bin/python
```

## Steps

1. **Sample.** `$PY sample.py`
   Writes `out/sample.csv` (gold included), `out/sample_docs.txt`, and renders every page of the 37 sampled
   documents to `cache/pages/<doc_stem>/<page:04d>.jpg` (144 dpi, long side at most 1600 px, JPEG 90).
   Seed 777. 40 items (12 chart, 12 table, 8 figure, 8 text, at most 2 per document) plus 3 practice items.
   Practice items come from documents outside the real sample, so their gold pages give no hint about a real item.

2. **Content inventory (GPU).** `screen -S inventory ./run_inventory.sh`
   One process per GPU (`inventory.py run --shard k --nshards 2`), then `inventory.py aggregate`.
   Writes `out/inventory/pages.jsonl` (per page: raw output, parsed elements with boxes in [0, 1], OCR text and
   method), `out/inventory/docs.json` (per document counts) and `out/inventory/check.txt` (gold-type recall).
   The run is resumable. Pages with fewer than 20 text-layer words get OCR: tesseract when it is readable
   (at least 5 words, mean confidence 70 or more), otherwise a transcription by the same VLM.

3. **Form.** `$PY build_form.py` (or `--inventory labels` for the label-based fallback).
   Writes `annotation/items.js` and `annotation/img/<item_id>.jpg`, runs the blindness checks, and zips the
   folder as `annotation.zip`. Annotators unzip it and double-click `annotation/index.html`. Work autosaves in
   the browser; **Export** downloads `annotations_<name>_<YYYYMMDD-HHMM>.json`.

4. **Analysis.** `$PY analyze_A.py annotations_A.json annotations_B.json`
   Writes `out/partA/` (`metrics.json`, `summary.md`, `items_long.csv`, `cues.csv`, `fig_partA*.pdf`).
   Practice items are ignored. Synthetic files are refused unless `--allow-synthetic` is given; their results go
   to `tests/out_SYNTHETIC/`, never to `out/partA/`.

## Part B: machine proposer, image generation, retrieval

1. `$PY proposer.py inputs` writes blind proposer inputs (question, document type, page count, inventory) for the
   144 pool questions in the sampled documents. The proposer (Claude Opus 5.5, fresh context; see `AI_USAGE.md`)
   writes `proposer/outputs_*.json`; `$PY proposer.py collect` checks them into `proposer/specs.jsonl`.
2. `$PY render.py specs` (code drawings), `$PY render.py questions` (question as image),
   `gen_images.py` (Qwen-Image-2.1). André's step-2 specs: `proposer/human_specs.jsonl`, `renders/*_human/`.
3. `retrieve.py pages` then `retrieve.py queries` (ColQwen2.5; models in `/media/ephemeral/dre/hf` because the
   `HF_HOME` quota is full). Writes `out/partB/scores.jsonl`.
4. `$PY analyze_B.py` writes `out/partB/` (summary, metrics, ranks, figures).

## Tests

- `$PY tests/make_synthetic.py` writes two random `tests/annotations_SYNTHETIC_*.json` files (random values,
  not annotations). `$PY analyze_A.py --allow-synthetic tests/annotations_SYNTHETIC_*.json` runs the full analysis.
- `build_form.py` checks that `items.js` parses, every image exists, gold fields decode, items hold only the
  allowed fields, and no document name, answer or evidence label appears in plain text in `annotation/`.
- The form was not tested in a browser (no browser on the cluster). Its scripts were syntax-checked with `esprima`.

## Models and downloads

| Model | Use | Size | Location |
|---|---|---|---|
| `Qwen/Qwen2.5-VL-7B-Instruct` | Step 2 inventory and OCR fallback | 16.6 GB (bf16) | `$HF_HOME/hub` |
| `vidore/colqwen2.5-v0.2` + `vidore/colqwen2.5-base` | Part B retriever | 0.24 GB + 7.5 GB | `/media/ephemeral/dre/hf` |
| `Qwen/Qwen-Image-2.1` | Part B image generation (already on the cluster) | 31 GB | `$HF_HOME/hub` |

Run with Hugging Face transformers 5.18 (greedy decoding, images resized to at most 1 megapixel, sides multiples
of 28). vLLM 0.10.1.1 in `cmu` fails to load the model with transformers 5.18 (a rope config conflict), so it
was not used. Python packages added to `cmu`: `pymupdf`, `pytesseract`, `esprima` (form syntax check).

## Notes

- 9 questions list an evidence page outside the PDF; they are excluded from the pool.
- The inventory has no "layout" type. In `check.txt`, layout gold counts as found when text or other is listed.
- Answers of 4 items appear in their own question (multiple-choice questions). This is visible by design.

## Project layout (read in this order)

**Start here.** `README.md` (commands), `AI_USAGE.md` (dated log of decisions and agent work), `../../MIDTERM_PLAN.md`.

**The pipeline, one script per stage.**

| Stage | Script | Output |
|---|---|---|
| Data | `common.py` (paths, QA loading, 304-question pool, page rendering; imported by everything) | `cache/pages/` |
| Index time | `inventory.py` (Qwen2.5-VL-7B lists the elements of every page, OCR) | `out/inventory/` |
| Index time | `retrieve.py pages` (ColQwen page embeddings) | `cache/colqwen/` |
| Query time | `proposer.py` (blind inputs; collects Claude's specs) | `proposer/specs.jsonl`, `proposer/id_map.csv` |
| Query time | `proposer_local.py` (midterm baseline proposer, Qwen2.5-VL-7B, same prompt) | `proposer/specs_qwen7b.jsonl` |
| Render | `render.py` (matplotlib drawings; controls: generic, perturb, questions) | `renders/*` |
| Render | `gen_images.py` (Qwen-Image drawings) | `renders/*gen*` |
| Score | `retrieve_midterm.py` (every query variant against every page) | `out/midterm/scores.jsonl` |
| Analyse | `analyze_midterm.py` (ranks, paired tests, failures, figures) | `out/midterm/` |

`retrieve.py queries` and `analyze_B.py` are the assignment-2 versions of the last two stages; `analyze_midterm.py`
imports its statistics helpers from `analyze_B.py`.

**Part A only (assignment 2, frozen).** `sample.py`, `build_form.py`, `annotation/`, `exports/`, `analyze_A.py`,
`make_report_figure.py`.

**Launchers.** `run_midterm_*.sh` (one per screen job: inventory shards, page embeddings, dry run, overnight chain).
`run_partB_*.sh` and `run_inventory.sh` are assignment 2.

**Data folders.** `cache/` regenerable, gitignored. `renders/`: `code`, `gen`, `question` are the Claude-spec renders of
assignment 2; `claude_generic`, `claude_pert_*` the midterm controls; `qwen7b_*` the baseline proposer's; `gen_flux3klein`
and `*_human` are side experiments. `proposer/id_map.csv` maps question id to document, gold page and gold type (the
proposer never sees it). `out/partA`, `out/partB` are assignment 2; `out/midterm` the midterm; `out/log_*.txt` job logs.
`tests/` holds synthetic inputs for the analysis scripts, not real data.

## Final phase: training the proposer (plan: `../../FINAL_PLAN_IDEA4.md`)

Every script takes `--dataset mmlb|longdocurl` (default `mmlb`, the midterm paths). Large files of the final phase
live outside the project, under `IDEA4_STORE` (default `/media/ephemeral/dre/mmml_idea4`, local to `cavado`); small
outputs go to `out/final/`, split files to `../../data/final/splits/`. Midterm outputs are never written.

Data (CPU):

1. Download `dengchao/LongDocURL` at revision `5c96dbe9055f0382f207228d0f84b77206b6bcb6` (Apache-2.0) into
   `$IDEA4_STORE/longdocurl/raw/` and extract `pdf_files.tar.gz` into `$IDEA4_STORE/longdocurl/pdf_extract/`.
2. `$PY longdocurl.py docs --dataset longdocurl` links the PDFs as `<doc_no>.pdf` and checks the page counts.
3. `$PY longdocurl.py dedup --dataset longdocurl` compares every document with the 135 MMLongBench-Doc documents
   (page-text hashes, image hashes, title and first page) and writes `dedup_report.md`.
4. `$PY longdocurl.py split --dataset longdocurl` writes `train_docs.txt`, `dev_docs.txt`, `split_report.md`,
   `out/final/longdocurl/all_docs.txt` and `questions.jsonl` (seed 777, by document).
5. `$PY longdocurl.py render --dataset longdocurl` renders the pages (same settings as the midterm, 8.3 GB).

Index time (GPU, one screen per GPU; check `nvidia-smi` first):

6. `screen -dmS inv0 ./run_final_inventory.sh 0 0 2` and `screen -dmS inv1 ./run_final_inventory.sh 1 1 2`, then
   `$PY inventory.py aggregate --dataset longdocurl --docs all`. Uses the vLLM backend
   (`VLLM_USE_FLASHINFER_SAMPLER=0`, repetition penalty 1.05 as in HF `generate`).
   `$PY check_inventory_backend.py` compares vLLM with the midterm's HF inventory on 50 midterm pages.
7. `screen -dmS pages ./run_final_pages.sh 0` (ColQwen2.5 page embeddings).

LongDocURL notes: evidence sources are Text, Layout, Figure and Table. Charts are labelled Figure, and there is no
document-type field. 13 of 2,325 questions are left out (8 not answerable, 2 without an evidence page, 3 with source
"Others" only).

Gate 1 and Gate 2 (2026-11-13), in order:

    python inventory.py aggregate --dataset longdocurl --docs all
    screen -dmS doctype ./run_final_doctype.sh 1            # doctype.py check, then doctype.py run
    python rollout.py inputs --dataset longdocurl
    screen -dmS rollouts ./run_final_rollouts.sh 1          # sample (spec, hyde), render, score, build_train.py
    screen -dmS eval ./run_eval_proposer.sh 0 untrained     # test path check (.791); also --from-midterm
    screen -dmS dryrun ./run_train_proposer.sh 0 configs/train_proposer.yaml --set run_name=dryrun max_steps=20 \
        n_train=32 n_dev=32 eval_steps=10 save_steps=10 logging_steps=1 report_to=none
    # checkpoint selection on dev: rollout.py sample --split dev --k 0 --adapter CKPT --tag T; render; score; reward
    # training (only after André's go): screen -dmS train ./run_train_proposer.sh 0

Training, teacher and evaluation (2026-11-13 to 2026-11-20; results in `../../project-delivery/`):

    # training runs (configs/train_proposer.yaml; LoRA r 16 / alpha 32, lr 1e-4 cosine, 3 epochs, effective batch 16)
    screen -dmS train ./run_train_proposer.sh 0                                      # v1 rsft_spec_v1 (RSFT with gate)
    ./run_train_proposer.sh 1 configs/train_proposer.yaml --set run_name=rsft_hyde_v1 \
        train_file=out/final/train/sft_hyde.jsonl dev_file=out/final/dev/sft_hyde.jsonl   # HyDE control
    python build_train.py --dataset longdocurl --no-gate                              # v2 targets (always draw)
    python teacher.py inputs|collect --dataset longdocurl --split train|dev           # Claude teacher specs (blind)
    screen -dmS sel ./run_final_score_tag.sh 1 claude_train                           # render + score Claude specs
    python build_teacher.py --dataset longdocurl --mode distill|select                # v3 / v4 targets
    ./run_train_proposer.sh 0 configs/train_proposer.yaml --set run_name=distill_v3 \
        train_file=out/final/train/sft_spec_distill.jsonl dev_file=out/final/dev/sft_spec_distill.jsonl
    # checkpoint selection on LongDocURL dev (greedy MRR; one line per checkpoint in rollouts/dev_selection.txt)
    screen -dmS sel ./run_final_select.sh 0 spec $CKPT_DIR checkpoint-100 checkpoint-200 final
    # test, once per chosen model (MMLongBench-Doc, 304 q.)
    screen -dmS eval ./run_eval_proposer.sh 0 distill_v3_ck100 $CKPT_DIR/distill_v3/checkpoint-100 spec

Controls and report tables (no training; MMLongBench-Doc is never used to choose anything):

| Script | What | Output |
|---|---|---|
| `spec_text_control.py` | the same test specs as text instead of drawn | `out/final/eval/spec_text_control.md` (T7) |
| `w_sweep.py` | fusion weight w on dev (chosen) and test (reported) | `out/final/w_sweep_<dataset>.csv` (T6) |
| `run_gen_distill.sh` + `score_gen_distill.py` | Qwen-Image drawings (4 seeds) of the distilled chart/figure/table specs, on an A100 host | `out/final/eval/gen_distill_v3/` (T8) |
| `delivery_tables.py` | T1–T6 with paired bootstrap and Wilcoxon | `../../project-delivery/results/` |
| `gate_probe.py` | P(render = true) of a trained model on dev | `rollouts/gate_probe_*.csv` |

Final-phase models: `$IDEA4_STORE/checkpoints/{rsft_spec_v1, rsft_hyde_v1, rsft_nogate_v2, distill_v3, select_v4}`
(LoRA adapters, not committed). The report uses rsft_spec_v1 ck100, rsft_hyde_v1 ck250, distill_v3 ck100 and
select_v4 ck100. On a host without `/media/ephemeral` (guadiana), set `HF_HOME=/media/general_storage6/drestorage/HuggingFace`.
