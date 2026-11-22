# Qwen-Image drawings of the distilled specs (MMLongBench-Doc test, ColQwen2.5, MRR)

Seeds scored: [777, 778, 779, 780]. Visual specs (own type chart/figure/table): 179; with every seed: 179. Paired bootstrap 95% CI, 10,000 resamples.

## On the 179 visual specs

| row | MRR |
|---|---|
| question alone | 0.8223 |
| + matplotlib drawing | 0.8382 |
| + Qwen-Image, 1 candidate | 0.8379 |
| + Qwen-Image, 4 candidates (per-page max) | 0.8382 |

Qwen-Image 1 − matplotlib: -0.0003 [-0.0121, +0.0126]  
Qwen-Image 4 − matplotlib: -0.0000 [-0.0117, +0.0121]  
Qwen-Image 4 − 1: +0.0003 [-0.0029, +0.0034]

## All 304 questions

| row | MRR |
|---|---|
| question alone | 0.7978 |
| + distilled, matplotlib everywhere | 0.8163 |
| + distilled, hybrid (Qwen-Image for visual specs) | 0.8163 |

hybrid − matplotlib: -0.0000 [-0.0069, +0.0075]  
hybrid − question alone: +0.0185 [-0.0062, +0.0428]

## By gold type, visual specs only

| gold_type   |   rr_q |   rr_matplotlib |   rr_gen1 |   rr_genK |   n |
|:------------|-------:|----------------:|----------:|----------:|----:|
| chart       | 0.8827 |          0.8722 |    0.8678 |    0.869  |  66 |
| figure      | 0.8533 |          0.8464 |    0.8629 |    0.8591 |  52 |
| layout      | 1      |          1      |    1      |    1      |   1 |
| table       | 0.7146 |          0.808  |    0.8056 |    0.809  |  49 |
| text        | 0.7775 |          0.7152 |    0.6697 |    0.6697 |  11 |
