# Idea 2+3 baseline results

## multi

|                              |   n |   answered |   complete |   recall |   acc |   score |
|:-----------------------------|----:|-----------:|-----------:|---------:|------:|--------:|
| ('topk', 3)                  | 310 |        310 |       40   |     59   |  24.2 |    23.7 |
| ('topk', 5)                  | 310 |        310 |       51.3 |     69.1 |  24.2 |    23.8 |
| ('coverage', 3)              | 310 |        310 |       42.6 |     61   |  25.8 |    25.4 |
| ('coverage', 5)              | 310 |        310 |       52.9 |     69.9 |  24.5 |    24.1 |
| ('elem_coverage_mod', 3)     | 310 |        310 |       38.1 |     59.1 |  22.6 |    22.3 |
| ('elem_coverage_mod', 5)     | 310 |        310 |       51.9 |     69.9 |  25.5 |    25.1 |
| ('evidence', 3)              | 310 |        310 |       45.2 |     66   |  26.8 |    26.3 |
| ('evidence', 5)              | 310 |        310 |       57.7 |     74.5 |  26.5 |    26.1 |
| ('evidence_cont', 3)         | 310 |        310 |       46.8 |     67   |  26.8 |    26.3 |
| ('evidence_cont', 5)         | 310 |        310 |       59   |     75.1 |  26.5 |    26.1 |
| ('evidence_cont_tab0.25', 3) | 310 |        310 |       47.4 |     67.7 |  27.4 |    27   |
| ('evidence_cont_tab0.25', 5) | 310 |        310 |       61   |     76.3 |  26.1 |    25.8 |
| ('gold', 0)                  | 310 |        310 |      100   |    100   |  32.9 |    32.3 |

## same_mod

|                              |   n |   answered |   complete |   recall |   acc |   score |
|:-----------------------------|----:|-----------:|-----------:|---------:|------:|--------:|
| ('topk', 3)                  | 201 |        201 |       36.3 |     54.7 |  22.4 |    21.8 |
| ('topk', 5)                  | 201 |        201 |       45.8 |     64.3 |  22.9 |    22.3 |
| ('coverage', 3)              | 201 |        201 |       38.8 |     56.6 |  23.9 |    23.3 |
| ('coverage', 5)              | 201 |        201 |       47.8 |     65.5 |  22.9 |    22.3 |
| ('elem_coverage_mod', 3)     | 201 |        201 |       35.8 |     54.6 |  21.4 |    20.9 |
| ('elem_coverage_mod', 5)     | 201 |        201 |       47.8 |     65.7 |  24.4 |    23.8 |
| ('evidence', 3)              | 201 |        201 |       41.3 |     62.1 |  26.9 |    26.2 |
| ('evidence', 5)              | 201 |        201 |       53.2 |     70.4 |  25.9 |    25.4 |
| ('evidence_cont', 3)         | 201 |        201 |       42.8 |     63   |  26.9 |    26.2 |
| ('evidence_cont', 5)         | 201 |        201 |       54.7 |     71.1 |  25.9 |    25.4 |
| ('evidence_cont_tab0.25', 3) | 201 |        201 |       43.8 |     63.9 |  27.4 |    26.7 |
| ('evidence_cont_tab0.25', 5) | 201 |        201 |       56.2 |     71.9 |  25.4 |    24.9 |
| ('gold', 0)                  | 201 |        201 |      100   |    100   |  30.8 |    30   |

## cross_multi

|                              |   n |   answered |   complete |   recall |   acc |   score |
|:-----------------------------|----:|-----------:|-----------:|---------:|------:|--------:|
| ('topk', 3)                  | 109 |        109 |       46.8 |     67.2 |  27.5 |    27.4 |
| ('topk', 5)                  | 109 |        109 |       61.5 |     77.9 |  26.6 |    26.6 |
| ('coverage', 3)              | 109 |        109 |       49.5 |     69.2 |  29.4 |    29.2 |
| ('coverage', 5)              | 109 |        109 |       62.4 |     77.9 |  27.5 |    27.5 |
| ('elem_coverage_mod', 3)     | 109 |        109 |       42.2 |     67.5 |  24.8 |    24.7 |
| ('elem_coverage_mod', 5)     | 109 |        109 |       59.6 |     77.6 |  27.5 |    27.5 |
| ('evidence', 3)              | 109 |        109 |       52.3 |     73.2 |  26.6 |    26.6 |
| ('evidence', 5)              | 109 |        109 |       66.1 |     82.1 |  27.5 |    27.5 |
| ('evidence_cont', 3)         | 109 |        109 |       54.1 |     74.3 |  26.6 |    26.6 |
| ('evidence_cont', 5)         | 109 |        109 |       67   |     82.5 |  27.5 |    27.5 |
| ('evidence_cont_tab0.25', 3) | 109 |        109 |       54.1 |     74.8 |  27.5 |    27.5 |
| ('evidence_cont_tab0.25', 5) | 109 |        109 |       69.7 |     84.4 |  27.5 |    27.5 |
| ('gold', 0)                  | 109 |        109 |      100   |    100   |  36.7 |    36.6 |

