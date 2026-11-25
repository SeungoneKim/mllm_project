# Idea 2+3 baseline results

## multi

|                              |   n |   answered |   complete |   recall |   acc |   score |
|:-----------------------------|----:|-----------:|-----------:|---------:|------:|--------:|
| ('topk', 3)                  | 310 |          7 |       39.7 |     60   |  42.9 |    42.9 |
| ('topk', 5)                  | 310 |        310 |       53.5 |     71.9 |  26.1 |    25.7 |
| ('coverage', 3)              | 310 |          7 |       41.3 |     60.9 |  42.9 |    42.9 |
| ('coverage', 5)              | 310 |        310 |       55.5 |     73   |  26.8 |    26.4 |
| ('evidence', 3)              | 310 |         10 |       46.1 |     66.8 |  50   |    50   |
| ('evidence', 5)              | 310 |        310 |       60.3 |     75.7 |  30.6 |    29.9 |
| ('evidence_cont', 3)         | 310 |         10 |       47.7 |     67.8 |  50   |    50   |
| ('evidence_cont', 5)         | 310 |        310 |       61.6 |     76.3 |  31.3 |    30.6 |
| ('evidence_cont_tab0.25', 3) | 310 |         10 |       48.7 |     68.6 |  50   |    50   |
| ('evidence_cont_tab0.25', 5) | 310 |        310 |       62.6 |     77.1 |  31   |    30.3 |
| ('gold', 0)                  | 310 |        310 |      100   |    100   |  34.8 |    34.2 |

## same_mod

|                              |   n |   answered |   complete |   recall |   acc |   score |
|:-----------------------------|----:|-----------:|-----------:|---------:|------:|--------:|
| ('topk', 3)                  | 201 |          5 |       35.8 |     55.9 |  40   |    40   |
| ('topk', 5)                  | 201 |        201 |       48.8 |     68.6 |  25.9 |    25.3 |
| ('coverage', 3)              | 201 |          5 |       38.3 |     57.3 |  40   |    40   |
| ('coverage', 5)              | 201 |        201 |       50.7 |     69.5 |  26.4 |    25.8 |
| ('evidence', 3)              | 201 |          7 |       41.8 |     62.9 |  42.9 |    42.9 |
| ('evidence', 5)              | 201 |        201 |       55.2 |     71.5 |  28.9 |    27.9 |
| ('evidence_cont', 3)         | 201 |          7 |       43.3 |     63.8 |  42.9 |    42.9 |
| ('evidence_cont', 5)         | 201 |        201 |       56.7 |     72.2 |  29.9 |    28.9 |
| ('evidence_cont_tab0.25', 3) | 201 |          7 |       44.8 |     64.8 |  42.9 |    42.9 |
| ('evidence_cont_tab0.25', 5) | 201 |        201 |       58.2 |     73.2 |  29.4 |    28.4 |
| ('gold', 0)                  | 201 |        201 |      100   |    100   |  32.8 |    31.9 |

## cross_multi

|                              |   n |   answered |   complete |   recall |   acc |   score |
|:-----------------------------|----:|-----------:|-----------:|---------:|------:|--------:|
| ('topk', 3)                  | 109 |          2 |       46.8 |     67.5 |  50   |    50   |
| ('topk', 5)                  | 109 |        109 |       62.4 |     78   |  26.6 |    26.4 |
| ('coverage', 3)              | 109 |          2 |       46.8 |     67.5 |  50   |    50   |
| ('coverage', 5)              | 109 |        109 |       64.2 |     79.4 |  27.5 |    27.3 |
| ('evidence', 3)              | 109 |          3 |       54.1 |     74.1 |  66.7 |    66.7 |
| ('evidence', 5)              | 109 |        109 |       69.7 |     83.4 |  33.9 |    33.6 |
| ('evidence_cont', 3)         | 109 |          3 |       56   |     75.2 |  66.7 |    66.7 |
| ('evidence_cont', 5)         | 109 |        109 |       70.6 |     83.9 |  33.9 |    33.6 |
| ('evidence_cont_tab0.25', 3) | 109 |          3 |       56   |     75.7 |  66.7 |    66.7 |
| ('evidence_cont_tab0.25', 5) | 109 |        109 |       70.6 |     84.4 |  33.9 |    33.6 |
| ('gold', 0)                  | 109 |        109 |      100   |    100   |  38.5 |    38.5 |

## control

