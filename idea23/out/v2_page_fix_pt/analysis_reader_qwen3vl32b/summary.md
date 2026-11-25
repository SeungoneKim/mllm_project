# Idea 2+3 baseline results

## multi

|                              |   n |   answered |   complete |   recall |   acc |   score |
|:-----------------------------|----:|-----------:|-----------:|---------:|------:|--------:|
| ('topk', 3)                  | 310 |          7 |       39.7 |     60   |  57.1 |    57.1 |
| ('topk', 5)                  | 310 |        310 |       53.5 |     71.9 |  31.9 |    31.6 |
| ('coverage', 3)              | 310 |          7 |       41.3 |     60.9 |  57.1 |    57.1 |
| ('coverage', 5)              | 310 |        310 |       55.5 |     73   |  33.2 |    32.9 |
| ('evidence', 3)              | 310 |         10 |       46.1 |     66.8 |  50   |    46.5 |
| ('evidence', 5)              | 310 |        310 |       60.3 |     75.7 |  37.1 |    36.7 |
| ('evidence_cont', 3)         | 310 |         10 |       47.7 |     67.8 |  50   |    46.5 |
| ('evidence_cont', 5)         | 310 |        310 |       61.6 |     76.3 |  37.4 |    37   |
| ('evidence_cont_tab0.25', 3) | 310 |         10 |       48.7 |     68.6 |  50   |    46.5 |
| ('evidence_cont_tab0.25', 5) | 310 |        310 |       62.6 |     77.1 |  37.7 |    37.4 |
| ('gold', 0)                  | 310 |        310 |      100   |    100   |  41.6 |    41   |

## same_mod

|                              |   n |   answered |   complete |   recall |   acc |   score |
|:-----------------------------|----:|-----------:|-----------:|---------:|------:|--------:|
| ('topk', 3)                  | 201 |          5 |       35.8 |     55.9 |  60   |    60   |
| ('topk', 5)                  | 201 |        201 |       48.8 |     68.6 |  31.3 |    30.9 |
| ('coverage', 3)              | 201 |          5 |       38.3 |     57.3 |  60   |    60   |
| ('coverage', 5)              | 201 |        201 |       50.7 |     69.5 |  32.3 |    31.9 |
| ('evidence', 3)              | 201 |          7 |       41.8 |     62.9 |  28.6 |    23.6 |
| ('evidence', 5)              | 201 |        201 |       55.2 |     71.5 |  36.8 |    36.2 |
| ('evidence_cont', 3)         | 201 |          7 |       43.3 |     63.8 |  28.6 |    23.6 |
| ('evidence_cont', 5)         | 201 |        201 |       56.7 |     72.2 |  36.8 |    36.2 |
| ('evidence_cont_tab0.25', 3) | 201 |          7 |       44.8 |     64.8 |  28.6 |    23.6 |
| ('evidence_cont_tab0.25', 5) | 201 |        201 |       58.2 |     73.2 |  37.3 |    36.7 |
| ('gold', 0)                  | 201 |        201 |      100   |    100   |  39.3 |    38.5 |

## cross_multi

|                              |   n |   answered |   complete |   recall |   acc |   score |
|:-----------------------------|----:|-----------:|-----------:|---------:|------:|--------:|
| ('topk', 3)                  | 109 |          2 |       46.8 |     67.5 |  50   |    50   |
| ('topk', 5)                  | 109 |        109 |       62.4 |     78   |  33   |    33   |
| ('coverage', 3)              | 109 |          2 |       46.8 |     67.5 |  50   |    50   |
| ('coverage', 5)              | 109 |        109 |       64.2 |     79.4 |  34.9 |    34.8 |
| ('evidence', 3)              | 109 |          3 |       54.1 |     74.1 | 100   |   100   |
| ('evidence', 5)              | 109 |        109 |       69.7 |     83.4 |  37.6 |    37.6 |
| ('evidence_cont', 3)         | 109 |          3 |       56   |     75.2 | 100   |   100   |
| ('evidence_cont', 5)         | 109 |        109 |       70.6 |     83.9 |  38.5 |    38.5 |
| ('evidence_cont_tab0.25', 3) | 109 |          3 |       56   |     75.7 | 100   |   100   |
| ('evidence_cont_tab0.25', 5) | 109 |        109 |       70.6 |     84.4 |  38.5 |    38.5 |
| ('gold', 0)                  | 109 |        109 |      100   |    100   |  45.9 |    45.8 |

