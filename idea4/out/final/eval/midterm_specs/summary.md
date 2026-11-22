# Proposer evaluation: midterm_specs

Adapter: none (untrained Qwen2.5-VL-7B-Instruct). w = 1.0. 304 questions; parse ok 1.000; draw rate (own render flag) 0.753; type accuracy 0.530.

MRR of the gold page (ColQwen2.5):

| gold_type   |   rr_q |   rr_always |   rr_own_gate |   n |
|:------------|-------:|------------:|--------------:|----:|
| chart       | 0.8894 |      0.8754 |        0.8754 |  70 |
| figure      | 0.8245 |      0.8003 |        0.8022 |  89 |
| layout      | 0.6533 |      0.6515 |        0.6533 |  18 |
| table       | 0.7316 |      0.7291 |        0.7288 |  62 |
| text        | 0.7659 |      0.7847 |        0.7792 |  65 |
| all         | 0.7978 |      0.7909 |        0.7903 | 304 |

Midterm Qwen row: 0.7906; same specs and drawings scored again here: 0.7909. Mean over questions of the largest absolute score difference against out/midterm/scores.jsonl: question 0.074, drawing 1.002; same top-1 page for the question on 0.993 of the questions.
