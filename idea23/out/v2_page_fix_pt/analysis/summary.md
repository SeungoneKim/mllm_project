# Idea 2+3 baseline results

## multi

|                              |   n |   answered |   complete |   recall |   acc |   score |
|:-----------------------------|----:|-----------:|-----------:|---------:|------:|--------:|
| ('topk', 3)                  | 310 |        221 |       39.7 |     60   |  25.3 |    24.7 |
| ('topk', 5)                  | 310 |        310 |       53.5 |     71.9 |  24.2 |    23.8 |
| ('coverage', 3)              | 310 |        222 |       41.3 |     60.9 |  27   |    26.4 |
| ('coverage', 5)              | 310 |        310 |       55.5 |     73   |  24.5 |    24.1 |
| ('evidence', 3)              | 310 |        269 |       46.1 |     66.8 |  27.9 |    27.3 |
| ('evidence', 5)              | 310 |        310 |       60.3 |     75.7 |  26.1 |    25.6 |
| ('evidence_cont', 3)         | 310 |        268 |       47.7 |     67.8 |  28   |    27.4 |
| ('evidence_cont', 5)         | 310 |        310 |       61.6 |     76.3 |  26.5 |    26   |
| ('evidence_cont_tab0.25', 3) | 310 |        272 |       48.7 |     68.6 |  27.2 |    26.6 |
| ('evidence_cont_tab0.25', 5) | 310 |        310 |       62.6 |     77.1 |  26.1 |    25.6 |
| ('gold', 0)                  | 310 |        310 |      100   |    100   |  32.9 |    32.3 |

## same_mod

|                              |   n |   answered |   complete |   recall |   acc |   score |
|:-----------------------------|----:|-----------:|-----------:|---------:|------:|--------:|
| ('topk', 3)                  | 201 |        141 |       35.8 |     55.9 |  27   |    26.1 |
| ('topk', 5)                  | 201 |        201 |       48.8 |     68.6 |  23.4 |    22.7 |
| ('coverage', 3)              | 201 |        143 |       38.3 |     57.3 |  28.7 |    27.8 |
| ('coverage', 5)              | 201 |        201 |       50.7 |     69.5 |  22.9 |    22.2 |
| ('evidence', 3)              | 201 |        177 |       41.8 |     62.9 |  29.4 |    28.6 |
| ('evidence', 5)              | 201 |        201 |       55.2 |     71.5 |  26.4 |    25.6 |
| ('evidence_cont', 3)         | 201 |        176 |       43.3 |     63.8 |  29.5 |    28.8 |
| ('evidence_cont', 5)         | 201 |        201 |       56.7 |     72.2 |  26.9 |    26.1 |
| ('evidence_cont_tab0.25', 3) | 201 |        180 |       44.8 |     64.8 |  28.3 |    27.6 |
| ('evidence_cont_tab0.25', 5) | 201 |        201 |       58.2 |     73.2 |  26.4 |    25.6 |
| ('gold', 0)                  | 201 |        201 |      100   |    100   |  30.8 |    30   |

## cross_multi

|                              |   n |   answered |   complete |   recall |   acc |   score |
|:-----------------------------|----:|-----------:|-----------:|---------:|------:|--------:|
| ('topk', 3)                  | 109 |         80 |       46.8 |     67.5 |  22.5 |    22.4 |
| ('topk', 5)                  | 109 |        109 |       62.4 |     78   |  25.7 |    25.7 |
| ('coverage', 3)              | 109 |         79 |       46.8 |     67.5 |  24.1 |    23.9 |
| ('coverage', 5)              | 109 |        109 |       64.2 |     79.4 |  27.5 |    27.5 |
| ('evidence', 3)              | 109 |         92 |       54.1 |     74.1 |  25   |    24.8 |
| ('evidence', 5)              | 109 |        109 |       69.7 |     83.4 |  25.7 |    25.6 |
| ('evidence_cont', 3)         | 109 |         92 |       56   |     75.2 |  25   |    24.8 |
| ('evidence_cont', 5)         | 109 |        109 |       70.6 |     83.9 |  25.7 |    25.6 |
| ('evidence_cont_tab0.25', 3) | 109 |         92 |       56   |     75.7 |  25   |    24.8 |
| ('evidence_cont_tab0.25', 5) | 109 |        109 |       70.6 |     84.4 |  25.7 |    25.6 |
| ('gold', 0)                  | 109 |        109 |      100   |    100   |  36.7 |    36.6 |