## control

|                              |   n |   answered |   complete |   recall |   acc |   score |
|:-----------------------------|----:|-----------:|-----------:|---------:|------:|--------:|
| ('topk', 3)                  | 453 |          0 |       82.3 |     82.3 | nan   |   nan   |
| ('topk', 5)                  | 453 |        453 |       87.4 |     87.4 |  60   |    59.3 |
| ('coverage', 3)              | 453 |          0 |       83.2 |     83.2 | nan   |   nan   |
| ('coverage', 5)              | 453 |        453 |       87.9 |     87.9 |  60   |    59.3 |
| ('evidence', 3)              | 453 |          0 |       87.2 |     87.2 | nan   |   nan   |
| ('evidence', 5)              | 453 |        453 |       89.4 |     89.4 |  60.5 |    59.8 |
| ('evidence_cont', 3)         | 453 |          0 |       87.2 |     87.2 | nan   |   nan   |
| ('evidence_cont', 5)         | 453 |        453 |       89.4 |     89.4 |  60.7 |    60   |
| ('evidence_cont_tab0.25', 3) | 453 |          0 |       87   |     87   | nan   |   nan   |
| ('evidence_cont_tab0.25', 5) | 453 |        453 |       89.2 |     89.2 |  60.5 |    59.8 |
| ('gold', 0)                  | 453 |        453 |      100   |    100   |  64   |    63.3 |

## Paired against top-k (k = 5): wins / losses, exact McNemar p

|                                          |   k |   answer_wins |   answer_losses |   answer_p |   complete_wins |   complete_losses |   complete_p |
|:-----------------------------------------|----:|--------------:|----------------:|-----------:|----------------:|------------------:|-------------:|
| ('multi', 'coverage')                    |   5 |             4 |               0 |     0.125  |               6 |                 0 |       0.0312 |
| ('multi', 'evidence')                    |   5 |            24 |               8 |     0.007  |              29 |                 8 |       0.0008 |
| ('multi', 'evidence_cont')               |   5 |            25 |               8 |     0.0046 |              34 |                 9 |       0.0002 |
| ('multi', 'evidence_cont_tab0.25')       |   5 |            25 |               7 |     0.0021 |              36 |                 8 |       0      |
| ('multi', 'gold')                        |   5 |            46 |              16 |     0.0002 |             144 |                 0 |       0      |
| ('same_mod', 'coverage')                 |   5 |             2 |               0 |     0.5    |               4 |                 0 |       0.125  |
| ('same_mod', 'evidence')                 |   5 |            15 |               4 |     0.0192 |              19 |                 6 |       0.0146 |
| ('same_mod', 'evidence_cont')            |   5 |            15 |               4 |     0.0192 |              23 |                 7 |       0.0052 |
| ('same_mod', 'evidence_cont_tab0.25')    |   5 |            16 |               4 |     0.0118 |              25 |                 6 |       0.0009 |
| ('same_mod', 'gold')                     |   5 |            27 |              11 |     0.0139 |             103 |                 0 |       0      |
| ('cross_multi', 'coverage')              |   5 |             2 |               0 |     0.5    |               2 |                 0 |       0.5    |
| ('cross_multi', 'evidence')              |   5 |             9 |               4 |     0.2668 |              10 |                 2 |       0.0386 |
| ('cross_multi', 'evidence_cont')         |   5 |            10 |               4 |     0.1796 |              11 |                 2 |       0.0225 |
| ('cross_multi', 'evidence_cont_tab0.25') |   5 |             9 |               3 |     0.146  |              11 |                 2 |       0.0225 |
| ('cross_multi', 'gold')                  |   5 |            19 |               5 |     0.0066 |              41 |                 0 |       0      |
| ('control', 'coverage')                  |   5 |             0 |               0 |     1      |               2 |                 0 |       0.5    |
| ('control', 'evidence')                  |   5 |            10 |               8 |     0.8145 |              18 |                 9 |       0.1221 |
| ('control', 'evidence_cont')             |   5 |            11 |               8 |     0.6476 |              18 |                 9 |       0.1221 |
| ('control', 'evidence_cont_tab0.25')     |   5 |            11 |               9 |     0.8238 |              18 |                10 |       0.1849 |
| ('control', 'gold')                      |   5 |            40 |              22 |     0.03   |              57 |                 0 |       0      |

