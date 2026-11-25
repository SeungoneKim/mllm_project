# Idea 2+3 baseline results

## multi

|                              |   n |   answered |   complete |   recall |   acc |   score |
|:-----------------------------|----:|-----------:|-----------:|---------:|------:|--------:|
| ('topk', 3)                  | 310 |          9 |       40   |     59   |  55.6 |    55.6 |
| ('topk', 5)                  | 310 |        310 |       51.3 |     69.1 |  31.6 |    31.2 |
| ('coverage', 3)              | 310 |          9 |       42.6 |     61   |  55.6 |    55.6 |
| ('coverage', 5)              | 310 |        310 |       52.9 |     69.9 |  33.2 |    32.8 |
| ('elem_coverage_mod', 3)     | 310 |          6 |       38.1 |     59.1 |  33.3 |    33.3 |
| ('elem_coverage_mod', 5)     | 310 |        243 |       51.9 |     69.9 |  39.1 |    38.7 |
| ('evidence', 3)              | 310 |         10 |       45.2 |     66   |  50   |    46.5 |
| ('evidence', 5)              | 310 |        310 |       57.7 |     74.5 |  36.5 |    36.1 |
| ('evidence_cont', 3)         | 310 |         10 |       46.8 |     67   |  50   |    46.5 |
| ('evidence_cont', 5)         | 310 |        310 |       59   |     75.1 |  36.8 |    36.4 |
| ('evidence_cont_tab0.25', 3) | 310 |         10 |       47.4 |     67.7 |  50   |    46.5 |
| ('evidence_cont_tab0.25', 5) | 310 |        310 |       61   |     76.3 |  37.4 |    37.1 |
| ('gold', 0)                  | 310 |        310 |      100   |    100   |  41.6 |    41   |

## same_mod

|                              |   n |   answered |   complete |   recall |   acc |   score |
|:-----------------------------|----:|-----------:|-----------:|---------:|------:|--------:|
| ('topk', 3)                  | 201 |          6 |       36.3 |     54.7 |  50   |    50   |
| ('topk', 5)                  | 201 |        201 |       45.8 |     64.3 |  29.4 |    28.7 |
| ('coverage', 3)              | 201 |          6 |       38.8 |     56.6 |  50   |    50   |
| ('coverage', 5)              | 201 |        201 |       47.8 |     65.5 |  30.3 |    29.7 |
| ('elem_coverage_mod', 3)     | 201 |          4 |       35.8 |     54.6 |  25   |    25   |
| ('elem_coverage_mod', 5)     | 201 |        152 |       47.8 |     65.7 |  40.1 |    39.5 |
| ('evidence', 3)              | 201 |          7 |       41.3 |     62.1 |  28.6 |    23.6 |
| ('evidence', 5)              | 201 |        201 |       53.2 |     70.4 |  36.3 |    35.8 |
| ('evidence_cont', 3)         | 201 |          7 |       42.8 |     63   |  28.6 |    23.6 |
| ('evidence_cont', 5)         | 201 |        201 |       54.7 |     71.1 |  36.3 |    35.8 |
| ('evidence_cont_tab0.25', 3) | 201 |          7 |       43.8 |     63.9 |  28.6 |    23.6 |
| ('evidence_cont_tab0.25', 5) | 201 |        201 |       56.2 |     71.9 |  36.3 |    35.8 |
| ('gold', 0)                  | 201 |        201 |      100   |    100   |  39.3 |    38.5 |

## cross_multi

|                              |   n |   answered |   complete |   recall |   acc |   score |
|:-----------------------------|----:|-----------:|-----------:|---------:|------:|--------:|
| ('topk', 3)                  | 109 |          3 |       46.8 |     67.2 |  66.7 |    66.7 |
| ('topk', 5)                  | 109 |        109 |       61.5 |     77.9 |  35.8 |    35.7 |
| ('coverage', 3)              | 109 |          3 |       49.5 |     69.2 |  66.7 |    66.7 |
| ('coverage', 5)              | 109 |        109 |       62.4 |     77.9 |  38.5 |    38.5 |
| ('elem_coverage_mod', 3)     | 109 |          2 |       42.2 |     67.5 |  50   |    50   |
| ('elem_coverage_mod', 5)     | 109 |         91 |       59.6 |     77.6 |  37.4 |    37.3 |
| ('evidence', 3)              | 109 |          3 |       52.3 |     73.2 | 100   |   100   |
| ('evidence', 5)              | 109 |        109 |       66.1 |     82.1 |  36.7 |    36.6 |
| ('evidence_cont', 3)         | 109 |          3 |       54.1 |     74.3 | 100   |   100   |
| ('evidence_cont', 5)         | 109 |        109 |       67   |     82.5 |  37.6 |    37.6 |
| ('evidence_cont_tab0.25', 3) | 109 |          3 |       54.1 |     74.8 | 100   |   100   |
| ('evidence_cont_tab0.25', 5) | 109 |        109 |       69.7 |     84.4 |  39.4 |    39.4 |
| ('gold', 0)                  | 109 |        109 |      100   |    100   |  45.9 |    45.8 |

## control

