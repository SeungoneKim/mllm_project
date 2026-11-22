# Proposer evaluation: distill_v3_ck100

Adapter: /media/ephemeral/dre/mmml_idea4/checkpoints/distill_v3/checkpoint-100. w = 1.0. 304 questions; parse ok 0.987; draw rate (own render flag) 0.987; type accuracy 0.612.

MRR of the gold page (ColQwen2.5):

| gold_type   |   rr_q |   rr_always |   rr_own_gate |   n |
|:------------|-------:|------------:|--------------:|----:|
| chart       | 0.8894 |      0.8795 |        0.8795 |  70 |
| figure      | 0.8245 |      0.8033 |        0.8033 |  89 |
| layout      | 0.6533 |      0.7357 |        0.7357 |  18 |
| table       | 0.7316 |      0.8147 |        0.8147 |  62 |
| text        | 0.7659 |      0.79   |        0.79   |  65 |
| all         | 0.7978 |      0.8163 |        0.8163 | 304 |