## Paired against evidence (k = 5): wins / losses, exact McNemar p

|                                          |   k |   answer_wins |   answer_losses |   answer_p |   complete_wins |   complete_losses |   complete_p |
|:-----------------------------------------|----:|--------------:|----------------:|-----------:|----------------:|------------------:|-------------:|
| ('multi', 'topk')                        |   5 |             8 |              24 |     0.007  |               8 |                29 |       0.0008 |
| ('multi', 'coverage')                    |   5 |             8 |              20 |     0.0357 |               8 |                23 |       0.0107 |
| ('multi', 'evidence_cont')               |   5 |             1 |               0 |     1      |               5 |                 1 |       0.2188 |
| ('multi', 'evidence_cont_tab0.25')       |   5 |             4 |               2 |     0.6875 |               8 |                 1 |       0.0391 |
| ('multi', 'gold')                        |   5 |            32 |              18 |     0.0649 |             123 |                 0 |       0      |
| ('same_mod', 'topk')                     |   5 |             4 |              15 |     0.0192 |               6 |                19 |       0.0146 |
| ('same_mod', 'coverage')                 |   5 |             4 |              13 |     0.049  |               6 |                15 |       0.0784 |
| ('same_mod', 'evidence_cont')            |   5 |             0 |               0 |     1      |               4 |                 1 |       0.375  |
| ('same_mod', 'evidence_cont_tab0.25')    |   5 |             3 |               2 |     1      |               7 |                 1 |       0.0703 |
| ('same_mod', 'gold')                     |   5 |            17 |              12 |     0.4583 |              90 |                 0 |       0      |
| ('cross_multi', 'topk')                  |   5 |             4 |               9 |     0.2668 |               2 |                10 |       0.0386 |
| ('cross_multi', 'coverage')              |   5 |             4 |               7 |     0.5488 |               2 |                 8 |       0.1094 |
| ('cross_multi', 'evidence_cont')         |   5 |             1 |               0 |     1      |               1 |                 0 |       1      |
| ('cross_multi', 'evidence_cont_tab0.25') |   5 |             1 |               0 |     1      |               1 |                 0 |       1      |
| ('cross_multi', 'gold')                  |   5 |            15 |               6 |     0.0784 |              33 |                 0 |       0      |
| ('control', 'topk')                      |   5 |             8 |              10 |     0.8145 |               9 |                18 |       0.1221 |
| ('control', 'coverage')                  |   5 |             8 |              10 |     0.8145 |              10 |                17 |       0.2478 |
| ('control', 'evidence_cont')             |   5 |             1 |               0 |     1      |               0 |                 0 |       1      |
| ('control', 'evidence_cont_tab0.25')     |   5 |             2 |               2 |     1      |               0 |                 1 |       1      |
| ('control', 'gold')                      |   5 |            41 |              25 |     0.064  |              48 |                 0 |       0      |

## Paired against evidence_cont (k = 5): wins / losses, exact McNemar p