## control

|                              |   n |   answered |   complete |   recall |   acc |   score |
|:-----------------------------|----:|-----------:|-----------:|---------:|------:|--------:|
| ('topk', 3)                  | 453 |        283 |       82.3 |     82.3 |  50.9 |    49.5 |
| ('topk', 5)                  | 453 |        453 |       87.4 |     87.4 |  53.6 |    52.9 |
| ('coverage', 3)              | 453 |        284 |       83.2 |     83.2 |  50.7 |    49.5 |
| ('coverage', 5)              | 453 |        453 |       87.9 |     87.9 |  53.4 |    52.8 |
| ('evidence', 3)              | 453 |        374 |       87.2 |     87.2 |  54.5 |    53.4 |
| ('evidence', 5)              | 453 |        453 |       89.4 |     89.4 |  53   |    52.2 |
| ('evidence_cont', 3)         | 453 |        376 |       87.2 |     87.2 |  54.3 |    53.1 |
| ('evidence_cont', 5)         | 453 |        453 |       89.4 |     89.4 |  52.8 |    51.9 |
| ('evidence_cont_tab0.25', 3) | 453 |        367 |       87   |     87   |  54.5 |    53.4 |
| ('evidence_cont_tab0.25', 5) | 453 |        453 |       89.2 |     89.2 |  52.5 |    51.9 |
| ('gold', 0)                  | 453 |        453 |      100   |    100   |  59.8 |    59   |

## Paired against top-k (k = 5): wins / losses, exact McNemar p

|                                          |   k |   answer_wins |   answer_losses |   answer_p |   complete_wins |   complete_losses |   complete_p |
|:-----------------------------------------|----:|--------------:|----------------:|-----------:|----------------:|------------------:|-------------:|
| ('multi', 'coverage')                    |   5 |             3 |               2 |     1      |               6 |                 0 |       0.0312 |
| ('multi', 'evidence')                    |   5 |            14 |               8 |     0.2863 |              29 |                 8 |       0.0008 |
| ('multi', 'evidence_cont')               |   5 |            15 |               8 |     0.21   |              34 |                 9 |       0.0002 |
| ('multi', 'evidence_cont_tab0.25')       |   5 |            14 |               8 |     0.2863 |              36 |                 8 |       0      |
| ('multi', 'gold')                        |   5 |            36 |               9 |     0.0001 |             144 |                 0 |       0      |
| ('same_mod', 'coverage')                 |   5 |             1 |               2 |     1      |               4 |                 0 |       0.125  |
| ('same_mod', 'evidence')                 |   5 |            10 |               4 |     0.1796 |              19 |                 6 |       0.0146 |
| ('same_mod', 'evidence_cont')            |   5 |            11 |               4 |     0.1185 |              23 |                 7 |       0.0052 |
| ('same_mod', 'evidence_cont_tab0.25')    |   5 |            10 |               4 |     0.1796 |              25 |                 6 |       0.0009 |
| ('same_mod', 'gold')                     |   5 |            23 |               8 |     0.0107 |             103 |                 0 |       0      |
| ('cross_multi', 'coverage')              |   5 |             2 |               0 |     0.5    |               2 |                 0 |       0.5    |
| ('cross_multi', 'evidence')              |   5 |             4 |               4 |     1      |              10 |                 2 |       0.0386 |
| ('cross_multi', 'evidence_cont')         |   5 |             4 |               4 |     1      |              11 |                 2 |       0.0225 |
| ('cross_multi', 'evidence_cont_tab0.25') |   5 |             4 |               4 |     1      |              11 |                 2 |       0.0225 |
| ('cross_multi', 'gold')                  |   5 |            13 |               1 |     0.0018 |              41 |                 0 |       0      |
| ('control', 'coverage')                  |   5 |             0 |               1 |     1      |               2 |                 0 |       0.5    |
| ('control', 'evidence')                  |   5 |            12 |              15 |     0.7011 |              18 |                 9 |       0.1221 |
| ('control', 'evidence_cont')             |   5 |            11 |              15 |     0.5572 |              18 |                 9 |       0.1221 |
| ('control', 'evidence_cont_tab0.25')     |   5 |            13 |              18 |     0.4731 |              18 |                10 |       0.1849 |
| ('control', 'gold')                      |   5 |            49 |              21 |     0.0011 |              57 |                 0 |       0      |

