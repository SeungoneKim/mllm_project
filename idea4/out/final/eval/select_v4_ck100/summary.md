# Proposer evaluation: select_v4_ck100

Adapter: /media/ephemeral/dre/mmml_idea4/checkpoints/select_v4/checkpoint-100. w = 1.0. 304 questions; parse ok 0.990; draw rate (own render flag) 0.990; type accuracy 0.589.

MRR of the gold page (ColQwen2.5):

| gold_type   |   rr_q |   rr_always |   rr_own_gate |   n |
|:------------|-------:|------------:|--------------:|----:|
| chart       | 0.8894 |      0.88   |        0.88   |  70 |
| figure      | 0.8245 |      0.8116 |        0.8116 |  89 |
| layout      | 0.6533 |      0.7083 |        0.7083 |  18 |
| table       | 0.7316 |      0.7596 |        0.7596 |  62 |
| text        | 0.7659 |      0.7586 |        0.7586 |  65 |
| all         | 0.7978 |      0.7993 |        0.7993 | 304 |

