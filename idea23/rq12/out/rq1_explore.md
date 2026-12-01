# RQ1 exploratory tables (written by rq12/explore_rq1.py)

Complete-evidence recall (%) on multi-page questions, split by the number of needs m of the version's decomposition, and on single-page questions. All rows are exploratory.

## mmlb v2_page_fix_pt

### k = 5

| selector                   |   all (n=310) |   m = 1 (n=173) |   m >= 2 (n=137) |   single |
|:---------------------------|--------------:|----------------:|-----------------:|---------:|
| page_rel                   |          53.5 |            43.9 |             65.7 |     87.4 |
| need_rel                   |          49.4 |            41.0 |             59.9 |     85.4 |
| need_relmax                |          52.9 |            41.0 |             67.9 |     86.5 |
| need_cov                   |          55.5 |            43.9 |             70.1 |     87.9 |
| elem_q_rel                 |          51.6 |            41.0 |             65.0 |     87.4 |
| elem_need_rel              |          46.1 |            38.7 |             55.5 |     82.1 |
| elem_need_relmax           |          47.1 |            38.7 |             57.7 |     81.9 |
| elem_cov_mod               |          55.2 |            42.2 |             71.5 |     87.9 |
| fact_rel+fill_q|plain      |          59.4 |            48.6 |             73.0 |     89.4 |
| fact_rel+fill_rel|plain    |          56.8 |            48.0 |             67.9 |     89.2 |
| fact_rel+fill_relmax|plain |          56.8 |            48.0 |             67.9 |     89.2 |
| fact_rel+fill_cov|plain    |          60.3 |            49.1 |             74.5 |     89.4 |
| fact_cov+fill_q|plain      |          59.4 |            48.6 |             73.0 |     89.4 |
| fact_cov+fill_rel|plain    |          56.8 |            48.0 |             67.9 |     89.2 |
| fact_cov+fill_relmax|plain |          56.8 |            48.0 |             67.9 |     89.2 |
| fact_cov+fill_cov|plain    |          60.3 |            49.1 |             74.5 |     89.4 |
| fact_rel+fill_q|full       |          62.3 |            50.3 |             77.4 |     89.2 |
| fact_rel+fill_rel|full     |          58.4 |            48.6 |             70.8 |     89.2 |
| fact_rel+fill_relmax|full  |          58.4 |            48.6 |             70.8 |     89.2 |
| fact_rel+fill_cov|full     |          62.6 |            50.9 |             77.4 |     89.2 |
| fact_cov+fill_q|full       |          62.3 |            50.3 |             77.4 |     89.2 |
| fact_cov+fill_rel|full     |          58.4 |            48.6 |             70.8 |     89.2 |
| fact_cov+fill_relmax|full  |          58.4 |            48.6 |             70.8 |     89.2 |
| fact_cov+fill_cov|full     |          62.6 |            50.9 |             77.4 |     89.2 |

### k = 3

| selector                   |   all (n=310) |   m = 1 (n=173) |   m >= 2 (n=137) |   single |
|:---------------------------|--------------:|----------------:|-----------------:|---------:|
| page_rel                   |          39.7 |            31.8 |             49.6 |     82.3 |
| need_rel                   |          36.5 |            26.6 |             48.9 |     81.0 |
| need_relmax                |          39.4 |            26.6 |             55.5 |     81.0 |
| need_cov                   |          41.3 |            30.6 |             54.7 |     83.2 |
| elem_q_rel                 |          38.4 |            28.9 |             50.4 |     83.4 |
| elem_need_rel              |          32.9 |            25.4 |             42.3 |     78.6 |
| elem_need_relmax           |          34.2 |            25.4 |             45.3 |     77.9 |
| elem_cov_mod               |          39.0 |            29.5 |             51.1 |     84.8 |
| fact_rel+fill_q|plain      |          47.4 |            32.9 |             65.7 |     87.2 |
| fact_rel+fill_rel|plain    |          44.5 |            32.4 |             59.9 |     87.2 |
| fact_rel+fill_relmax|plain |          44.2 |            32.4 |             59.1 |     87.0 |
| fact_rel+fill_cov|plain    |          46.5 |            33.5 |             62.8 |     87.2 |
| fact_cov+fill_q|plain      |          47.1 |            31.8 |             66.4 |     87.2 |
| fact_cov+fill_rel|plain    |          44.2 |            31.2 |             60.6 |     87.2 |
| fact_cov+fill_relmax|plain |          43.9 |            31.2 |             59.9 |     87.0 |
| fact_cov+fill_cov|plain    |          46.1 |            32.4 |             63.5 |     87.2 |
| fact_rel+fill_q|full       |          49.7 |            34.1 |             69.3 |     87.0 |
| fact_rel+fill_rel|full     |          46.1 |            33.5 |             62.0 |     87.0 |
| fact_rel+fill_relmax|full  |          46.1 |            33.5 |             62.0 |     86.8 |
| fact_rel+fill_cov|full     |          49.0 |            34.7 |             67.2 |     87.0 |
| fact_cov+fill_q|full       |          49.4 |            32.9 |             70.1 |     87.0 |
| fact_cov+fill_rel|full     |          45.8 |            32.4 |             62.8 |     87.0 |
| fact_cov+fill_relmax|full  |          45.8 |            32.4 |             62.8 |     86.8 |
| fact_cov+fill_cov|full     |          48.7 |            33.5 |             67.9 |     87.0 |

### Paired, multi-page