## control

|                              |   n |   answered |   complete |   recall |   acc |   score |
|:-----------------------------|----:|-----------:|-----------:|---------:|------:|--------:|
| ('topk', 3)                  | 453 |        453 |       82.3 |     82.3 |  52.3 |    51.2 |
| ('topk', 5)                  | 453 |        453 |       86.3 |     86.3 |  53.4 |    52.7 |
| ('coverage', 3)              | 453 |        453 |       83.4 |     83.4 |  52.3 |    51.2 |
| ('coverage', 5)              | 453 |        453 |       86.5 |     86.5 |  53.9 |    53   |
| ('elem_coverage_mod', 3)     | 453 |        453 |       84.5 |     84.5 |  54.3 |    53.2 |
| ('elem_coverage_mod', 5)     | 453 |        453 |       87.4 |     87.4 |  52.8 |    51.9 |
| ('evidence', 3)              | 453 |        453 |       87.6 |     87.6 |  55.8 |    54.7 |
| ('evidence', 5)              | 453 |        453 |       89.2 |     89.2 |  53   |    52.2 |
| ('evidence_cont', 3)         | 453 |        453 |       87.6 |     87.6 |  55.8 |    54.7 |
| ('evidence_cont', 5)         | 453 |        453 |       89.2 |     89.2 |  52.8 |    51.9 |
| ('evidence_cont_tab0.25', 3) | 453 |        453 |       87.2 |     87.2 |  56.3 |    55.2 |
| ('evidence_cont_tab0.25', 5) | 453 |        453 |       89.2 |     89.2 |  52.1 |    51.2 |
| ('gold', 0)                  | 453 |        453 |      100   |    100   |  59.8 |    59   |

## Paired against top-k (k = 5): wins / losses, exact McNemar p

|                                          |   k |   answer_wins |   answer_losses |   answer_p |   complete_wins |   complete_losses |   complete_p |
|:-----------------------------------------|----:|--------------:|----------------:|-----------:|----------------:|------------------:|-------------:|
| ('multi', 'coverage')                    |   5 |             2 |               1 |     1      |               6 |                 1 |       0.125  |
| ('multi', 'elem_coverage_mod')           |   5 |            10 |               6 |     0.4545 |              15 |                13 |       0.8506 |
| ('multi', 'evidence')                    |   5 |            16 |               9 |     0.2295 |              31 |                11 |       0.0029 |
| ('multi', 'evidence_cont')               |   5 |            16 |               9 |     0.2295 |              35 |                11 |       0.0005 |
| ('multi', 'evidence_cont_tab0.25')       |   5 |            15 |               9 |     0.3075 |              42 |                12 |       0.0001 |
| ('multi', 'gold')                        |   5 |            36 |               9 |     0.0001 |             151 |                 0 |       0      |
| ('same_mod', 'coverage')                 |   5 |             1 |               1 |     1      |               4 |                 0 |       0.125  |
| ('same_mod', 'elem_coverage_mod')        |   5 |             9 |               6 |     0.6072 |              10 |                 6 |       0.4545 |
| ('same_mod', 'evidence')                 |   5 |            13 |               7 |     0.2632 |              22 |                 7 |       0.0081 |
| ('same_mod', 'evidence_cont')            |   5 |            13 |               7 |     0.2632 |              25 |                 7 |       0.0021 |
| ('same_mod', 'evidence_cont_tab0.25')    |   5 |            12 |               7 |     0.3593 |              29 |                 8 |       0.0008 |
| ('same_mod', 'gold')                     |   5 |            24 |               8 |     0.007  |             109 |                 0 |       0      |
| ('cross_multi', 'coverage')              |   5 |             1 |               0 |     1      |               2 |                 1 |       1      |
| ('cross_multi', 'elem_coverage_mod')     |   5 |             1 |               0 |     1      |               5 |                 7 |       0.7744 |
| ('cross_multi', 'evidence')              |   5 |             3 |               2 |     1      |               9 |                 4 |       0.2668 |
| ('cross_multi', 'evidence_cont')         |   5 |             3 |               2 |     1      |              10 |                 4 |       0.1796 |
| ('cross_multi', 'evidence_cont_tab0.25') |   5 |             3 |               2 |     1      |              13 |                 4 |       0.049  |
| ('cross_multi', 'gold')                  |   5 |            12 |               1 |     0.0034 |              42 |                 0 |       0      |
| ('control', 'coverage')                  |   5 |             2 |               0 |     0.5    |               2 |                 1 |       1      |
| ('control', 'elem_coverage_mod')         |   5 |            14 |              17 |     0.7201 |              13 |                 8 |       0.3833 |
| ('control', 'evidence')                  |   5 |            13 |              15 |     0.8506 |              20 |                 7 |       0.0192 |
| ('control', 'evidence_cont')             |   5 |            12 |              15 |     0.7011 |              20 |                 7 |       0.0192 |
| ('control', 'evidence_cont_tab0.25')     |   5 |            13 |              19 |     0.3771 |              20 |                 7 |       0.0192 |
| ('control', 'gold')                      |   5 |            50 |              21 |     0.0008 |              62 |                 0 |       0      |