## Paired against evidence (k = 5): wins / losses, exact McNemar p

|                                          |   k |   answer_wins |   answer_losses |   answer_p |   complete_wins |   complete_losses |   complete_p |
|:-----------------------------------------|----:|--------------:|----------------:|-----------:|----------------:|------------------:|-------------:|
| ('multi', 'topk')                        |   5 |             8 |              14 |     0.2863 |               8 |                29 |       0.0008 |
| ('multi', 'coverage')                    |   5 |             7 |              12 |     0.3593 |               8 |                23 |       0.0107 |
| ('multi', 'evidence_cont')               |   5 |             1 |               0 |     1      |               5 |                 1 |       0.2188 |
| ('multi', 'evidence_cont_tab0.25')       |   5 |             2 |               2 |     1      |               8 |                 1 |       0.0391 |
| ('multi', 'gold')                        |   5 |            33 |              12 |     0.0025 |             123 |                 0 |       0      |
| ('same_mod', 'topk')                     |   5 |             4 |              10 |     0.1796 |               6 |                19 |       0.0146 |
| ('same_mod', 'coverage')                 |   5 |             2 |               9 |     0.0654 |               6 |                15 |       0.0784 |
| ('same_mod', 'evidence_cont')            |   5 |             1 |               0 |     1      |               4 |                 1 |       0.375  |
| ('same_mod', 'evidence_cont_tab0.25')    |   5 |             2 |               2 |     1      |               7 |                 1 |       0.0703 |
| ('same_mod', 'gold')                     |   5 |            20 |              11 |     0.1496 |              90 |                 0 |       0      |
| ('cross_multi', 'topk')                  |   5 |             4 |               4 |     1      |               2 |                10 |       0.0386 |
| ('cross_multi', 'coverage')              |   5 |             5 |               3 |     0.7266 |               2 |                 8 |       0.1094 |
| ('cross_multi', 'evidence_cont')         |   5 |             0 |               0 |     1      |               1 |                 0 |       1      |
| ('cross_multi', 'evidence_cont_tab0.25') |   5 |             0 |               0 |     1      |               1 |                 0 |       1      |
| ('cross_multi', 'gold')                  |   5 |            13 |               1 |     0.0018 |              33 |                 0 |       0      |
| ('control', 'topk')                      |   5 |            15 |              12 |     0.7011 |               9 |                18 |       0.1221 |
| ('control', 'coverage')                  |   5 |            15 |              13 |     0.8506 |              10 |                17 |       0.2478 |
| ('control', 'evidence_cont')             |   5 |             0 |               1 |     1      |               0 |                 0 |       1      |
| ('control', 'evidence_cont_tab0.25')     |   5 |             4 |               6 |     0.7539 |               0 |                 1 |       1      |
| ('control', 'gold')                      |   5 |            51 |              20 |     0.0003 |              48 |                 0 |       0      |

## Paired against evidence_cont (k = 5): wins / losses, exact McNemar p