|                              |   n |   answered |   complete |   recall |   acc |   score |
|:-----------------------------|----:|-----------:|-----------:|---------:|------:|--------:|
| ('topk', 3)                  | 453 |          0 |       82.3 |     82.3 | nan   |   nan   |
| ('topk', 5)                  | 453 |        453 |       87.4 |     87.4 |  56.5 |    55.4 |
| ('coverage', 3)              | 453 |          0 |       83.2 |     83.2 | nan   |   nan   |
| ('coverage', 5)              | 453 |        453 |       87.9 |     87.9 |  56.5 |    55.4 |
| ('evidence', 3)              | 453 |          0 |       87.2 |     87.2 | nan   |   nan   |
| ('evidence', 5)              | 453 |        453 |       89.4 |     89.4 |  57.4 |    56.3 |
| ('evidence_cont', 3)         | 453 |          0 |       87.2 |     87.2 | nan   |   nan   |
| ('evidence_cont', 5)         | 453 |        453 |       89.4 |     89.4 |  57.6 |    56.5 |
| ('evidence_cont_tab0.25', 3) | 453 |          0 |       87   |     87   | nan   |   nan   |
| ('evidence_cont_tab0.25', 5) | 453 |        453 |       89.2 |     89.2 |  57.6 |    56.5 |
| ('gold', 0)                  | 453 |        453 |      100   |    100   |  61.1 |    60.1 |

## Paired against top-k (k = 5): wins / losses, exact McNemar p

|                                          |   k |   answer_wins |   answer_losses |   answer_p |   complete_wins |   complete_losses |   complete_p |
|:-----------------------------------------|----:|--------------:|----------------:|-----------:|----------------:|------------------:|-------------:|
| ('multi', 'coverage')                    |   5 |             3 |               1 |     0.625  |               6 |                 0 |       0.0312 |
| ('multi', 'evidence')                    |   5 |            18 |               4 |     0.0043 |              29 |                 8 |       0.0008 |
| ('multi', 'evidence_cont')               |   5 |            20 |               4 |     0.0015 |              34 |                 9 |       0.0002 |
| ('multi', 'evidence_cont_tab0.25')       |   5 |            20 |               5 |     0.0041 |              36 |                 8 |       0      |
| ('multi', 'gold')                        |   5 |            41 |              14 |     0.0004 |             144 |                 0 |       0      |
| ('same_mod', 'coverage')                 |   5 |             2 |               1 |     1      |               4 |                 0 |       0.125  |
| ('same_mod', 'evidence')                 |   5 |            10 |               4 |     0.1796 |              19 |                 6 |       0.0146 |
| ('same_mod', 'evidence_cont')            |   5 |            12 |               4 |     0.0768 |              23 |                 7 |       0.0052 |
| ('same_mod', 'evidence_cont_tab0.25')    |   5 |            12 |               5 |     0.1435 |              25 |                 6 |       0.0009 |
| ('same_mod', 'gold')                     |   5 |            22 |               8 |     0.0161 |             103 |                 0 |       0      |
| ('cross_multi', 'coverage')              |   5 |             1 |               0 |     1      |               2 |                 0 |       0.5    |
| ('cross_multi', 'evidence')              |   5 |             8 |               0 |     0.0078 |              10 |                 2 |       0.0386 |
| ('cross_multi', 'evidence_cont')         |   5 |             8 |               0 |     0.0078 |              11 |                 2 |       0.0225 |
| ('cross_multi', 'evidence_cont_tab0.25') |   5 |             8 |               0 |     0.0078 |              11 |                 2 |       0.0225 |
| ('cross_multi', 'gold')                  |   5 |            19 |               6 |     0.0146 |              41 |                 0 |       0      |
| ('control', 'coverage')                  |   5 |             1 |               1 |     1      |               2 |                 0 |       0.5    |
| ('control', 'evidence')                  |   5 |            16 |              12 |     0.5716 |              18 |                 9 |       0.1221 |
| ('control', 'evidence_cont')             |   5 |            16 |              11 |     0.4421 |              18 |                 9 |       0.1221 |
| ('control', 'evidence_cont_tab0.25')     |   5 |            15 |              10 |     0.4244 |              18 |                10 |       0.1849 |
| ('control', 'gold')                      |   5 |            39 |              18 |     0.0075 |              57 |                 0 |       0      |

## Paired against evidence (k = 5): wins / losses, exact McNemar p