## Paired against elem_coverage_mod (k = 5): wins / losses, exact McNemar p

|                                          |   k |   answer_wins |   answer_losses |   answer_p |   complete_wins |   complete_losses |   complete_p |
|:-----------------------------------------|----:|--------------:|----------------:|-----------:|----------------:|------------------:|-------------:|
| ('multi', 'topk')                        |   5 |             6 |              10 |     0.4545 |              13 |                15 |       0.8506 |
| ('multi', 'coverage')                    |   5 |             6 |               9 |     0.6072 |              13 |                10 |       0.6776 |
| ('multi', 'evidence')                    |   5 |             8 |               5 |     0.5811 |              21 |                 3 |       0.0003 |
| ('multi', 'evidence_cont')               |   5 |             8 |               5 |     0.5811 |              25 |                 3 |       0      |
| ('multi', 'evidence_cont_tab0.25')       |   5 |             9 |               7 |     0.8036 |              32 |                 4 |       0      |
| ('multi', 'gold')                        |   5 |            35 |              12 |     0.0011 |             149 |                 0 |       0      |
| ('same_mod', 'topk')                     |   5 |             6 |               9 |     0.6072 |               6 |                10 |       0.4545 |
| ('same_mod', 'coverage')                 |   5 |             5 |               8 |     0.5811 |               6 |                 6 |       1      |
| ('same_mod', 'evidence')                 |   5 |             6 |               3 |     0.5078 |              13 |                 2 |       0.0074 |
| ('same_mod', 'evidence_cont')            |   5 |             6 |               3 |     0.5078 |              16 |                 2 |       0.0013 |
| ('same_mod', 'evidence_cont_tab0.25')    |   5 |             7 |               5 |     0.7744 |              20 |                 3 |       0.0005 |
| ('same_mod', 'gold')                     |   5 |            24 |              11 |     0.041  |             105 |                 0 |       0      |
| ('cross_multi', 'topk')                  |   5 |             0 |               1 |     1      |               7 |                 5 |       0.7744 |
| ('cross_multi', 'coverage')              |   5 |             1 |               1 |     1      |               7 |                 4 |       0.5488 |
| ('cross_multi', 'evidence')              |   5 |             2 |               2 |     1      |               8 |                 1 |       0.0391 |
| ('cross_multi', 'evidence_cont')         |   5 |             2 |               2 |     1      |               9 |                 1 |       0.0215 |
| ('cross_multi', 'evidence_cont_tab0.25') |   5 |             2 |               2 |     1      |              12 |                 1 |       0.0034 |
| ('cross_multi', 'gold')                  |   5 |            11 |               1 |     0.0063 |              44 |                 0 |       0      |
| ('control', 'topk')                      |   5 |            17 |              14 |     0.7201 |               8 |                13 |       0.3833 |
| ('control', 'coverage')                  |   5 |            17 |              12 |     0.4583 |               9 |                13 |       0.5235 |
| ('control', 'evidence')                  |   5 |             5 |               4 |     1      |               8 |                 0 |       0.0078 |
| ('control', 'evidence_cont')             |   5 |             5 |               5 |     1      |               8 |                 0 |       0.0078 |
| ('control', 'evidence_cont_tab0.25')     |   5 |             5 |               8 |     0.5811 |               8 |                 0 |       0.0078 |
| ('control', 'gold')                      |   5 |            51 |              19 |     0.0002 |              57 |                 0 |       0      |

## Paired against evidence (k = 5): wins / losses, exact McNemar p