| stratum   |   k | a                       | b                          |   n |   a % |   b % |   diff pp |   ci lo |   ci hi |   W |   L |        p |   changed % |
|:----------|----:|:------------------------|:---------------------------|----:|------:|------:|----------:|--------:|--------:|----:|----:|---------:|------------:|
| all       |   3 | elem_cov_mod            | elem_need_relmax           | 310 |  39   |  34.2 |     4.84  |   1     |   8.79  |  26 |  11 | 0.0201   |       64.5  |
| m = 1     |   3 | elem_cov_mod            | elem_need_relmax           | 173 |  29.5 |  25.4 |     4.05  |   0     |   8.54  |  12 |   5 | 0.143    |       66.5  |
| m >= 2    |   3 | elem_cov_mod            | elem_need_relmax           | 137 |  51.1 |  45.3 |     5.84  |  -0.807 |  12.5   |  14 |   6 | 0.115    |       62    |
| all       |   5 | elem_cov_mod            | elem_need_relmax           | 310 |  55.2 |  47.1 |     8.06  |   3.33  |  12.9   |  39 |  14 | 0.000802 |       84.5  |
| m = 1     |   5 | elem_cov_mod            | elem_need_relmax           | 173 |  42.2 |  38.7 |     3.47  |  -2.31  |   9.39  |  16 |  10 | 0.327    |       85    |
| m >= 2    |   5 | elem_cov_mod            | elem_need_relmax           | 137 |  71.5 |  57.7 |    13.9   |   6.67  |  21.1   |  23 |   4 | 0.000311 |       83.9  |
| all       |   3 | elem_cov_mod            | elem_q_rel                 | 310 |  39   |  38.4 |     0.645 |  -2.16  |   3.26  |  10 |   8 | 0.815    |       18.4  |
| m = 1     |   3 | elem_cov_mod            | elem_q_rel                 | 173 |  29.5 |  28.9 |     0.578 |   0     |   1.95  |   1 |   0 | 1        |        9.83 |
| m >= 2    |   3 | elem_cov_mod            | elem_q_rel                 | 137 |  51.1 |  50.4 |     0.73  |  -5.34  |   6.21  |   9 |   8 | 1        |       29.2  |
| all       |   5 | elem_cov_mod            | elem_q_rel                 | 310 |  55.2 |  51.6 |     3.55  |   1.77  |   5.49  |  11 |   0 | 0.000977 |       16.1  |
| m = 1     |   5 | elem_cov_mod            | elem_q_rel                 | 173 |  42.2 |  41   |     1.16  |   0     |   3.05  |   2 |   0 | 0.5      |        9.25 |
| m >= 2    |   5 | elem_cov_mod            | elem_q_rel                 | 137 |  71.5 |  65   |     6.57  |   2.96  |  10.4   |   9 |   0 | 0.00391  |       24.8  |
| all       |   3 | fact_cov+fill_cov|full  | fact_cov+fill_q|full       | 310 |  48.7 |  49.4 |    -0.645 |  -2.58  |   1.02  |   3 |   5 | 0.727    |       13.2  |
| m = 1     |   3 | fact_cov+fill_cov|full  | fact_cov+fill_q|full       | 173 |  33.5 |  32.9 |     0.578 |  -1.27  |   2.65  |   2 |   1 | 1        |        9.83 |
| m >= 2    |   3 | fact_cov+fill_cov|full  | fact_cov+fill_q|full       | 137 |  67.9 |  70.1 |    -2.19  |  -5.69  |   0.752 |   1 |   4 | 0.375    |       17.5  |
| all       |   5 | fact_cov+fill_cov|full  | fact_cov+fill_q|full       | 310 |  62.6 |  62.3 |     0.323 |   0     |   1.02  |   1 |   0 | 1        |       11.3  |
| m = 1     |   5 | fact_cov+fill_cov|full  | fact_cov+fill_q|full       | 173 |  50.9 |  50.3 |     0.578 |   0     |   1.9   |   1 |   0 | 1        |        8.09 |
| m >= 2    |   5 | fact_cov+fill_cov|full  | fact_cov+fill_q|full       | 137 |  77.4 |  77.4 |     0     |   0     |   0     |   0 |   0 | 1        |       15.3  |
| all       |   3 | fact_cov+fill_cov|full  | fact_cov+fill_relmax|full  | 310 |  48.7 |  45.8 |     2.9   |   0.604 |   5.52  |  14 |   5 | 0.0636   |       37.1  |
| m = 1     |   3 | fact_cov+fill_cov|full  | fact_cov+fill_relmax|full  | 173 |  33.5 |  32.4 |     1.16  |  -1.14  |   3.57  |   5 |   3 | 0.727    |       37.6  |
| m >= 2    |   3 | fact_cov+fill_cov|full  | fact_cov+fill_relmax|full  | 137 |  67.9 |  62.8 |     5.11  |   0.73  |  10     |   9 |   2 | 0.0654   |       36.5  |
| all       |   5 | fact_cov+fill_cov|full  | fact_cov+fill_relmax|full  | 310 |  62.6 |  58.4 |     4.19  |   1.31  |   7.35  |  18 |   5 | 0.0106   |       66.5  |
| m = 1     |   5 | fact_cov+fill_cov|full  | fact_cov+fill_relmax|full  | 173 |  50.9 |  48.6 |     2.31  |  -1.79  |   6.63  |   9 |   5 | 0.424    |       62.4  |
| m >= 2    |   5 | fact_cov+fill_cov|full  | fact_cov+fill_relmax|full  | 137 |  77.4 |  70.8 |     6.57  |   2.86  |  11.4   |   9 |   0 | 0.00391  |       71.5  |
| all       |   3 | fact_cov+fill_cov|plain | fact_cov+fill_q|plain      | 310 |  46.1 |  47.1 |    -0.968 |  -2.88  |   0.639 |   2 |   5 | 0.453    |       12.9  |
| m = 1     |   3 | fact_cov+fill_cov|plain | fact_cov+fill_q|plain      | 173 |  32.4 |  31.8 |     0.578 |   0     |   1.95  |   1 |   0 | 1        |        7.51 |
| m >= 2    |   3 | fact_cov+fill_cov|plain | fact_cov+fill_q|plain      | 137 |  63.5 |  66.4 |    -2.92  |  -6.84  |   0.614 |   1 |   5 | 0.219    |       19.7  |
| all       |   5 | fact_cov+fill_cov|plain | fact_cov+fill_q|plain      | 310 |  60.3 |  59.4 |     0.968 |   0     |   2.52  |   3 |   0 | 0.25     |       10.6  |
| m = 1     |   5 | fact_cov+fill_cov|plain | fact_cov+fill_q|plain      | 173 |  49.1 |  48.6 |     0.578 |   0     |   1.9   |   1 |   0 | 1        |        6.36 |
| m >= 2    |   5 | fact_cov+fill_cov|plain | fact_cov+fill_q|plain      | 137 |  74.5 |  73   |     1.46  |   0     |   4.72  |   2 |   0 | 0.5      |       16.1  |
| all       |   3 | fact_cov+fill_cov|plain | fact_cov+fill_relmax|plain | 310 |  46.1 |  43.9 |     2.26  |  -0.332 |   4.98  |  13 |   6 | 0.167    |       40.6  |
| m = 1     |   3 | fact_cov+fill_cov|plain | fact_cov+fill_relmax|plain | 173 |  32.4 |  31.2 |     1.16  |  -1.86  |   4.42  |   6 |   4 | 0.754    |       41.6  |
| m >= 2    |   3 | fact_cov+fill_cov|plain | fact_cov+fill_relmax|plain | 137 |  63.5 |  59.9 |     3.65  |  -0.764 |   8.45  |   7 |   2 | 0.18     |       39.4  |
| all       |   5 | fact_cov+fill_cov|plain | fact_cov+fill_relmax|plain | 310 |  60.3 |  56.8 |     3.55  |   0.323 |   6.83  |  18 |   7 | 0.0433   |       71.6  |
| m = 1     |   5 | fact_cov+fill_cov|plain | fact_cov+fill_relmax|plain | 173 |  49.1 |  48   |     1.16  |  -2.84  |   5.62  |   8 |   6 | 0.791    |       68.2  |
| m >= 2    |   5 | fact_cov+fill_cov|plain | fact_cov+fill_relmax|plain | 137 |  74.5 |  67.9 |     6.57  |   2.22  |  11.8   |  10 |   1 | 0.0117   |       75.9  |
| all       |   3 | fact_cov+fill_cov|plain | fact_rel+fill_q|plain      | 310 |  46.1 |  47.4 |    -1.29  |  -3.45  |   0.633 |   3 |   7 | 0.344    |       18.7  |
| m = 1     |   3 | fact_cov+fill_cov|plain | fact_rel+fill_q|plain      | 173 |  32.4 |  32.9 |    -0.578 |  -2.6   |   1.31  |   1 |   2 | 1        |       14.5  |
| m >= 2    |   3 | fact_cov+fill_cov|plain | fact_rel+fill_q|plain      | 137 |  63.5 |  65.7 |    -2.19  |  -6.43  |   1.44  |   2 |   5 | 0.453    |       24.1  |
| all       |   5 | fact_cov+fill_cov|plain | fact_rel+fill_q|plain      | 310 |  60.3 |  59.4 |     0.968 |   0     |   2.52  |   3 |   0 | 0.25     |       13.2  |
| m = 1     |   5 | fact_cov+fill_cov|plain | fact_rel+fill_q|plain      | 173 |  49.1 |  48.6 |     0.578 |   0     |   1.9   |   1 |   0 | 1        |       10.4  |
| m >= 2    |   5 | fact_cov+fill_cov|plain | fact_rel+fill_q|plain      | 137 |  74.5 |  73   |     1.46  |   0     |   4.72  |   2 |   0 | 0.5      |       16.8  |
| all       |   3 | fact_rel+fill_q|plain   | page_rel                   | 310 |  47.4 |  39.7 |     7.74  |   3.65  |  11.9   |  38 |  14 | 0.0012   |       65.5  |
| m = 1     |   3 | fact_rel+fill_q|plain   | page_rel                   | 173 |  32.9 |  31.8 |     1.16  |  -4.12  |   5.98  |  12 |  10 | 0.832    |       70.5  |
| m >= 2    |   3 | fact_rel+fill_q|plain   | page_rel                   | 137 |  65.7 |  49.6 |    16.1   |   9.76  |  22.7   |  26 |   4 | 5.95e-05 |       59.1  |
| all       |   5 | fact_rel+fill_q|plain   | page_rel                   | 310 |  59.4 |  53.5 |     5.81  |   1.59  |   9.94  |  28 |  10 | 0.0051   |       66.1  |
| m = 1     |   5 | fact_rel+fill_q|plain   | page_rel                   | 173 |  48.6 |  43.9 |     4.62  |   0     |   9.47  |  13 |   5 | 0.0963   |       72.3  |
| m >= 2    |   5 | fact_rel+fill_q|plain   | page_rel                   | 137 |  73   |  65.7 |     7.3   |   0     |  14.2   |  15 |   5 | 0.0414   |       58.4  |
| all       |   3 | need_cov                | need_relmax                | 310 |  41.3 |  39.4 |     1.94  |  -1.62  |   5.56  |  19 |  13 | 0.377    |       48.4  |
| m = 1     |   3 | need_cov                | need_relmax                | 173 |  30.6 |  26.6 |     4.05  |   0     |   8.49  |  11 |   4 | 0.118    |       49.1  |
| m >= 2    |   3 | need_cov                | need_relmax                | 137 |  54.7 |  55.5 |    -0.73  |  -6.45  |   5.15  |   8 |   9 | 1        |       47.4  |
| all       |   5 | need_cov                | need_relmax                | 310 |  55.5 |  52.9 |     2.58  |  -0.984 |   6.23  |  19 |  11 | 0.2      |       62.3  |
| m = 1     |   5 | need_cov                | need_relmax                | 173 |  43.9 |  41   |     2.89  |  -0.556 |   6.41  |   8 |   3 | 0.227    |       59.5  |
| m >= 2    |   5 | need_cov                | need_relmax                | 137 |  70.1 |  67.9 |     2.19  |  -4.2   |   8.57  |  11 |   8 | 0.648    |       65.7  |
| all       |   3 | need_cov                | page_rel                   | 310 |  41.3 |  39.7 |     1.61  |  -0.968 |   4.18  |  10 |   5 | 0.302    |       14.2  |
| m = 1     |   3 | need_cov                | page_rel                   | 173 |  30.6 |  31.8 |    -1.16  |  -2.94  |   0     |   0 |   2 | 0.5      |        7.51 |
| m >= 2    |   3 | need_cov                | page_rel                   | 137 |  54.7 |  49.6 |     5.11  |   0     |  10.1   |  10 |   3 | 0.0923   |       22.6  |
| all       |   5 | need_cov                | page_rel                   | 310 |  55.5 |  53.5 |     1.94  |   0.635 |   3.56  |   6 |   0 | 0.0312   |       10.3  |
| m = 1     |   5 | need_cov                | page_rel                   | 173 |  43.9 |  43.9 |     0     |   0     |   0     |   0 |   0 | 1        |        6.36 |
| m >= 2    |   5 | need_cov                | page_rel                   | 137 |  70.1 |  65.7 |     4.38  |   1.46  |   7.8   |   6 |   0 | 0.0312   |       15.3  |
| all       |   3 | need_relmax             | page_rel                   | 310 |  39.4 |  39.7 |    -0.323 |  -4.65  |   3.9   |  21 |  22 | 1        |       54.2  |
| m = 1     |   3 | need_relmax             | page_rel                   | 173 |  26.6 |  31.8 |    -5.2   |  -9.84  |  -1.09  |   3 |  12 | 0.0352   |       51.4  |
| m >= 2    |   3 | need_relmax             | page_rel                   | 137 |  55.5 |  49.6 |     5.84  |  -2.08  |  13.6   |  18 |  10 | 0.185    |       57.7  |
| all       |   5 | need_relmax             | page_rel                   | 310 |  52.9 |  53.5 |    -0.645 |  -4.35  |   2.91  |  17 |  19 | 0.868    |       62.6  |
| m = 1     |   5 | need_relmax             | page_rel                   | 173 |  41   |  43.9 |    -2.89  |  -6.41  |   0.556 |   3 |   8 | 0.227    |       60.7  |
| m >= 2    |   5 | need_relmax             | page_rel                   | 137 |  67.9 |  65.7 |     2.19  |  -4.69  |   8.45  |  14 |  11 | 0.69     |       65    |

## mmlb v2_page_tab_nr

### k = 5

| selector                   |   all (n=310) |   m = 1 (n=104) |   m >= 2 (n=206) |   single |
|:---------------------------|--------------:|----------------:|-----------------:|---------:|
| page_rel                   |          53.5 |            51.0 |             54.9 |     87.4 |
| need_rel                   |          51.3 |            51.0 |             51.5 |     87.2 |
| need_relmax                |          54.2 |            51.0 |             55.8 |     87.9 |
| need_cov                   |          55.5 |            51.0 |             57.8 |     87.6 |
| elem_q_rel                 |          53.9 |            52.9 |             54.4 |     87.9 |
| elem_need_rel              |          47.1 |            47.1 |             47.1 |     83.7 |
| elem_need_relmax           |          48.4 |            47.1 |             49.0 |     83.4 |
| elem_cov_mod               |          56.8 |            53.8 |             58.3 |     88.7 |
| fact_rel+fill_q|plain      |          62.6 |            58.7 |             64.6 |     91.4 |
| fact_rel+fill_rel|plain    |          61.0 |            55.8 |             63.6 |     90.9 |
| fact_rel+fill_relmax|plain |          61.3 |            55.8 |             64.1 |     90.9 |
| fact_rel+fill_cov|plain    |          63.5 |            59.6 |             65.5 |     91.2 |
| fact_cov+fill_q|plain      |          61.9 |            57.7 |             64.1 |     91.4 |
| fact_cov+fill_rel|plain    |          60.3 |            54.8 |             63.1 |     90.9 |
| fact_cov+fill_relmax|plain |          60.6 |            54.8 |             63.6 |     90.9 |
| fact_cov+fill_cov|plain    |          62.9 |            58.7 |             65.0 |     91.2 |
| fact_rel+fill_q|full       |          64.2 |            60.6 |             66.0 |     91.2 |
| fact_rel+fill_rel|full     |          62.6 |            56.7 |             65.5 |     90.9 |
| fact_rel+fill_relmax|full  |          62.9 |            56.7 |             66.0 |     90.7 |
| fact_rel+fill_cov|full     |          65.2 |            61.5 |             67.0 |     90.9 |
| fact_cov+fill_q|full       |          63.5 |            59.6 |             65.5 |     91.2 |
| fact_cov+fill_rel|full     |          61.9 |            55.8 |             65.0 |     90.9 |
| fact_cov+fill_relmax|full  |          62.3 |            55.8 |             65.5 |     90.7 |
| fact_cov+fill_cov|full     |          64.5 |            60.6 |             66.5 |     90.9 |

### k = 3

| selector                   |   all (n=310) |   m = 1 (n=104) |   m >= 2 (n=206) |   single |
|:---------------------------|--------------:|----------------:|-----------------:|---------:|
| page_rel                   |          39.7 |            35.6 |             41.7 |     82.3 |
| need_rel                   |          35.2 |            30.8 |             37.4 |     83.7 |
| need_relmax                |          39.4 |            30.8 |             43.7 |     83.7 |
| need_cov                   |          40.3 |            34.6 |             43.2 |     83.0 |
| elem_q_rel                 |          38.7 |            36.5 |             39.8 |     84.1 |
| elem_need_rel              |          33.9 |            33.7 |             34.0 |     79.5 |
| elem_need_relmax           |          35.5 |            33.7 |             36.4 |     78.4 |
| elem_cov_mod               |          40.0 |            37.5 |             41.3 |     85.9 |
| fact_rel+fill_q|plain      |          52.9 |            43.3 |             57.8 |     89.6 |
| fact_rel+fill_rel|plain    |          51.3 |            42.3 |             55.8 |     89.0 |
| fact_rel+fill_relmax|plain |          51.9 |            42.3 |             56.8 |     88.5 |
| fact_rel+fill_cov|plain    |          53.2 |            44.2 |             57.8 |     89.4 |
| fact_cov+fill_q|plain      |          52.6 |            43.3 |             57.3 |     89.2 |
| fact_cov+fill_rel|plain    |          51.0 |            42.3 |             55.3 |     88.5 |
| fact_cov+fill_relmax|plain |          51.6 |            42.3 |             56.3 |     88.1 |
| fact_cov+fill_cov|plain    |          52.9 |            44.2 |             57.3 |     89.0 |
| fact_rel+fill_q|full       |          55.2 |            45.2 |             60.2 |     89.2 |
| fact_rel+fill_rel|full     |          51.9 |            43.3 |             56.3 |     88.7 |
| fact_rel+fill_relmax|full  |          52.3 |            43.3 |             56.8 |     88.3 |
| fact_rel+fill_cov|full     |          55.2 |            45.2 |             60.2 |     89.0 |
| fact_cov+fill_q|full       |          55.2 |            45.2 |             60.2 |     88.7 |
| fact_cov+fill_rel|full     |          51.9 |            43.3 |             56.3 |     88.3 |
| fact_cov+fill_relmax|full  |          51.9 |            43.3 |             56.3 |     87.9 |
| fact_cov+fill_cov|full     |          54.8 |            45.2 |             59.7 |     88.5 |

