# Idea 2+3 baseline results

## multi

|                              |   n |   answered |   complete |   recall |   acc |   score |
|:-----------------------------|----:|-----------:|-----------:|---------:|------:|--------:|
| ('topk', 3)                  | 310 |          9 |       40   |     59   |  33.3 |    33.3 |
| ('topk', 5)                  | 310 |        310 |       51.3 |     69.1 |  25.8 |    25.3 |
| ('coverage', 3)              | 310 |          9 |       42.6 |     61   |  33.3 |    33.3 |
| ('coverage', 5)              | 310 |        310 |       52.9 |     69.9 |  27.1 |    26.6 |
| ('elem_coverage_mod', 3)     | 310 |          6 |       38.1 |     59.1 |  50   |    50   |
| ('elem_coverage_mod', 5)     | 310 |        243 |       51.9 |     69.9 |  31.3 |    30.5 |
| ('evidence', 3)              | 310 |         10 |       45.2 |     66   |  50   |    50   |
| ('evidence', 5)              | 310 |        310 |       57.7 |     74.5 |  29.4 |    28.8 |
| ('evidence_cont', 3)         | 310 |         10 |       46.8 |     67   |  50   |    50   |
| ('evidence_cont', 5)         | 310 |        310 |       59   |     75.1 |  29.4 |    28.8 |
| ('evidence_cont_tab0.25', 3) | 310 |         10 |       47.4 |     67.7 |  50   |    50   |
| ('evidence_cont_tab0.25', 5) | 310 |        310 |       61   |     76.3 |  30.6 |    30.1 |
| ('gold', 0)                  | 310 |        310 |      100   |    100   |  34.8 |    34.2 |

## same_mod

|                              |   n |   answered |   complete |   recall |   acc |   score |
|:-----------------------------|----:|-----------:|-----------:|---------:|------:|--------:|
| ('topk', 3)                  | 201 |          6 |       36.3 |     54.7 |  33.3 |    33.3 |
| ('topk', 5)                  | 201 |        201 |       45.8 |     64.3 |  24.9 |    24.2 |
| ('coverage', 3)              | 201 |          6 |       38.8 |     56.6 |  33.3 |    33.3 |
| ('coverage', 5)              | 201 |        201 |       47.8 |     65.5 |  25.9 |    25.2 |
| ('elem_coverage_mod', 3)     | 201 |          4 |       35.8 |     54.6 |  50   |    50   |
| ('elem_coverage_mod', 5)     | 201 |        152 |       47.8 |     65.7 |  30.3 |    29.3 |
| ('evidence', 3)              | 201 |          7 |       41.3 |     62.1 |  42.9 |    42.9 |
| ('evidence', 5)              | 201 |        201 |       53.2 |     70.4 |  27.9 |    27.1 |
| ('evidence_cont', 3)         | 201 |          7 |       42.8 |     63   |  42.9 |    42.9 |
| ('evidence_cont', 5)         | 201 |        201 |       54.7 |     71.1 |  27.9 |    27.1 |
| ('evidence_cont_tab0.25', 3) | 201 |          7 |       43.8 |     63.9 |  42.9 |    42.9 |
| ('evidence_cont_tab0.25', 5) | 201 |        201 |       56.2 |     71.9 |  28.9 |    28.1 |
| ('gold', 0)                  | 201 |        201 |      100   |    100   |  32.8 |    31.9 |

## cross_multi