|                                          |   k |   answer_wins |   answer_losses |   answer_p |   complete_wins |   complete_losses |   complete_p |
|:-----------------------------------------|----:|--------------:|----------------:|-----------:|----------------:|------------------:|-------------:|
| ('multi', 'topk')                        |   5 |             9 |              16 |     0.2295 |              11 |                31 |       0.0029 |
| ('multi', 'coverage')                    |   5 |             9 |              15 |     0.3075 |              11 |                26 |       0.0201 |
| ('multi', 'elem_coverage_mod')           |   5 |             5 |               8 |     0.5811 |               3 |                21 |       0.0003 |
| ('multi', 'evidence_cont')               |   5 |             0 |               0 |     1      |               4 |                 0 |       0.125  |
| ('multi', 'evidence_cont_tab0.25')       |   5 |             1 |               2 |     1      |              11 |                 1 |       0.0063 |
| ('multi', 'gold')                        |   5 |            33 |              13 |     0.0045 |             131 |                 0 |       0      |
| ('same_mod', 'topk')                     |   5 |             7 |              13 |     0.2632 |               7 |                22 |       0.0081 |
| ('same_mod', 'coverage')                 |   5 |             6 |              12 |     0.2379 |               7 |                18 |       0.0433 |
| ('same_mod', 'elem_coverage_mod')        |   5 |             3 |               6 |     0.5078 |               2 |                13 |       0.0074 |
| ('same_mod', 'evidence_cont')            |   5 |             0 |               0 |     1      |               3 |                 0 |       0.25   |
| ('same_mod', 'evidence_cont_tab0.25')    |   5 |             1 |               2 |     1      |               7 |                 1 |       0.0703 |
| ('same_mod', 'gold')                     |   5 |            21 |              11 |     0.1102 |              94 |                 0 |       0      |
| ('cross_multi', 'topk')                  |   5 |             2 |               3 |     1      |               4 |                 9 |       0.2668 |
| ('cross_multi', 'coverage')              |   5 |             3 |               3 |     1      |               4 |                 8 |       0.3877 |
| ('cross_multi', 'elem_coverage_mod')     |   5 |             2 |               2 |     1      |               1 |                 8 |       0.0391 |
| ('cross_multi', 'evidence_cont')         |   5 |             0 |               0 |     1      |               1 |                 0 |       1      |
| ('cross_multi', 'evidence_cont_tab0.25') |   5 |             0 |               0 |     1      |               4 |                 0 |       0.125  |
| ('cross_multi', 'gold')                  |   5 |            12 |               2 |     0.0129 |              37 |                 0 |       0      |
| ('control', 'topk')                      |   5 |            15 |              13 |     0.8506 |               7 |                20 |       0.0192 |
| ('control', 'coverage')                  |   5 |            15 |              11 |     0.5572 |               8 |                20 |       0.0357 |
| ('control', 'elem_coverage_mod')         |   5 |             4 |               5 |     1      |               0 |                 8 |       0.0078 |
| ('control', 'evidence_cont')             |   5 |             0 |               1 |     1      |               0 |                 0 |       1      |
| ('control', 'evidence_cont_tab0.25')     |   5 |             1 |               5 |     0.2188 |               0 |                 0 |       1      |
| ('control', 'gold')                      |   5 |            50 |              19 |     0.0002 |              49 |                 0 |       0      |

## Paired against evidence_cont (k = 5): wins / losses, exact McNemar p

