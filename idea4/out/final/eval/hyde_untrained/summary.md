# HyDE proposer evaluation: hyde_untrained

Adapter: none (untrained Qwen2.5-VL-7B-Instruct). w = 1.0. 304 questions; parse ok 0.984.

MRR of the gold page (ColQwen2.5), question + passage as text:

| gold_type   |   rr_q |   rr_hyde |   n |
|:------------|-------:|----------:|----:|
| chart       | 0.8894 |    0.849  |  70 |
| figure      | 0.8245 |    0.7991 |  89 |
| layout      | 0.6533 |    0.7163 |  18 |
| table       | 0.7316 |    0.7181 |  62 |
| text        | 0.7659 |    0.7744 |  65 |
| all         | 0.7978 |    0.7839 | 304 |

Midterm HyDE row (qwen7b:fuse_hyde_text): 0.7826; this run: 0.7839.
Passages identical to the midterm's on 0.763 of the questions.