|                              |   n |   answered |   complete |   recall |   acc |   score |
|:-----------------------------|----:|-----------:|-----------:|---------:|------:|--------:|
| ('topk', 3)                  | 109 |          3 |       46.8 |     67.2 |  33.3 |    33.3 |
| ('topk', 5)                  | 109 |        109 |       61.5 |     77.9 |  27.5 |    27.3 |
| ('coverage', 3)              | 109 |          3 |       49.5 |     69.2 |  33.3 |    33.3 |
| ('coverage', 5)              | 109 |        109 |       62.4 |     77.9 |  29.4 |    29.2 |
| ('elem_coverage_mod', 3)     | 109 |          2 |       42.2 |     67.5 |  50   |    50   |
| ('elem_coverage_mod', 5)     | 109 |         91 |       59.6 |     77.6 |  33   |    32.6 |
| ('evidence', 3)              | 109 |          3 |       52.3 |     73.2 |  66.7 |    66.7 |
| ('evidence', 5)              | 109 |        109 |       66.1 |     82.1 |  32.1 |    31.8 |
| ('evidence_cont', 3)         | 109 |          3 |       54.1 |     74.3 |  66.7 |    66.7 |
| ('evidence_cont', 5)         | 109 |        109 |       67   |     82.5 |  32.1 |    31.8 |
| ('evidence_cont_tab0.25', 3) | 109 |          3 |       54.1 |     74.8 |  66.7 |    66.7 |
| ('evidence_cont_tab0.25', 5) | 109 |        109 |       69.7 |     84.4 |  33.9 |    33.6 |
| ('gold', 0)                  | 109 |        109 |      100   |    100   |  38.5 |    38.5 |

## control

|                              |   n |   answered |   complete |   recall |   acc |   score |
|:-----------------------------|----:|-----------:|-----------:|---------:|------:|--------:|
| ('topk', 3)                  | 453 |          0 |       82.3 |     82.3 | nan   |   nan   |
| ('topk', 5)                  | 453 |        453 |       86.3 |     86.3 |  55.6 |    54.7 |
| ('coverage', 3)              | 453 |          0 |       83.4 |     83.4 | nan   |   nan   |
| ('coverage', 5)              | 453 |        453 |       86.5 |     86.5 |  55.6 |    54.7 |
| ('elem_coverage_mod', 3)     | 453 |          0 |       84.5 |     84.5 | nan   |   nan   |
| ('elem_coverage_mod', 5)     | 453 |        420 |       87.4 |     87.4 |  59.3 |    58.3 |
| ('evidence', 3)              | 453 |          0 |       87.6 |     87.6 | nan   |   nan   |
| ('evidence', 5)              | 453 |        453 |       89.2 |     89.2 |  57   |    56   |
| ('evidence_cont', 3)         | 453 |          0 |       87.6 |     87.6 | nan   |   nan   |
| ('evidence_cont', 5)         | 453 |        453 |       89.2 |     89.2 |  57.2 |    56.2 |
| ('evidence_cont_tab0.25', 3) | 453 |          0 |       87.2 |     87.2 | nan   |   nan   |
| ('evidence_cont_tab0.25', 5) | 453 |        453 |       89.2 |     89.2 |  57.6 |    56.5 |
| ('gold', 0)                  | 453 |        453 |      100   |    100   |  61.1 |    60.1 |

## Paired against top-k (k = 5): wins / losses, exact McNemar p