|                                          |   k |   answer_wins |   answer_losses |   answer_p |   complete_wins |   complete_losses |   complete_p |
|:-----------------------------------------|----:|--------------:|----------------:|-----------:|----------------:|------------------:|-------------:|
| ('multi', 'topk')                        |   5 |             8 |              15 |     0.21   |               9 |                34 |       0.0002 |
| ('multi', 'coverage')                    |   5 |             7 |              13 |     0.2632 |               9 |                28 |       0.0026 |
| ('multi', 'evidence')                    |   5 |             0 |               1 |     1      |               1 |                 5 |       0.2188 |
| ('multi', 'evidence_cont_tab0.25')       |   5 |             1 |               2 |     1      |               4 |                 1 |       0.375  |
| ('multi', 'gold')                        |   5 |            32 |              12 |     0.0037 |             119 |                 0 |       0      |
| ('same_mod', 'topk')                     |   5 |             4 |              11 |     0.1185 |               7 |                23 |       0.0052 |
| ('same_mod', 'coverage')                 |   5 |             2 |              10 |     0.0386 |               7 |                19 |       0.029  |
| ('same_mod', 'evidence')                 |   5 |             0 |               1 |     1      |               1 |                 4 |       0.375  |
| ('same_mod', 'evidence_cont_tab0.25')    |   5 |             1 |               2 |     1      |               4 |                 1 |       0.375  |
| ('same_mod', 'gold')                     |   5 |            19 |              11 |     0.2005 |              87 |                 0 |       0      |
| ('cross_multi', 'topk')                  |   5 |             4 |               4 |     1      |               2 |                11 |       0.0225 |
| ('cross_multi', 'coverage')              |   5 |             5 |               3 |     0.7266 |               2 |                 9 |       0.0654 |
| ('cross_multi', 'evidence')              |   5 |             0 |               0 |     1      |               0 |                 1 |       1      |
| ('cross_multi', 'evidence_cont_tab0.25') |   5 |             0 |               0 |     1      |               0 |                 0 |       1      |
| ('cross_multi', 'gold')                  |   5 |            13 |               1 |     0.0018 |              32 |                 0 |       0      |
| ('control', 'topk')                      |   5 |            15 |              11 |     0.5572 |               9 |                18 |       0.1221 |
| ('control', 'coverage')                  |   5 |            15 |              12 |     0.7011 |              10 |                17 |       0.2478 |
| ('control', 'evidence')                  |   5 |             1 |               0 |     1      |               0 |                 0 |       1      |
| ('control', 'evidence_cont_tab0.25')     |   5 |             4 |               5 |     1      |               0 |                 1 |       1      |
| ('control', 'gold')                      |   5 |            52 |              20 |     0.0002 |              48 |                 0 |       0      |

## Paired against v2's evidence (element crops), same questions: wins / losses, exact McNemar p

|                    |   answer_wins |   answer_losses |   answer_p |   complete_wins |   complete_losses |   complete_p |
|:-------------------|--------------:|----------------:|-----------:|----------------:|------------------:|-------------:|
| ('control', 3)     |             6 |               9 |     0.6072 |              12 |                 6 |       0.2379 |
| ('cross_multi', 3) |             2 |               3 |     1      |               9 |                 6 |       0.6072 |
| ('multi', 3)       |            12 |               5 |     0.1435 |              25 |                13 |       0.073  |
| ('same_mod', 3)    |            10 |               2 |     0.0386 |              16 |                 7 |       0.0931 |
| ('control', 5)     |             6 |              12 |     0.2379 |               9 |                 4 |       0.2668 |
| ('cross_multi', 5) |             1 |               3 |     0.625  |               6 |                 1 |       0.125  |
| ('multi', 5)       |             6 |               8 |     0.7905 |              24 |                 4 |       0.0002 |
| ('same_mod', 5)    |             5 |               5 |     1      |              18 |                 3 |       0.0015 |

## Paired against top-k (k = 3): wins / losses, exact McNemar p