|                                          |   k |   answer_wins |   answer_losses |   answer_p |   complete_wins |   complete_losses |   complete_p |
|:-----------------------------------------|----:|--------------:|----------------:|-----------:|----------------:|------------------:|-------------:|
| ('multi', 'topk')                        |   5 |             9 |              16 |     0.2295 |              11 |                35 |       0.0005 |
| ('multi', 'coverage')                    |   5 |             9 |              15 |     0.3075 |              11 |                30 |       0.0043 |
| ('multi', 'elem_coverage_mod')           |   5 |             5 |               8 |     0.5811 |               3 |                25 |       0      |
| ('multi', 'evidence')                    |   5 |             0 |               0 |     1      |               0 |                 4 |       0.125  |
| ('multi', 'evidence_cont_tab0.25')       |   5 |             1 |               2 |     1      |               7 |                 1 |       0.0703 |
| ('multi', 'gold')                        |   5 |            33 |              13 |     0.0045 |             127 |                 0 |       0      |
| ('same_mod', 'topk')                     |   5 |             7 |              13 |     0.2632 |               7 |                25 |       0.0021 |
| ('same_mod', 'coverage')                 |   5 |             6 |              12 |     0.2379 |               7 |                21 |       0.0125 |
| ('same_mod', 'elem_coverage_mod')        |   5 |             3 |               6 |     0.5078 |               2 |                16 |       0.0013 |
| ('same_mod', 'evidence')                 |   5 |             0 |               0 |     1      |               0 |                 3 |       0.25   |
| ('same_mod', 'evidence_cont_tab0.25')    |   5 |             1 |               2 |     1      |               4 |                 1 |       0.375  |
| ('same_mod', 'gold')                     |   5 |            21 |              11 |     0.1102 |              91 |                 0 |       0      |
| ('cross_multi', 'topk')                  |   5 |             2 |               3 |     1      |               4 |                10 |       0.1796 |
| ('cross_multi', 'coverage')              |   5 |             3 |               3 |     1      |               4 |                 9 |       0.2668 |
| ('cross_multi', 'elem_coverage_mod')     |   5 |             2 |               2 |     1      |               1 |                 9 |       0.0215 |
| ('cross_multi', 'evidence')              |   5 |             0 |               0 |     1      |               0 |                 1 |       1      |
| ('cross_multi', 'evidence_cont_tab0.25') |   5 |             0 |               0 |     1      |               3 |                 0 |       0.25   |
| ('cross_multi', 'gold')                  |   5 |            12 |               2 |     0.0129 |              36 |                 0 |       0      |
| ('control', 'topk')                      |   5 |            15 |              12 |     0.7011 |               7 |                20 |       0.0192 |
| ('control', 'coverage')                  |   5 |            15 |              10 |     0.4244 |               8 |                20 |       0.0357 |
| ('control', 'elem_coverage_mod')         |   5 |             5 |               5 |     1      |               0 |                 8 |       0.0078 |
| ('control', 'evidence')                  |   5 |             1 |               0 |     1      |               0 |                 0 |       1      |
| ('control', 'evidence_cont_tab0.25')     |   5 |             1 |               4 |     0.375  |               0 |                 0 |       1      |
| ('control', 'gold')                      |   5 |            51 |              19 |     0.0002 |              49 |                 0 |       0      |

## Paired against v2's evidence (element crops), same questions: wins / losses, exact McNemar p

|                    |   answer_wins |   answer_losses |   answer_p |   complete_wins |   complete_losses |   complete_p |
|:-------------------|--------------:|----------------:|-----------:|----------------:|------------------:|-------------:|
| ('control', 3)     |             6 |               7 |     1      |              12 |                 4 |       0.0768 |
| ('cross_multi', 3) |             2 |               3 |     1      |               8 |                 7 |       1      |
| ('multi', 3)       |            11 |               6 |     0.3323 |              23 |                14 |       0.1877 |
| ('same_mod', 3)    |             9 |               3 |     0.146  |              15 |                 7 |       0.1338 |
| ('control', 5)     |             3 |               9 |     0.146  |               8 |                 4 |       0.3877 |
| ('cross_multi', 5) |             1 |               1 |     1      |               2 |                 1 |       1      |
| ('multi', 5)       |             5 |               6 |     1      |              17 |                 5 |       0.0169 |
| ('same_mod', 5)    |             4 |               5 |     1      |              15 |                 4 |       0.0192 |

## Paired against top-k (k = 3): wins / losses, exact McNemar p

