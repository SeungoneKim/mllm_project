"""Final phase, diagnostic: how sure is a trained proposer about its own gate? LongDocURL dev only.

  CUDA_VISIBLE_DEVICES=1 python gate_probe.py --dataset longdocurl --tag spec_rsft_spec_v1_checkpoint-100 \
      --adapter /media/ephemeral/dre/mmml_idea4/checkpoints/rsft_spec_v1_keep/checkpoint-100
      # writes out/final/longdocurl/rollouts/gate_probe_<tag>.csv and prints the dev MRR for a few thresholds

For each dev question it takes the checkpoint's own greedy output (samples_spec_<tag>.jsonl), cuts it right after
'"render": ', and reads P(true) / (P(true) + P(false)) for the next token (HF transformers, teacher forcing). Then
"draw if P(true) > t" is scored with the same ColQwen scores as rollout.py reward. The question, document type, page
count and inventory are the only inputs (blind). Nothing here touches MMLongBench-Doc, and no threshold is fixed here:
this only shows whether the collapsed gate (draw rate 0 at greedy) still ranks questions sensibly.
"""
import argparse
import json

import numpy as np
import pandas as pd

ap = argparse.ArgumentParser()
ap.add_argument("--dataset", default="longdocurl")
ap.add_argument("--tag", required=True)
ap.add_argument("--adapter", required=True)
ap.add_argument("--w", type=float, default=1.0)
a = ap.parse_args()

from analyze_B import rank_of, z  # noqa: E402
from rollout import MODEL, RDIR, load_ids, load_items, score_files, spec_prompt  # noqa: E402

import torch  # noqa: E402
from peft import PeftModel  # noqa: E402
from transformers import AutoModelForImageTextToText, AutoTokenizer  # noqa: E402

tok = AutoTokenizer.from_pretrained(MODEL)
model = AutoModelForImageTextToText.from_pretrained(MODEL, dtype=torch.bfloat16, device_map="cuda", attn_implementation="sdpa")
model = PeftModel.from_pretrained(model, a.adapter).eval()
t_true, t_false = tok(" true", add_special_tokens=False)["input_ids"], tok(" false", add_special_tokens=False)["input_ids"]
assert len(t_true) == 1 and len(t_false) == 1

items = {x["id"]: x for x in load_items()}
samples = [json.loads(l) for l in (RDIR / f"samples_spec_{a.tag}.jsonl").open()]
rows = []
for s in samples:
    cut = s["raw"].find('"render":')
    if not s["parse_ok"] or cut < 0:
        continue
    prefix = s["raw"][:cut + len('"render":')]
    p = tok.apply_chat_template([{"role": "user", "content": spec_prompt(items[s["rid"]])}], tokenize=True,
                                add_generation_prompt=True, return_dict=True)["input_ids"]
    ids = torch.tensor([p + tok(prefix, add_special_tokens=False)["input_ids"]], device="cuda")
    with torch.inference_mode():
        logits = model(input_ids=ids).logits[0, -1].float()
    lt, lf = logits[t_true[0]].item(), logits[t_false[0]].item()
    rows.append({"rid": s["rid"], "p_true": 1 / (1 + np.exp(lf - lt)), "type": s["type"]})
d = pd.DataFrame(rows)
d.to_csv(RDIR / f"gate_probe_{a.tag}.csv", index=False)

sc = {}
for path in score_files(a.tag):
    for line in path.open():
        r = json.loads(line)
        sc[(r["rid"], r["variant"])] = np.array(r["scores"])
idm = load_ids().set_index("rid")
target = {json.loads(l)["rid"]: bool(json.loads(l)["d_target"])
          for l in (RDIR.parent.parent / "dev" / "rows_spec.jsonl").open()} if (RDIR.parent.parent / "dev" / "rows_spec.jsonl").exists() else {}
rr = []
for r in d.itertuples():
    gold = [p - 1 for p in json.loads(idm.loc[r.rid, "ev_pages"])]
    zq = z(sc[(r.rid, "q_text")])
    zs = z(sc[(r.rid, "spec_img:0")]) if (r.rid, "spec_img:0") in sc else np.zeros_like(zq)
    f = lambda v: 1 / min(rank_of(v, g) for g in gold)
    rr.append((f(zq), f(zq + a.w * zs)))
d["rr_q"], d["rr_draw"] = zip(*rr)
d["target_draw"] = d["rid"].map(target)
print(f"{len(d)} dev questions; P(true): mean {d.p_true.mean():.3f}, median {d.p_true.median():.3f}, "
      f"max {d.p_true.max():.3f}; share > 0.5: {(d.p_true > 0.5).mean():.3f}")
if d["target_draw"].notna().any():
    from sklearn.metrics import roc_auc_score
    m = d["target_draw"].notna()
    print(f"AUC of P(true) against the training-rule draw label on dev: {roc_auc_score(d.loc[m, 'target_draw'].astype(int), d.loc[m, 'p_true']):.3f} "
          f"(draw labels: {d.loc[m, 'target_draw'].mean():.3f})")
for q in [0, 0.25, 0.5, 0.65, 0.75, 0.9, 1.0]:
    t = d.p_true.quantile(1 - q) if 0 < q < 1 else (np.inf if q == 0 else -np.inf)
    draw = d.p_true >= t if q > 0 else np.zeros(len(d), bool)
    mrr = np.where(draw, d.rr_draw, d.rr_q).mean()
    print(f"draw the top {q:.2f} by P(true): MRR {mrr:.4f} (r {mrr - d.rr_q.mean():+.4f})")
