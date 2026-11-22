# HyDE proposer evaluation: hyde_rsft_v1_ck250

Adapter: /media/ephemeral/dre/mmml_idea4/checkpoints/rsft_hyde_v1/checkpoint-250. w = 1.0. 304 questions; parse ok 0.997.

MRR of the gold page (ColQwen2.5), question + passage as text:

| gold_type   |   rr_q |   rr_hyde |   n |
|:------------|-------:|----------:|----:|
| chart       | 0.8894 |    0.8541 |  70 |
| figure      | 0.8245 |    0.7965 |  89 |
| layout      | 0.6533 |    0.7139 |  18 |
| table       | 0.7316 |    0.7132 |  62 |
| text        | 0.7659 |    0.769  |  65 |
| all         | 0.7978 |    0.782  | 304 |

Midterm HyDE row (qwen7b:fuse_hyde_text): 0.7826; this run: 0.7820.
