# Spec drawn vs spec as text (MMLongBench-Doc test, 304 questions, ColQwen2.5, MRR)

Same greedy specs; drawing = matplotlib render (scores.jsonl), text = retrieve.spec_as_text. Both fused with the question as z(q) + z(query). Paired bootstrap, 10,000 resamples.

| proposer | question alone | + spec as text | + spec drawn | drawn − text (95% CI) |
|---|---|---|---|---|
| untrained | 0.7978 | 0.7872 | 0.7879 | +0.0007 [-0.0147, +0.0162] |
| rsft_spec_v1_ck100 | 0.7978 | 0.7803 | 0.7864 | +0.0061 [-0.0123, +0.0243] |
| select_v4_ck100 | 0.7978 | 0.7985 | 0.7993 | +0.0008 [-0.0114, +0.0133] |
| distill_v3_ck100 | 0.7978 | 0.8134 | 0.8163 | +0.0029 [-0.0114, +0.0172] |
| midterm claude (A100) | 0.7963 | 0.8247 | 0.8323 | +0.0076 [-0.0062, +0.0219] |
| midterm qwen7b (A100) | 0.7963 | 0.7899 | 0.7906 | +0.0007 [-0.0149, +0.0159] |