|                              |   n |   answered |   complete |   recall |   acc |   score |
|:-----------------------------|----:|-----------:|-----------:|---------:|------:|--------:|
| ('topk', 3)                  | 453 |          0 |       82.3 |     82.3 | nan   |   nan   |
| ('topk', 5)                  | 453 |        453 |       86.3 |     86.3 |  59.2 |    58.4 |
| ('coverage', 3)              | 453 |          0 |       83.4 |     83.4 | nan   |   nan   |
| ('coverage', 5)              | 453 |        453 |       86.5 |     86.5 |  59.4 |    58.5 |
| ('elem_coverage_mod', 3)     | 453 |          0 |       84.5 |     84.5 | nan   |   nan   |
| ('elem_coverage_mod', 5)     | 453 |        423 |       87.4 |     87.4 |  64.3 |    63.5 |
| ('evidence', 3)              | 453 |          0 |       87.6 |     87.6 | nan   |   nan   |
| ('evidence', 5)              | 453 |        453 |       89.2 |     89.2 |  61.8 |    61.1 |
| ('evidence_cont', 3)         | 453 |          0 |       87.6 |     87.6 | nan   |   nan   |
| ('evidence_cont', 5)         | 453 |        453 |       89.2 |     89.2 |  61.6 |    60.8 |
| ('evidence_cont_tab0.25', 3) | 453 |          0 |       87.2 |     87.2 | nan   |   nan   |
| ('evidence_cont_tab0.25', 5) | 453 |        453 |       89.2 |     89.2 |  61.1 |    60.4 |
| ('gold', 0)                  | 453 |        453 |      100   |    100   |  64   |    63.3 |

## Paired against top-k (k = 5): wins / losses, exact McNemar p

|                                          |   k |   answer_wins |   answer_losses |   answer_p |   complete_wins |   complete_losses |   complete_p |
|:-----------------------------------------|----:|--------------:|----------------:|-----------:|----------------:|------------------:|-------------:|
| ('multi', 'coverage')                    |   5 |             5 |               0 |     0.0625 |               6 |                 1 |       0.125  |
| ('multi', 'elem_coverage_mod')           |   5 |            11 |               4 |     0.1185 |              15 |                13 |       0.8506 |
| ('multi', 'evidence')                    |   5 |            23 |               8 |     0.0107 |              31 |                11 |       0.0029 |
| ('multi', 'evidence_cont')               |   5 |            24 |               8 |     0.007  |              35 |                11 |       0.0005 |
| ('multi', 'evidence_cont_tab0.25')       |   5 |            26 |               8 |     0.0029 |              42 |                12 |       0.0001 |
| ('multi', 'gold')                        |   5 |            45 |              14 |     0.0001 |             151 |                 0 |       0      |
| ('same_mod', 'coverage')                 |   5 |             2 |               0 |     0.5    |               4 |                 0 |       0.125  |
| ('same_mod', 'elem_coverage_mod')        |   5 |             9 |               1 |     0.0215 |              10 |                 6 |       0.4545 |
| ('same_mod', 'evidence')                 |   5 |            16 |               2 |     0.0013 |              22 |                 7 |       0.0081 |
| ('same_mod', 'evidence_cont')            |   5 |            16 |               2 |     0.0013 |              25 |                 7 |       0.0021 |
| ('same_mod', 'evidence_cont_tab0.25')    |   5 |            17 |               3 |     0.0026 |              29 |                 8 |       0.0008 |
| ('same_mod', 'gold')                     |   5 |            28 |               8 |     0.0012 |             109 |                 0 |       0      |
| ('cross_multi', 'coverage')              |   5 |             3 |               0 |     0.25   |               2 |                 1 |       1      |
| ('cross_multi', 'elem_coverage_mod')     |   5 |             2 |               3 |     1      |               5 |                 7 |       0.7744 |
| ('cross_multi', 'evidence')              |   5 |             7 |               6 |     1      |               9 |                 4 |       0.2668 |
| ('cross_multi', 'evidence_cont')         |   5 |             8 |               6 |     0.7905 |              10 |                 4 |       0.1796 |
| ('cross_multi', 'evidence_cont_tab0.25') |   5 |             9 |               5 |     0.424  |              13 |                 4 |       0.049  |
| ('cross_multi', 'gold')                  |   5 |            17 |               6 |     0.0347 |              42 |                 0 |       0      |
| ('control', 'coverage')                  |   5 |             1 |               0 |     1      |               2 |                 1 |       1      |
| ('control', 'elem_coverage_mod')         |   5 |            11 |               3 |     0.0574 |              13 |                 8 |       0.3833 |
| ('control', 'evidence')                  |   5 |            17 |               5 |     0.0169 |              20 |                 7 |       0.0192 |
| ('control', 'evidence_cont')             |   5 |            16 |               5 |     0.0266 |              20 |                 7 |       0.0192 |
| ('control', 'evidence_cont_tab0.25')     |   5 |            15 |               6 |     0.0784 |              20 |                 7 |       0.0192 |
| ('control', 'gold')                      |   5 |            41 |              19 |     0.0062 |              62 |                 0 |       0      |