|                                          |   k |   answer_wins |   answer_losses |   answer_p |   complete_wins |   complete_losses |   complete_p |
|:-----------------------------------------|----:|--------------:|----------------:|-----------:|----------------:|------------------:|-------------:|
| ('multi', 'coverage')                    |   3 |             5 |               0 |     0.0625 |               9 |                 1 |       0.0215 |
| ('multi', 'elem_coverage_mod')           |   3 |             5 |              10 |     0.3018 |              12 |                18 |       0.3616 |
| ('multi', 'evidence')                    |   3 |            16 |               8 |     0.1516 |              33 |                17 |       0.0328 |
| ('multi', 'evidence_cont')               |   3 |            16 |               8 |     0.1516 |              37 |                16 |       0.0055 |
| ('multi', 'evidence_cont_tab0.25')       |   3 |            19 |               9 |     0.0872 |              40 |                17 |       0.0032 |
| ('multi', 'gold')                        |   3 |            39 |              12 |     0.0002 |             186 |                 0 |       0      |
| ('same_mod', 'coverage')                 |   3 |             3 |               0 |     0.25   |               5 |                 0 |       0.0625 |
| ('same_mod', 'elem_coverage_mod')        |   3 |             4 |               6 |     0.7539 |               8 |                 9 |       1      |
| ('same_mod', 'evidence')                 |   3 |            12 |               3 |     0.0352 |              20 |                10 |       0.0987 |
| ('same_mod', 'evidence_cont')            |   3 |            12 |               3 |     0.0352 |              23 |                10 |       0.0351 |
| ('same_mod', 'evidence_cont_tab0.25')    |   3 |            14 |               4 |     0.0309 |              25 |                10 |       0.0167 |
| ('same_mod', 'gold')                     |   3 |            25 |               8 |     0.0046 |             128 |                 0 |       0      |
| ('cross_multi', 'coverage')              |   3 |             2 |               0 |     0.5    |               4 |                 1 |       0.375  |
| ('cross_multi', 'elem_coverage_mod')     |   3 |             1 |               4 |     0.375  |               4 |                 9 |       0.2668 |
| ('cross_multi', 'evidence')              |   3 |             4 |               5 |     1      |              13 |                 7 |       0.2632 |
| ('cross_multi', 'evidence_cont')         |   3 |             4 |               5 |     1      |              14 |                 6 |       0.1153 |
| ('cross_multi', 'evidence_cont_tab0.25') |   3 |             5 |               5 |     1      |              15 |                 7 |       0.1338 |
| ('cross_multi', 'gold')                  |   3 |            14 |               4 |     0.0309 |              58 |                 0 |       0      |
| ('control', 'coverage')                  |   3 |             2 |               2 |     1      |               5 |                 0 |       0.0625 |
| ('control', 'elem_coverage_mod')         |   3 |            15 |               6 |     0.0784 |              18 |                 8 |       0.0755 |
| ('control', 'evidence')                  |   3 |            25 |               9 |     0.009  |              31 |                 7 |       0.0001 |
| ('control', 'evidence_cont')             |   3 |            25 |               9 |     0.009  |              31 |                 7 |       0.0001 |
| ('control', 'evidence_cont_tab0.25')     |   3 |            26 |               8 |     0.0029 |              31 |                 9 |       0.0007 |
| ('control', 'gold')                      |   3 |            54 |              20 |     0.0001 |              80 |                 0 |       0      |

## Failure decomposition, topk, multi, k = 5

| outcome   |   n |   correct |   wrong |   wrong_fixed_by_gold |
|:----------|----:|----------:|--------:|----------------------:|
| complete  | 159 |        56 |     103 |                    11 |
| partial   | 108 |        15 |      93 |                    18 |
| none      |  43 |         4 |      39 |                     7 |

## Failure decomposition, evidence_cont_tab0.25, multi, k = 5

| outcome   |   n |   correct |   wrong |   wrong_fixed_by_gold |
|:----------|----:|----------:|--------:|----------------------:|
| complete  | 189 |        62 |     127 |                    18 |
| partial   |  92 |        15 |      77 |                    11 |
| none      |  29 |         4 |      25 |                     4 |

## By stratum (multi, k = 5; complete-evidence recall and accuracy, %)

| stratum     |   n |   topk complete |   topk acc |   coverage complete |   coverage acc |   evidence_cont_tab0.25 complete |   evidence_cont_tab0.25 acc |   gold acc |
|:------------|----:|----------------:|-----------:|--------------------:|---------------:|---------------------------------:|----------------------------:|-----------:|
| same_mod    | 201 |            45.8 |       22.9 |                47.8 |           22.9 |                             56.2 |                        25.4 |       30.8 |
| cross_multi | 109 |            61.5 |       26.6 |                62.4 |           27.5 |                             69.7 |                        27.5 |       36.7 |

## By needs (multi, k = 5; complete-evidence recall and accuracy, %)

|   needs |   n |   topk complete |   topk acc |   coverage complete |   coverage acc |   evidence_cont_tab0.25 complete |   evidence_cont_tab0.25 acc |   gold acc |
|--------:|----:|----------------:|-----------:|--------------------:|---------------:|---------------------------------:|----------------------------:|-----------:|
|       1 | 173 |            39.9 |       22.5 |                39.9 |           22.5 |                             49.1 |                        27.2 |       34.7 |
|       2 | 117 |            66.7 |       23.9 |                70.9 |           24.8 |                             77.8 |                        23.1 |       29.9 |
|       3 |  20 |            60   |       40   |                60   |           40   |                             65   |                        35   |       35   |

## By qtype (multi, k = 5; complete-evidence recall and accuracy, %)