|                                          |   k |   answer_wins |   answer_losses |   answer_p |   complete_wins |   complete_losses |   complete_p |
|:-----------------------------------------|----:|--------------:|----------------:|-----------:|----------------:|------------------:|-------------:|
| ('multi', 'topk')                        |   5 |             8 |              25 |     0.0046 |               9 |                34 |       0.0002 |
| ('multi', 'coverage')                    |   5 |             8 |              21 |     0.0241 |               9 |                28 |       0.0026 |
| ('multi', 'evidence')                    |   5 |             0 |               1 |     1      |               1 |                 5 |       0.2188 |
| ('multi', 'evidence_cont_tab0.25')       |   5 |             4 |               3 |     1      |               4 |                 1 |       0.375  |
| ('multi', 'gold')                        |   5 |            31 |              18 |     0.0854 |             119 |                 0 |       0      |
| ('same_mod', 'topk')                     |   5 |             4 |              15 |     0.0192 |               7 |                23 |       0.0052 |
| ('same_mod', 'coverage')                 |   5 |             4 |              13 |     0.049  |               7 |                19 |       0.029  |
| ('same_mod', 'evidence')                 |   5 |             0 |               0 |     1      |               1 |                 4 |       0.375  |
| ('same_mod', 'evidence_cont_tab0.25')    |   5 |             3 |               2 |     1      |               4 |                 1 |       0.375  |
| ('same_mod', 'gold')                     |   5 |            17 |              12 |     0.4583 |              87 |                 0 |       0      |
| ('cross_multi', 'topk')                  |   5 |             4 |              10 |     0.1796 |               2 |                11 |       0.0225 |
| ('cross_multi', 'coverage')              |   5 |             4 |               8 |     0.3877 |               2 |                 9 |       0.0654 |
| ('cross_multi', 'evidence')              |   5 |             0 |               1 |     1      |               0 |                 1 |       1      |
| ('cross_multi', 'evidence_cont_tab0.25') |   5 |             1 |               1 |     1      |               0 |                 0 |       1      |
| ('cross_multi', 'gold')                  |   5 |            14 |               6 |     0.1153 |              32 |                 0 |       0      |
| ('control', 'topk')                      |   5 |             8 |              11 |     0.6476 |               9 |                18 |       0.1221 |
| ('control', 'coverage')                  |   5 |             8 |              11 |     0.6476 |              10 |                17 |       0.2478 |
| ('control', 'evidence')                  |   5 |             0 |               1 |     1      |               0 |                 0 |       1      |
| ('control', 'evidence_cont_tab0.25')     |   5 |             1 |               2 |     1      |               0 |                 1 |       1      |
| ('control', 'gold')                      |   5 |            40 |              25 |     0.0817 |              48 |                 0 |       0      |

## Paired against v2's evidence (element crops), same questions: wins / losses, exact McNemar p

|                    |   answer_wins |   answer_losses |   answer_p |   complete_wins |   complete_losses |   complete_p |
|:-------------------|--------------:|----------------:|-----------:|----------------:|------------------:|-------------:|
| ('control', 3)     |             0 |               0 |     1      |              12 |                 6 |       0.2379 |
| ('cross_multi', 3) |             0 |               0 |     1      |               9 |                 6 |       0.6072 |
| ('multi', 3)       |             0 |               0 |     1      |              25 |                13 |       0.073  |
| ('same_mod', 3)    |             0 |               0 |     1      |              16 |                 7 |       0.0931 |
| ('control', 5)     |             1 |               7 |     0.0703 |               9 |                 4 |       0.2668 |
| ('cross_multi', 5) |             2 |               1 |     1      |               6 |                 1 |       0.125  |
| ('multi', 5)       |             4 |               2 |     0.6875 |              24 |                 4 |       0.0002 |
| ('same_mod', 5)    |             2 |               1 |     1      |              18 |                 3 |       0.0015 |

## Paired against top-k (k = 3): wins / losses, exact McNemar p

|                                          |   k |   answer_wins |   answer_losses |   answer_p |   complete_wins |   complete_losses |   complete_p |
|:-----------------------------------------|----:|--------------:|----------------:|-----------:|----------------:|------------------:|-------------:|
| ('multi', 'coverage')                    |   3 |             0 |               0 |          1 |              10 |                 5 |       0.3018 |
| ('multi', 'evidence')                    |   3 |             0 |               0 |          1 |              38 |                18 |       0.0105 |
| ('multi', 'evidence_cont')               |   3 |             0 |               0 |          1 |              42 |                17 |       0.0015 |
| ('multi', 'evidence_cont_tab0.25')       |   3 |             0 |               0 |          1 |              46 |                18 |       0.0006 |
| ('multi', 'gold')                        |   3 |             0 |               0 |          1 |             187 |                 0 |       0      |
| ('same_mod', 'coverage')                 |   3 |             0 |               0 |          1 |               7 |                 2 |       0.1797 |
| ('same_mod', 'evidence')                 |   3 |             0 |               0 |          1 |              20 |                 8 |       0.0357 |
| ('same_mod', 'evidence_cont')            |   3 |             0 |               0 |          1 |              23 |                 8 |       0.0107 |
| ('same_mod', 'evidence_cont_tab0.25')    |   3 |             0 |               0 |          1 |              26 |                 8 |       0.0029 |
| ('same_mod', 'gold')                     |   3 |             0 |               0 |          1 |             129 |                 0 |       0      |
| ('cross_multi', 'coverage')              |   3 |             0 |               0 |          1 |               3 |                 3 |       1      |
| ('cross_multi', 'evidence')              |   3 |             0 |               0 |          1 |              18 |                10 |       0.1849 |
| ('cross_multi', 'evidence_cont')         |   3 |             0 |               0 |          1 |              19 |                 9 |       0.0872 |
| ('cross_multi', 'evidence_cont_tab0.25') |   3 |             0 |               0 |          1 |              20 |                10 |       0.0987 |
| ('cross_multi', 'gold')                  |   3 |             0 |               0 |          1 |              58 |                 0 |       0      |
| ('control', 'coverage')                  |   3 |             0 |               0 |          1 |               4 |                 0 |       0.125  |
| ('control', 'evidence')                  |   3 |             0 |               0 |          1 |              33 |                11 |       0.0013 |
| ('control', 'evidence_cont')             |   3 |             0 |               0 |          1 |              33 |                11 |       0.0013 |
| ('control', 'evidence_cont_tab0.25')     |   3 |             0 |               0 |          1 |              33 |                12 |       0.0025 |
| ('control', 'gold')                      |   3 |             0 |               0 |          1 |              80 |                 0 |       0      |

