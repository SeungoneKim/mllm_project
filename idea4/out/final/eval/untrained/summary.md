# Proposer evaluation: untrained

Adapter: none (untrained Qwen2.5-VL-7B-Instruct). w = 1.0. 304 questions; parse ok 1.000; draw rate (own render flag) 0.750; type accuracy 0.530.

MRR of the gold page (ColQwen2.5):

| gold_type   |   rr_q |   rr_always |   rr_own_gate |   n |
|:------------|-------:|------------:|--------------:|----:|
| chart       | 0.8894 |      0.8622 |        0.8622 |  70 |
| figure      | 0.8245 |      0.8018 |        0.8031 |  89 |
| layout      | 0.6533 |      0.6525 |        0.6533 |  18 |
| table       | 0.7316 |      0.7467 |        0.7464 |  62 |
| text        | 0.7659 |      0.7658 |        0.7612 |  65 |
| all         | 0.7978 |      0.7879 |        0.7873 | 304 |

Midterm Qwen row (always fused): 0.7906; this run: 0.7879. Specs identical to the midterm's on 0.510 of the questions.
