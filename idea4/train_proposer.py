"""Final phase: rejection-sampling fine-tuning of the proposer (LoRA on Qwen2.5-VL-7B-Instruct, text only).

  CUDA_VISIBLE_DEVICES=0 python train_proposer.py --config configs/train_proposer.yaml
  CUDA_VISIBLE_DEVICES=0 python train_proposer.py --config configs/train_proposer.yaml \
      --set run_name=dryrun max_steps=20 n_train=32 n_dev=32 eval_steps=10 save_steps=10 report_to=none   # dry run
      # checkpoints: <output_root>/<run_name>/checkpoint-<step>; log: log_history.csv and config.yaml in the same folder

Rows come from build_train.py: {"rid", "prompt", "completion"}, where the prompt is exactly what the proposer saw at
rollout time (proposer.PROMPT + the blind item) and the completion is the selected target JSON. The rows are tokenized
here, not by TRL: TRL 0.22 expects apply_chat_template to return a token list, but transformers 5.18 returns a dict,
which made TRL mask only 2 prompt tokens and put the loss on the whole prompt (found in the dry run, 2026-11-13).
input_ids = chat template up to "<|im_start|>assistant\n" (same system and user turns as inference, checked at
start) + completion + "<|im_end|>"; completion_mask marks the completion tokens, so the loss is on the target only.
All hyperparameters are in the config file.
"""
import argparse
import csv
import json
import os
from pathlib import Path

import yaml

IDEA4 = Path(__file__).resolve().parent


def load_config(path, overrides):
    cfg = yaml.safe_load(Path(path).read_text())
    for kv in overrides:
        k, v = kv.split("=", 1)
        assert k in cfg, f"unknown config key {k}"
        cfg[k] = yaml.safe_load(v)
    return cfg


def load_rows(path, n, seed, tok):
    import random
    rows = [json.loads(l) for l in (IDEA4 / path).open()]
    if n and n < len(rows):
        rows = random.Random(seed).sample(rows, n)
    out = []
    for r in rows:
        p = tok.apply_chat_template([{"role": "user", "content": r["prompt"]}], tokenize=True,
                                    add_generation_prompt=True, return_dict=True)["input_ids"]
        c = tok(r["completion"] + "<|im_end|>", add_special_tokens=False)["input_ids"]
        out.append({"rid": r["rid"], "input_ids": p + c, "completion_mask": [0] * len(p) + [1] * len(c)})
    return out


def check_template(tok, model_id, prompt):
    """The training prompt must tokenize like the inference prompt (processor chat template, text-only content)."""
    from transformers import AutoProcessor
    proc = AutoProcessor.from_pretrained(model_id)
    a = proc.apply_chat_template([{"role": "user", "content": [{"type": "text", "text": prompt}]}], tokenize=False,
                                 add_generation_prompt=True)
    b = tok.apply_chat_template([{"role": "user", "content": prompt}], tokenize=False, add_generation_prompt=True)
    assert a == b, "chat templates of training and inference differ"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", default="configs/train_proposer.yaml")
    ap.add_argument("--set", nargs="*", default=[], help="key=value overrides of config entries")
    a = ap.parse_args()
    cfg = load_config(IDEA4 / a.config, a.set)
    out_dir = Path(cfg["output_root"]) / cfg["run_name"]
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "config.yaml").write_text(yaml.safe_dump(cfg, sort_keys=False))
    if cfg["report_to"] == "wandb":
        os.environ.setdefault("WANDB_PROJECT", cfg["wandb_project"])

    import torch
    from datasets import Dataset
    from peft import LoraConfig
    from transformers import AutoModelForImageTextToText, AutoTokenizer, TrainerCallback
    from trl import SFTConfig, SFTTrainer

    tok = AutoTokenizer.from_pretrained(cfg["model"])
    check_template(tok, cfg["model"], json.loads((IDEA4 / cfg["train_file"]).open().readline())["prompt"])
    train = load_rows(cfg["train_file"], cfg["n_train"], cfg["seed"], tok)
    dev = load_rows(cfg["dev_file"], cfg["n_dev"], cfg["seed"], tok)
    lengths = [len(r["input_ids"]) for r in train]
    too_long = sum(n > cfg["max_length"] for n in lengths)
    print(f"train {len(train)} rows, dev {len(dev)} rows; tokens per row: max {max(lengths)}, "
          f"mean {sum(lengths) / len(lengths):.0f}; completion tokens mean "
          f"{sum(sum(r['completion_mask']) for r in train) / len(train):.0f}; over max_length: {too_long}", flush=True)
    assert too_long == 0, "rows longer than max_length would be truncated"

    model = AutoModelForImageTextToText.from_pretrained(cfg["model"], dtype=torch.bfloat16,
                                                        attn_implementation="sdpa")
    lora = LoraConfig(r=cfg["lora_r"], lora_alpha=cfg["lora_alpha"], lora_dropout=cfg["lora_dropout"],
                      target_modules=cfg["lora_target_regex"], task_type="CAUSAL_LM")
    args = SFTConfig(
        output_dir=str(out_dir), run_name=cfg["run_name"], seed=cfg["seed"],
        learning_rate=cfg["learning_rate"], lr_scheduler_type=cfg["lr_scheduler_type"], warmup_steps=cfg["warmup_ratio"],  # float = ratio (transformers 5)
        num_train_epochs=cfg["num_train_epochs"], max_steps=cfg["max_steps"],
        per_device_train_batch_size=cfg["per_device_train_batch_size"],
        gradient_accumulation_steps=cfg["gradient_accumulation_steps"],
        per_device_eval_batch_size=cfg["per_device_eval_batch_size"], max_length=cfg["max_length"],
        bf16=cfg["bf16"], gradient_checkpointing=cfg["gradient_checkpointing"],
        completion_only_loss=cfg["completion_only_loss"], packing=False,
        logging_steps=cfg["logging_steps"], eval_strategy="steps", eval_steps=cfg["eval_steps"],
        save_strategy="steps", save_steps=cfg["save_steps"], save_total_limit=cfg["save_total_limit"],
        report_to=[] if cfg["report_to"] == "none" else [cfg["report_to"]])

    class CSVLog(TrainerCallback):
        def on_log(self, args, state, control, logs=None, **kw):
            path = out_dir / "log_history.csv"
            new = not path.exists()
            with path.open("a", newline="") as f:
                w = csv.writer(f)
                if new:
                    w.writerow(["step", "key", "value"])
                for k, v in (logs or {}).items():
                    w.writerow([state.global_step, k, v])

    trainer = SFTTrainer(model=model, args=args, train_dataset=Dataset.from_list(train), eval_dataset=Dataset.from_list(dev),
                         processing_class=tok, peft_config=lora, callbacks=[CSVLog()])
    trainer.model.print_trainable_parameters()
    trainer.train(resume_from_checkpoint=any(out_dir.glob("checkpoint-*")) or None)
    trainer.save_model(str(out_dir / "final"))
    print(f"saved {out_dir / 'final'}", flush=True)


if __name__ == "__main__":
    main()