## Failure decomposition, topk, multi, k = 5

| outcome   |   n |   correct |   wrong |   wrong_fixed_by_gold |
|:----------|----:|----------:|--------:|----------------------:|
| complete  | 166 |        79 |      87 |                    14 |
| partial   | 111 |        16 |      95 |                    25 |
| none      |  33 |         4 |      29 |                     7 |

## Failure decomposition, evidence_cont_tab0.25, multi, k = 5

| outcome   |   n |   correct |   wrong |   wrong_fixed_by_gold |
|:----------|----:|----------:|--------:|----------------------:|
| complete  | 194 |        94 |     100 |                    15 |
| partial   |  87 |        19 |      68 |                    11 |
| none      |  29 |         4 |      25 |                     4 |

## By stratum (multi, k = 5; complete-evidence recall and accuracy, %)

| stratum     |   n |   topk complete |   topk acc |   coverage complete |   coverage acc |   evidence_cont_tab0.25 complete |   evidence_cont_tab0.25 acc |   gold acc |
|:------------|----:|----------------:|-----------:|--------------------:|---------------:|---------------------------------:|----------------------------:|-----------:|
| same_mod    | 201 |            48.8 |       31.3 |                50.7 |           32.3 |                             58.2 |                        37.3 |       39.3 |
| cross_multi | 109 |            62.4 |       33   |                64.2 |           34.9 |                             70.6 |                        38.5 |       45.9 |

## By needs (multi, k = 5; complete-evidence recall and accuracy, %)

|   needs |   n |   topk complete |   topk acc |   coverage complete |   coverage acc |   evidence_cont_tab0.25 complete |   evidence_cont_tab0.25 acc |   gold acc |
|--------:|----:|----------------:|-----------:|--------------------:|---------------:|---------------------------------:|----------------------------:|-----------:|
|       1 | 173 |            43.9 |       27.7 |                43.9 |           27.7 |                             50.9 |                        34.1 |       34.7 |
|       2 | 117 |            67.5 |       35.9 |                71.8 |           38.5 |                             78.6 |                        39.3 |       51.3 |
|       3 |  20 |            55   |       45   |                60   |           50   |                             70   |                        60   |       45   |

## By qtype (multi, k = 5; complete-evidence recall and accuracy, %)

| qtype           |   n |   topk complete |   topk acc |   coverage complete |   coverage acc |   evidence_cont_tab0.25 complete |   evidence_cont_tab0.25 acc |   gold acc |
|:----------------|----:|----------------:|-----------:|--------------------:|---------------:|---------------------------------:|----------------------------:|-----------:|
| count           | 125 |            48.8 |       26.4 |                51.2 |           27.2 |                             59.2 |                        29.6 |       33.6 |
| lookup          |  86 |            55.8 |       41.9 |                57   |           43   |                             65.1 |                        48.8 |       50   |
| list            |  53 |            58.5 |       37.7 |                60.4 |           39.6 |                             66   |                        50.9 |       56.6 |
| compare/compute |  46 |            56.5 |       21.7 |                58.7 |           23.9 |                             63   |                        23.9 |       30.4 |