## Paired against elem_coverage_mod (k = 5): wins / losses, exact McNemar p

|                                          |   k |   answer_wins |   answer_losses |   answer_p |   complete_wins |   complete_losses |   complete_p |
|:-----------------------------------------|----:|--------------:|----------------:|-----------:|----------------:|------------------:|-------------:|
| ('multi', 'topk')                        |   5 |             4 |              11 |     0.1185 |              13 |                15 |       0.8506 |
| ('multi', 'coverage')                    |   5 |             5 |               8 |     0.5811 |              13 |                10 |       0.6776 |
| ('multi', 'evidence')                    |   5 |             3 |               1 |     0.625  |              21 |                 3 |       0.0003 |
| ('multi', 'evidence_cont')               |   5 |             3 |               1 |     0.625  |              25 |                 3 |       0      |
| ('multi', 'evidence_cont_tab0.25')       |   5 |             6 |               4 |     0.7539 |              32 |                 4 |       0      |
| ('multi', 'gold')                        |   5 |            26 |              14 |     0.0807 |             149 |                 0 |       0      |
| ('same_mod', 'topk')                     |   5 |             1 |               9 |     0.0215 |               6 |                10 |       0.4545 |
| ('same_mod', 'coverage')                 |   5 |             1 |               7 |     0.0703 |               6 |                 6 |       1      |
| ('same_mod', 'evidence')                 |   5 |             1 |               0 |     1      |              13 |                 2 |       0.0074 |
| ('same_mod', 'evidence_cont')            |   5 |             1 |               0 |     1      |              16 |                 2 |       0.0013 |
| ('same_mod', 'evidence_cont_tab0.25')    |   5 |             2 |               3 |     1      |              20 |                 3 |       0.0005 |
| ('same_mod', 'gold')                     |   5 |            15 |              10 |     0.4244 |             105 |                 0 |       0      |
| ('cross_multi', 'topk')                  |   5 |             3 |               2 |     1      |               7 |                 5 |       0.7744 |
| ('cross_multi', 'coverage')              |   5 |             4 |               1 |     0.375  |               7 |                 4 |       0.5488 |
| ('cross_multi', 'evidence')              |   5 |             2 |               1 |     1      |               8 |                 1 |       0.0391 |
| ('cross_multi', 'evidence_cont')         |   5 |             2 |               1 |     1      |               9 |                 1 |       0.0215 |
| ('cross_multi', 'evidence_cont_tab0.25') |   5 |             4 |               1 |     0.375  |              12 |                 1 |       0.0034 |
| ('cross_multi', 'gold')                  |   5 |            11 |               4 |     0.1185 |              44 |                 0 |       0      |
| ('control', 'topk')                      |   5 |             3 |              11 |     0.0574 |               8 |                13 |       0.3833 |
| ('control', 'coverage')                  |   5 |             3 |              10 |     0.0923 |               9 |                13 |       0.5235 |
| ('control', 'evidence')                  |   5 |             1 |               0 |     1      |               8 |                 0 |       0.0078 |
| ('control', 'evidence_cont')             |   5 |             1 |               1 |     1      |               8 |                 0 |       0.0078 |
| ('control', 'evidence_cont_tab0.25')     |   5 |             1 |               2 |     1      |               8 |                 0 |       0.0078 |
| ('control', 'gold')                      |   5 |            30 |              22 |     0.3317 |              57 |                 0 |       0      |

## Paired against evidence (k = 5): wins / losses, exact McNemar p