### Paired, multi-page

| stratum   |   k | a                       | b                          |   n |   a % |   b % |   diff pp |   ci lo |   ci hi |   W |   L |        p |   changed % |
|:----------|----:|:------------------------|:---------------------------|----:|------:|------:|----------:|--------:|--------:|----:|----:|---------:|------------:|
| all       |   3 | elem_cov_mod            | elem_need_relmax           | 310 |  40   |  35.5 |     4.52  |   0.348 |    8.97 |  28 |  14 | 0.0436   |       64.8  |
| m = 1     |   3 | elem_cov_mod            | elem_need_relmax           | 104 |  37.5 |  33.7 |     3.85  |  -1.82  |   10.4  |   6 |   2 | 0.289    |       55.8  |
| m >= 2    |   3 | elem_cov_mod            | elem_need_relmax           | 206 |  41.3 |  36.4 |     4.85  |  -0.976 |   10.7  |  22 |  12 | 0.121    |       69.4  |
| all       |   5 | elem_cov_mod            | elem_need_relmax           | 310 |  56.8 |  48.4 |     8.39  |   3.75  |   13.2  |  40 |  14 | 0.000535 |       81.6  |
| m = 1     |   5 | elem_cov_mod            | elem_need_relmax           | 104 |  53.8 |  47.1 |     6.73  |   0     |   14    |  11 |   4 | 0.118    |       79.8  |
| m >= 2    |   5 | elem_cov_mod            | elem_need_relmax           | 206 |  58.3 |  49   |     9.22  |   3.28  |   15.5  |  29 |  10 | 0.00338  |       82.5  |
| all       |   3 | elem_cov_mod            | elem_q_rel                 | 310 |  40   |  38.7 |     1.29  |  -1.58  |    4.05 |  12 |   8 | 0.503    |       22.6  |
| m = 1     |   3 | elem_cov_mod            | elem_q_rel                 | 104 |  37.5 |  36.5 |     0.962 |   0     |    3.06 |   1 |   0 | 1        |       10.6  |
| m >= 2    |   3 | elem_cov_mod            | elem_q_rel                 | 206 |  41.3 |  39.8 |     1.46  |  -2.79  |    5.91 |  11 |   8 | 0.648    |       28.6  |
| all       |   5 | elem_cov_mod            | elem_q_rel                 | 310 |  56.8 |  53.9 |     2.9   |   0.629 |    5.44 |  11 |   2 | 0.0225   |       17.4  |
| m = 1     |   5 | elem_cov_mod            | elem_q_rel                 | 104 |  53.8 |  52.9 |     0.962 |   0     |    3.06 |   1 |   0 | 1        |        6.73 |
| m >= 2    |   5 | elem_cov_mod            | elem_q_rel                 | 206 |  58.3 |  54.4 |     3.88  |   0.505 |    7.25 |  10 |   2 | 0.0386   |       22.8  |
| all       |   3 | fact_cov+fill_cov|full  | fact_cov+fill_q|full       | 310 |  54.8 |  55.2 |    -0.323 |  -1.97  |    1.31 |   3 |   4 | 1        |       14.2  |
| m = 1     |   3 | fact_cov+fill_cov|full  | fact_cov+fill_q|full       | 104 |  45.2 |  45.2 |     0     |  -2.83  |    2.83 |   1 |   1 | 1        |       11.5  |
| m >= 2    |   3 | fact_cov+fill_cov|full  | fact_cov+fill_q|full       | 206 |  59.7 |  60.2 |    -0.485 |  -2.7   |    1.54 |   2 |   3 | 1        |       15.5  |
| all       |   5 | fact_cov+fill_cov|full  | fact_cov+fill_q|full       | 310 |  64.5 |  63.5 |     0.968 |   0     |    2.24 |   3 |   0 | 0.25     |       12.6  |
| m = 1     |   5 | fact_cov+fill_cov|full  | fact_cov+fill_q|full       | 104 |  60.6 |  59.6 |     0.962 |   0     |    3.06 |   1 |   0 | 1        |        6.73 |
| m >= 2    |   5 | fact_cov+fill_cov|full  | fact_cov+fill_q|full       | 206 |  66.5 |  65.5 |     0.971 |   0     |    2.49 |   2 |   0 | 0.5      |       15.5  |
| all       |   3 | fact_cov+fill_cov|full  | fact_cov+fill_relmax|full  | 310 |  54.8 |  51.9 |     2.9   |   0     |    5.98 |  14 |   5 | 0.0636   |       36.8  |
| m = 1     |   3 | fact_cov+fill_cov|full  | fact_cov+fill_relmax|full  | 104 |  45.2 |  43.3 |     1.92  |  -1.89  |    6    |   3 |   1 | 0.625    |       35.6  |
| m >= 2    |   3 | fact_cov+fill_cov|full  | fact_cov+fill_relmax|full  | 206 |  59.7 |  56.3 |     3.4   |  -0.518 |    7.37 |  11 |   4 | 0.118    |       37.4  |
| all       |   5 | fact_cov+fill_cov|full  | fact_cov+fill_relmax|full  | 310 |  64.5 |  62.3 |     2.26  |  -0.906 |    5.5  |  17 |  10 | 0.248    |       68.1  |
| m = 1     |   5 | fact_cov+fill_cov|full  | fact_cov+fill_relmax|full  | 104 |  60.6 |  55.8 |     4.81  |  -0.02  |   10.4  |   7 |   2 | 0.18     |       63.5  |
| m >= 2    |   5 | fact_cov+fill_cov|full  | fact_cov+fill_relmax|full  | 206 |  66.5 |  65.5 |     0.971 |  -3.26  |    5    |  10 |   8 | 0.815    |       70.4  |
| all       |   3 | fact_cov+fill_cov|plain | fact_cov+fill_q|plain      | 310 |  52.9 |  52.6 |     0.323 |  -1.29  |    1.97 |   4 |   3 | 1        |       13.2  |
| m = 1     |   3 | fact_cov+fill_cov|plain | fact_cov+fill_q|plain      | 104 |  44.2 |  43.3 |     0.962 |   0     |    3.06 |   1 |   0 | 1        |        7.69 |
| m >= 2    |   3 | fact_cov+fill_cov|plain | fact_cov+fill_q|plain      | 206 |  57.3 |  57.3 |     0     |  -2.39  |    2.37 |   3 |   3 | 1        |       16    |
| all       |   5 | fact_cov+fill_cov|plain | fact_cov+fill_q|plain      | 310 |  62.9 |  61.9 |     0.968 |   0     |    2.24 |   3 |   0 | 0.25     |       10.6  |
| m = 1     |   5 | fact_cov+fill_cov|plain | fact_cov+fill_q|plain      | 104 |  58.7 |  57.7 |     0.962 |   0     |    3.06 |   1 |   0 | 1        |        5.77 |
| m >= 2    |   5 | fact_cov+fill_cov|plain | fact_cov+fill_q|plain      | 206 |  65   |  64.1 |     0.971 |   0     |    2.49 |   2 |   0 | 0.5      |       13.1  |
| all       |   3 | fact_cov+fill_cov|plain | fact_cov+fill_relmax|plain | 310 |  52.9 |  51.6 |     1.29  |  -1.73  |    4.53 |  13 |   9 | 0.523    |       41.6  |
| m = 1     |   3 | fact_cov+fill_cov|plain | fact_cov+fill_relmax|plain | 104 |  44.2 |  42.3 |     1.92  |  -2.59  |    6.93 |   4 |   2 | 0.688    |       42.3  |
| m >= 2    |   3 | fact_cov+fill_cov|plain | fact_cov+fill_relmax|plain | 206 |  57.3 |  56.3 |     0.971 |  -2.97  |    4.87 |   9 |   7 | 0.804    |       41.3  |
| all       |   5 | fact_cov+fill_cov|plain | fact_cov+fill_relmax|plain | 310 |  62.9 |  60.6 |     2.26  |  -0.95  |    5.36 |  17 |  10 | 0.248    |       69.7  |
| m = 1     |   5 | fact_cov+fill_cov|plain | fact_cov+fill_relmax|plain | 104 |  58.7 |  54.8 |     3.85  |  -0.99  |    9    |   6 |   2 | 0.289    |       66.3  |
| m >= 2    |   5 | fact_cov+fill_cov|plain | fact_cov+fill_relmax|plain | 206 |  65   |  63.6 |     1.46  |  -2.78  |    5.61 |  11 |   8 | 0.648    |       71.4  |
| all       |   3 | fact_cov+fill_cov|plain | fact_rel+fill_q|plain      | 310 |  52.9 |  52.9 |     0     |  -1.94  |    1.95 |   5 |   5 | 1        |       17.7  |
| m = 1     |   3 | fact_cov+fill_cov|plain | fact_rel+fill_q|plain      | 104 |  44.2 |  43.3 |     0.962 |  -2.08  |    4.63 |   2 |   1 | 1        |       14.4  |
| m >= 2    |   3 | fact_cov+fill_cov|plain | fact_rel+fill_q|plain      | 206 |  57.3 |  57.8 |    -0.485 |  -3.11  |    1.98 |   3 |   4 | 1        |       19.4  |
| all       |   5 | fact_cov+fill_cov|plain | fact_rel+fill_q|plain      | 310 |  62.9 |  62.6 |     0.323 |  -1.01  |    1.87 |   3 |   2 | 1        |       14.2  |
| m = 1     |   5 | fact_cov+fill_cov|plain | fact_rel+fill_q|plain      | 104 |  58.7 |  58.7 |     0     |  -2.88  |    2.83 |   1 |   1 | 1        |        8.65 |
| m >= 2    |   5 | fact_cov+fill_cov|plain | fact_rel+fill_q|plain      | 206 |  65   |  64.6 |     0.485 |  -1.03  |    2.14 |   2 |   1 | 1        |       17    |
| all       |   3 | fact_rel+fill_q|plain   | page_rel                   | 310 |  52.9 |  39.7 |    13.2   |   8.36  |   18.4  |  52 |  11 | 1.67e-07 |       64.5  |
| m = 1     |   3 | fact_rel+fill_q|plain   | page_rel                   | 104 |  43.3 |  35.6 |     7.69  |   1.83  |   14.2  |  10 |   2 | 0.0386   |       56.7  |
| m >= 2    |   3 | fact_rel+fill_q|plain   | page_rel                   | 206 |  57.8 |  41.7 |    16     |   9.18  |   23.1  |  42 |   9 | 3.39e-06 |       68.4  |
| all       |   5 | fact_rel+fill_q|plain   | page_rel                   | 310 |  62.6 |  53.5 |     9.03  |   4.56  |   13.5  |  36 |   8 | 2.54e-05 |       66.1  |
| m = 1     |   5 | fact_rel+fill_q|plain   | page_rel                   | 104 |  58.7 |  51   |     7.69  |   2.08  |   13.5  |   9 |   1 | 0.0215   |       62.5  |
| m >= 2    |   5 | fact_rel+fill_q|plain   | page_rel                   | 206 |  64.6 |  54.9 |     9.71  |   4.26  |   15.6  |  27 |   7 | 0.000821 |       68    |
| all       |   3 | need_cov                | need_relmax                | 310 |  40.3 |  39.4 |     0.968 |  -2.52  |    4.76 |  17 |  14 | 0.72     |       51.3  |
| m = 1     |   3 | need_cov                | need_relmax                | 104 |  34.6 |  30.8 |     3.85  |   0     |    8.74 |   5 |   1 | 0.219    |       43.3  |
| m >= 2    |   3 | need_cov                | need_relmax                | 206 |  43.2 |  43.7 |    -0.485 |  -5.45  |    5    |  12 |  13 | 1        |       55.3  |
| all       |   5 | need_cov                | need_relmax                | 310 |  55.5 |  54.2 |     1.29  |  -1.99  |    4.79 |  17 |  13 | 0.585    |       63.9  |
| m = 1     |   5 | need_cov                | need_relmax                | 104 |  51   |  51   |     0     |  -4.67  |    4.63 |   3 |   3 | 1        |       56.7  |
| m >= 2    |   5 | need_cov                | need_relmax                | 206 |  57.8 |  55.8 |     1.94  |  -2.51  |    6.73 |  14 |  10 | 0.541    |       67.5  |
| all       |   3 | need_cov                | page_rel                   | 310 |  40.3 |  39.7 |     0.645 |  -1.67  |    2.95 |   8 |   6 | 0.791    |       20    |
| m = 1     |   3 | need_cov                | page_rel                   | 104 |  34.6 |  35.6 |    -0.962 |  -3.06  |    0    |   0 |   1 | 1        |        5.77 |
| m >= 2    |   3 | need_cov                | page_rel                   | 206 |  43.2 |  41.7 |     1.46  |  -1.95  |    4.93 |   8 |   5 | 0.581    |       27.2  |
| all       |   5 | need_cov                | page_rel                   | 310 |  55.5 |  53.5 |     1.94  |   0.633 |    3.54 |   6 |   0 | 0.0312   |       13.2  |
| m = 1     |   5 | need_cov                | page_rel                   | 104 |  51   |  51   |     0     |   0     |    0    |   0 |   0 | 1        |        3.85 |
| m >= 2    |   5 | need_cov                | page_rel                   | 206 |  57.8 |  54.9 |     2.91  |   0.971 |    5.26 |   6 |   0 | 0.0312   |       18    |
| all       |   3 | need_relmax             | page_rel                   | 310 |  39.4 |  39.7 |    -0.323 |  -4.78  |    3.95 |  21 |  22 | 1        |       56.1  |
| m = 1     |   3 | need_relmax             | page_rel                   | 104 |  30.8 |  35.6 |    -4.81  | -10.1   |    0    |   1 |   6 | 0.125    |       43.3  |
| m >= 2    |   3 | need_relmax             | page_rel                   | 206 |  43.7 |  41.7 |     1.94  |  -4.51  |    8.22 |  20 |  16 | 0.618    |       62.6  |
| all       |   5 | need_relmax             | page_rel                   | 310 |  54.2 |  53.5 |     0.645 |  -3.04  |    4.24 |  19 |  17 | 0.868    |       65.2  |
| m = 1     |   5 | need_relmax             | page_rel                   | 104 |  51   |  51   |     0     |  -4.63  |    4.67 |   3 |   3 | 1        |       56.7  |
| m >= 2    |   5 | need_relmax             | page_rel                   | 206 |  55.8 |  54.9 |     0.971 |  -4.11  |    5.94 |  16 |  14 | 0.856    |       69.4  |