| qtype           |   n |   topk complete |   topk acc |   coverage complete |   coverage acc |   evidence_cont_tab0.25 complete |   evidence_cont_tab0.25 acc |   gold acc |
|:----------------|----:|----------------:|-----------:|--------------------:|---------------:|---------------------------------:|----------------------------:|-----------:|
| count           | 125 |            48.8 |       24   |                50.4 |           23.2 |                             57.6 |                        24   |       28.8 |
| lookup          |  86 |            52.3 |       32.6 |                52.3 |           33.7 |                             64   |                        34.9 |       39.5 |
| list            |  53 |            56.6 |       17   |                60.4 |           18.9 |                             64.2 |                        24.5 |       41.5 |
| compare/compute |  46 |            50   |       17.4 |                52.2 |           17.4 |                             60.9 |                        17.4 |       21.7 |

## By gap (multi, k = 5; complete-evidence recall and accuracy, %)

| gap      |   n |   topk complete |   topk acc |   coverage complete |   coverage acc |   evidence_cont_tab0.25 complete |   evidence_cont_tab0.25 acc |   gold acc |
|:---------|----:|----------------:|-----------:|--------------------:|---------------:|---------------------------------:|----------------------------:|-----------:|
| adjacent | 143 |            62.2 |       26.6 |                64.3 |           27.3 |                             71.3 |                        30.1 |       35.7 |
| gap >=5  |  88 |            37.5 |       17   |                38.6 |           15.9 |                             47.7 |                        19.3 |       23.9 |
| gap 2-4  |  79 |            46.8 |       27.8 |                48.1 |           29.1 |                             57   |                        26.6 |       38   |

## By n_gold (multi, k = 5; complete-evidence recall and accuracy, %)

|   n_gold |   n |   topk complete |   topk acc |   coverage complete |   coverage acc |   evidence_cont_tab0.25 complete |   evidence_cont_tab0.25 acc |   gold acc |
|---------:|----:|----------------:|-----------:|--------------------:|---------------:|---------------------------------:|----------------------------:|-----------:|
|        2 | 235 |            60   |       25.1 |                62.1 |           25.5 |                             70.6 |                        26.8 |       31.1 |
|        3 |  40 |            35   |       32.5 |                35   |           32.5 |                             50   |                        32.5 |       47.5 |
|        4 |  21 |            14.3 |        4.8 |                14.3 |            4.8 |                             14.3 |                        14.3 |       28.6 |
|        5 |  14 |             7.1 |       14.3 |                 7.1 |           14.3 |                              0   |                        14.3 |       28.6 |

## By combo (multi, k = 5; complete-evidence recall and accuracy, %)

| combo                |   n |   topk complete |   topk acc |   coverage complete |   coverage acc |   evidence_cont_tab0.25 complete |   evidence_cont_tab0.25 acc |   gold acc |
|:---------------------|----:|----------------:|-----------:|--------------------:|---------------:|---------------------------------:|----------------------------:|-----------:|
| Table                |  64 |            28.1 |        9.4 |                29.7 |            9.4 |                             48.4 |                        12.5 |       17.2 |
| Figure               |  59 |            47.5 |       28.8 |                49.2 |           27.1 |                             52.5 |                        28.8 |       33.9 |
| Text                 |  41 |            56.1 |       29.3 |                58.5 |           31.7 |                             58.5 |                        34.1 |       41.5 |
| Chart                |  27 |            63   |       25.9 |                66.7 |           25.9 |                             77.8 |                        29.6 |       25.9 |
| other                |  25 |            44   |       16   |                44   |           16   |                             64   |                        16   |       28   |
| Chart + Text         |  21 |            52.4 |       14.3 |                52.4 |           14.3 |                             52.4 |                        14.3 |       14.3 |
| Table + Text         |  17 |            64.7 |       23.5 |                64.7 |           23.5 |                             76.5 |                        29.4 |       35.3 |
| Figure + Layout      |  15 |            80   |       40   |                80   |           40   |                             73.3 |                        33.3 |       53.3 |
| Figure + Text        |  11 |            81.8 |       72.7 |                81.8 |           72.7 |                             90.9 |                        63.6 |       81.8 |
| Layout               |  10 |            60   |       40   |                60   |           40   |                             60   |                        40   |       70   |
| Layout + Text        |   9 |            66.7 |       22.2 |                66.7 |           22.2 |                             66.7 |                        33.3 |       44.4 |
| Chart + Table + Text |   6 |            33.3 |       16.7 |                50   |           33.3 |                             66.7 |                        16.7 |       16.7 |
| Figure + Table       |   5 |           100   |       20   |               100   |           20   |                            100   |                        40   |       40   |

## By answer_format (multi, k = 5; complete-evidence recall and accuracy, %)