|                                          |   k |   answer_wins |   answer_losses |   answer_p |   complete_wins |   complete_losses |   complete_p |
|:-----------------------------------------|----:|--------------:|----------------:|-----------:|----------------:|------------------:|-------------:|
| ('multi', 'topk')                        |   5 |             8 |              23 |     0.0107 |              11 |                31 |       0.0029 |
| ('multi', 'coverage')                    |   5 |             9 |              19 |     0.0872 |              11 |                26 |       0.0201 |
| ('multi', 'elem_coverage_mod')           |   5 |             1 |               3 |     0.625  |               3 |                21 |       0.0003 |
| ('multi', 'evidence_cont')               |   5 |             1 |               0 |     1      |               4 |                 0 |       0.125  |
| ('multi', 'evidence_cont_tab0.25')       |   5 |             6 |               3 |     0.5078 |              11 |                 1 |       0.0063 |
| ('multi', 'gold')                        |   5 |            34 |              18 |     0.0365 |             131 |                 0 |       0      |
| ('same_mod', 'topk')                     |   5 |             2 |              16 |     0.0013 |               7 |                22 |       0.0081 |
| ('same_mod', 'coverage')                 |   5 |             2 |              14 |     0.0042 |               7 |                18 |       0.0433 |
| ('same_mod', 'elem_coverage_mod')        |   5 |             0 |               1 |     1      |               2 |                13 |       0.0074 |
| ('same_mod', 'evidence_cont')            |   5 |             0 |               0 |     1      |               3 |                 0 |       0.25   |
| ('same_mod', 'evidence_cont_tab0.25')    |   5 |             3 |               3 |     1      |               7 |                 1 |       0.0703 |
| ('same_mod', 'gold')                     |   5 |            18 |              12 |     0.3616 |              94 |                 0 |       0      |
| ('cross_multi', 'topk')                  |   5 |             6 |               7 |     1      |               4 |                 9 |       0.2668 |
| ('cross_multi', 'coverage')              |   5 |             7 |               5 |     0.7744 |               4 |                 8 |       0.3877 |
| ('cross_multi', 'elem_coverage_mod')     |   5 |             1 |               2 |     1      |               1 |                 8 |       0.0391 |
| ('cross_multi', 'evidence_cont')         |   5 |             1 |               0 |     1      |               1 |                 0 |       1      |
| ('cross_multi', 'evidence_cont_tab0.25') |   5 |             3 |               0 |     0.25   |               4 |                 0 |       0.125  |
| ('cross_multi', 'gold')                  |   5 |            16 |               6 |     0.0525 |              37 |                 0 |       0      |
| ('control', 'topk')                      |   5 |             5 |              17 |     0.0169 |               7 |                20 |       0.0192 |
| ('control', 'coverage')                  |   5 |             5 |              16 |     0.0266 |               8 |                20 |       0.0357 |
| ('control', 'elem_coverage_mod')         |   5 |             0 |               1 |     1      |               0 |                 8 |       0.0078 |
| ('control', 'evidence_cont')             |   5 |             0 |               1 |     1      |               0 |                 0 |       1      |
| ('control', 'evidence_cont_tab0.25')     |   5 |             0 |               3 |     0.25   |               0 |                 0 |       1      |
| ('control', 'gold')                      |   5 |            36 |              26 |     0.2529 |              49 |                 0 |       0      |

## Paired against evidence_cont (k = 5): wins / losses, exact McNemar p

|                                          |   k |   answer_wins |   answer_losses |   answer_p |   complete_wins |   complete_losses |   complete_p |
|:-----------------------------------------|----:|--------------:|----------------:|-----------:|----------------:|------------------:|-------------:|
| ('multi', 'topk')                        |   5 |             8 |              24 |     0.007  |              11 |                35 |       0.0005 |
| ('multi', 'coverage')                    |   5 |             9 |              20 |     0.0614 |              11 |                30 |       0.0043 |
| ('multi', 'elem_coverage_mod')           |   5 |             1 |               3 |     0.625  |               3 |                25 |       0      |
| ('multi', 'evidence')                    |   5 |             0 |               1 |     1      |               0 |                 4 |       0.125  |
| ('multi', 'evidence_cont_tab0.25')       |   5 |             5 |               3 |     0.7266 |               7 |                 1 |       0.0703 |
| ('multi', 'gold')                        |   5 |            33 |              18 |     0.0489 |             127 |                 0 |       0      |
| ('same_mod', 'topk')                     |   5 |             2 |              16 |     0.0013 |               7 |                25 |       0.0021 |
| ('same_mod', 'coverage')                 |   5 |             2 |              14 |     0.0042 |               7 |                21 |       0.0125 |
| ('same_mod', 'elem_coverage_mod')        |   5 |             0 |               1 |     1      |               2 |                16 |       0.0013 |
| ('same_mod', 'evidence')                 |   5 |             0 |               0 |     1      |               0 |                 3 |       0.25   |
| ('same_mod', 'evidence_cont_tab0.25')    |   5 |             3 |               3 |     1      |               4 |                 1 |       0.375  |
| ('same_mod', 'gold')                     |   5 |            18 |              12 |     0.3616 |              91 |                 0 |       0      |
| ('cross_multi', 'topk')                  |   5 |             6 |               8 |     0.7905 |               4 |                10 |       0.1796 |
| ('cross_multi', 'coverage')              |   5 |             7 |               6 |     1      |               4 |                 9 |       0.2668 |
| ('cross_multi', 'elem_coverage_mod')     |   5 |             1 |               2 |     1      |               1 |                 9 |       0.0215 |
| ('cross_multi', 'evidence')              |   5 |             0 |               1 |     1      |               0 |                 1 |       1      |
| ('cross_multi', 'evidence_cont_tab0.25') |   5 |             2 |               0 |     0.5    |               3 |                 0 |       0.25   |
| ('cross_multi', 'gold')                  |   5 |            15 |               6 |     0.0784 |              36 |                 0 |       0      |
| ('control', 'topk')                      |   5 |             5 |              16 |     0.0266 |               7 |                20 |       0.0192 |
| ('control', 'coverage')                  |   5 |             5 |              15 |     0.0414 |               8 |                20 |       0.0357 |
| ('control', 'elem_coverage_mod')         |   5 |             1 |               1 |     1      |               0 |                 8 |       0.0078 |
| ('control', 'evidence')                  |   5 |             1 |               0 |     1      |               0 |                 0 |       1      |
| ('control', 'evidence_cont_tab0.25')     |   5 |             1 |               3 |     0.625  |               0 |                 0 |       1      |
| ('control', 'gold')                      |   5 |            37 |              26 |     0.2074 |              49 |                 0 |       0      |

## Paired against v2's evidence (element crops), same questions: wins / losses, exact McNemar p