## longdocurl v2_page_tab_nr

### k = 5

| selector                   |   all (n=1176) |   m = 1 (n=425) |   m >= 2 (n=751) |   single |
|:---------------------------|---------------:|----------------:|-----------------:|---------:|
| page_rel                   |           42.9 |            47.1 |             40.5 |     92.6 |
| need_rel                   |           41.4 |            45.4 |             39.1 |     92.0 |
| need_relmax                |           41.8 |            45.4 |             39.7 |     92.4 |
| need_cov                   |           43.1 |            46.6 |             41.1 |     92.6 |
| elem_q_rel                 |           40.7 |            46.1 |             37.7 |     92.9 |
| elem_need_rel              |           38.2 |            38.8 |             37.8 |     90.0 |
| elem_need_relmax           |           38.2 |            38.8 |             37.8 |     89.8 |
| elem_cov_mod               |           41.4 |            46.1 |             38.7 |     93.1 |
| fact_rel+fill_q|plain      |           45.2 |            47.3 |             43.9 |     93.9 |
| fact_rel+fill_rel|plain    |           43.0 |            43.1 |             43.0 |     93.6 |
| fact_rel+fill_relmax|plain |           43.1 |            43.1 |             43.1 |     93.4 |
| fact_rel+fill_cov|plain    |           44.8 |            47.1 |             43.5 |     93.6 |
| fact_cov+fill_q|plain      |           44.8 |            47.3 |             43.4 |     94.1 |
| fact_cov+fill_rel|plain    |           42.6 |            42.8 |             42.5 |     93.8 |
| fact_cov+fill_relmax|plain |           42.8 |            42.8 |             42.7 |     93.6 |
| fact_cov+fill_cov|plain    |           44.6 |            47.1 |             43.1 |     93.8 |
| fact_rel+fill_q|full       |           45.3 |            47.1 |             44.3 |     94.0 |
| fact_rel+fill_rel|full     |           43.5 |            43.5 |             43.4 |     93.7 |
| fact_rel+fill_relmax|full  |           43.5 |            43.5 |             43.5 |     93.5 |
| fact_rel+fill_cov|full     |           45.0 |            46.8 |             43.9 |     93.7 |
| fact_cov+fill_q|full       |           45.1 |            47.1 |             43.9 |     94.2 |
| fact_cov+fill_rel|full     |           43.0 |            43.3 |             42.9 |     93.9 |
| fact_cov+fill_relmax|full  |           43.2 |            43.3 |             43.1 |     93.7 |
| fact_cov+fill_cov|full     |           44.8 |            46.8 |             43.7 |     93.9 |

### k = 3

| selector                   |   all (n=1176) |   m = 1 (n=425) |   m >= 2 (n=751) |   single |
|:---------------------------|---------------:|----------------:|-----------------:|---------:|
| page_rel                   |           28.6 |            31.5 |             26.9 |     90.2 |
| need_rel                   |           28.3 |            30.6 |             27.0 |     89.3 |
| need_relmax                |           29.3 |            30.6 |             28.5 |     89.6 |
| need_cov                   |           29.8 |            31.5 |             28.8 |     90.0 |
| elem_q_rel                 |           27.2 |            32.2 |             24.4 |     91.0 |
| elem_need_rel              |           26.9 |            29.9 |             25.2 |     87.3 |
| elem_need_relmax           |           26.8 |            29.9 |             25.0 |     86.6 |
| elem_cov_mod               |           27.0 |            31.8 |             24.4 |     90.3 |
| fact_rel+fill_q|plain      |           33.8 |            35.3 |             32.9 |     91.6 |
| fact_rel+fill_rel|plain    |           32.6 |            33.4 |             32.1 |     91.5 |
| fact_rel+fill_relmax|plain |           32.3 |            33.4 |             31.7 |     91.1 |
| fact_rel+fill_cov|plain    |           33.1 |            34.8 |             32.1 |     91.3 |
| fact_cov+fill_q|plain      |           33.4 |            35.1 |             32.5 |     91.8 |
| fact_cov+fill_rel|plain    |           32.2 |            33.2 |             31.7 |     91.7 |
| fact_cov+fill_relmax|plain |           32.1 |            33.2 |             31.4 |     91.3 |
| fact_cov+fill_cov|plain    |           32.7 |            34.6 |             31.6 |     91.5 |
| fact_rel+fill_q|full       |           34.4 |            35.5 |             33.7 |     91.6 |
| fact_rel+fill_rel|full     |           33.2 |            33.6 |             32.9 |     91.6 |
| fact_rel+fill_relmax|full  |           33.0 |            33.6 |             32.6 |     91.2 |
| fact_rel+fill_cov|full     |           34.0 |            34.8 |             33.6 |     91.4 |
| fact_cov+fill_q|full       |           34.1 |            35.3 |             33.4 |     91.8 |
| fact_cov+fill_rel|full     |           32.8 |            33.4 |             32.5 |     91.8 |
| fact_cov+fill_relmax|full  |           32.7 |            33.4 |             32.4 |     91.4 |
| fact_cov+fill_cov|full     |           33.7 |            34.6 |             33.2 |     91.6 |

### Paired, multi-page