|                                          |   k |   answer_wins |   answer_losses |   answer_p |   complete_wins |   complete_losses |   complete_p |
|:-----------------------------------------|----:|--------------:|----------------:|-----------:|----------------:|------------------:|-------------:|
| ('multi', 'coverage')                    |   3 |             3 |               0 |     0.25   |              10 |                 5 |       0.3018 |
| ('multi', 'evidence')                    |   3 |            14 |               7 |     0.1892 |              38 |                18 |       0.0105 |
| ('multi', 'evidence_cont')               |   3 |            14 |               7 |     0.1892 |              42 |                17 |       0.0015 |
| ('multi', 'evidence_cont_tab0.25')       |   3 |            14 |               8 |     0.2863 |              46 |                18 |       0.0006 |
| ('multi', 'gold')                        |   3 |            32 |              11 |     0.0019 |             187 |                 0 |       0      |
| ('same_mod', 'coverage')                 |   3 |             2 |               0 |     0.5    |               7 |                 2 |       0.1797 |
| ('same_mod', 'evidence')                 |   3 |            11 |               3 |     0.0574 |              20 |                 8 |       0.0357 |
| ('same_mod', 'evidence_cont')            |   3 |            11 |               3 |     0.0574 |              23 |                 8 |       0.0107 |
| ('same_mod', 'evidence_cont_tab0.25')    |   3 |            11 |               4 |     0.1185 |              26 |                 8 |       0.0029 |
| ('same_mod', 'gold')                     |   3 |            20 |               8 |     0.0357 |             129 |                 0 |       0      |
| ('cross_multi', 'coverage')              |   3 |             1 |               0 |     1      |               3 |                 3 |       1      |
| ('cross_multi', 'evidence')              |   3 |             3 |               4 |     1      |              18 |                10 |       0.1849 |
| ('cross_multi', 'evidence_cont')         |   3 |             3 |               4 |     1      |              19 |                 9 |       0.0872 |
| ('cross_multi', 'evidence_cont_tab0.25') |   3 |             3 |               4 |     1      |              20 |                10 |       0.0987 |
| ('cross_multi', 'gold')                  |   3 |            12 |               3 |     0.0352 |              58 |                 0 |       0      |
| ('control', 'coverage')                  |   3 |             0 |               0 |     1      |               4 |                 0 |       0.125  |
| ('control', 'evidence')                  |   3 |            12 |               2 |     0.0129 |              33 |                11 |       0.0013 |
| ('control', 'evidence_cont')             |   3 |            12 |               2 |     0.0129 |              33 |                11 |       0.0013 |
| ('control', 'evidence_cont_tab0.25')     |   3 |            13 |               1 |     0.0018 |              33 |                12 |       0.0025 |
| ('control', 'gold')                      |   3 |            33 |              11 |     0.0013 |              80 |                 0 |       0      |

## Failure decomposition, topk, multi, k = 5

| outcome   |   n |   correct |   wrong |   wrong_fixed_by_gold |
|:----------|----:|----------:|--------:|----------------------:|
| complete  | 166 |        58 |     108 |                    11 |
| partial   | 111 |        13 |      98 |                    20 |
| none      |  33 |         4 |      29 |                     5 |

## Failure decomposition, evidence_cont_tab0.25, multi, k = 5

| outcome   |   n |   correct |   wrong |   wrong_fixed_by_gold |
|:----------|----:|----------:|--------:|----------------------:|
| complete  | 194 |        63 |     131 |                    18 |
| partial   |  87 |        13 |      74 |                    10 |
| none      |  29 |         5 |      24 |                     4 |

## By stratum (multi, k = 5; complete-evidence recall and accuracy, %)

| stratum     |   n |   topk complete |   topk acc |   coverage complete |   coverage acc |   evidence_cont_tab0.25 complete |   evidence_cont_tab0.25 acc |   gold acc |
|:------------|----:|----------------:|-----------:|--------------------:|---------------:|---------------------------------:|----------------------------:|-----------:|
| same_mod    | 201 |            48.8 |       23.4 |                50.7 |           22.9 |                             58.2 |                        26.4 |       30.8 |
| cross_multi | 109 |            62.4 |       25.7 |                64.2 |           27.5 |                             70.6 |                        25.7 |       36.7 |