|                    |   answer_wins |   answer_losses |   answer_p |   complete_wins |   complete_losses |   complete_p |
|:-------------------|--------------:|----------------:|-----------:|----------------:|------------------:|-------------:|
| ('control', 3)     |             0 |               0 |          1 |              12 |                 4 |       0.0768 |
| ('cross_multi', 3) |             0 |               0 |          1 |               8 |                 7 |       1      |
| ('multi', 3)       |             0 |               0 |          1 |              23 |                14 |       0.1877 |
| ('same_mod', 3)    |             0 |               0 |          1 |              15 |                 7 |       0.1338 |
| ('control', 5)     |             0 |               0 |          1 |               8 |                 4 |       0.3877 |
| ('cross_multi', 5) |             1 |               1 |          1 |               2 |                 1 |       1      |
| ('multi', 5)       |             2 |               1 |          1 |              17 |                 5 |       0.0169 |
| ('same_mod', 5)    |             1 |               0 |          1 |              15 |                 4 |       0.0192 |

## Paired against top-k (k = 3): wins / losses, exact McNemar p

|                                          |   k |   answer_wins |   answer_losses |   answer_p |   complete_wins |   complete_losses |   complete_p |
|:-----------------------------------------|----:|--------------:|----------------:|-----------:|----------------:|------------------:|-------------:|
| ('multi', 'coverage')                    |   3 |             0 |               0 |          1 |               9 |                 1 |       0.0215 |
| ('multi', 'elem_coverage_mod')           |   3 |             0 |               0 |          1 |              12 |                18 |       0.3616 |
| ('multi', 'evidence')                    |   3 |             0 |               0 |          1 |              33 |                17 |       0.0328 |
| ('multi', 'evidence_cont')               |   3 |             0 |               0 |          1 |              37 |                16 |       0.0055 |
| ('multi', 'evidence_cont_tab0.25')       |   3 |             0 |               0 |          1 |              40 |                17 |       0.0032 |
| ('multi', 'gold')                        |   3 |             0 |               0 |          1 |             186 |                 0 |       0      |
| ('same_mod', 'coverage')                 |   3 |             0 |               0 |          1 |               5 |                 0 |       0.0625 |
| ('same_mod', 'elem_coverage_mod')        |   3 |             0 |               0 |          1 |               8 |                 9 |       1      |
| ('same_mod', 'evidence')                 |   3 |             0 |               0 |          1 |              20 |                10 |       0.0987 |
| ('same_mod', 'evidence_cont')            |   3 |             0 |               0 |          1 |              23 |                10 |       0.0351 |
| ('same_mod', 'evidence_cont_tab0.25')    |   3 |             0 |               0 |          1 |              25 |                10 |       0.0167 |
| ('same_mod', 'gold')                     |   3 |             0 |               0 |          1 |             128 |                 0 |       0      |
| ('cross_multi', 'coverage')              |   3 |             0 |               0 |          1 |               4 |                 1 |       0.375  |
| ('cross_multi', 'elem_coverage_mod')     |   3 |             0 |               0 |          1 |               4 |                 9 |       0.2668 |
| ('cross_multi', 'evidence')              |   3 |             0 |               0 |          1 |              13 |                 7 |       0.2632 |
| ('cross_multi', 'evidence_cont')         |   3 |             0 |               0 |          1 |              14 |                 6 |       0.1153 |
| ('cross_multi', 'evidence_cont_tab0.25') |   3 |             0 |               0 |          1 |              15 |                 7 |       0.1338 |
| ('cross_multi', 'gold')                  |   3 |             0 |               0 |          1 |              58 |                 0 |       0      |
| ('control', 'coverage')                  |   3 |             0 |               0 |          1 |               5 |                 0 |       0.0625 |
| ('control', 'elem_coverage_mod')         |   3 |             0 |               0 |          1 |              18 |                 8 |       0.0755 |
| ('control', 'evidence')                  |   3 |             0 |               0 |          1 |              31 |                 7 |       0.0001 |
| ('control', 'evidence_cont')             |   3 |             0 |               0 |          1 |              31 |                 7 |       0.0001 |
| ('control', 'evidence_cont_tab0.25')     |   3 |             0 |               0 |          1 |              31 |                 9 |       0.0007 |
| ('control', 'gold')                      |   3 |             0 |               0 |          1 |              80 |                 0 |       0      |

## Failure decomposition, topk, multi, k = 5

| outcome   |   n |   correct |   wrong |   wrong_fixed_by_gold |
|:----------|----:|----------:|--------:|----------------------:|
| complete  | 159 |        77 |      82 |                    13 |
| partial   | 108 |        19 |      89 |                    23 |
| none      |  43 |         2 |      41 |                     9 |

## Failure decomposition, evidence_cont_tab0.25, multi, k = 5

| outcome   |   n |   correct |   wrong |   wrong_fixed_by_gold |
|:----------|----:|----------:|--------:|----------------------:|
| complete  | 189 |        91 |      98 |                    17 |
| partial   |  92 |        21 |      71 |                    11 |
| none      |  29 |         4 |      25 |                     4 |