|                                          |   k |   answer_wins |   answer_losses |   answer_p |   complete_wins |   complete_losses |   complete_p |
|:-----------------------------------------|----:|--------------:|----------------:|-----------:|----------------:|------------------:|-------------:|
| ('multi', 'topk')                        |   5 |             4 |              18 |     0.0043 |               8 |                29 |       0.0008 |
| ('multi', 'coverage')                    |   5 |             5 |              17 |     0.0169 |               8 |                23 |       0.0107 |
| ('multi', 'evidence_cont')               |   5 |             2 |               0 |     0.5    |               5 |                 1 |       0.2188 |
| ('multi', 'evidence_cont_tab0.25')       |   5 |             3 |               2 |     1      |               8 |                 1 |       0.0391 |
| ('multi', 'gold')                        |   5 |            30 |              17 |     0.0789 |             123 |                 0 |       0      |
| ('same_mod', 'topk')                     |   5 |             4 |              10 |     0.1796 |               6 |                19 |       0.0146 |
| ('same_mod', 'coverage')                 |   5 |             5 |              10 |     0.3018 |               6 |                15 |       0.0784 |
| ('same_mod', 'evidence_cont')            |   5 |             2 |               0 |     0.5    |               4 |                 1 |       0.375  |
| ('same_mod', 'evidence_cont_tab0.25')    |   5 |             3 |               2 |     1      |               7 |                 1 |       0.0703 |
| ('same_mod', 'gold')                     |   5 |            16 |               8 |     0.1516 |              90 |                 0 |       0      |
| ('cross_multi', 'topk')                  |   5 |             0 |               8 |     0.0078 |               2 |                10 |       0.0386 |
| ('cross_multi', 'coverage')              |   5 |             0 |               7 |     0.0156 |               2 |                 8 |       0.1094 |
| ('cross_multi', 'evidence_cont')         |   5 |             0 |               0 |     1      |               1 |                 0 |       1      |
| ('cross_multi', 'evidence_cont_tab0.25') |   5 |             0 |               0 |     1      |               1 |                 0 |       1      |
| ('cross_multi', 'gold')                  |   5 |            14 |               9 |     0.4049 |              33 |                 0 |       0      |
| ('control', 'topk')                      |   5 |            12 |              16 |     0.5716 |               9 |                18 |       0.1221 |
| ('control', 'coverage')                  |   5 |            12 |              16 |     0.5716 |              10 |                17 |       0.2478 |
| ('control', 'evidence_cont')             |   5 |             1 |               0 |     1      |               0 |                 0 |       1      |
| ('control', 'evidence_cont_tab0.25')     |   5 |             2 |               1 |     1      |               0 |                 1 |       1      |
| ('control', 'gold')                      |   5 |            37 |              20 |     0.0331 |              48 |                 0 |       0      |

## Paired against evidence_cont (k = 5): wins / losses, exact McNemar p

|                                          |   k |   answer_wins |   answer_losses |   answer_p |   complete_wins |   complete_losses |   complete_p |
|:-----------------------------------------|----:|--------------:|----------------:|-----------:|----------------:|------------------:|-------------:|
| ('multi', 'topk')                        |   5 |             4 |              20 |     0.0015 |               9 |                34 |       0.0002 |
| ('multi', 'coverage')                    |   5 |             5 |              19 |     0.0066 |               9 |                28 |       0.0026 |
| ('multi', 'evidence')                    |   5 |             0 |               2 |     0.5    |               1 |                 5 |       0.2188 |
| ('multi', 'evidence_cont_tab0.25')       |   5 |             1 |               2 |     1      |               4 |                 1 |       0.375  |
| ('multi', 'gold')                        |   5 |            30 |              19 |     0.1524 |             119 |                 0 |       0      |
| ('same_mod', 'topk')                     |   5 |             4 |              12 |     0.0768 |               7 |                23 |       0.0052 |
| ('same_mod', 'coverage')                 |   5 |             5 |              12 |     0.1435 |               7 |                19 |       0.029  |
| ('same_mod', 'evidence')                 |   5 |             0 |               2 |     0.5    |               1 |                 4 |       0.375  |
| ('same_mod', 'evidence_cont_tab0.25')    |   5 |             1 |               2 |     1      |               4 |                 1 |       0.375  |
| ('same_mod', 'gold')                     |   5 |            16 |              10 |     0.3269 |              87 |                 0 |       0      |
| ('cross_multi', 'topk')                  |   5 |             0 |               8 |     0.0078 |               2 |                11 |       0.0225 |
| ('cross_multi', 'coverage')              |   5 |             0 |               7 |     0.0156 |               2 |                 9 |       0.0654 |
| ('cross_multi', 'evidence')              |   5 |             0 |               0 |     1      |               0 |                 1 |       1      |
| ('cross_multi', 'evidence_cont_tab0.25') |   5 |             0 |               0 |     1      |               0 |                 0 |       1      |
| ('cross_multi', 'gold')                  |   5 |            14 |               9 |     0.4049 |              32 |                 0 |       0      |
| ('control', 'topk')                      |   5 |            11 |              16 |     0.4421 |               9 |                18 |       0.1221 |
| ('control', 'coverage')                  |   5 |            11 |              16 |     0.4421 |              10 |                17 |       0.2478 |
| ('control', 'evidence')                  |   5 |             0 |               1 |     1      |               0 |                 0 |       1      |
| ('control', 'evidence_cont_tab0.25')     |   5 |             1 |               1 |     1      |               0 |                 1 |       1      |
| ('control', 'gold')                      |   5 |            36 |              20 |     0.044  |              48 |                 0 |       0      |