## By needs (multi, k = 5; complete-evidence recall and accuracy, %)

|   needs |   n |   topk complete |   topk acc |   coverage complete |   coverage acc |   evidence_cont_tab0.25 complete |   evidence_cont_tab0.25 acc |   gold acc |
|--------:|----:|----------------:|-----------:|--------------------:|---------------:|---------------------------------:|----------------------------:|-----------:|
|       1 | 173 |            43.9 |       23.1 |                43.9 |           22.5 |                             50.9 |                        26   |       34.7 |
|       2 | 117 |            67.5 |       24.8 |                71.8 |           25.6 |                             78.6 |                        24.8 |       29.9 |
|       3 |  20 |            55   |       30   |                60   |           35   |                             70   |                        35   |       35   |

## By qtype (multi, k = 5; complete-evidence recall and accuracy, %)

| qtype           |   n |   topk complete |   topk acc |   coverage complete |   coverage acc |   evidence_cont_tab0.25 complete |   evidence_cont_tab0.25 acc |   gold acc |
|:----------------|----:|----------------:|-----------:|--------------------:|---------------:|---------------------------------:|----------------------------:|-----------:|
| count           | 125 |            48.8 |       23.2 |                51.2 |           22.4 |                             59.2 |                        24.8 |       28.8 |
| lookup          |  86 |            55.8 |       33.7 |                57   |           34.9 |                             65.1 |                        33.7 |       39.5 |
| list            |  53 |            58.5 |       17   |                60.4 |           18.9 |                             66   |                        24.5 |       41.5 |
| compare/compute |  46 |            56.5 |       17.4 |                58.7 |           17.4 |                             63   |                        17.4 |       21.7 |

## By gap (multi, k = 5; complete-evidence recall and accuracy, %)

| gap      |   n |   topk complete |   topk acc |   coverage complete |   coverage acc |   evidence_cont_tab0.25 complete |   evidence_cont_tab0.25 acc |   gold acc |
|:---------|----:|----------------:|-----------:|--------------------:|---------------:|---------------------------------:|----------------------------:|-----------:|
| adjacent | 143 |            64.3 |       25.9 |                67.1 |           27.3 |                             72.7 |                        30.8 |       35.7 |
| gap >=5  |  88 |            38.6 |       15.9 |                39.8 |           14.8 |                             47.7 |                        17   |       23.9 |
| gap 2-4  |  79 |            50.6 |       30.4 |                51.9 |           30.4 |                             60.8 |                        27.8 |       38   |

## By n_gold (multi, k = 5; complete-evidence recall and accuracy, %)

|   n_gold |   n |   topk complete |   topk acc |   coverage complete |   coverage acc |   evidence_cont_tab0.25 complete |   evidence_cont_tab0.25 acc |   gold acc |
|---------:|----:|----------------:|-----------:|--------------------:|---------------:|---------------------------------:|----------------------------:|-----------:|
|        2 | 235 |            63.8 |       25.1 |                66.4 |           25.5 |                             72.3 |                        26.4 |       31.1 |
|        3 |  40 |            35   |       30   |                35   |           30   |                             52.5 |                        35   |       47.5 |
|        4 |  21 |             9.5 |        9.5 |                 9.5 |            9.5 |                             14.3 |                        14.3 |       28.6 |
|        5 |  14 |             0   |       14.3 |                 0   |           14.3 |                              0   |                        14.3 |       28.6 |

## By combo (multi, k = 5; complete-evidence recall and accuracy, %)