|                                          |   k |   answer_wins |   answer_losses |   answer_p |   complete_wins |   complete_losses |   complete_p |
|:-----------------------------------------|----:|--------------:|----------------:|-----------:|----------------:|------------------:|-------------:|
| ('multi', 'coverage')                    |   5 |             4 |               0 |     0.125  |               6 |                 1 |       0.125  |
| ('multi', 'elem_coverage_mod')           |   5 |             9 |               5 |     0.424  |              15 |                13 |       0.8506 |
| ('multi', 'evidence')                    |   5 |            18 |               7 |     0.0433 |              31 |                11 |       0.0029 |
| ('multi', 'evidence_cont')               |   5 |            18 |               7 |     0.0433 |              35 |                11 |       0.0005 |
| ('multi', 'evidence_cont_tab0.25')       |   5 |            23 |               8 |     0.0107 |              42 |                12 |       0.0001 |
| ('multi', 'gold')                        |   5 |            44 |              16 |     0.0004 |             151 |                 0 |       0      |
| ('same_mod', 'coverage')                 |   5 |             2 |               0 |     0.5    |               4 |                 0 |       0.125  |
| ('same_mod', 'elem_coverage_mod')        |   5 |             7 |               5 |     0.7744 |              10 |                 6 |       0.4545 |
| ('same_mod', 'evidence')                 |   5 |            12 |               6 |     0.2379 |              22 |                 7 |       0.0081 |
| ('same_mod', 'evidence_cont')            |   5 |            12 |               6 |     0.2379 |              25 |                 7 |       0.0021 |
| ('same_mod', 'evidence_cont_tab0.25')    |   5 |            15 |               7 |     0.1338 |              29 |                 8 |       0.0008 |
| ('same_mod', 'gold')                     |   5 |            26 |              10 |     0.0113 |             109 |                 0 |       0      |
| ('cross_multi', 'coverage')              |   5 |             2 |               0 |     0.5    |               2 |                 1 |       1      |
| ('cross_multi', 'elem_coverage_mod')     |   5 |             2 |               0 |     0.5    |               5 |                 7 |       0.7744 |
| ('cross_multi', 'evidence')              |   5 |             6 |               1 |     0.125  |               9 |                 4 |       0.2668 |
| ('cross_multi', 'evidence_cont')         |   5 |             6 |               1 |     0.125  |              10 |                 4 |       0.1796 |
| ('cross_multi', 'evidence_cont_tab0.25') |   5 |             8 |               1 |     0.0391 |              13 |                 4 |       0.049  |
| ('cross_multi', 'gold')                  |   5 |            18 |               6 |     0.0227 |              42 |                 0 |       0      |
| ('control', 'coverage')                  |   5 |             1 |               1 |     1      |               2 |                 1 |       1      |
| ('control', 'elem_coverage_mod')         |   5 |            10 |               7 |     0.6291 |              13 |                 8 |       0.3833 |
| ('control', 'evidence')                  |   5 |            15 |               9 |     0.3075 |              20 |                 7 |       0.0192 |
| ('control', 'evidence_cont')             |   5 |            15 |               8 |     0.21   |              20 |                 7 |       0.0192 |
| ('control', 'evidence_cont_tab0.25')     |   5 |            17 |               8 |     0.1078 |              20 |                 7 |       0.0192 |
| ('control', 'gold')                      |   5 |            41 |              16 |     0.0013 |              62 |                 0 |       0      |

## Paired against elem_coverage_mod (k = 5): wins / losses, exact McNemar p

|                                          |   k |   answer_wins |   answer_losses |   answer_p |   complete_wins |   complete_losses |   complete_p |
|:-----------------------------------------|----:|--------------:|----------------:|-----------:|----------------:|------------------:|-------------:|
| ('multi', 'topk')                        |   5 |             5 |               9 |     0.424  |              13 |                15 |       0.8506 |
| ('multi', 'coverage')                    |   5 |             6 |               6 |     1      |              13 |                10 |       0.6776 |
| ('multi', 'evidence')                    |   5 |             4 |               2 |     0.6875 |              21 |                 3 |       0.0003 |
| ('multi', 'evidence_cont')               |   5 |             4 |               2 |     0.6875 |              25 |                 3 |       0      |
| ('multi', 'evidence_cont_tab0.25')       |   5 |             8 |               3 |     0.2266 |              32 |                 4 |       0      |
| ('multi', 'gold')                        |   5 |            25 |              14 |     0.1081 |             149 |                 0 |       0      |
| ('same_mod', 'topk')                     |   5 |             5 |               7 |     0.7744 |               6 |                10 |       0.4545 |
| ('same_mod', 'coverage')                 |   5 |             5 |               5 |     1      |               6 |                 6 |       1      |
| ('same_mod', 'evidence')                 |   5 |             3 |               1 |     0.625  |              13 |                 2 |       0.0074 |
| ('same_mod', 'evidence_cont')            |   5 |             3 |               1 |     0.625  |              16 |                 2 |       0.0013 |
| ('same_mod', 'evidence_cont_tab0.25')    |   5 |             5 |               2 |     0.4531 |              20 |                 3 |       0.0005 |
| ('same_mod', 'gold')                     |   5 |            16 |               8 |     0.1516 |             105 |                 0 |       0      |
| ('cross_multi', 'topk')                  |   5 |             0 |               2 |     0.5    |               7 |                 5 |       0.7744 |
| ('cross_multi', 'coverage')              |   5 |             1 |               1 |     1      |               7 |                 4 |       0.5488 |
| ('cross_multi', 'evidence')              |   5 |             1 |               1 |     1      |               8 |                 1 |       0.0391 |
| ('cross_multi', 'evidence_cont')         |   5 |             1 |               1 |     1      |               9 |                 1 |       0.0215 |
| ('cross_multi', 'evidence_cont_tab0.25') |   5 |             3 |               1 |     0.625  |              12 |                 1 |       0.0034 |
| ('cross_multi', 'gold')                  |   5 |             9 |               6 |     0.6072 |              44 |                 0 |       0      |
| ('control', 'topk')                      |   5 |             7 |              10 |     0.6291 |               8 |                13 |       0.3833 |
| ('control', 'coverage')                  |   5 |             8 |              10 |     0.8145 |               9 |                13 |       0.5235 |
| ('control', 'evidence')                  |   5 |             1 |               0 |     1      |               8 |                 0 |       0.0078 |
| ('control', 'evidence_cont')             |   5 |             2 |               0 |     0.5    |               8 |                 0 |       0.0078 |
| ('control', 'evidence_cont_tab0.25')     |   5 |             4 |               0 |     0.125  |               8 |                 0 |       0.0078 |
| ('control', 'gold')                      |   5 |            35 |              18 |     0.027  |              57 |                 0 |       0      |