| stratum   |   k | a                       | b                          |    n |   a % |   b % |   diff pp |    ci lo |   ci hi |   W |   L |        p |   changed % |
|:----------|----:|:------------------------|:---------------------------|-----:|------:|------:|----------:|---------:|--------:|----:|----:|---------:|------------:|
| all       |   3 | elem_cov_mod            | elem_need_relmax           | 1176 |  27   |  26.8 |     0.255 | -1.78    |  2.17   |  71 |  68 | 0.865    |       63.4  |
| m = 1     |   3 | elem_cov_mod            | elem_need_relmax           |  425 |  31.8 |  29.9 |     1.88  | -1.27    |  4.84   |  29 |  21 | 0.322    |       58.1  |
| m >= 2    |   3 | elem_cov_mod            | elem_need_relmax           |  751 |  24.4 |  25   |    -0.666 | -3.23    |  1.89   |  42 |  47 | 0.672    |       66.3  |
| all       |   5 | elem_cov_mod            | elem_need_relmax           | 1176 |  41.4 |  38.2 |     3.23  |  1.04    |  5.62   | 112 |  74 | 0.00651  |       83    |
| m = 1     |   5 | elem_cov_mod            | elem_need_relmax           |  425 |  46.1 |  38.8 |     7.29  |  3.73    | 10.9    |  48 |  17 | 0.000152 |       76.2  |
| m >= 2    |   5 | elem_cov_mod            | elem_need_relmax           |  751 |  38.7 |  37.8 |     0.932 | -1.78    |  3.74   |  64 |  57 | 0.586    |       86.8  |
| all       |   3 | elem_cov_mod            | elem_q_rel                 | 1176 |  27   |  27.2 |    -0.17  | -1.31    |  0.898  |  18 |  20 | 0.871    |       23.7  |
| m = 1     |   3 | elem_cov_mod            | elem_q_rel                 |  425 |  31.8 |  32.2 |    -0.471 | -1.73    |  0.901  |   3 |   5 | 0.727    |       13.9  |
| m >= 2    |   3 | elem_cov_mod            | elem_q_rel                 |  751 |  24.4 |  24.4 |     0     | -1.49    |  1.47   |  15 |  15 | 1        |       29.3  |
| all       |   5 | elem_cov_mod            | elem_q_rel                 | 1176 |  41.4 |  40.7 |     0.68  | -0.16    |  1.57   |  16 |   8 | 0.152    |       17.5  |
| m = 1     |   5 | elem_cov_mod            | elem_q_rel                 |  425 |  46.1 |  46.1 |     0     |  0       |  0      |   0 |   0 | 1        |        9.18 |
| m >= 2    |   5 | elem_cov_mod            | elem_q_rel                 |  751 |  38.7 |  37.7 |     1.07  | -0.267   |  2.43   |  16 |   8 | 0.152    |       22.2  |
| all       |   3 | fact_cov+fill_cov|full  | fact_cov+fill_q|full       | 1176 |  33.7 |  34.1 |    -0.425 | -1.06    |  0.17   |   4 |   9 | 0.267    |        9.69 |
| m = 1     |   3 | fact_cov+fill_cov|full  | fact_cov+fill_q|full       |  425 |  34.6 |  35.3 |    -0.706 | -1.82    |  0.236  |   1 |   4 | 0.375    |        6.35 |
| m >= 2    |   3 | fact_cov+fill_cov|full  | fact_cov+fill_q|full       |  751 |  33.2 |  33.4 |    -0.266 | -1.03    |  0.488  |   3 |   5 | 0.727    |       11.6  |
| all       |   5 | fact_cov+fill_cov|full  | fact_cov+fill_q|full       | 1176 |  44.8 |  45.1 |    -0.255 | -0.705   |  0.17   |   2 |   5 | 0.453    |       10.4  |
| m = 1     |   5 | fact_cov+fill_cov|full  | fact_cov+fill_q|full       |  425 |  46.8 |  47.1 |    -0.235 | -0.737   |  0      |   0 |   1 | 1        |        5.18 |
| m >= 2    |   5 | fact_cov+fill_cov|full  | fact_cov+fill_q|full       |  751 |  43.7 |  43.9 |    -0.266 | -0.931   |  0.386  |   2 |   4 | 0.688    |       13.3  |
| all       |   3 | fact_cov+fill_cov|full  | fact_cov+fill_relmax|full  | 1176 |  33.7 |  32.7 |     0.935 | -0.44    |  2.29   |  37 |  26 | 0.207    |       32.1  |
| m = 1     |   3 | fact_cov+fill_cov|full  | fact_cov+fill_relmax|full  |  425 |  34.6 |  33.4 |     1.18  | -1.6     |  3.9    |  17 |  12 | 0.458    |       34.4  |
| m >= 2    |   3 | fact_cov+fill_cov|full  | fact_cov+fill_relmax|full  |  751 |  33.2 |  32.4 |     0.799 | -0.785   |  2.33   |  20 |  14 | 0.392    |       30.8  |
| all       |   5 | fact_cov+fill_cov|full  | fact_cov+fill_relmax|full  | 1176 |  44.8 |  43.2 |     1.62  | -0.172   |  3.47   |  68 |  49 | 0.0957   |       64.7  |
| m = 1     |   5 | fact_cov+fill_cov|full  | fact_cov+fill_relmax|full  |  425 |  46.8 |  43.3 |     3.53  |  0.506   |  6.49   |  27 |  12 | 0.0237   |       63.8  |
| m >= 2    |   5 | fact_cov+fill_cov|full  | fact_cov+fill_relmax|full  |  751 |  43.7 |  43.1 |     0.533 | -1.87    |  2.75   |  41 |  37 | 0.734    |       65.2  |
| all       |   3 | fact_cov+fill_cov|plain | fact_cov+fill_q|plain      | 1176 |  32.7 |  33.4 |    -0.765 | -1.48    | -0.0952 |   3 |  12 | 0.0352   |       10.8  |
| m = 1     |   3 | fact_cov+fill_cov|plain | fact_cov+fill_q|plain      |  425 |  34.6 |  35.1 |    -0.471 | -1.67    |  0.674  |   2 |   4 | 0.688    |        8.24 |
| m >= 2    |   3 | fact_cov+fill_cov|plain | fact_cov+fill_q|plain      |  751 |  31.6 |  32.5 |    -0.932 | -1.85    | -0.141  |   1 |   8 | 0.0391   |       12.3  |
| all       |   5 | fact_cov+fill_cov|plain | fact_cov+fill_q|plain      | 1176 |  44.6 |  44.8 |    -0.255 | -0.705   |  0.17   |   2 |   5 | 0.453    |       11.6  |
| m = 1     |   5 | fact_cov+fill_cov|plain | fact_cov+fill_q|plain      |  425 |  47.1 |  47.3 |    -0.235 | -0.737   |  0      |   0 |   1 | 1        |        6.59 |
| m >= 2    |   5 | fact_cov+fill_cov|plain | fact_cov+fill_q|plain      |  751 |  43.1 |  43.4 |    -0.266 | -0.931   |  0.386  |   2 |   4 | 0.688    |       14.5  |
| all       |   3 | fact_cov+fill_cov|plain | fact_cov+fill_relmax|plain | 1176 |  32.7 |  32.1 |     0.595 | -0.845   |  2.03   |  37 |  30 | 0.464    |       35.3  |
| m = 1     |   3 | fact_cov+fill_cov|plain | fact_cov+fill_relmax|plain |  425 |  34.6 |  33.2 |     1.41  | -1.41    |  4.17   |  19 |  13 | 0.377    |       38.1  |
| m >= 2    |   3 | fact_cov+fill_cov|plain | fact_cov+fill_relmax|plain |  751 |  31.6 |  31.4 |     0.133 | -1.53    |  1.66   |  18 |  17 | 1        |       33.7  |
| all       |   5 | fact_cov+fill_cov|plain | fact_cov+fill_relmax|plain | 1176 |  44.6 |  42.8 |     1.79  | -0.00199 |  3.69   |  75 |  54 | 0.0778   |       67.7  |
| m = 1     |   5 | fact_cov+fill_cov|plain | fact_cov+fill_relmax|plain |  425 |  47.1 |  42.8 |     4.24  |  1.19    |  7.42   |  31 |  13 | 0.00956  |       64.7  |
| m >= 2    |   5 | fact_cov+fill_cov|plain | fact_cov+fill_relmax|plain |  751 |  43.1 |  42.7 |     0.399 | -1.93    |  2.74   |  44 |  41 | 0.828    |       69.4  |
| all       |   3 | fact_cov+fill_cov|plain | fact_rel+fill_q|plain      | 1176 |  32.7 |  33.8 |    -1.11  | -2.03    | -0.172  |   7 |  20 | 0.0192   |       17.9  |
| m = 1     |   3 | fact_cov+fill_cov|plain | fact_rel+fill_q|plain      |  425 |  34.6 |  35.3 |    -0.706 | -2.18    |  0.683  |   3 |   6 | 0.508    |       13.9  |
| m >= 2    |   3 | fact_cov+fill_cov|plain | fact_rel+fill_q|plain      |  751 |  31.6 |  32.9 |    -1.33  | -2.54    | -0.137  |   4 |  14 | 0.0309   |       20.2  |
| all       |   5 | fact_cov+fill_cov|plain | fact_rel+fill_q|plain      | 1176 |  44.6 |  45.2 |    -0.595 | -1.15    | -0.0722 |   2 |   9 | 0.0654   |       14.8  |
| m = 1     |   5 | fact_cov+fill_cov|plain | fact_rel+fill_q|plain      |  425 |  47.1 |  47.3 |    -0.235 | -0.737   |  0      |   0 |   1 | 1        |        8.71 |
| m >= 2    |   5 | fact_cov+fill_cov|plain | fact_rel+fill_q|plain      |  751 |  43.1 |  43.9 |    -0.799 | -1.6     |  0      |   2 |   8 | 0.109    |       18.2  |
| all       |   3 | fact_rel+fill_q|plain   | page_rel                   | 1176 |  33.8 |  28.6 |     5.19  |  2.84    |  7.47   | 112 |  51 | 2.01e-06 |       63.7  |
| m = 1     |   3 | fact_rel+fill_q|plain   | page_rel                   |  425 |  35.3 |  31.5 |     3.76  |  0       |  7.44   |  35 |  19 | 0.0402   |       59.1  |
| m >= 2    |   3 | fact_rel+fill_q|plain   | page_rel                   |  751 |  32.9 |  26.9 |     5.99  |  3.25    |  8.91   |  77 |  32 | 1.94e-05 |       66.3  |
| all       |   5 | fact_rel+fill_q|plain   | page_rel                   | 1176 |  45.2 |  42.9 |     2.3   |  0.0801  |  4.54   |  84 |  57 | 0.0282   |       71.3  |
| m = 1     |   5 | fact_rel+fill_q|plain   | page_rel                   |  425 |  47.3 |  47.1 |     0.235 | -2.86    |  3.44   |  20 |  19 | 1        |       67.5  |
| m >= 2    |   5 | fact_rel+fill_q|plain   | page_rel                   |  751 |  43.9 |  40.5 |     3.46  |  0.576   |  6.7    |  64 |  38 | 0.0129   |       73.5  |
| all       |   3 | need_cov                | need_relmax                | 1176 |  29.8 |  29.3 |     0.51  | -1.3     |  2.34   |  46 |  40 | 0.59     |       46.3  |
| m = 1     |   3 | need_cov                | need_relmax                |  425 |  31.5 |  30.6 |     0.941 | -1.5     |  3.27   |  14 |  10 | 0.541    |       38.6  |
| m >= 2    |   3 | need_cov                | need_relmax                |  751 |  28.8 |  28.5 |     0.266 | -2.03    |  2.59   |  32 |  30 | 0.899    |       50.6  |
| all       |   5 | need_cov                | need_relmax                | 1176 |  43.1 |  41.8 |     1.36  | -0.278   |  3.02   |  59 |  43 | 0.137    |       69.6  |
| m = 1     |   5 | need_cov                | need_relmax                |  425 |  46.6 |  45.4 |     1.18  | -1.14    |  3.52   |  16 |  11 | 0.442    |       55.8  |
| m >= 2    |   5 | need_cov                | need_relmax                |  751 |  41.1 |  39.7 |     1.46  | -0.793   |  3.76   |  43 |  32 | 0.248    |       77.4  |
| all       |   3 | need_cov                | page_rel                   | 1176 |  29.8 |  28.6 |     1.19  |  0.267   |  2.16   |  21 |   7 | 0.0125   |       15.8  |
| m = 1     |   3 | need_cov                | page_rel                   |  425 |  31.5 |  31.5 |     0     | -0.711   |  0.68   |   1 |   1 | 1        |        4.71 |
| m >= 2    |   3 | need_cov                | page_rel                   |  751 |  28.8 |  26.9 |     1.86  |  0.41    |  3.36   |  20 |   6 | 0.00936  |       22.1  |
| all       |   5 | need_cov                | page_rel                   | 1176 |  43.1 |  42.9 |     0.255 | -0.531   |  1.08   |  11 |   8 | 0.648    |       10.4  |
| m = 1     |   5 | need_cov                | page_rel                   |  425 |  46.6 |  47.1 |    -0.471 | -1.18    |  0      |   0 |   2 | 0.5      |        2.82 |
| m >= 2    |   5 | need_cov                | page_rel                   |  751 |  41.1 |  40.5 |     0.666 | -0.498   |  1.88   |  11 |   6 | 0.332    |       14.6  |
| all       |   3 | need_relmax             | page_rel                   | 1176 |  29.3 |  28.6 |     0.68  | -1.3     |  2.66   |  56 |  48 | 0.493    |       51.9  |
| m = 1     |   3 | need_relmax             | page_rel                   |  425 |  30.6 |  31.5 |    -0.941 | -3.26    |  1.43   |  10 |  14 | 0.541    |       39.1  |
| m >= 2    |   3 | need_relmax             | page_rel                   |  751 |  28.5 |  26.9 |     1.6   | -1.08    |  4.21   |  46 |  34 | 0.219    |       59.1  |
| all       |   5 | need_relmax             | page_rel                   | 1176 |  41.8 |  42.9 |    -1.11  | -2.92    |  0.57   |  50 |  63 | 0.259    |       70.2  |
| m = 1     |   5 | need_relmax             | page_rel                   |  425 |  45.4 |  47.1 |    -1.65  | -3.79    |  0.475  |   9 |  16 | 0.23     |       55.8  |
| m >= 2    |   5 | need_relmax             | page_rel                   |  751 |  39.7 |  40.5 |    -0.799 | -3.28    |  1.8    |  41 |  47 | 0.594    |       78.3  |

## mmlb v2_page_hyb

### k = 5

| selector                   |   all (n=310) |   m = 1 (n=104) |   m >= 2 (n=206) |   single |
|:---------------------------|--------------:|----------------:|-----------------:|---------:|
| page_rel                   |          53.5 |            51.0 |             54.9 |     87.4 |
| need_rel                   |          51.3 |            51.0 |             51.5 |     87.2 |
| need_relmax                |          54.2 |            51.0 |             55.8 |     87.9 |
| need_cov                   |          55.5 |            51.0 |             57.8 |     87.6 |
| elem_q_rel                 |          53.9 |            52.9 |             54.4 |     87.9 |
| elem_need_rel              |          47.1 |            47.1 |             47.1 |     83.7 |
| elem_need_relmax           |          48.4 |            47.1 |             49.0 |     83.4 |
| elem_cov_mod               |          56.8 |            53.8 |             58.3 |     88.7 |
| fact_rel+fill_q|plain      |          63.9 |            58.7 |             66.5 |     91.4 |
| fact_rel+fill_rel|plain    |          61.9 |            54.8 |             65.5 |     90.1 |
| fact_rel+fill_relmax|plain |          62.3 |            54.8 |             66.0 |     90.1 |
| fact_rel+fill_cov|plain    |          64.5 |            59.6 |             67.0 |     91.2 |
| fact_cov+fill_q|plain      |          62.9 |            58.7 |             65.0 |     91.4 |
| fact_cov+fill_rel|plain    |          61.0 |            54.8 |             64.1 |     90.1 |
| fact_cov+fill_relmax|plain |          61.3 |            54.8 |             64.6 |     90.1 |
| fact_cov+fill_cov|plain    |          63.5 |            59.6 |             65.5 |     91.2 |
| fact_rel+fill_q|full       |          65.5 |            60.6 |             68.0 |     90.7 |
| fact_rel+fill_rel|full     |          63.5 |            55.8 |             67.5 |     89.8 |
| fact_rel+fill_relmax|full  |          63.9 |            55.8 |             68.0 |     89.6 |
| fact_rel+fill_cov|full     |          66.1 |            61.5 |             68.4 |     90.5 |
| fact_cov+fill_q|full       |          64.5 |            60.6 |             66.5 |     90.7 |
| fact_cov+fill_rel|full     |          62.6 |            55.8 |             66.0 |     89.8 |
| fact_cov+fill_relmax|full  |          62.9 |            55.8 |             66.5 |     89.6 |
| fact_cov+fill_cov|full     |          65.2 |            61.5 |             67.0 |     90.5 |