| combo                |   n |   topk complete |   topk acc |   coverage complete |   coverage acc |   evidence_cont_tab0.25 complete |   evidence_cont_tab0.25 acc |   gold acc |
|:---------------------|----:|----------------:|-----------:|--------------------:|---------------:|---------------------------------:|----------------------------:|-----------:|
| Table                |  64 |            35.9 |       10.9 |                37.5 |           10.9 |                             51.6 |                        14.1 |       17.2 |
| Figure               |  59 |            49.2 |       28.8 |                50.8 |           27.1 |                             54.2 |                        28.8 |       33.9 |
| Text                 |  41 |            56.1 |       29.3 |                58.5 |           31.7 |                             61   |                        36.6 |       41.5 |
| Chart                |  27 |            63   |       25.9 |                66.7 |           22.2 |                             77.8 |                        29.6 |       25.9 |
| other                |  25 |            48   |       16   |                48   |           16   |                             64   |                        16   |       28   |
| Chart + Text         |  21 |            52.4 |        9.5 |                52.4 |            9.5 |                             52.4 |                        14.3 |       14.3 |
| Table + Text         |  17 |            70.6 |       23.5 |                70.6 |           23.5 |                             76.5 |                        29.4 |       35.3 |
| Figure + Layout      |  15 |            73.3 |       46.7 |                73.3 |           46.7 |                             73.3 |                        33.3 |       53.3 |
| Figure + Text        |  11 |            90.9 |       72.7 |                90.9 |           72.7 |                             90.9 |                        63.6 |       81.8 |
| Layout               |  10 |            60   |       40   |                60   |           40   |                             60   |                        40   |       70   |
| Layout + Text        |   9 |            55.6 |       22.2 |                66.7 |           33.3 |                             77.8 |                        33.3 |       44.4 |
| Chart + Table + Text |   6 |            33.3 |        0   |                50   |           16.7 |                             66.7 |                         0   |       16.7 |
| Figure + Table       |   5 |           100   |       20   |               100   |           20   |                            100   |                        20   |       40   |

## By answer_format (multi, k = 5; complete-evidence recall and accuracy, %)

| answer_format   |   n |   topk complete |   topk acc |   coverage complete |   coverage acc |   evidence_cont_tab0.25 complete |   evidence_cont_tab0.25 acc |   gold acc |
|:----------------|----:|----------------:|-----------:|--------------------:|---------------:|---------------------------------:|----------------------------:|-----------:|
| Int             | 128 |            53.1 |       25.8 |                53.9 |           24.2 |                             59.4 |                        25   |       29.7 |
| Float           |  63 |            38.1 |        7.9 |                42.9 |            9.5 |                             52.4 |                        11.1 |       12.7 |
| List            |  62 |            54.8 |       16.1 |                58.1 |           19.4 |                             67.7 |                        24.2 |       41.9 |
| Str             |  57 |            70.2 |       47.4 |                70.2 |           47.4 |                             75.4 |                        47.4 |       52.6 |

## By doc_type (multi, k = 5; complete-evidence recall and accuracy, %)

| doc_type                       |   n |   topk complete |   topk acc |   coverage complete |   coverage acc |   evidence_cont_tab0.25 complete |   evidence_cont_tab0.25 acc |   gold acc |
|:-------------------------------|----:|----------------:|-----------:|--------------------:|---------------:|---------------------------------:|----------------------------:|-----------:|
| Research report / Introduction |  85 |            55.3 |       20   |                58.8 |           21.2 |                             67.1 |                        21.2 |       27.1 |
| Academic paper                 |  62 |            56.5 |       25.8 |                59.7 |           24.2 |                             69.4 |                        30.6 |       29   |
| Financial report               |  43 |            32.6 |        2.3 |                32.6 |            2.3 |                             39.5 |                         2.3 |        7   |
| Tutorial/Workshop              |  40 |            60   |       50   |                60   |           50   |                             65   |                        52.5 |       62.5 |
| Guidebook                      |  38 |            65.8 |       39.5 |                65.8 |           39.5 |                             71.1 |                        36.8 |       47.4 |
| Brochure                       |  26 |            50   |        7.7 |                53.8 |           11.5 |                             53.8 |                        15.4 |       34.6 |
| Administration/Industry file   |  16 |            50   |       25   |                50   |           25   |                             62.5 |                        25   |       37.5 |