## Paired against evidence (k = 5): wins / losses, exact McNemar p

|                                          |   k |   answer_wins |   answer_losses |   answer_p |   complete_wins |   complete_losses |   complete_p |
|:-----------------------------------------|----:|--------------:|----------------:|-----------:|----------------:|------------------:|-------------:|
| ('multi', 'topk')                        |   5 |             7 |              18 |     0.0433 |              11 |                31 |       0.0029 |
| ('multi', 'coverage')                    |   5 |             9 |              16 |     0.2295 |              11 |                26 |       0.0201 |
| ('multi', 'elem_coverage_mod')           |   5 |             2 |               4 |     0.6875 |               3 |                21 |       0.0003 |
| ('multi', 'evidence_cont')               |   5 |             0 |               0 |     1      |               4 |                 0 |       0.125  |
| ('multi', 'evidence_cont_tab0.25')       |   5 |             5 |               1 |     0.2188 |              11 |                 1 |       0.0063 |
| ('multi', 'gold')                        |   5 |            32 |              15 |     0.0186 |             131 |                 0 |       0      |
| ('same_mod', 'topk')                     |   5 |             6 |              12 |     0.2379 |               7 |                22 |       0.0081 |
| ('same_mod', 'coverage')                 |   5 |             7 |              11 |     0.4807 |               7 |                18 |       0.0433 |
| ('same_mod', 'elem_coverage_mod')        |   5 |             1 |               3 |     0.625  |               2 |                13 |       0.0074 |
| ('same_mod', 'evidence_cont')            |   5 |             0 |               0 |     1      |               3 |                 0 |       0.25   |
| ('same_mod', 'evidence_cont_tab0.25')    |   5 |             3 |               1 |     0.625  |               7 |                 1 |       0.0703 |
| ('same_mod', 'gold')                     |   5 |            18 |               8 |     0.0755 |              94 |                 0 |       0      |
| ('cross_multi', 'topk')                  |   5 |             1 |               6 |     0.125  |               4 |                 9 |       0.2668 |
| ('cross_multi', 'coverage')              |   5 |             2 |               5 |     0.4531 |               4 |                 8 |       0.3877 |
| ('cross_multi', 'elem_coverage_mod')     |   5 |             1 |               1 |     1      |               1 |                 8 |       0.0391 |
| ('cross_multi', 'evidence_cont')         |   5 |             0 |               0 |     1      |               1 |                 0 |       1      |
| ('cross_multi', 'evidence_cont_tab0.25') |   5 |             2 |               0 |     0.5    |               4 |                 0 |       0.125  |
| ('cross_multi', 'gold')                  |   5 |            14 |               7 |     0.1892 |              37 |                 0 |       0      |
| ('control', 'topk')                      |   5 |             9 |              15 |     0.3075 |               7 |                20 |       0.0192 |
| ('control', 'coverage')                  |   5 |             9 |              15 |     0.3075 |               8 |                20 |       0.0357 |
| ('control', 'elem_coverage_mod')         |   5 |             0 |               1 |     1      |               0 |                 8 |       0.0078 |
| ('control', 'evidence_cont')             |   5 |             1 |               0 |     1      |               0 |                 0 |       1      |
| ('control', 'evidence_cont_tab0.25')     |   5 |             3 |               0 |     0.25   |               0 |                 0 |       1      |
| ('control', 'gold')                      |   5 |            40 |              21 |     0.0204 |              49 |                 0 |       0      |