## Paired against v2's evidence (element crops), same questions: wins / losses, exact McNemar p

|                    |   answer_wins |   answer_losses |   answer_p |   complete_wins |   complete_losses |   complete_p |
|:-------------------|--------------:|----------------:|-----------:|----------------:|------------------:|-------------:|
| ('control', 3)     |             0 |               0 |     1      |              12 |                 6 |       0.2379 |
| ('cross_multi', 3) |             0 |               0 |     1      |               9 |                 6 |       0.6072 |
| ('multi', 3)       |             0 |               0 |     1      |              25 |                13 |       0.073  |
| ('same_mod', 3)    |             0 |               0 |     1      |              16 |                 7 |       0.0931 |
| ('control', 5)     |             6 |               5 |     1      |               9 |                 4 |       0.2668 |
| ('cross_multi', 5) |             2 |               1 |     1      |               6 |                 1 |       0.125  |
| ('multi', 5)       |             7 |               4 |     0.5488 |              24 |                 4 |       0.0002 |
| ('same_mod', 5)    |             5 |               3 |     0.7266 |              18 |                 3 |       0.0015 |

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
| complete  | 166 |        62 |     104 |                    14 |
| partial   | 111 |        17 |      94 |                    21 |
| none      |  33 |         2 |      31 |                     6 |

## Failure decomposition, evidence_cont_tab0.25, multi, k = 5

| outcome   |   n |   correct |   wrong |   wrong_fixed_by_gold |
|:----------|----:|----------:|--------:|----------------------:|
| complete  | 194 |        72 |     122 |                    17 |
| partial   |  87 |        20 |      67 |                     9 |
| none      |  29 |         4 |      25 |                     4 |

## By stratum (multi, k = 5; complete-evidence recall and accuracy, %)

| stratum     |   n |   topk complete |   topk acc |   coverage complete |   coverage acc |   evidence_cont_tab0.25 complete |   evidence_cont_tab0.25 acc |   gold acc |
|:------------|----:|----------------:|-----------:|--------------------:|---------------:|---------------------------------:|----------------------------:|-----------:|
| same_mod    | 201 |            48.8 |       25.9 |                50.7 |           26.4 |                             58.2 |                        29.4 |       32.8 |
| cross_multi | 109 |            62.4 |       26.6 |                64.2 |           27.5 |                             70.6 |                        33.9 |       38.5 |

## By needs (multi, k = 5; complete-evidence recall and accuracy, %)

|   needs |   n |   topk complete |   topk acc |   coverage complete |   coverage acc |   evidence_cont_tab0.25 complete |   evidence_cont_tab0.25 acc |   gold acc |
|--------:|----:|----------------:|-----------:|--------------------:|---------------:|---------------------------------:|----------------------------:|-----------:|
|       1 | 173 |            43.9 |       24.9 |                43.9 |           24.9 |                             50.9 |                        30.1 |       38.2 |
|       2 | 117 |            67.5 |       27.4 |                71.8 |           29.1 |                             78.6 |                        32.5 |       32.5 |
|       3 |  20 |            55   |       30   |                60   |           30   |                             70   |                        30   |       20   |

## By qtype (multi, k = 5; complete-evidence recall and accuracy, %)