## By gap (multi, k = 5; complete-evidence recall and accuracy, %)

| gap      |   n |   topk complete |   topk acc |   coverage complete |   coverage acc |   evidence_cont_tab0.25 complete |   evidence_cont_tab0.25 acc |   gold acc |
|:---------|----:|----------------:|-----------:|--------------------:|---------------:|---------------------------------:|----------------------------:|-----------:|
| adjacent | 143 |            64.3 |       37.8 |                67.1 |           39.9 |                             72.7 |                        46.9 |       45.5 |
| gap >=5  |  88 |            38.6 |       25   |                39.8 |           25   |                             47.7 |                        29.5 |       35.2 |
| gap 2-4  |  79 |            50.6 |       29.1 |                51.9 |           30.4 |                             60.8 |                        30.4 |       41.8 |

## By n_gold (multi, k = 5; complete-evidence recall and accuracy, %)

|   n_gold |   n |   topk complete |   topk acc |   coverage complete |   coverage acc |   evidence_cont_tab0.25 complete |   evidence_cont_tab0.25 acc |   gold acc |
|---------:|----:|----------------:|-----------:|--------------------:|---------------:|---------------------------------:|----------------------------:|-----------:|
|        2 | 235 |            63.8 |       34   |                66.4 |           35.7 |                             72.3 |                        38.3 |       41.7 |
|        3 |  40 |            35   |       37.5 |                35   |           37.5 |                             52.5 |                        52.5 |       47.5 |
|        4 |  21 |             9.5 |        9.5 |                 9.5 |            9.5 |                             14.3 |                        19   |       38.1 |
|        5 |  14 |             0   |       14.3 |                 0   |           14.3 |                              0   |                        14.3 |       28.6 |

## By combo (multi, k = 5; complete-evidence recall and accuracy, %)

| combo                |   n |   topk complete |   topk acc |   coverage complete |   coverage acc |   evidence_cont_tab0.25 complete |   evidence_cont_tab0.25 acc |   gold acc |
|:---------------------|----:|----------------:|-----------:|--------------------:|---------------:|---------------------------------:|----------------------------:|-----------:|
| Table                |  64 |            35.9 |       18.8 |                37.5 |           20.3 |                             51.6 |                        23.4 |       20.3 |
| Figure               |  59 |            49.2 |       37.3 |                50.8 |           37.3 |                             54.2 |                        39   |       40.7 |
| Text                 |  41 |            56.1 |       39   |                58.5 |           41.5 |                             61   |                        51.2 |       53.7 |
| Chart                |  27 |            63   |       29.6 |                66.7 |           29.6 |                             77.8 |                        37   |       44.4 |
| other                |  25 |            48   |       28   |                48   |           28   |                             64   |                        28   |       40   |
| Chart + Text         |  21 |            52.4 |       19   |                52.4 |           19   |                             52.4 |                        28.6 |       33.3 |
| Table + Text         |  17 |            70.6 |       29.4 |                70.6 |           29.4 |                             76.5 |                        35.3 |       41.2 |
| Figure + Layout      |  15 |            73.3 |       40   |                73.3 |           40   |                             73.3 |                        46.7 |       60   |
| Figure + Text        |  11 |            90.9 |       72.7 |                90.9 |           72.7 |                             90.9 |                        81.8 |       72.7 |
| Layout               |  10 |            60   |       50   |                60   |           50   |                             60   |                        60   |       80   |
| Layout + Text        |   9 |            55.6 |       44.4 |                66.7 |           55.6 |                             77.8 |                        44.4 |       55.6 |
| Chart + Table + Text |   6 |            33.3 |       16.7 |                50   |           33.3 |                             66.7 |                        33.3 |       33.3 |
| Figure + Table       |   5 |           100   |       20   |               100   |           20   |                            100   |                        20   |       40   |

## By answer_format (multi, k = 5; complete-evidence recall and accuracy, %)