## By stratum (multi, k = 5; complete-evidence recall and accuracy, %)

| stratum     |   n |   topk complete |   topk acc |   coverage complete |   coverage acc |   evidence_cont_tab0.25 complete |   evidence_cont_tab0.25 acc |   gold acc |
|:------------|----:|----------------:|-----------:|--------------------:|---------------:|---------------------------------:|----------------------------:|-----------:|
| same_mod    | 201 |            45.8 |       29.4 |                47.8 |           30.3 |                             56.2 |                        36.3 |       39.3 |
| cross_multi | 109 |            61.5 |       35.8 |                62.4 |           38.5 |                             69.7 |                        39.4 |       45.9 |

## By needs (multi, k = 5; complete-evidence recall and accuracy, %)

|   needs |   n |   topk complete |   topk acc |   coverage complete |   coverage acc |   evidence_cont_tab0.25 complete |   evidence_cont_tab0.25 acc |   gold acc |
|--------:|----:|----------------:|-----------:|--------------------:|---------------:|---------------------------------:|----------------------------:|-----------:|
|       1 | 173 |            39.9 |       25.4 |                39.9 |           25.4 |                             49.1 |                        32.9 |       34.7 |
|       2 | 117 |            66.7 |       37.6 |                70.9 |           41.9 |                             77.8 |                        40.2 |       51.3 |
|       3 |  20 |            60   |       50   |                60   |           50   |                             65   |                        60   |       45   |

## By qtype (multi, k = 5; complete-evidence recall and accuracy, %)

| qtype           |   n |   topk complete |   topk acc |   coverage complete |   coverage acc |   evidence_cont_tab0.25 complete |   evidence_cont_tab0.25 acc |   gold acc |
|:----------------|----:|----------------:|-----------:|--------------------:|---------------:|---------------------------------:|----------------------------:|-----------:|
| count           | 125 |            48.8 |       27.2 |                50.4 |           27.2 |                             57.6 |                        29.6 |       33.6 |
| lookup          |  86 |            52.3 |       41.9 |                52.3 |           44.2 |                             64   |                        48.8 |       50   |
| list            |  53 |            56.6 |       37.7 |                60.4 |           41.5 |                             64.2 |                        49.1 |       56.6 |
| compare/compute |  46 |            50   |       17.4 |                52.2 |           19.6 |                             60.9 |                        23.9 |       30.4 |

## By gap (multi, k = 5; complete-evidence recall and accuracy, %)

| gap      |   n |   topk complete |   topk acc |   coverage complete |   coverage acc |   evidence_cont_tab0.25 complete |   evidence_cont_tab0.25 acc |   gold acc |
|:---------|----:|----------------:|-----------:|--------------------:|---------------:|---------------------------------:|----------------------------:|-----------:|
| adjacent | 143 |            62.2 |       37.1 |                64.3 |           39.2 |                             71.3 |                        47.6 |       45.5 |
| gap >=5  |  88 |            37.5 |       22.7 |                38.6 |           23.9 |                             47.7 |                        27.3 |       35.2 |
| gap 2-4  |  79 |            46.8 |       31.6 |                48.1 |           32.9 |                             57   |                        30.4 |       41.8 |

## By n_gold (multi, k = 5; complete-evidence recall and accuracy, %)

|   n_gold |   n |   topk complete |   topk acc |   coverage complete |   coverage acc |   evidence_cont_tab0.25 complete |   evidence_cont_tab0.25 acc |   gold acc |
|---------:|----:|----------------:|-----------:|--------------------:|---------------:|---------------------------------:|----------------------------:|-----------:|
|        2 | 235 |            60   |       33.6 |                62.1 |           35.7 |                             70.6 |                        38.7 |       41.7 |
|        3 |  40 |            35   |       37.5 |                35   |           37.5 |                             50   |                        52.5 |       47.5 |
|        4 |  21 |            14.3 |        4.8 |                14.3 |            4.8 |                             14.3 |                         9.5 |       38.1 |
|        5 |  14 |             7.1 |       21.4 |                 7.1 |           21.4 |                              0   |                        14.3 |       28.6 |

## By combo (multi, k = 5; complete-evidence recall and accuracy, %)

