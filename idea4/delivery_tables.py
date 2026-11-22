"""Final report, Idea 4: every results table, rebuilt from saved per-question ranks (no GPU, no new runs).

  python delivery_tables.py      # writes Project/project-delivery/results/*.md (+ .csv)

Test = MMLongBench-Doc, 304 questions (out/final/eval/<name>/ranks.csv, A40; midterm rows from out/midterm/ranks.csv,
A100). Dev = LongDocURL dev, 441 questions (rollout.py score files). Paired bootstrap (10,000 resamples, seed 0) and
Wilcoxon signed-rank on per-question reciprocal ranks. Ideal gate = per question, the better of question alone and
question + drawing (uses the gold page; an upper bound, as at the midterm).
"""
import json

import numpy as np
import pandas as pd
from scipy.stats import wilcoxon

from common import FINAL, IDEA4

OUTDIR = IDEA4.parents[1] / "project-delivery" / "results"
E = FINAL / "eval"
RNG = np.random.default_rng(0)


def test_rows():
    """pid -> reciprocal rank, one Series per report row."""
    ev = {n: pd.read_csv(E / n / "ranks.csv").set_index("pid") for n in
          ["untrained", "rsft_spec_v1_ck100", "select_v4_ck100", "distill_v3_ck100", "hyde_untrained",
           "hyde_rsft_v1_ck250"]}
    m = pd.read_csv(IDEA4 / "out" / "midterm" / "ranks.csv")
    mid = {v: m[m.variant == v].set_index("pid").rr for v in
           ["q_text", "qwen7b:fuse_hyde_text", "qwen7b:fuse_code_img", "claude:fuse_hyde_text",
            "claude:fuse_code_img", "crop:fuse_img"]}
    u, v3 = ev["untrained"], ev["distill_v3_ck100"]
    return [
        # (group, row label, series, source)
        ("Baselines", "Question alone", u.rr_q, "A40 rerun"),
        ("Baselines", "+ HyDE text, prompted Qwen", ev["hyde_untrained"].rr_hyde, "A40 rerun (midterm .7826)"),
        ("Baselines", "+ drawing, prompted Qwen (midterm system)", u.rr_always, "A40 rerun (midterm .7906)"),
        ("Trained Qwen", "+ HyDE text, RSFT (control)", ev["hyde_rsft_v1_ck250"].rr_hyde, "hyde_rsft_v1 ck250"),
        ("Trained Qwen", "+ drawing, RSFT with gate, own gate", ev["rsft_spec_v1_ck100"].rr_own_gate, "rsft_spec_v1 ck100"),
        ("Trained Qwen", "+ drawing, RSFT with gate, always drawn", ev["rsft_spec_v1_ck100"].rr_always, "rsft_spec_v1 ck100"),
        ("Trained Qwen", "+ drawing, reward-selected Claude/Qwen targets", ev["select_v4_ck100"].rr_always, "select_v4 ck100"),
        ("Trained Qwen", "+ drawing, distilled from Claude", v3.rr_always, "distill_v3 ck100"),
        ("Reference", "+ HyDE text, prompted Claude", mid["claude:fuse_hyde_text"], "midterm, A100"),
        ("Reference", "+ drawing, prompted Claude", mid["claude:fuse_code_img"], "midterm, A100"),
        ("Oracle", "+ drawing, prompted Qwen, ideal gate", np.maximum(u.rr_q, u.rr_always), "uses gold page"),
        ("Oracle", "+ drawing, distilled, ideal gate", np.maximum(v3.rr_q, v3.rr_always), "uses gold page"),
        ("Oracle", "+ real crop of the evidence (207 q.)", mid["crop:fuse_img"], "midterm, A100"),
    ]


def stats(s):
    return {"MRR": s.mean(), "R@1": (s >= 1 - 1e-9).mean(), "R@5": (s >= 0.2 - 1e-9).mean(), "n": len(s)}