| answer_format   |   n |   topk complete |   topk acc |   coverage complete |   coverage acc |   evidence_cont_tab0.25 complete |   evidence_cont_tab0.25 acc |   gold acc |
|:----------------|----:|----------------:|-----------:|--------------------:|---------------:|---------------------------------:|----------------------------:|-----------:|
| Int             | 128 |            53.1 |       25.8 |                53.9 |           25.8 |                             59.4 |                        27.3 |       32   |
| Float           |  63 |            38.1 |       14.3 |                42.9 |           17.5 |                             52.4 |                        23.8 |       22.2 |
| List            |  62 |            54.8 |       37.1 |                58.1 |           40.3 |                             67.7 |                        50   |       56.5 |
| Str             |  57 |            70.2 |       59.6 |                70.2 |           59.6 |                             75.4 |                        63.2 |       68.4 |

## By doc_type (multi, k = 5; complete-evidence recall and accuracy, %)

| doc_type                       |   n |   topk complete |   topk acc |   coverage complete |   coverage acc |   evidence_cont_tab0.25 complete |   evidence_cont_tab0.25 acc |   gold acc |
|:-------------------------------|----:|----------------:|-----------:|--------------------:|---------------:|---------------------------------:|----------------------------:|-----------:|
| Research report / Introduction |  85 |            55.3 |       29.4 |                58.8 |           31.8 |                             67.1 |                        38.8 |       41.2 |
| Academic paper                 |  62 |            56.5 |       27.4 |                59.7 |           29   |                             69.4 |                        32.3 |       37.1 |
| Financial report               |  43 |            32.6 |       11.6 |                32.6 |           11.6 |                             39.5 |                        14   |       11.6 |
| Tutorial/Workshop              |  40 |            60   |       60   |                60   |           60   |                             65   |                        62.5 |       75   |
| Guidebook                      |  38 |            65.8 |       52.6 |                65.8 |           52.6 |                             71.1 |                        50   |       50   |
| Brochure                       |  26 |            50   |       15.4 |                53.8 |           19.2 |                             53.8 |                        26.9 |       38.5 |
| Administration/Industry file   |  16 |            50   |       25   |                50   |           25   |                             62.5 |                        43.8 |       43.8 |

## By Analysis 2 category (annotated questions in multi only)

| category    |   n |   topk complete |   topk acc |   coverage complete |   coverage acc |   evidence_cont_tab0.25 complete |   evidence_cont_tab0.25 acc |   gold acc |
|:------------|----:|----------------:|-----------:|--------------------:|---------------:|---------------------------------:|----------------------------:|-----------:|
| composition |   8 |            62.5 |       37.5 |                62.5 |           37.5 |                             62.5 |                        50   |       37.5 |
| partition   |   7 |            85.7 |       28.6 |                85.7 |           28.6 |                             85.7 |                        28.6 |       28.6 |
| redundant   |   2 |           100   |      100   |               100   |          100   |                            100   |                       100   |      100   |

## Ablation: reader asked to reason before answering (multi, k = 5)

| method                |   n |   short answer acc |   reasoning acc |   reasoning wins |   reasoning losses |
|:----------------------|----:|-------------------:|----------------:|-----------------:|-------------------:|
| topk                  | 310 |               31.9 |            44.2 |               56 |                 18 |
| coverage              | 310 |               33.2 |            45.8 |               55 |                 16 |
| evidence              | 310 |               37.1 |            49   |               56 |                 19 |
| evidence_cont_tab0.25 | 310 |               37.7 |            50.3 |               57 |                 18 |
| gold                  | 310 |               41.6 |            56.5 |               57 |                 11 |

Top-k, by retrieval outcome (accuracy %):

| outcome   |   n |   short |   reasoning |
|:----------|----:|--------:|------------:|
| complete  | 166 |    47.6 |        63.3 |
| partial   | 111 |    14.4 |        23.4 |
| none      |  33 |    12.1 |        18.2 |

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
| ('control', 'fallback (no fact)') |                   6 |                   6 |                       16.7 |                       33.3 |                   0   |                   0   |
| ('control', 'with facts')         |                 447 |                 447 |                       88.8 |                       90.2 |                  60.9 |                  61.3 |
| ('multi', 'fallback (no fact)')   |                   6 |                   6 |                        0   |                        0   |                   0   |                   0   |
| ('multi', 'with facts')           |                 304 |                 304 |                       56.6 |                       61.5 |                  33.9 |                  37.8 |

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