| combo                |   n |   topk complete |   topk acc |   coverage complete |   coverage acc |   evidence_cont_tab0.25 complete |   evidence_cont_tab0.25 acc |   gold acc |
|:---------------------|----:|----------------:|-----------:|--------------------:|---------------:|---------------------------------:|----------------------------:|-----------:|
| Table                |  64 |            28.1 |       17.2 |                29.7 |           18.8 |                             48.4 |                        23.4 |       20.3 |
| Figure               |  59 |            47.5 |       33.9 |                49.2 |           33.9 |                             52.5 |                        39   |       40.7 |
| Text                 |  41 |            56.1 |       36.6 |                58.5 |           39   |                             58.5 |                        46.3 |       53.7 |
| Chart                |  27 |            63   |       29.6 |                66.7 |           29.6 |                             77.8 |                        37   |       44.4 |
| other                |  25 |            44   |       24   |                44   |           28   |                             64   |                        28   |       40   |
| Chart + Text         |  21 |            52.4 |       33.3 |                52.4 |           33.3 |                             52.4 |                        28.6 |       33.3 |
| Table + Text         |  17 |            64.7 |       35.3 |                64.7 |           35.3 |                             76.5 |                        41.2 |       41.2 |
| Figure + Layout      |  15 |            80   |       46.7 |                80   |           46.7 |                             73.3 |                        46.7 |       60   |
| Figure + Text        |  11 |            81.8 |       63.6 |                81.8 |           63.6 |                             90.9 |                        81.8 |       72.7 |
| Layout               |  10 |            60   |       50   |                60   |           50   |                             60   |                        60   |       80   |
| Layout + Text        |   9 |            66.7 |       55.6 |                66.7 |           55.6 |                             66.7 |                        44.4 |       55.6 |
| Chart + Table + Text |   6 |            33.3 |        0   |                50   |           33.3 |                             66.7 |                        33.3 |       33.3 |
| Figure + Table       |   5 |           100   |       20   |               100   |           20   |                            100   |                        20   |       40   |

## By answer_format (multi, k = 5; complete-evidence recall and accuracy, %)

| answer_format   |   n |   topk complete |   topk acc |   coverage complete |   coverage acc |   evidence_cont_tab0.25 complete |   evidence_cont_tab0.25 acc |   gold acc |
|:----------------|----:|----------------:|-----------:|--------------------:|---------------:|---------------------------------:|----------------------------:|-----------:|
| Int             | 128 |            52.3 |       25.8 |                53.1 |           25.8 |                             58.6 |                        28.1 |       32   |
| Float           |  63 |            31.7 |       12.7 |                36.5 |           17.5 |                             49.2 |                        22.2 |       22.2 |
| List            |  62 |            56.5 |       40.3 |                59.7 |           43.5 |                             64.5 |                        48.4 |       56.5 |
| Str             |  57 |            64.9 |       56.1 |                63.2 |           56.1 |                             75.4 |                        63.2 |       68.4 |

## By doc_type (multi, k = 5; complete-evidence recall and accuracy, %)

| doc_type                       |   n |   topk complete |   topk acc |   coverage complete |   coverage acc |   evidence_cont_tab0.25 complete |   evidence_cont_tab0.25 acc |   gold acc |
|:-------------------------------|----:|----------------:|-----------:|--------------------:|---------------:|---------------------------------:|----------------------------:|-----------:|
| Research report / Introduction |  85 |            55.3 |       31.8 |                58.8 |           36.5 |                             67.1 |                        38.8 |       41.2 |
| Academic paper                 |  62 |            54.8 |       25.8 |                58.1 |           27.4 |                             66.1 |                        32.3 |       37.1 |
| Financial report               |  43 |            20.9 |        9.3 |                20.9 |            9.3 |                             34.9 |                        14   |       11.6 |
| Tutorial/Workshop              |  40 |            60   |       55   |                60   |           55   |                             65   |                        60   |       75   |
| Guidebook                      |  38 |            63.2 |       52.6 |                63.2 |           52.6 |                             71.1 |                        52.6 |       50   |
| Brochure                       |  26 |            50   |       19.2 |                50   |           19.2 |                             50   |                        26.9 |       38.5 |
| Administration/Industry file   |  16 |            50   |       25   |                50   |           25   |                             62.5 |                        37.5 |       43.8 |

## By Analysis 2 category (annotated questions in multi only)

| category    |   n |   topk complete |   topk acc |   coverage complete |   coverage acc |   evidence_cont_tab0.25 complete |   evidence_cont_tab0.25 acc |   gold acc |
|:------------|----:|----------------:|-----------:|--------------------:|---------------:|---------------------------------:|----------------------------:|-----------:|
| composition |   8 |            62.5 |       37.5 |                62.5 |           37.5 |                             62.5 |                        50   |       37.5 |
| partition   |   7 |            85.7 |       28.6 |                85.7 |           28.6 |                             85.7 |                        28.6 |       28.6 |
| redundant   |   2 |           100   |      100   |               100   |          100   |                            100   |                       100   |      100   |

## Gold pages by evidence form (multi, k = 5): how often each method misses them

|                             |   pages |   median ColQwen rank |   topk missed % |   coverage missed % |   evidence_cont_tab0.25 missed % |
|:----------------------------|--------:|----------------------:|----------------:|--------------------:|---------------------------------:|
| ('cross_multi', 'Chart')    |      37 |                     2 |            18.9 |                21.6 |                             13.5 |
| ('cross_multi', 'Figure')   |      47 |                     2 |            17   |                17   |                             21.3 |
| ('cross_multi', 'Layout')   |      20 |                     2 |            20   |                20   |                             15   |
| ('cross_multi', 'Table')    |      59 |                     3 |            30.5 |                27.1 |                             10.2 |
| ('cross_multi', 'Text')     |      82 |                     3 |            30.5 |                31.7 |                             28   |
| ('cross_multi', 'untagged') |       3 |                     1 |             0   |                 0   |                              0   |
| ('same_mod', 'Chart')       |      66 |                     3 |            34.8 |                33.3 |                             22.7 |
| ('same_mod', 'Figure')      |     161 |                     3 |            36   |                35.4 |                             37.3 |
| ('same_mod', 'Layout')      |      29 |                     3 |            27.6 |                27.6 |                             24.1 |
| ('same_mod', 'Table')       |     136 |                     6 |            52.9 |                51.5 |                             35.3 |
| ('same_mod', 'Text')        |     104 |                     3 |            29.8 |                28.8 |                             27.9 |

