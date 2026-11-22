# Proposer evaluation: rsft_spec_v1_ck100

Adapter: /media/ephemeral/dre/mmml_idea4/checkpoints/rsft_spec_v1_keep/checkpoint-100. w = 1.0. 304 questions; parse ok 0.997; draw rate (own render flag) 0.000; type accuracy 0.556.

MRR of the gold page (ColQwen2.5):

| gold_type   |   rr_q |   rr_always |   rr_own_gate |   n |
|:------------|-------:|------------:|--------------:|----:|
| chart       | 0.8894 |      0.891  |        0.8894 |  70 |
| figure      | 0.8245 |      0.7767 |        0.8245 |  89 |
| layout      | 0.6533 |      0.646  |        0.6533 |  18 |
| table       | 0.7316 |      0.7578 |        0.7316 |  62 |
| text        | 0.7659 |      0.7532 |        0.7659 |  65 |
| all         | 0.7978 |      0.7864 |        0.7978 | 304 |