def paired(a, b):
    d = (a - b.reindex(a.index)).dropna().values
    boot = np.array([d[RNG.integers(0, len(d), len(d))].mean() for _ in range(10000)])
    p = wilcoxon(d[d != 0]).pvalue if (d != 0).sum() > 0 else 1.0
    return {"diff": d.mean(), "ci_lo": np.percentile(boot, 2.5), "ci_hi": np.percentile(boot, 97.5),
            "wilcoxon_p": p, "up": int((d > 0).sum()), "same": int((d == 0).sum()), "down": int((d < 0).sum())}


def md(df, path, title, note=""):
    df.to_csv(path.with_suffix(".csv"))
    text = f"# {title}\n\n{note}\n\n" + df.to_markdown(floatfmt=".4f") + "\n"
    path.with_suffix(".md").write_text(text)
    return text


def dev_table():
    sel = {}
    for line in (IDEA4 / "out" / "final" / "longdocurl" / "rollouts" / "dev_selection.txt").open():
        if ": 441 questions" in line and not line.startswith("hyde"):
            tag = line.split(":")[0]
            f = {k: float(v) for k, v in [("q", line.split("MRR q ")[1].split(",")[0]),
                                          ("always", line.split("always ")[1].split(" ")[0]),
                                          ("gate", line.split("own gate ")[1].split(" ")[0]),
                                          ("draw", line.split("draw rate ")[1].split(",")[0])]}
            sel[tag] = f
    rows = [("Question alone", sel["spec_base"]["q"], None, None),
            ("Prompted Qwen", sel["spec_base"]["always"], sel["spec_base"]["gate"], sel["spec_base"]["draw"]),
            ("v1 RSFT with gate (ck100, chosen)", sel["spec_rsft_spec_v1_checkpoint-100"]["always"],
             sel["spec_rsft_spec_v1_checkpoint-100"]["gate"], sel["spec_rsft_spec_v1_checkpoint-100"]["draw"]),
            ("v2 RSFT, no gate (best ck200)", sel["spec_rsft_nogate_v2_checkpoint-200"]["always"], None, None),
            ("v3 distilled from Claude (ck100, chosen)", sel["spec_distill_v3_checkpoint-100"]["always"], None, None),
            ("v4 reward-selected targets (ck100, chosen)", sel["spec_select_v4_checkpoint-100"]["always"], None, None),
            ("Prompted Claude (teacher)", sel["claude_dev"]["always"], sel["claude_dev"]["gate"], sel["claude_dev"]["draw"])]
    return pd.DataFrame(rows, columns=["row", "MRR always drawn", "MRR own gate", "draw rate"]).set_index("row")