## Paired against evidence_cont (k = 5): wins / losses, exact McNemar p

|                                          |   k |   answer_wins |   answer_losses |   answer_p |   complete_wins |   complete_losses |   complete_p |
|:-----------------------------------------|----:|--------------:|----------------:|-----------:|----------------:|------------------:|-------------:|
| ('multi', 'topk')                        |   5 |             7 |              18 |     0.0433 |              11 |                35 |       0.0005 |
| ('multi', 'coverage')                    |   5 |             9 |              16 |     0.2295 |              11 |                30 |       0.0043 |
| ('multi', 'elem_coverage_mod')           |   5 |             2 |               4 |     0.6875 |               3 |                25 |       0      |
| ('multi', 'evidence')                    |   5 |             0 |               0 |     1      |               0 |                 4 |       0.125  |
| ('multi', 'evidence_cont_tab0.25')       |   5 |             5 |               1 |     0.2188 |               7 |                 1 |       0.0703 |
| ('multi', 'gold')                        |   5 |            32 |              15 |     0.0186 |             127 |                 0 |       0      |
| ('same_mod', 'topk')                     |   5 |             6 |              12 |     0.2379 |               7 |                25 |       0.0021 |
| ('same_mod', 'coverage')                 |   5 |             7 |              11 |     0.4807 |               7 |                21 |       0.0125 |
| ('same_mod', 'elem_coverage_mod')        |   5 |             1 |               3 |     0.625  |               2 |                16 |       0.0013 |
| ('same_mod', 'evidence')                 |   5 |             0 |               0 |     1      |               0 |                 3 |       0.25   |
| ('same_mod', 'evidence_cont_tab0.25')    |   5 |             3 |               1 |     0.625  |               4 |                 1 |       0.375  |
| ('same_mod', 'gold')                     |   5 |            18 |               8 |     0.0755 |              91 |                 0 |       0      |
| ('cross_multi', 'topk')                  |   5 |             1 |               6 |     0.125  |               4 |                10 |       0.1796 |
| ('cross_multi', 'coverage')              |   5 |             2 |               5 |     0.4531 |               4 |                 9 |       0.2668 |
| ('cross_multi', 'elem_coverage_mod')     |   5 |             1 |               1 |     1      |               1 |                 9 |       0.0215 |
| ('cross_multi', 'evidence')              |   5 |             0 |               0 |     1      |               0 |                 1 |       1      |
| ('cross_multi', 'evidence_cont_tab0.25') |   5 |             2 |               0 |     0.5    |               3 |                 0 |       0.25   |
| ('cross_multi', 'gold')                  |   5 |            14 |               7 |     0.1892 |              36 |                 0 |       0      |
| ('control', 'topk')                      |   5 |             8 |              15 |     0.21   |               7 |                20 |       0.0192 |
| ('control', 'coverage')                  |   5 |             8 |              15 |     0.21   |               8 |                20 |       0.0357 |
| ('control', 'elem_coverage_mod')         |   5 |             0 |               2 |     0.5    |               0 |                 8 |       0.0078 |
| ('control', 'evidence')                  |   5 |             0 |               1 |     1      |               0 |                 0 |       1      |
| ('control', 'evidence_cont_tab0.25')     |   5 |             2 |               0 |     0.5    |               0 |                 0 |       1      |
| ('control', 'gold')                      |   5 |            39 |              21 |     0.0273 |              49 |                 0 |       0      |