## Cross-modal questions retrieved in part by top-k: form of found -> missed page

| found -> missed      |   pairs |
|:---------------------|--------:|
| ('Text', 'Text')     |      19 |
| ('Table', 'Table')   |      11 |
| ('Chart', 'Chart')   |       6 |
| ('Figure', 'Layout') |       5 |
| ('Layout', 'Layout') |       4 |
| ('Chart', 'Text')    |       4 |
| ('Chart', 'Table')   |       2 |
| ('Text', 'Table')    |       2 |
| ('Table', 'Text')    |       2 |
| ('Text', 'Figure')   |       2 |
| ('Figure', 'Text')   |       1 |
| ('Text', 'Chart')    |       1 |
| ('Layout', 'Figure') |       1 |
| ('Layout', 'Table')  |       1 |

## Decomposition diagnostics (multi)

```
{
 "n": 310,
 "unparsed": 0,
 "needs_hist": {
  "1": 173,
  "2": 117,
  "3": 17,
  "4": 3
 },
 "gold_pages_ranked_first_by_some_need_pct": 39.0,
 "all_gold_ranked_first_by_needs_pct": 14.5,
 "question_top1_in_gold_pct": 63.5
}
```

## Need forms and page forms (multi)

```
{
 "n": 310,
 "unparsed": 4,
 "all_needs_any_pct": 1.9,
 "predicted_forms_include_a_labelled_source_pct": 72.3,
 "predicted_forms_include_every_labelled_source_pct": 48.1,
 "gold_pages_holding_an_expected_form_pct": 79.1
}
```

## VLM aggregation (aggregate.py) and the evidence selector (multi)

```
{
 "n": 310,
 "model": "Qwen3-VL-8B-Instruct",
 "unparsed": 0,
 "facts_per_question": 2.23,
 "no_fact_pct": 20.6,
 "with_joint_fact_pct": 4.5,
 "with_cross_page_joint_fact_pct": 4.5,
 "with_redundant_copy_pct": 0.0,
 "with_missing_need_pct": 7.1,
 "gold_recall_of_candidate_pages": 82.6,
 "gold_recall_of_fact_pages": 50.4,
 "all_gold_in_candidate_pages_pct": 70.0,
 "all_gold_in_fact_pages_pct": 30.6
}
```

## Questions with VLM facts and those that fall back to elem_coverage_mod (k = 5, %)

|                                   |   ('n', 'coverage') |   ('n', 'elem_coverage_mod') |   ('n', 'evidence') |   ('complete', 'coverage') |   ('complete', 'elem_coverage_mod') |   ('complete', 'evidence') |   ('acc', 'coverage') |   ('acc', 'elem_coverage_mod') |   ('acc', 'evidence') |
|:----------------------------------|--------------------:|-----------------------------:|--------------------:|---------------------------:|------------------------------------:|---------------------------:|----------------------:|-------------------------------:|----------------------:|
| ('control', 'fallback (no fact)') |                   6 |                            6 |                   6 |                       16.7 |                                33.3 |                       33.3 |                   0   |                            0   |                   0   |
| ('control', 'with facts')         |                 447 |                          447 |                 447 |                       87.5 |                                88.1 |                       89.9 |                  60.2 |                           65.2 |                  62.6 |
| ('multi', 'fallback (no fact)')   |                   6 |                            6 |                   6 |                        0   |                                 0   |                        0   |                   0   |                            0   |                   0   |
| ('multi', 'with facts')           |                 304 |                          304 |                 304 |                       53.9 |                                53   |                       58.9 |                  33.9 |                           40.1 |                  37.2 |

## Multi-page questions without a VLM fact, by doc_type

| doc_type                       |   n |   no_fact_pct |
|:-------------------------------|----:|--------------:|
| Research report / Introduction |  85 |           0   |
| Academic paper                 |  62 |           1.6 |
| Financial report               |  43 |           2.3 |
| Tutorial/Workshop              |  40 |           2.5 |
| Guidebook                      |  38 |           2.6 |
| Brochure                       |  26 |           7.7 |
| Administration/Industry file   |  16 |           0   |

## Multi-page questions without a VLM fact, by qtype

| qtype           |   n |   no_fact_pct |
|:----------------|----:|--------------:|
| count           | 125 |           3.2 |
| lookup          |  86 |           1.2 |
| list            |  53 |           1.9 |
| compare/compute |  46 |           0   |

## Multi-page questions without a VLM fact, by needs

|   needs |   n |   no_fact_pct |
|--------:|----:|--------------:|
|       1 | 173 |           2.3 |
|       2 | 117 |           1.7 |
|       3 |  20 |           0   |