def main():
    OUTDIR.mkdir(parents=True, exist_ok=True)
    rows = test_rows()
    t = pd.DataFrame([{"group": g, "row": r, **stats(s), "source": src} for g, r, s, src in rows]).set_index("row")
    out = [md(t, OUTDIR / "T1_test_main", "T1. Test: MMLongBench-Doc, ColQwen2.5, gold-page retrieval",
              "All rows are fused with the question, z(q) + w·z(query), w = 1. Final-phase rows are A40 runs; "
              "midterm rows (A100) differ by about ±0.003 from rerun noise.")]
    S = {r: s for _, r, s, _ in rows}
    v3 = S["+ drawing, distilled from Claude"]
    comps = [("distilled vs prompted Qwen drawing (midterm system)", v3, S["+ drawing, prompted Qwen (midterm system)"]),
             ("distilled vs HyDE text, prompted Qwen (baseline to beat)", v3, S["+ HyDE text, prompted Qwen"]),
             ("distilled vs question alone", v3, S["Question alone"]),
             ("distilled vs HyDE text, RSFT", v3, S["+ HyDE text, RSFT (control)"]),
             ("distilled vs reward-selected targets", v3, S["+ drawing, reward-selected Claude/Qwen targets"]),
             ("distilled vs prompted Claude drawing", v3, S["+ drawing, prompted Claude"]),
             ("RSFT always drawn vs prompted Qwen drawing", S["+ drawing, RSFT with gate, always drawn"],
              S["+ drawing, prompted Qwen (midterm system)"]),
             ("reward-selected vs prompted Qwen drawing", S["+ drawing, reward-selected Claude/Qwen targets"],
              S["+ drawing, prompted Qwen (midterm system)"]),
             ("prompted Qwen drawing vs question alone", S["+ drawing, prompted Qwen (midterm system)"], S["Question alone"]),
             ("HyDE RSFT vs HyDE prompted", S["+ HyDE text, RSFT (control)"], S["+ HyDE text, prompted Qwen"])]
    p = pd.DataFrame([{"comparison": c, **paired(a, b)} for c, a, b in comps]).set_index("comparison")
    out.append(md(p, OUTDIR / "T2_test_paired", "T2. Test: paired differences in reciprocal rank (304 questions)",
                  "Bootstrap 95% CI (10,000 resamples) and two-sided Wilcoxon signed-rank p (ties dropped). "
                  "Comparisons with Claude rows mix A40 and A100 runs. Two trained spec models (v3, v4) were run on "
                  "test; the CIs are not corrected for that choice."))
    u = pd.read_csv(E / "untrained" / "ranks.csv").set_index("pid")
    d3 = pd.read_csv(E / "distill_v3_ck100" / "ranks.csv").set_index("pid")
    pt = pd.DataFrame({"n": u.groupby("gold_type").size(), "question alone": u.groupby("gold_type").rr_q.mean(),
                       "prompted Qwen": u.groupby("gold_type").rr_always.mean(),
                       "distilled": d3.groupby("gold_type").rr_always.mean()})
    pt.loc["all"] = [len(u), u.rr_q.mean(), u.rr_always.mean(), d3.rr_always.mean()]
    out.append(md(pt, OUTDIR / "T3_test_per_type", "T3. Test MRR by gold evidence type (drawing always fused)"))
    tacc = []
    for n, lab in [("untrained", "prompted Qwen"), ("rsft_spec_v1_ck100", "RSFT with gate"),
                   ("select_v4_ck100", "reward-selected"), ("distill_v3_ck100", "distilled")]:
        r = pd.read_csv(E / n / "ranks.csv")
        tacc.append({"proposer": lab, "type accuracy": (r["type"] == r["gold_type"]).mean(),
                     "own draw rate": r["render"].mean(), "parse rate": r["parse_ok"].mean()})
    m = pd.read_csv(IDEA4 / "out" / "midterm" / "ranks.csv")
    mq = m[m.variant == "q_text"]
    tacc.append({"proposer": "prompted Claude (midterm)", "type accuracy": (mq.claude_type == mq.gold_type).mean(),
                 "own draw rate": mq.claude_render.mean(), "parse rate": mq.claude_parse_ok.mean()})
    out.append(md(pd.DataFrame(tacc).set_index("proposer"), OUTDIR / "T4_test_proposer_behaviour",
                  "T4. Test: what each proposer writes (evidence-type accuracy, own draw decision, JSON parse rate)"))
    out.append(md(dev_table(), OUTDIR / "T5_dev_selection",
                  "T5. Dev: LongDocURL dev (441 questions), greedy decoding, gain measured by MRR",
                  "Checkpoints were chosen here by MRR always drawn (the own gate of v1 never draws). Paired "
                  "bootstrap on dev: Claude − prompted Qwen +.010 [−.008, +.029]; distilled − prompted Qwen −.004 "
                  "[−.023, +.015]; reward-selected − prompted Qwen +.003 [−.014, +.020] (AI_USAGE.md, 2026-11-19)."))
    for ds, lab in [("longdocurl", "dev (LongDocURL, 441 q.; w chosen here)"), ("mmlb", "test (MMLongBench-Doc, 304 q.)")]:
        w = pd.read_csv(FINAL / f"w_sweep_{ds}.csv").pivot(index="w", columns="proposer", values="mrr")
        out.append(md(w, OUTDIR / f"T6_w_sweep_{ds}", f"T6. Fusion weight w: MRR of z(q) + w·z(drawing), {lab}",
                      "w = 0 is the question alone. Built by w_sweep.py from saved scores."))
    print("\n".join(out))


if __name__ == "__main__":
    main()