## Paired against v2's evidence (element crops), same questions: wins / losses, exact McNemar p

|                    |   answer_wins |   answer_losses |   answer_p |   complete_wins |   complete_losses |   complete_p |
|:-------------------|--------------:|----------------:|-----------:|----------------:|------------------:|-------------:|
| ('control', 3)     |             0 |               0 |          1 |              12 |                 4 |       0.0768 |
| ('cross_multi', 3) |             0 |               0 |          1 |               8 |                 7 |       1      |
| ('multi', 3)       |             0 |               0 |          1 |              23 |                14 |       0.1877 |
| ('same_mod', 3)    |             0 |               0 |          1 |              15 |                 7 |       0.1338 |
| ('control', 5)     |             0 |               0 |          1 |               8 |                 4 |       0.3877 |
| ('cross_multi', 5) |             0 |               1 |          1 |               2 |                 1 |       1      |
| ('multi', 5)       |             3 |               4 |          1 |              17 |                 5 |       0.0169 |
| ('same_mod', 5)    |             3 |               3 |          1 |              15 |                 4 |       0.0192 |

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
| complete  | 159 |        60 |      99 |                    13 |
| partial   | 108 |        19 |      89 |                    23 |
| none      |  43 |         1 |      42 |                     8 |

## Failure decomposition, evidence_cont_tab0.25, multi, k = 5

| outcome   |   n |   correct |   wrong |   wrong_fixed_by_gold |
|:----------|----:|----------:|--------:|----------------------:|
| complete  | 189 |        70 |     119 |                    18 |
| partial   |  92 |        22 |      70 |                     9 |
| none      |  29 |         3 |      26 |                     4 |

## By stratum (multi, k = 5; complete-evidence recall and accuracy, %)

| stratum     |   n |   topk complete |   topk acc |   coverage complete |   coverage acc |   evidence_cont_tab0.25 complete |   evidence_cont_tab0.25 acc |   gold acc |
|:------------|----:|----------------:|-----------:|--------------------:|---------------:|---------------------------------:|----------------------------:|-----------:|
| same_mod    | 201 |            45.8 |       24.9 |                47.8 |           25.9 |                             56.2 |                        28.9 |       32.8 |
| cross_multi | 109 |            61.5 |       27.5 |                62.4 |           29.4 |                             69.7 |                        33.9 |       38.5 |

## By needs (multi, k = 5; complete-evidence recall and accuracy, %)

|   needs |   n |   topk complete |   topk acc |   coverage complete |   coverage acc |   evidence_cont_tab0.25 complete |   evidence_cont_tab0.25 acc |   gold acc |
|--------:|----:|----------------:|-----------:|--------------------:|---------------:|---------------------------------:|----------------------------:|-----------:|
|       1 | 173 |            39.9 |       23.7 |                39.9 |           23.7 |                             49.1 |                        30.1 |       38.2 |
|       2 | 117 |            66.7 |       26.5 |                70.9 |           29.9 |                             77.8 |                        30.8 |       32.5 |
|       3 |  20 |            60   |       40   |                60   |           40   |                             65   |                        35   |       20   |

## By qtype (multi, k = 5; complete-evidence recall and accuracy, %)