| answer_format   |   n |   topk complete |   topk acc |   coverage complete |   coverage acc |   evidence_cont_tab0.25 complete |   evidence_cont_tab0.25 acc |   gold acc |
|:----------------|----:|----------------:|-----------:|--------------------:|---------------:|---------------------------------:|----------------------------:|-----------:|
| Int             | 128 |            52.3 |       26.6 |                53.1 |           25.8 |                             58.6 |                        24.2 |       29.7 |
| Float           |  63 |            31.7 |        6.3 |                36.5 |            7.9 |                             49.2 |                        12.7 |       12.7 |
| List            |  62 |            56.5 |       17.7 |                59.7 |           19.4 |                             64.5 |                        24.2 |       41.9 |
| Str             |  57 |            64.9 |       45.6 |                63.2 |           45.6 |                             75.4 |                        47.4 |       52.6 |

## By doc_type (multi, k = 5; complete-evidence recall and accuracy, %)

| doc_type                       |   n |   topk complete |   topk acc |   coverage complete |   coverage acc |   evidence_cont_tab0.25 complete |   evidence_cont_tab0.25 acc |   gold acc |
|:-------------------------------|----:|----------------:|-----------:|--------------------:|---------------:|---------------------------------:|----------------------------:|-----------:|
| Research report / Introduction |  85 |            55.3 |       17.6 |                58.8 |           20   |                             67.1 |                        21.2 |       27.1 |
| Academic paper                 |  62 |            54.8 |       27.4 |                58.1 |           25.8 |                             66.1 |                        27.4 |       29   |
| Financial report               |  43 |            20.9 |        0   |                20.9 |            0   |                             34.9 |                         2.3 |        7   |
| Tutorial/Workshop              |  40 |            60   |       52.5 |                60   |           52.5 |                             65   |                        57.5 |       62.5 |
| Guidebook                      |  38 |            63.2 |       39.5 |                63.2 |           39.5 |                             71.1 |                        36.8 |       47.4 |
| Brochure                       |  26 |            50   |       11.5 |                50   |           11.5 |                             50   |                        15.4 |       34.6 |
| Administration/Industry file   |  16 |            50   |       25   |                50   |           25   |                             62.5 |                        25   |       37.5 |

## By Analysis 2 category (annotated questions in multi only)

| category    |   n |   topk complete |   topk acc |   coverage complete |   coverage acc |   evidence_cont_tab0.25 complete |   evidence_cont_tab0.25 acc |   gold acc |
|:------------|----:|----------------:|-----------:|--------------------:|---------------:|---------------------------------:|----------------------------:|-----------:|
| composition |   8 |            62.5 |       12.5 |                62.5 |           12.5 |                             62.5 |                        12.5 |       25   |
| partition   |   7 |            85.7 |       28.6 |                85.7 |           28.6 |                             85.7 |                        28.6 |       28.6 |
| redundant   |   2 |           100   |       50   |               100   |           50   |                            100   |                        50   |      100   |

## Ablation: reader asked to reason before answering (multi, k = 5)

| method                |   n |   short answer acc |   reasoning acc |   reasoning wins |   reasoning losses |
|:----------------------|----:|-------------------:|----------------:|-----------------:|-------------------:|
| topk                  | 310 |               24.2 |            25.5 |               28 |                 24 |
| coverage              | 310 |               24.5 |            26.8 |               31 |                 24 |
| evidence              | 310 |               26.5 |            28.1 |               30 |                 25 |
| evidence_cont_tab0.25 | 310 |               26.1 |            27.7 |               31 |                 26 |
| gold                  | 310 |               32.9 |            38.7 |               39 |                 21 |

Top-k, by retrieval outcome (accuracy %):

| outcome   |   n |   short |   reasoning |
|:----------|----:|--------:|------------:|
| complete  | 159 |    35.2 |        36.5 |
| partial   | 108 |    13.9 |        18.5 |
| none      |  43 |     9.3 |         2.3 |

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
| ('control', 'fallback (no fact)') |                   6 |                            6 |                   6 |                       16.7 |                                33.3 |                       33.3 |                  16.7 |                            0   |                   0   |
| ('control', 'with facts')         |                 447 |                          447 |                 447 |                       87.5 |                                88.1 |                       89.9 |                  54.4 |                           53.5 |                  53.7 |
| ('multi', 'fallback (no fact)')   |                   6 |                            6 |                   6 |                        0   |                                 0   |                        0   |                   0   |                            0   |                   0   |
| ('multi', 'with facts')           |                 304 |                          304 |                 304 |                       53.9 |                                53   |                       58.9 |                  25   |                           26   |                  27   |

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