### k = 3

| selector                   |   all (n=310) |   m = 1 (n=104) |   m >= 2 (n=206) |   single |
|:---------------------------|--------------:|----------------:|-----------------:|---------:|
| page_rel                   |          39.7 |            35.6 |             41.7 |     82.3 |
| need_rel                   |          35.2 |            30.8 |             37.4 |     83.7 |
| need_relmax                |          39.4 |            30.8 |             43.7 |     83.7 |
| need_cov                   |          40.3 |            34.6 |             43.2 |     83.0 |
| elem_q_rel                 |          38.7 |            36.5 |             39.8 |     84.1 |
| elem_need_rel              |          33.9 |            33.7 |             34.0 |     79.5 |
| elem_need_relmax           |          35.5 |            33.7 |             36.4 |     78.4 |
| elem_cov_mod               |          40.0 |            37.5 |             41.3 |     85.9 |
| fact_rel+fill_q|plain      |          51.6 |            41.3 |             56.8 |     88.1 |
| fact_rel+fill_rel|plain    |          50.6 |            40.4 |             55.8 |     87.4 |
| fact_rel+fill_relmax|plain |          51.0 |            40.4 |             56.3 |     87.0 |
| fact_rel+fill_cov|plain    |          51.9 |            42.3 |             56.8 |     87.6 |
| fact_cov+fill_q|plain      |          51.0 |            41.3 |             55.8 |     88.1 |
| fact_cov+fill_rel|plain    |          50.0 |            40.4 |             54.9 |     87.4 |
| fact_cov+fill_relmax|plain |          50.3 |            40.4 |             55.3 |     87.0 |
| fact_cov+fill_cov|plain    |          51.3 |            42.3 |             55.8 |     87.6 |
| fact_rel+fill_q|full       |          53.2 |            42.3 |             58.7 |     87.6 |
| fact_rel+fill_rel|full     |          50.3 |            40.4 |             55.3 |     87.4 |
| fact_rel+fill_relmax|full  |          50.3 |            40.4 |             55.3 |     87.0 |
| fact_rel+fill_cov|full     |          53.9 |            42.3 |             59.7 |     87.4 |
| fact_cov+fill_q|full       |          52.6 |            42.3 |             57.8 |     87.6 |
| fact_cov+fill_rel|full     |          49.7 |            40.4 |             54.4 |     87.4 |
| fact_cov+fill_relmax|full  |          49.7 |            40.4 |             54.4 |     87.0 |
| fact_cov+fill_cov|full     |          53.2 |            42.3 |             58.7 |     87.4 |

### Paired, multi-page

| stratum   |   k | a                       | b                          |   n |   a % |   b % |   diff pp |   ci lo |   ci hi |   W |   L |        p |   changed % |
|:----------|----:|:------------------------|:---------------------------|----:|------:|------:|----------:|--------:|--------:|----:|----:|---------:|------------:|
| all       |   3 | elem_cov_mod            | elem_need_relmax           | 310 |  40   |  35.5 |     4.52  |   0.348 |   8.97  |  28 |  14 | 0.0436   |       64.8  |
| m = 1     |   3 | elem_cov_mod            | elem_need_relmax           | 104 |  37.5 |  33.7 |     3.85  |  -1.82  |  10.4   |   6 |   2 | 0.289    |       55.8  |
| m >= 2    |   3 | elem_cov_mod            | elem_need_relmax           | 206 |  41.3 |  36.4 |     4.85  |  -0.976 |  10.7   |  22 |  12 | 0.121    |       69.4  |
| all       |   5 | elem_cov_mod            | elem_need_relmax           | 310 |  56.8 |  48.4 |     8.39  |   3.75  |  13.2   |  40 |  14 | 0.000535 |       81.6  |
| m = 1     |   5 | elem_cov_mod            | elem_need_relmax           | 104 |  53.8 |  47.1 |     6.73  |   0     |  14     |  11 |   4 | 0.118    |       79.8  |
| m >= 2    |   5 | elem_cov_mod            | elem_need_relmax           | 206 |  58.3 |  49   |     9.22  |   3.28  |  15.5   |  29 |  10 | 0.00338  |       82.5  |
| all       |   3 | elem_cov_mod            | elem_q_rel                 | 310 |  40   |  38.7 |     1.29  |  -1.58  |   4.05  |  12 |   8 | 0.503    |       22.6  |
| m = 1     |   3 | elem_cov_mod            | elem_q_rel                 | 104 |  37.5 |  36.5 |     0.962 |   0     |   3.06  |   1 |   0 | 1        |       10.6  |
| m >= 2    |   3 | elem_cov_mod            | elem_q_rel                 | 206 |  41.3 |  39.8 |     1.46  |  -2.79  |   5.91  |  11 |   8 | 0.648    |       28.6  |
| all       |   5 | elem_cov_mod            | elem_q_rel                 | 310 |  56.8 |  53.9 |     2.9   |   0.629 |   5.44  |  11 |   2 | 0.0225   |       17.4  |
| m = 1     |   5 | elem_cov_mod            | elem_q_rel                 | 104 |  53.8 |  52.9 |     0.962 |   0     |   3.06  |   1 |   0 | 1        |        6.73 |
| m >= 2    |   5 | elem_cov_mod            | elem_q_rel                 | 206 |  58.3 |  54.4 |     3.88  |   0.505 |   7.25  |  10 |   2 | 0.0386   |       22.8  |
| all       |   3 | fact_cov+fill_cov|full  | fact_cov+fill_q|full       | 310 |  53.2 |  52.6 |     0.645 |  -1.02  |   2.37  |   5 |   3 | 0.727    |       14.5  |
| m = 1     |   3 | fact_cov+fill_cov|full  | fact_cov+fill_q|full       | 104 |  42.3 |  42.3 |     0     |  -2.83  |   2.83  |   1 |   1 | 1        |       13.5  |
| m >= 2    |   3 | fact_cov+fill_cov|full  | fact_cov+fill_q|full       | 206 |  58.7 |  57.8 |     0.971 |  -1.3   |   3.26  |   4 |   2 | 0.688    |       15    |
| all       |   5 | fact_cov+fill_cov|full  | fact_cov+fill_q|full       | 310 |  65.2 |  64.5 |     0.645 |   0     |   1.72  |   2 |   0 | 0.5      |       14.2  |
| m = 1     |   5 | fact_cov+fill_cov|full  | fact_cov+fill_q|full       | 104 |  61.5 |  60.6 |     0.962 |   0     |   3.06  |   1 |   0 | 1        |        7.69 |
| m >= 2    |   5 | fact_cov+fill_cov|full  | fact_cov+fill_q|full       | 206 |  67   |  66.5 |     0.485 |   0     |   1.6   |   1 |   0 | 1        |       17.5  |
| all       |   3 | fact_cov+fill_cov|full  | fact_cov+fill_relmax|full  | 310 |  53.2 |  49.7 |     3.55  |   0.678 |   6.75  |  14 |   3 | 0.0127   |       35.8  |
| m = 1     |   3 | fact_cov+fill_cov|full  | fact_cov+fill_relmax|full  | 104 |  42.3 |  40.4 |     1.92  |  -1.89  |   6     |   3 |   1 | 0.625    |       37.5  |
| m >= 2    |   3 | fact_cov+fill_cov|full  | fact_cov+fill_relmax|full  | 206 |  58.7 |  54.4 |     4.37  |   0.467 |   8.76  |  11 |   2 | 0.0225   |       35    |
| all       |   5 | fact_cov+fill_cov|full  | fact_cov+fill_relmax|full  | 310 |  65.2 |  62.9 |     2.26  |  -1.01  |   5.71  |  17 |  10 | 0.248    |       68.7  |
| m = 1     |   5 | fact_cov+fill_cov|full  | fact_cov+fill_relmax|full  | 104 |  61.5 |  55.8 |     5.77  |   0     |  11.3   |   8 |   2 | 0.109    |       64.4  |
| m >= 2    |   5 | fact_cov+fill_cov|full  | fact_cov+fill_relmax|full  | 206 |  67   |  66.5 |     0.485 |  -3.88  |   4.76  |   9 |   8 | 1        |       70.9  |
| all       |   3 | fact_cov+fill_cov|plain | fact_cov+fill_q|plain      | 310 |  51.3 |  51   |     0.323 |  -1.52  |   2.28  |   4 |   3 | 1        |       13.5  |
| m = 1     |   3 | fact_cov+fill_cov|plain | fact_cov+fill_q|plain      | 104 |  42.3 |  41.3 |     0.962 |   0     |   3.06  |   1 |   0 | 1        |       10.6  |
| m >= 2    |   3 | fact_cov+fill_cov|plain | fact_cov+fill_q|plain      | 206 |  55.8 |  55.8 |     0     |  -2.56  |   2.6   |   3 |   3 | 1        |       15    |
| all       |   5 | fact_cov+fill_cov|plain | fact_cov+fill_q|plain      | 310 |  63.5 |  62.9 |     0.645 |   0     |   1.72  |   2 |   0 | 0.5      |       11.6  |
| m = 1     |   5 | fact_cov+fill_cov|plain | fact_cov+fill_q|plain      | 104 |  59.6 |  58.7 |     0.962 |   0     |   3.06  |   1 |   0 | 1        |        5.77 |
| m >= 2    |   5 | fact_cov+fill_cov|plain | fact_cov+fill_q|plain      | 206 |  65.5 |  65   |     0.485 |   0     |   1.6   |   1 |   0 | 1        |       14.6  |
| all       |   3 | fact_cov+fill_cov|plain | fact_cov+fill_relmax|plain | 310 |  51.3 |  50.3 |     0.968 |  -1.81  |   4.01  |  10 |   7 | 0.629    |       37.7  |
| m = 1     |   3 | fact_cov+fill_cov|plain | fact_cov+fill_relmax|plain | 104 |  42.3 |  40.4 |     1.92  |  -2.59  |   6.93  |   4 |   2 | 0.688    |       41.3  |
| m >= 2    |   3 | fact_cov+fill_cov|plain | fact_cov+fill_relmax|plain | 206 |  55.8 |  55.3 |     0.485 |  -3.23  |   4.55  |   6 |   5 | 1        |       35.9  |
| all       |   5 | fact_cov+fill_cov|plain | fact_cov+fill_relmax|plain | 310 |  63.5 |  61.3 |     2.26  |  -1.04  |   5.56  |  17 |  10 | 0.248    |       71.3  |
| m = 1     |   5 | fact_cov+fill_cov|plain | fact_cov+fill_relmax|plain | 104 |  59.6 |  54.8 |     4.81  |   0     |  10.1   |   7 |   2 | 0.18     |       68.3  |
| m >= 2    |   5 | fact_cov+fill_cov|plain | fact_cov+fill_relmax|plain | 206 |  65.5 |  64.6 |     0.971 |  -3.61  |   5.29  |  10 |   8 | 0.815    |       72.8  |
| all       |   3 | fact_cov+fill_cov|plain | fact_rel+fill_q|plain      | 310 |  51.3 |  51.6 |    -0.323 |  -2.66  |   2.03  |   5 |   6 | 1        |       19    |
| m = 1     |   3 | fact_cov+fill_cov|plain | fact_rel+fill_q|plain      | 104 |  42.3 |  41.3 |     0.962 |   0     |   3.06  |   1 |   0 | 1        |       15.4  |
| m >= 2    |   3 | fact_cov+fill_cov|plain | fact_rel+fill_q|plain      | 206 |  55.8 |  56.8 |    -0.971 |  -4.4   |   2.39  |   4 |   6 | 0.754    |       20.9  |
| all       |   5 | fact_cov+fill_cov|plain | fact_rel+fill_q|plain      | 310 |  63.5 |  63.9 |    -0.323 |  -1.45  |   0.692 |   2 |   3 | 1        |       14.5  |
| m = 1     |   5 | fact_cov+fill_cov|plain | fact_rel+fill_q|plain      | 104 |  59.6 |  58.7 |     0.962 |   0     |   3.06  |   1 |   0 | 1        |        7.69 |
| m >= 2    |   5 | fact_cov+fill_cov|plain | fact_rel+fill_q|plain      | 206 |  65.5 |  66.5 |    -0.971 |  -2.97  |   0.966 |   1 |   3 | 0.625    |       18    |
| all       |   3 | fact_rel+fill_q|plain   | page_rel                   | 310 |  51.6 |  39.7 |    11.9   |   7.05  |  16.8   |  49 |  12 | 1.97e-06 |       64.8  |
| m = 1     |   3 | fact_rel+fill_q|plain   | page_rel                   | 104 |  41.3 |  35.6 |     5.77  |  -0.909 |  12.1   |   9 |   3 | 0.146    |       61.5  |
| m >= 2    |   3 | fact_rel+fill_q|plain   | page_rel                   | 206 |  56.8 |  41.7 |    15     |   8.65  |  21.8   |  40 |   9 | 9.26e-06 |       66.5  |
| all       |   5 | fact_rel+fill_q|plain   | page_rel                   | 310 |  63.9 |  53.5 |    10.3   |   6.3   |  14.2   |  36 |   4 | 1.86e-07 |       64.8  |
| m = 1     |   5 | fact_rel+fill_q|plain   | page_rel                   | 104 |  58.7 |  51   |     7.69  |   2     |  13.5   |   9 |   1 | 0.0215   |       60.6  |
| m >= 2    |   5 | fact_rel+fill_q|plain   | page_rel                   | 206 |  66.5 |  54.9 |    11.7   |   6.8   |  16.7   |  27 |   3 | 8.43e-06 |       67    |
| all       |   3 | need_cov                | need_relmax                | 310 |  40.3 |  39.4 |     0.968 |  -2.52  |   4.76  |  17 |  14 | 0.72     |       51.3  |
| m = 1     |   3 | need_cov                | need_relmax                | 104 |  34.6 |  30.8 |     3.85  |   0     |   8.74  |   5 |   1 | 0.219    |       43.3  |
| m >= 2    |   3 | need_cov                | need_relmax                | 206 |  43.2 |  43.7 |    -0.485 |  -5.45  |   5     |  12 |  13 | 1        |       55.3  |
| all       |   5 | need_cov                | need_relmax                | 310 |  55.5 |  54.2 |     1.29  |  -1.99  |   4.79  |  17 |  13 | 0.585    |       63.9  |
| m = 1     |   5 | need_cov                | need_relmax                | 104 |  51   |  51   |     0     |  -4.67  |   4.63  |   3 |   3 | 1        |       56.7  |
| m >= 2    |   5 | need_cov                | need_relmax                | 206 |  57.8 |  55.8 |     1.94  |  -2.51  |   6.73  |  14 |  10 | 0.541    |       67.5  |
| all       |   3 | need_cov                | page_rel                   | 310 |  40.3 |  39.7 |     0.645 |  -1.67  |   2.95  |   8 |   6 | 0.791    |       20    |
| m = 1     |   3 | need_cov                | page_rel                   | 104 |  34.6 |  35.6 |    -0.962 |  -3.06  |   0     |   0 |   1 | 1        |        5.77 |
| m >= 2    |   3 | need_cov                | page_rel                   | 206 |  43.2 |  41.7 |     1.46  |  -1.95  |   4.93  |   8 |   5 | 0.581    |       27.2  |
| all       |   5 | need_cov                | page_rel                   | 310 |  55.5 |  53.5 |     1.94  |   0.633 |   3.54  |   6 |   0 | 0.0312   |       13.2  |
| m = 1     |   5 | need_cov                | page_rel                   | 104 |  51   |  51   |     0     |   0     |   0     |   0 |   0 | 1        |        3.85 |
| m >= 2    |   5 | need_cov                | page_rel                   | 206 |  57.8 |  54.9 |     2.91  |   0.971 |   5.26  |   6 |   0 | 0.0312   |       18    |
| all       |   3 | need_relmax             | page_rel                   | 310 |  39.4 |  39.7 |    -0.323 |  -4.78  |   3.95  |  21 |  22 | 1        |       56.1  |
| m = 1     |   3 | need_relmax             | page_rel                   | 104 |  30.8 |  35.6 |    -4.81  | -10.1   |   0     |   1 |   6 | 0.125    |       43.3  |
| m >= 2    |   3 | need_relmax             | page_rel                   | 206 |  43.7 |  41.7 |     1.94  |  -4.51  |   8.22  |  20 |  16 | 0.618    |       62.6  |
| all       |   5 | need_relmax             | page_rel                   | 310 |  54.2 |  53.5 |     0.645 |  -3.04  |   4.24  |  19 |  17 | 0.868    |       65.2  |
| m = 1     |   5 | need_relmax             | page_rel                   | 104 |  51   |  51   |     0     |  -4.63  |   4.67  |   3 |   3 | 1        |       56.7  |
| m >= 2    |   5 | need_relmax             | page_rel                   | 206 |  55.8 |  54.9 |     0.971 |  -4.11  |   5.94  |  16 |  14 | 0.856    |       69.4  |