| qtype           |   n |   topk complete |   topk acc |   coverage complete |   coverage acc |   evidence_cont_tab0.25 complete |   evidence_cont_tab0.25 acc |   gold acc |
|:----------------|----:|----------------:|-----------:|--------------------:|---------------:|---------------------------------:|----------------------------:|-----------:|
| count           | 125 |            48.8 |       22.4 |                50.4 |           22.4 |                             57.6 |                        26.4 |       28.8 |
| lookup          |  86 |            52.3 |       36   |                52.3 |           38.4 |                             64   |                        40.7 |       43   |
| list            |  53 |            56.6 |       28.3 |                60.4 |           30.2 |                             64.2 |                        35.8 |       50.9 |
| compare/compute |  46 |            50   |       13   |                52.2 |           15.2 |                             60.9 |                        17.4 |       17.4 |

## By gap (multi, k = 5; complete-evidence recall and accuracy, %)

| gap      |   n |   topk complete |   topk acc |   coverage complete |   coverage acc |   evidence_cont_tab0.25 complete |   evidence_cont_tab0.25 acc |   gold acc |
|:---------|----:|----------------:|-----------:|--------------------:|---------------:|---------------------------------:|----------------------------:|-----------:|
| adjacent | 143 |            62.2 |       27.3 |                64.3 |           29.4 |                             71.3 |                        32.2 |       34.3 |
| gap >=5  |  88 |            37.5 |       20.5 |                38.6 |           20.5 |                             47.7 |                        27.3 |       29.5 |
| gap 2-4  |  79 |            46.8 |       29.1 |                48.1 |           30.4 |                             57   |                        31.6 |       41.8 |

## By n_gold (multi, k = 5; complete-evidence recall and accuracy, %)

|   n_gold |   n |   topk complete |   topk acc |   coverage complete |   coverage acc |   evidence_cont_tab0.25 complete |   evidence_cont_tab0.25 acc |   gold acc |
|---------:|----:|----------------:|-----------:|--------------------:|---------------:|---------------------------------:|----------------------------:|-----------:|
|        2 | 235 |            60   |       27.7 |                62.1 |           29.4 |                             70.6 |                        31.9 |       34.9 |
|        3 |  40 |            35   |       20   |                35   |           20   |                             50   |                        30   |       35   |
|        4 |  21 |            14.3 |       19   |                14.3 |           19   |                             14.3 |                        28.6 |       33.3 |
|        5 |  14 |             7.1 |       21.4 |                 7.1 |           21.4 |                              0   |                        14.3 |       35.7 |

## By combo (multi, k = 5; complete-evidence recall and accuracy, %)

| combo                |   n |   topk complete |   topk acc |   coverage complete |   coverage acc |   evidence_cont_tab0.25 complete |   evidence_cont_tab0.25 acc |   gold acc |
|:---------------------|----:|----------------:|-----------:|--------------------:|---------------:|---------------------------------:|----------------------------:|-----------:|
| Table                |  64 |            28.1 |       10.9 |                29.7 |           12.5 |                             48.4 |                        17.2 |       18.8 |
| Figure               |  59 |            47.5 |       30.5 |                49.2 |           30.5 |                             52.5 |                        33.9 |       35.6 |
| Text                 |  41 |            56.1 |       39   |                58.5 |           41.5 |                             58.5 |                        41.5 |       43.9 |
| Chart                |  27 |            63   |       18.5 |                66.7 |           18.5 |                             77.8 |                        22.2 |       33.3 |
| other                |  25 |            44   |       24   |                44   |           24   |                             64   |                        24   |       36   |
| Chart + Text         |  21 |            52.4 |       19   |                52.4 |           19   |                             52.4 |                        28.6 |       23.8 |
| Table + Text         |  17 |            64.7 |       29.4 |                64.7 |           29.4 |                             76.5 |                        41.2 |       41.2 |
| Figure + Layout      |  15 |            80   |       40   |                80   |           40   |                             73.3 |                        33.3 |       53.3 |
| Figure + Text        |  11 |            81.8 |       54.5 |                81.8 |           54.5 |                             90.9 |                        63.6 |       72.7 |
| Layout               |  10 |            60   |       40   |                60   |           40   |                             60   |                        40   |       60   |
| Layout + Text        |   9 |            66.7 |       22.2 |                66.7 |           22.2 |                             66.7 |                        33.3 |       44.4 |
| Chart + Table + Text |   6 |            33.3 |       16.7 |                50   |           50   |                             66.7 |                        50   |       16.7 |
| Figure + Table       |   5 |           100   |        0   |               100   |            0   |                            100   |                         0   |        0   |