| qtype           |   n |   topk complete |   topk acc |   coverage complete |   coverage acc |   evidence_cont_tab0.25 complete |   evidence_cont_tab0.25 acc |   gold acc |
|:----------------|----:|----------------:|-----------:|--------------------:|---------------:|---------------------------------:|----------------------------:|-----------:|
| count           | 125 |            48.8 |       22.4 |                51.2 |           22.4 |                             59.2 |                        25.6 |       28.8 |
| lookup          |  86 |            55.8 |       36   |                57   |           37.2 |                             65.1 |                        41.9 |       43   |
| list            |  53 |            58.5 |       26.4 |                60.4 |           28.3 |                             66   |                        37.7 |       50.9 |
| compare/compute |  46 |            56.5 |       17.4 |                58.7 |           17.4 |                             63   |                        17.4 |       17.4 |

## By gap (multi, k = 5; complete-evidence recall and accuracy, %)

| gap      |   n |   topk complete |   topk acc |   coverage complete |   coverage acc |   evidence_cont_tab0.25 complete |   evidence_cont_tab0.25 acc |   gold acc |
|:---------|----:|----------------:|-----------:|--------------------:|---------------:|---------------------------------:|----------------------------:|-----------:|
| adjacent | 143 |            64.3 |       29.4 |                67.1 |           30.1 |                             72.7 |                        32.9 |       34.3 |
| gap >=5  |  88 |            38.6 |       20.5 |                39.8 |           20.5 |                             47.7 |                        27.3 |       29.5 |
| gap 2-4  |  79 |            50.6 |       26.6 |                51.9 |           27.8 |                             60.8 |                        31.6 |       41.8 |

## By n_gold (multi, k = 5; complete-evidence recall and accuracy, %)

|   n_gold |   n |   topk complete |   topk acc |   coverage complete |   coverage acc |   evidence_cont_tab0.25 complete |   evidence_cont_tab0.25 acc |   gold acc |
|---------:|----:|----------------:|-----------:|--------------------:|---------------:|---------------------------------:|----------------------------:|-----------:|
|        2 | 235 |            63.8 |       29.4 |                66.4 |           30.2 |                             72.3 |                        32.3 |       34.9 |
|        3 |  40 |            35   |       17.5 |                35   |           17.5 |                             52.5 |                        27.5 |       35   |
|        4 |  21 |             9.5 |       14.3 |                 9.5 |           14.3 |                             14.3 |                        33.3 |       33.3 |
|        5 |  14 |             0   |       14.3 |                 0   |           14.3 |                              0   |                        14.3 |       35.7 |

## By combo (multi, k = 5; complete-evidence recall and accuracy, %)

| combo                |   n |   topk complete |   topk acc |   coverage complete |   coverage acc |   evidence_cont_tab0.25 complete |   evidence_cont_tab0.25 acc |   gold acc |
|:---------------------|----:|----------------:|-----------:|--------------------:|---------------:|---------------------------------:|----------------------------:|-----------:|
| Table                |  64 |            35.9 |       14.1 |                37.5 |           15.6 |                             51.6 |                        20.3 |       18.8 |
| Figure               |  59 |            49.2 |       30.5 |                50.8 |           30.5 |                             54.2 |                        33.9 |       35.6 |
| Text                 |  41 |            56.1 |       36.6 |                58.5 |           39   |                             61   |                        39   |       43.9 |
| Chart                |  27 |            63   |       22.2 |                66.7 |           18.5 |                             77.8 |                        22.2 |       33.3 |
| other                |  25 |            48   |       24   |                48   |           24   |                             64   |                        28   |       36   |
| Chart + Text         |  21 |            52.4 |       14.3 |                52.4 |           14.3 |                             52.4 |                        28.6 |       23.8 |
| Table + Text         |  17 |            70.6 |       29.4 |                70.6 |           29.4 |                             76.5 |                        41.2 |       41.2 |
| Figure + Layout      |  15 |            73.3 |       33.3 |                73.3 |           33.3 |                             73.3 |                        33.3 |       53.3 |
| Figure + Text        |  11 |            90.9 |       63.6 |                90.9 |           63.6 |                             90.9 |                        63.6 |       72.7 |
| Layout               |  10 |            60   |       40   |                60   |           40   |                             60   |                        40   |       60   |
| Layout + Text        |   9 |            55.6 |       22.2 |                66.7 |           22.2 |                             77.8 |                        33.3 |       44.4 |
| Chart + Table + Text |   6 |            33.3 |       16.7 |                50   |           33.3 |                             66.7 |                        33.3 |       16.7 |
| Figure + Table       |   5 |           100   |        0   |               100   |            0   |                            100   |                         0   |        0   |

## By answer_format (multi, k = 5; complete-evidence recall and accuracy, %)