## longdocurl v2_page_hyb

### k = 5

| selector                   |   all (n=1176) |   m = 1 (n=425) |   m >= 2 (n=751) |   single |
|:---------------------------|---------------:|----------------:|-----------------:|---------:|
| page_rel                   |           42.9 |            47.1 |             40.5 |     92.6 |
| need_rel                   |           41.4 |            45.4 |             39.1 |     92.0 |
| need_relmax                |           41.8 |            45.4 |             39.7 |     92.4 |
| need_cov                   |           43.1 |            46.6 |             41.1 |     92.6 |
| elem_q_rel                 |           40.7 |            46.1 |             37.7 |     92.9 |
| elem_need_rel              |           38.2 |            38.8 |             37.8 |     90.0 |
| elem_need_relmax           |           38.2 |            38.8 |             37.8 |     89.8 |
| elem_cov_mod               |           41.4 |            46.1 |             38.7 |     93.1 |
| fact_rel+fill_q|plain      |           46.9 |            49.4 |             45.4 |     94.2 |
| fact_rel+fill_rel|plain    |           45.1 |            45.4 |             44.9 |     94.0 |
| fact_rel+fill_relmax|plain |           45.3 |            45.4 |             45.3 |     94.0 |
| fact_rel+fill_cov|plain    |           46.7 |            49.4 |             45.1 |     94.1 |
| fact_cov+fill_q|plain      |           47.0 |            49.9 |             45.4 |     94.4 |
| fact_cov+fill_rel|plain    |           45.2 |            45.9 |             44.7 |     94.2 |
| fact_cov+fill_relmax|plain |           45.4 |            45.9 |             45.1 |     94.1 |
| fact_cov+fill_cov|plain    |           46.8 |            49.9 |             45.0 |     94.3 |
| fact_rel+fill_q|full       |           47.7 |            49.4 |             46.7 |     94.4 |
| fact_rel+fill_rel|full     |           45.9 |            46.1 |             45.8 |     94.1 |
| fact_rel+fill_relmax|full  |           46.1 |            46.1 |             46.1 |     94.0 |
| fact_rel+fill_cov|full     |           47.5 |            49.6 |             46.3 |     94.2 |
| fact_cov+fill_q|full       |           47.6 |            49.6 |             46.5 |     94.6 |
| fact_cov+fill_rel|full     |           45.8 |            46.4 |             45.5 |     94.3 |
| fact_cov+fill_relmax|full  |           46.0 |            46.4 |             45.8 |     94.2 |
| fact_cov+fill_cov|full     |           47.4 |            49.9 |             46.1 |     94.4 |

### k = 3

| selector                   |   all (n=1176) |   m = 1 (n=425) |   m >= 2 (n=751) |   single |
|:---------------------------|---------------:|----------------:|-----------------:|---------:|
| page_rel                   |           28.6 |            31.5 |             26.9 |     90.2 |
| need_rel                   |           28.3 |            30.6 |             27.0 |     89.3 |
| need_relmax                |           29.3 |            30.6 |             28.5 |     89.6 |
| need_cov                   |           29.8 |            31.5 |             28.8 |     90.0 |
| elem_q_rel                 |           27.2 |            32.2 |             24.4 |     91.0 |
| elem_need_rel              |           26.9 |            29.9 |             25.2 |     87.3 |
| elem_need_relmax           |           26.8 |            29.9 |             25.0 |     86.6 |
| elem_cov_mod               |           27.0 |            31.8 |             24.4 |     90.3 |
| fact_rel+fill_q|plain      |           34.9 |            36.2 |             34.2 |     92.8 |
| fact_rel+fill_rel|plain    |           34.0 |            35.1 |             33.4 |     92.3 |
| fact_rel+fill_relmax|plain |           34.0 |            35.1 |             33.4 |     92.1 |
| fact_rel+fill_cov|plain    |           34.4 |            35.8 |             33.6 |     92.6 |
| fact_cov+fill_q|plain      |           35.5 |            36.7 |             34.8 |     92.5 |
| fact_cov+fill_rel|plain    |           34.5 |            35.5 |             34.0 |     92.1 |
| fact_cov+fill_relmax|plain |           34.6 |            35.5 |             34.1 |     91.9 |
| fact_cov+fill_cov|plain    |           34.9 |            36.2 |             34.1 |     92.4 |
| fact_rel+fill_q|full       |           36.0 |            36.5 |             35.7 |     92.9 |
| fact_rel+fill_rel|full     |           35.1 |            35.5 |             34.9 |     92.3 |
| fact_rel+fill_relmax|full  |           35.0 |            35.5 |             34.8 |     92.1 |
| fact_rel+fill_cov|full     |           35.3 |            35.8 |             35.0 |     92.6 |
| fact_cov+fill_q|full       |           36.5 |            36.9 |             36.2 |     92.6 |
| fact_cov+fill_rel|full     |           35.6 |            36.0 |             35.4 |     92.1 |
| fact_cov+fill_relmax|full  |           35.6 |            36.0 |             35.4 |     91.9 |
| fact_cov+fill_cov|full     |           35.8 |            36.2 |             35.6 |     92.4 |

### Paired, multi-page