## By answer_format (multi, k = 5; complete-evidence recall and accuracy, %)

| answer_format   |   n |   topk complete |   topk acc |   coverage complete |   coverage acc |   evidence_cont_tab0.25 complete |   evidence_cont_tab0.25 acc |   gold acc |
|:----------------|----:|----------------:|-----------:|--------------------:|---------------:|---------------------------------:|----------------------------:|-----------:|
| Int             | 128 |            52.3 |       22.7 |                53.1 |           22.7 |                             58.6 |                        26.6 |       28.9 |
| Float           |  63 |            31.7 |        9.5 |                36.5 |           14.3 |                             49.2 |                        22.2 |       17.5 |
| List            |  62 |            56.5 |       29   |                59.7 |           30.6 |                             64.5 |                        33.9 |       46.8 |
| Str             |  57 |            64.9 |       47.4 |                63.2 |           47.4 |                             75.4 |                        45.6 |       54.4 |

## By doc_type (multi, k = 5; complete-evidence recall and accuracy, %)

| doc_type                       |   n |   topk complete |   topk acc |   coverage complete |   coverage acc |   evidence_cont_tab0.25 complete |   evidence_cont_tab0.25 acc |   gold acc |
|:-------------------------------|----:|----------------:|-----------:|--------------------:|---------------:|---------------------------------:|----------------------------:|-----------:|
| Research report / Introduction |  85 |            55.3 |       28.2 |                58.8 |           31.8 |                             67.1 |                        36.5 |       30.6 |
| Academic paper                 |  62 |            54.8 |       19.4 |                58.1 |           21   |                             66.1 |                        25.8 |       35.5 |
| Financial report               |  43 |            20.9 |        2.3 |                20.9 |            2.3 |                             34.9 |                         9.3 |       11.6 |
| Tutorial/Workshop              |  40 |            60   |       50   |                60   |           50   |                             65   |                        50   |       62.5 |
| Guidebook                      |  38 |            63.2 |       39.5 |                63.2 |           39.5 |                             71.1 |                        36.8 |       47.4 |
| Brochure                       |  26 |            50   |       15.4 |                50   |           15.4 |                             50   |                        19.2 |       30.8 |
| Administration/Industry file   |  16 |            50   |       25   |                50   |           25   |                             62.5 |                        31.2 |       25   |

## By Analysis 2 category (annotated questions in multi only)

| category    |   n |   topk complete |   topk acc |   coverage complete |   coverage acc |   evidence_cont_tab0.25 complete |   evidence_cont_tab0.25 acc |   gold acc |
|:------------|----:|----------------:|-----------:|--------------------:|---------------:|---------------------------------:|----------------------------:|-----------:|
| composition |   8 |            62.5 |       12.5 |                62.5 |           12.5 |                             62.5 |                        25   |       25   |
| partition   |   7 |            85.7 |       57.1 |                85.7 |           57.1 |                             85.7 |                        57.1 |       28.6 |
| redundant   |   2 |           100   |       50   |               100   |           50   |                            100   |                        50   |       50   |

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
| ('control', 'fallback (no fact)') |                   6 |                            6 |                   6 |                       16.7 |                                33.3 |                       33.3 |                   0   |                           16.7 |                  16.7 |
| ('control', 'with facts')         |                 447 |                          447 |                 447 |                       87.5 |                                88.1 |                       89.9 |                  56.4 |                           59.9 |                  57.5 |
| ('multi', 'fallback (no fact)')   |                   6 |                            6 |                   6 |                        0   |                                 0   |                        0   |                   0   |                            0   |                   0   |
| ('multi', 'with facts')           |                 304 |                          304 |                 304 |                       53.9 |                                53   |                       58.9 |                  27.6 |                           32.1 |                  29.9 |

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