| answer_format   |   n |   topk complete |   topk acc |   coverage complete |   coverage acc |   evidence_cont_tab0.25 complete |   evidence_cont_tab0.25 acc |   gold acc |
|:----------------|----:|----------------:|-----------:|--------------------:|---------------:|---------------------------------:|----------------------------:|-----------:|
| Int             | 128 |            53.1 |       22.7 |                53.9 |           22.7 |                             59.4 |                        25.8 |       28.9 |
| Float           |  63 |            38.1 |       15.9 |                42.9 |           17.5 |                             52.4 |                        23.8 |       17.5 |
| List            |  62 |            54.8 |       25.8 |                58.1 |           27.4 |                             67.7 |                        35.5 |       46.8 |
| Str             |  57 |            70.2 |       45.6 |                70.2 |           45.6 |                             75.4 |                        45.6 |       54.4 |

## By doc_type (multi, k = 5; complete-evidence recall and accuracy, %)

| doc_type                       |   n |   topk complete |   topk acc |   coverage complete |   coverage acc |   evidence_cont_tab0.25 complete |   evidence_cont_tab0.25 acc |   gold acc |
|:-------------------------------|----:|----------------:|-----------:|--------------------:|---------------:|---------------------------------:|----------------------------:|-----------:|
| Research report / Introduction |  85 |            55.3 |       28.2 |                58.8 |           29.4 |                             67.1 |                        37.6 |       30.6 |
| Academic paper                 |  62 |            56.5 |       21   |                59.7 |           22.6 |                             69.4 |                        27.4 |       35.5 |
| Financial report               |  43 |            32.6 |        7   |                32.6 |            7   |                             39.5 |                         9.3 |       11.6 |
| Tutorial/Workshop              |  40 |            60   |       47.5 |                60   |           47.5 |                             65   |                        50   |       62.5 |
| Guidebook                      |  38 |            65.8 |       36.8 |                65.8 |           36.8 |                             71.1 |                        36.8 |       47.4 |
| Brochure                       |  26 |            50   |       15.4 |                53.8 |           15.4 |                             53.8 |                        19.2 |       30.8 |
| Administration/Industry file   |  16 |            50   |       25   |                50   |           25   |                             62.5 |                        25   |       25   |

## By Analysis 2 category (annotated questions in multi only)

| category    |   n |   topk complete |   topk acc |   coverage complete |   coverage acc |   evidence_cont_tab0.25 complete |   evidence_cont_tab0.25 acc |   gold acc |
|:------------|----:|----------------:|-----------:|--------------------:|---------------:|---------------------------------:|----------------------------:|-----------:|
| composition |   8 |            62.5 |       12.5 |                62.5 |           12.5 |                             62.5 |                        25   |       25   |
| partition   |   7 |            85.7 |       57.1 |                85.7 |           57.1 |                             85.7 |                        57.1 |       28.6 |
| redundant   |   2 |           100   |       50   |               100   |           50   |                            100   |                        50   |       50   |

## Ablation: reader asked to reason before answering (multi, k = 5)

| method                |   n |   short answer acc |   reasoning acc |   reasoning wins |   reasoning losses |
|:----------------------|----:|-------------------:|----------------:|-----------------:|-------------------:|
| topk                  | 310 |               26.1 |            37.4 |               44 |                  9 |
| coverage              | 310 |               26.8 |            38.7 |               45 |                  8 |
| evidence              | 310 |               30.6 |            41.3 |               49 |                 16 |
| evidence_cont_tab0.25 | 310 |               31   |            41.9 |               50 |                 16 |
| gold                  | 310 |               34.8 |            51.3 |               69 |                 18 |

Top-k, by retrieval outcome (accuracy %):

| outcome   |   n |   short |   reasoning |
|:----------|----:|--------:|------------:|
| complete  | 166 |    37.3 |        55.4 |
| partial   | 111 |    15.3 |        18   |
| none      |  33 |     6.1 |        12.1 |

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
| ('control', 'fallback (no fact)') |                   6 |                   6 |                       16.7 |                       33.3 |                  16.7 |                  16.7 |
| ('control', 'with facts')         |                 447 |                 447 |                       88.8 |                       90.2 |                  57   |                  57.9 |
| ('multi', 'fallback (no fact)')   |                   6 |                   6 |                        0   |                        0   |                   0   |                   0   |
| ('multi', 'with facts')           |                 304 |                 304 |                       56.6 |                       61.5 |                  27.3 |                  31.2 |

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