| stratum   |   k | a                       | b                          |    n |   a % |   b % |   diff pp |   ci lo |   ci hi |   W |   L |        p |   changed % |
|:----------|----:|:------------------------|:---------------------------|-----:|------:|------:|----------:|--------:|--------:|----:|----:|---------:|------------:|
| all       |   3 | elem_cov_mod            | elem_need_relmax           | 1176 |  27   |  26.8 |     0.255 |  -1.78  |   2.17  |  71 |  68 | 0.865    |       63.4  |
| m = 1     |   3 | elem_cov_mod            | elem_need_relmax           |  425 |  31.8 |  29.9 |     1.88  |  -1.27  |   4.84  |  29 |  21 | 0.322    |       58.1  |
| m >= 2    |   3 | elem_cov_mod            | elem_need_relmax           |  751 |  24.4 |  25   |    -0.666 |  -3.23  |   1.89  |  42 |  47 | 0.672    |       66.3  |
| all       |   5 | elem_cov_mod            | elem_need_relmax           | 1176 |  41.4 |  38.2 |     3.23  |   1.04  |   5.62  | 112 |  74 | 0.00651  |       83    |
| m = 1     |   5 | elem_cov_mod            | elem_need_relmax           |  425 |  46.1 |  38.8 |     7.29  |   3.73  |  10.9   |  48 |  17 | 0.000152 |       76.2  |
| m >= 2    |   5 | elem_cov_mod            | elem_need_relmax           |  751 |  38.7 |  37.8 |     0.932 |  -1.78  |   3.74  |  64 |  57 | 0.586    |       86.8  |
| all       |   3 | elem_cov_mod            | elem_q_rel                 | 1176 |  27   |  27.2 |    -0.17  |  -1.31  |   0.898 |  18 |  20 | 0.871    |       23.7  |
| m = 1     |   3 | elem_cov_mod            | elem_q_rel                 |  425 |  31.8 |  32.2 |    -0.471 |  -1.73  |   0.901 |   3 |   5 | 0.727    |       13.9  |
| m >= 2    |   3 | elem_cov_mod            | elem_q_rel                 |  751 |  24.4 |  24.4 |     0     |  -1.49  |   1.47  |  15 |  15 | 1        |       29.3  |
| all       |   5 | elem_cov_mod            | elem_q_rel                 | 1176 |  41.4 |  40.7 |     0.68  |  -0.16  |   1.57  |  16 |   8 | 0.152    |       17.5  |
| m = 1     |   5 | elem_cov_mod            | elem_q_rel                 |  425 |  46.1 |  46.1 |     0     |   0     |   0     |   0 |   0 | 1        |        9.18 |
| m >= 2    |   5 | elem_cov_mod            | elem_q_rel                 |  751 |  38.7 |  37.7 |     1.07  |  -0.267 |   2.43  |  16 |   8 | 0.152    |       22.2  |
| all       |   3 | fact_cov+fill_cov|full  | fact_cov+fill_q|full       | 1176 |  35.8 |  36.5 |    -0.68  |  -1.4   |   0     |   5 |  13 | 0.0963   |       10.2  |
| m = 1     |   3 | fact_cov+fill_cov|full  | fact_cov+fill_q|full       |  425 |  36.2 |  36.9 |    -0.706 |  -1.98  |   0.467 |   2 |   5 | 0.453    |        8.24 |
| m >= 2    |   3 | fact_cov+fill_cov|full  | fact_cov+fill_q|full       |  751 |  35.6 |  36.2 |    -0.666 |  -1.61  |   0.14  |   3 |   8 | 0.227    |       11.3  |
| all       |   5 | fact_cov+fill_cov|full  | fact_cov+fill_q|full       | 1176 |  47.4 |  47.6 |    -0.17  |  -0.659 |   0.329 |   3 |   5 | 0.727    |       11    |
| m = 1     |   5 | fact_cov+fill_cov|full  | fact_cov+fill_q|full       |  425 |  49.9 |  49.6 |     0.235 |   0     |   0.75  |   1 |   0 | 1        |        6.82 |
| m >= 2    |   5 | fact_cov+fill_cov|full  | fact_cov+fill_q|full       |  751 |  46.1 |  46.5 |    -0.399 |  -1.12  |   0.258 |   2 |   5 | 0.453    |       13.3  |
| all       |   3 | fact_cov+fill_cov|full  | fact_cov+fill_relmax|full  | 1176 |  35.8 |  35.6 |     0.17  |  -1.09  |   1.41  |  31 |  29 | 0.897    |       31.9  |
| m = 1     |   3 | fact_cov+fill_cov|full  | fact_cov+fill_relmax|full  |  425 |  36.2 |  36   |     0.235 |  -2.35  |   2.67  |  13 |  12 | 1        |       34.8  |
| m >= 2    |   3 | fact_cov+fill_cov|full  | fact_cov+fill_relmax|full  |  751 |  35.6 |  35.4 |     0.133 |  -1.41  |   1.68  |  18 |  17 | 1        |       30.2  |
| all       |   5 | fact_cov+fill_cov|full  | fact_cov+fill_relmax|full  | 1176 |  47.4 |  46   |     1.45  |  -0.256 |   3.23  |  61 |  44 | 0.118    |       62.8  |
| m = 1     |   5 | fact_cov+fill_cov|full  | fact_cov+fill_relmax|full  |  425 |  49.9 |  46.4 |     3.53  |   0.932 |   6.3   |  25 |  10 | 0.0167   |       64    |
| m >= 2    |   5 | fact_cov+fill_cov|full  | fact_cov+fill_relmax|full  |  751 |  46.1 |  45.8 |     0.266 |  -1.98  |   2.47  |  36 |  34 | 0.905    |       62.2  |
| all       |   3 | fact_cov+fill_cov|plain | fact_cov+fill_q|plain      | 1176 |  34.9 |  35.5 |    -0.595 |  -1.37  |   0.168 |   6 |  13 | 0.167    |       11.6  |
| m = 1     |   3 | fact_cov+fill_cov|plain | fact_cov+fill_q|plain      |  425 |  36.2 |  36.7 |    -0.471 |  -1.84  |   0.73  |   3 |   5 | 0.727    |        9.88 |
| m >= 2    |   3 | fact_cov+fill_cov|plain | fact_cov+fill_q|plain      |  751 |  34.1 |  34.8 |    -0.666 |  -1.67  |   0.244 |   3 |   8 | 0.227    |       12.5  |
| all       |   5 | fact_cov+fill_cov|plain | fact_cov+fill_q|plain      | 1176 |  46.8 |  47   |    -0.255 |  -0.751 |   0.257 |   3 |   6 | 0.508    |       12.2  |
| m = 1     |   5 | fact_cov+fill_cov|plain | fact_cov+fill_q|plain      |  425 |  49.9 |  49.9 |     0     |   0     |   0     |   0 |   0 | 1        |        8    |
| m >= 2    |   5 | fact_cov+fill_cov|plain | fact_cov+fill_q|plain      |  751 |  45   |  45.4 |    -0.399 |  -1.2   |   0.387 |   3 |   6 | 0.508    |       14.5  |
| all       |   3 | fact_cov+fill_cov|plain | fact_cov+fill_relmax|plain | 1176 |  34.9 |  34.6 |     0.255 |  -1.19  |   1.65  |  36 |  33 | 0.81     |       35.6  |
| m = 1     |   3 | fact_cov+fill_cov|plain | fact_cov+fill_relmax|plain |  425 |  36.2 |  35.5 |     0.706 |  -2.03  |   3.3   |  17 |  14 | 0.72     |       39.1  |
| m >= 2    |   3 | fact_cov+fill_cov|plain | fact_cov+fill_relmax|plain |  751 |  34.1 |  34.1 |     0     |  -1.6   |   1.54  |  19 |  19 | 1        |       33.7  |
| all       |   5 | fact_cov+fill_cov|plain | fact_cov+fill_relmax|plain | 1176 |  46.8 |  45.4 |     1.36  |  -0.471 |   3.21  |  66 |  50 | 0.163    |       65.6  |
| m = 1     |   5 | fact_cov+fill_cov|plain | fact_cov+fill_relmax|plain |  425 |  49.9 |  45.9 |     4     |   1.16  |   7.14  |  29 |  12 | 0.0115   |       65.4  |
| m >= 2    |   5 | fact_cov+fill_cov|plain | fact_cov+fill_relmax|plain |  751 |  45   |  45.1 |    -0.133 |  -2.43  |   2.04  |  37 |  38 | 1        |       65.8  |
| all       |   3 | fact_cov+fill_cov|plain | fact_rel+fill_q|plain      | 1176 |  34.9 |  34.9 |    -0.085 |  -0.974 |   0.828 |  15 |  16 | 1        |       19.5  |
| m = 1     |   3 | fact_cov+fill_cov|plain | fact_rel+fill_q|plain      |  425 |  36.2 |  36.2 |     0     |  -1.45  |   1.41  |   5 |   5 | 1        |       13.6  |
| m >= 2    |   3 | fact_cov+fill_cov|plain | fact_rel+fill_q|plain      |  751 |  34.1 |  34.2 |    -0.133 |  -1.32  |   0.994 |  10 |  11 | 1        |       22.8  |
| all       |   5 | fact_cov+fill_cov|plain | fact_rel+fill_q|plain      | 1176 |  46.8 |  46.9 |    -0.085 |  -0.8   |   0.625 |   8 |   9 | 1        |       15.6  |
| m = 1     |   5 | fact_cov+fill_cov|plain | fact_rel+fill_q|plain      |  425 |  49.9 |  49.4 |     0.471 |   0     |   1.23  |   2 |   0 | 0.5      |       10.1  |
| m >= 2    |   5 | fact_cov+fill_cov|plain | fact_rel+fill_q|plain      |  751 |  45   |  45.4 |    -0.399 |  -1.48  |   0.66  |   6 |   9 | 0.607    |       18.8  |
| all       |   3 | fact_rel+fill_q|plain   | page_rel                   | 1176 |  34.9 |  28.6 |     6.38  |   3.98  |   8.74  | 120 |  45 | 4.57e-09 |       62.1  |
| m = 1     |   3 | fact_rel+fill_q|plain   | page_rel                   |  425 |  36.2 |  31.5 |     4.71  |   0.928 |   8.56  |  37 |  17 | 0.00907  |       58.4  |
| m >= 2    |   3 | fact_rel+fill_q|plain   | page_rel                   |  751 |  34.2 |  26.9 |     7.32  |   4.31  |  10.5   |  83 |  28 | 1.68e-07 |       64.2  |
| all       |   5 | fact_rel+fill_q|plain   | page_rel                   | 1176 |  46.9 |  42.9 |     4     |   1.79  |   6.21  |  93 |  46 | 8.27e-05 |       70.3  |
| m = 1     |   5 | fact_rel+fill_q|plain   | page_rel                   |  425 |  49.4 |  47.1 |     2.35  |  -0.691 |   5.53  |  25 |  15 | 0.154    |       65.2  |
| m >= 2    |   5 | fact_rel+fill_q|plain   | page_rel                   |  751 |  45.4 |  40.5 |     4.93  |   2.03  |   8.16  |  68 |  31 | 0.000255 |       73.2  |
| all       |   3 | need_cov                | need_relmax                | 1176 |  29.8 |  29.3 |     0.51  |  -1.3   |   2.34  |  46 |  40 | 0.59     |       46.3  |
| m = 1     |   3 | need_cov                | need_relmax                |  425 |  31.5 |  30.6 |     0.941 |  -1.5   |   3.27  |  14 |  10 | 0.541    |       38.6  |
| m >= 2    |   3 | need_cov                | need_relmax                |  751 |  28.8 |  28.5 |     0.266 |  -2.03  |   2.59  |  32 |  30 | 0.899    |       50.6  |
| all       |   5 | need_cov                | need_relmax                | 1176 |  43.1 |  41.8 |     1.36  |  -0.278 |   3.02  |  59 |  43 | 0.137    |       69.6  |
| m = 1     |   5 | need_cov                | need_relmax                |  425 |  46.6 |  45.4 |     1.18  |  -1.14  |   3.52  |  16 |  11 | 0.442    |       55.8  |
| m >= 2    |   5 | need_cov                | need_relmax                |  751 |  41.1 |  39.7 |     1.46  |  -0.793 |   3.76  |  43 |  32 | 0.248    |       77.4  |
| all       |   3 | need_cov                | page_rel                   | 1176 |  29.8 |  28.6 |     1.19  |   0.267 |   2.16  |  21 |   7 | 0.0125   |       15.8  |
| m = 1     |   3 | need_cov                | page_rel                   |  425 |  31.5 |  31.5 |     0     |  -0.711 |   0.68  |   1 |   1 | 1        |        4.71 |
| m >= 2    |   3 | need_cov                | page_rel                   |  751 |  28.8 |  26.9 |     1.86  |   0.41  |   3.36  |  20 |   6 | 0.00936  |       22.1  |
| all       |   5 | need_cov                | page_rel                   | 1176 |  43.1 |  42.9 |     0.255 |  -0.531 |   1.08  |  11 |   8 | 0.648    |       10.4  |
| m = 1     |   5 | need_cov                | page_rel                   |  425 |  46.6 |  47.1 |    -0.471 |  -1.18  |   0     |   0 |   2 | 0.5      |        2.82 |
| m >= 2    |   5 | need_cov                | page_rel                   |  751 |  41.1 |  40.5 |     0.666 |  -0.498 |   1.88  |  11 |   6 | 0.332    |       14.6  |
| all       |   3 | need_relmax             | page_rel                   | 1176 |  29.3 |  28.6 |     0.68  |  -1.3   |   2.66  |  56 |  48 | 0.493    |       51.9  |
| m = 1     |   3 | need_relmax             | page_rel                   |  425 |  30.6 |  31.5 |    -0.941 |  -3.26  |   1.43  |  10 |  14 | 0.541    |       39.1  |
| m >= 2    |   3 | need_relmax             | page_rel                   |  751 |  28.5 |  26.9 |     1.6   |  -1.08  |   4.21  |  46 |  34 | 0.219    |       59.1  |
| all       |   5 | need_relmax             | page_rel                   | 1176 |  41.8 |  42.9 |    -1.11  |  -2.92  |   0.57  |  50 |  63 | 0.259    |       70.2  |
| m = 1     |   5 | need_relmax             | page_rel                   |  425 |  45.4 |  47.1 |    -1.65  |  -3.79  |   0.475 |   9 |  16 | 0.23     |       55.8  |
| m >= 2    |   5 | need_relmax             | page_rel                   |  751 |  39.7 |  40.5 |    -0.799 |  -3.28  |   1.8   |  41 |  47 | 0.594    |       78.3  |