## By Analysis 2 category (annotated questions in multi only)

| category    |   n |   topk complete |   topk acc |   coverage complete |   coverage acc |   evidence_cont_tab0.25 complete |   evidence_cont_tab0.25 acc |   gold acc |
|:------------|----:|----------------:|-----------:|--------------------:|---------------:|---------------------------------:|----------------------------:|-----------:|
| composition |   8 |            62.5 |       12.5 |                62.5 |           12.5 |                             62.5 |                        12.5 |       25   |
| partition   |   7 |            85.7 |       42.9 |                85.7 |           42.9 |                             85.7 |                        28.6 |       28.6 |
| redundant   |   2 |           100   |       50   |               100   |           50   |                            100   |                        50   |      100   |

## Gold pages by evidence form (multi, k = 5): how often each method misses them

|                             |   pages |   median ColQwen rank |   topk missed % |   coverage missed % |   evidence_cont_tab0.25 missed % |
|:----------------------------|--------:|----------------------:|----------------:|--------------------:|---------------------------------:|
| ('cross_multi', 'Chart')    |      37 |                     2 |            21.6 |                21.6 |                             13.5 |
| ('cross_multi', 'Figure')   |      47 |                     2 |            21.3 |                19.1 |                             21.3 |
| ('cross_multi', 'Layout')   |      20 |                     2 |            20   |                20   |                             15   |
| ('cross_multi', 'Table')    |      59 |                     3 |            23.7 |                22   |                             10.2 |
| ('cross_multi', 'Text')     |      82 |                     3 |            32.9 |                31.7 |                             28   |
| ('cross_multi', 'untagged') |       3 |                     1 |             0   |                 0   |                              0   |
| ('same_mod', 'Chart')       |      66 |                     3 |            34.8 |                31.8 |                             21.2 |
| ('same_mod', 'Figure')      |     161 |                     3 |            36.6 |                36   |                             37.3 |
| ('same_mod', 'Layout')      |      29 |                     3 |            24.1 |                24.1 |                             24.1 |
| ('same_mod', 'Table')       |     136 |                     6 |            40.4 |                40.4 |                             33.1 |
| ('same_mod', 'Text')        |     104 |                     3 |            29.8 |                28.8 |                             26.9 |

## Cross-modal questions retrieved in part by top-k: form of found -> missed page

| found -> missed      |   pairs |
|:---------------------|--------:|
| ('Text', 'Text')     |      15 |
| ('Table', 'Table')   |      12 |
| ('Figure', 'Layout') |       5 |
| ('Chart', 'Text')    |       5 |
| ('Layout', 'Layout') |       4 |
| ('Figure', 'Figure') |       4 |
| ('Table', 'Text')    |       2 |
| ('Text', 'Figure')   |       2 |
| ('Chart', 'Chart')   |       2 |
| ('Chart', 'Table')   |       1 |
| ('Text', 'Table')    |       1 |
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

## Questions with VLM facts and those that fall back to elem_coverage_mod (k = 5, %)

|                                   |   ('n', 'coverage') |   ('n', 'evidence') |   ('complete', 'coverage') |   ('complete', 'evidence') |   ('acc', 'coverage') |   ('acc', 'evidence') |
|:----------------------------------|--------------------:|--------------------:|---------------------------:|---------------------------:|----------------------:|----------------------:|
| ('control', 'fallback (no fact)') |                   6 |                   6 |                       16.7 |                       33.3 |                  16.7 |                   0   |
| ('control', 'with facts')         |                 447 |                 447 |                       88.8 |                       90.2 |                  53.9 |                  53.7 |
| ('multi', 'fallback (no fact)')   |                   6 |                   6 |                        0   |                        0   |                   0   |                   0   |
| ('multi', 'with facts')           |                 304 |                 304 |                       56.6 |                       61.5 |                  25   |                  26.6 |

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
