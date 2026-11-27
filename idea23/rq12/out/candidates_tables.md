# Candidate routes at matched page counts (written by rq12/report_candidates.py)

Every route is cut to the same number of unique pages per question: N = 5, 10, 20, or n = the number of pages the VLM read for that question. Inputs are v2_page_tab's (d3 needs, page text channel, table heading crops and rows bonus). No VLM call is involved.

## mmlb

Multi-page questions 310, single-page 453; mean n = 10.6 pages; median document length 30 pages.

### Candidate-complete recall (%), gold-page recall (%), single-page recall (%)

| route             |   multi complete N=5 |   multi complete N=10 |   multi complete N=n |   multi complete N=20 |   gold pages N=10 |   single N=10 |   gold pages N=n |   single N=n |
|:------------------|---------------------:|----------------------:|---------------------:|----------------------:|------------------:|--------------:|-----------------:|-------------:|
| colqwen           |                 51.3 |                  68.4 |                 70.3 |                  81.9 |              79.6 |          92.3 |             81.0 |         91.8 |
| colqwen_need_rrf  |                 48.1 |                  67.7 |                 69.4 |                  83.9 |              79.2 |          93.6 |             80.9 |         93.6 |
| pagetext          |                 53.5 |                  69.7 |                 70.6 |                  83.5 |              80.4 |          92.3 |             81.5 |         92.1 |
| pagetext_need_rrf |                 48.4 |                  69.4 |                 69.7 |                  86.1 |              80.1 |          92.5 |             81.0 |         93.2 |
| elem              |                 56.1 |                  72.9 |                 72.9 |                  86.8 |              82.1 |          95.1 |             82.7 |         94.9 |
| hybrid            |                 56.5 |                  71.9 |                 74.5 |                  86.5 |              82.4 |          94.5 |             83.9 |         94.3 |
| hybrid_pt         |                 56.1 |                  74.2 |                 75.8 |                  86.8 |              83.2 |          94.7 |             84.5 |         94.3 |
| hybrid3_pt        |                 54.8 |                  73.2 |                 75.5 |                  86.5 |              82.7 |          94.3 |             84.1 |         94.5 |

### Gold-page recall by native evidence form (%), N = n

| route             |   Chart (n=103) |   Figure (n=208) |   Layout (n=49) |   Table (n=195) |   Text (n=186) |   untagged (n=3) |
|:------------------|----------------:|-----------------:|----------------:|----------------:|---------------:|-----------------:|
| colqwen           |            88.3 |             80.3 |            87.8 |            73.8 |           83.3 |              100 |
| colqwen_need_rrf  |            88.3 |             79.3 |            87.8 |            75.9 |           81.7 |              100 |
| pagetext          |            86.4 |             80.3 |            87.8 |            77.4 |           82.3 |              100 |
| pagetext_need_rrf |            85.4 |             78.4 |            85.7 |            81   |           80.1 |              100 |
| elem              |            88.3 |             76   |            81.6 |            86.7 |           82.8 |              100 |
| hybrid            |            91.3 |             79.8 |            87.8 |            83.1 |           83.9 |              100 |
| hybrid_pt         |            90.3 |             79.8 |            87.8 |            85.1 |           84.9 |              100 |
| hybrid3_pt        |            88.3 |             80.3 |            87.8 |            85.1 |           83.9 |              100 |

### Candidate-complete recall by number of gold pages (%), N = n

| route             |   2 gold (n=235) |   3 gold (n=40) |   4-5 gold (n=35) |
|:------------------|-----------------:|----------------:|------------------:|
| colqwen           |             75.3 |            70   |              37.1 |
| colqwen_need_rrf  |             75.7 |            67.5 |              28.6 |
| pagetext          |             76.6 |            67.5 |              34.3 |
| pagetext_need_rrf |             75.7 |            67.5 |              31.4 |
| elem              |             82.6 |            55   |              28.6 |
| hybrid            |             82.6 |            62.5 |              34.3 |
| hybrid_pt         |             83.4 |            65   |              37.1 |
| hybrid3_pt        |             82.6 |            67.5 |              37.1 |

### Gold-page recall by native evidence form (%), N = 10

| route             |   Chart (n=103) |   Figure (n=208) |   Layout (n=49) |   Table (n=195) |   Text (n=186) |   untagged (n=3) |
|:------------------|----------------:|-----------------:|----------------:|----------------:|---------------:|-----------------:|
| colqwen           |            87.4 |             78.8 |            87.8 |            71.3 |           82.3 |              100 |
| colqwen_need_rrf  |            85.4 |             76.9 |            87.8 |            73.8 |           81.2 |              100 |
| pagetext          |            88.3 |             78.8 |            85.7 |            74.9 |           81.7 |              100 |
| pagetext_need_rrf |            85.4 |             77.4 |            85.7 |            79.5 |           79   |              100 |
| elem              |            89.3 |             76.4 |            81.6 |            85.1 |           81.2 |              100 |
| hybrid            |            90.3 |             78.4 |            83.7 |            82.1 |           82.3 |              100 |
| hybrid_pt         |            90.3 |             77.9 |            83.7 |            83.6 |           84.4 |              100 |
| hybrid3_pt        |            89.3 |             78.4 |            83.7 |            82.1 |           83.9 |              100 |

### Candidate-complete recall by number of gold pages (%), N = 10

| route             |   2 gold (n=235) |   3 gold (n=40) |   4-5 gold (n=35) |
|:------------------|-----------------:|----------------:|------------------:|
| colqwen           |             74.9 |            65   |              28.6 |
| colqwen_need_rrf  |             73.2 |            70   |              28.6 |
| pagetext          |             75.3 |            70   |              31.4 |
| pagetext_need_rrf |             74.9 |            70   |              31.4 |
| elem              |             82.1 |            57.5 |              28.6 |
| hybrid            |             80   |            57.5 |              34.3 |
| hybrid_pt         |             81.7 |            62.5 |              37.1 |
| hybrid3_pt        |             80   |            65   |              37.1 |

### Paired, multi-page candidate-complete recall

| a                 | b        | N   |   n |   a % |   b % |   diff pp |   ci lo |   ci hi |   W |   L |       p |   dev diff |   test diff |
|:------------------|:---------|:----|----:|------:|------:|----------:|--------:|--------:|----:|----:|--------:|-----------:|------------:|
| elem              | pagetext | 10  | 310 |  72.9 |  69.7 |     3.23  |  -1.44  |    7.84 |  25 |  15 | 0.154   |       6.25 |       1.87  |
| elem              | pagetext | n   | 310 |  72.9 |  70.6 |     2.26  |  -2.49  |    6.91 |  26 |  19 | 0.371   |       3.12 |       1.87  |
| elem              | colqwen  | 10  | 310 |  72.9 |  68.4 |     4.52  |  -0.685 |    9.51 |  29 |  15 | 0.0488  |       5.21 |       4.21  |
| elem              | colqwen  | n   | 310 |  72.9 |  70.3 |     2.58  |  -2.64  |    7.33 |  27 |  19 | 0.302   |       3.12 |       2.34  |
| pagetext          | colqwen  | 10  | 310 |  69.7 |  68.4 |     1.29  |  -1.61  |    4.08 |  11 |   7 | 0.481   |      -1.04 |       2.34  |
| pagetext          | colqwen  | n   | 310 |  70.6 |  70.3 |     0.323 |  -2.54  |    2.89 |   9 |   8 | 1       |       0    |       0.467 |
| hybrid_pt         | pagetext | 10  | 310 |  74.2 |  69.7 |     4.52  |   1.08  |    7.75 |  19 |   5 | 0.00661 |       6.25 |       3.74  |
| hybrid_pt         | pagetext | n   | 310 |  75.8 |  70.6 |     5.16  |   1.29  |    8.7  |  23 |   7 | 0.00522 |       5.21 |       5.14  |
| hybrid_pt         | elem     | 10  | 310 |  74.2 |  72.9 |     1.29  |  -1.25  |    3.81 |  10 |   6 | 0.454   |       0    |       1.87  |
| hybrid_pt         | elem     | n   | 310 |  75.8 |  72.9 |     2.9   |   0     |    5.75 |  15 |   6 | 0.0784  |       2.08 |       3.27  |
| hybrid            | colqwen  | 10  | 310 |  71.9 |  68.4 |     3.55  |   0     |    7.19 |  20 |   9 | 0.0614  |       3.12 |       3.74  |
| hybrid            | colqwen  | n   | 310 |  74.5 |  70.3 |     4.19  |   0     |    8.2  |  23 |  10 | 0.0351  |       5.21 |       3.74  |
| hybrid3_pt        | pagetext | 10  | 310 |  73.2 |  69.7 |     3.55  |   0.687 |    6.31 |  16 |   5 | 0.0266  |       5.21 |       2.8   |
| hybrid3_pt        | pagetext | n   | 310 |  75.5 |  70.6 |     4.84  |   1     |    8.5  |  22 |   7 | 0.00813 |       4.17 |       5.14  |
| pagetext_need_rrf | pagetext | 10  | 310 |  69.4 |  69.7 |    -0.323 |  -3.64  |    2.79 |  11 |  12 | 1       |       2.08 |      -1.4   |
| pagetext_need_rrf | pagetext | n   | 310 |  69.7 |  70.6 |    -0.968 |  -3.82  |    1.69 |   9 |  12 | 0.664   |       0    |      -1.4   |
| colqwen_need_rrf  | colqwen  | 10  | 310 |  67.7 |  68.4 |    -0.645 |  -3.6   |    2.15 |   9 |  11 | 0.824   |      -1.04 |      -0.467 |
| colqwen_need_rrf  | colqwen  | n   | 310 |  69.4 |  70.3 |    -0.968 |  -3.91  |    1.9  |   9 |  12 | 0.664   |       0    |      -1.4   |

## longdocurl

Multi-page questions 1176, single-page 1091; mean n = 12.2 pages; median document length 84 pages.

### Candidate-complete recall (%), gold-page recall (%), single-page recall (%)

| route             |   multi complete N=5 |   multi complete N=10 |   multi complete N=n |   multi complete N=20 |   gold pages N=10 |   single N=10 |   gold pages N=n |   single N=n |
|:------------------|---------------------:|----------------------:|---------------------:|----------------------:|------------------:|--------------:|-----------------:|-------------:|
| colqwen           |                 42.2 |                  58.6 |                 62.8 |                  74.0 |              76.2 |          95.1 |             79.5 |         96.2 |
| colqwen_need_rrf  |                 39.7 |                  56.3 |                 61.1 |                  72.2 |              74.9 |          95.1 |             78.7 |         95.6 |
| pagetext          |                 42.9 |                  60.5 |                 64.2 |                  74.1 |              77.3 |          95.6 |             80.1 |         96.3 |
| pagetext_need_rrf |                 39.9 |                  57.1 |                 61.8 |                  72.7 |              75.4 |          95.0 |             79.2 |         95.8 |
| elem              |                 39.1 |                  55.3 |                 58.4 |                  71.3 |              75.0 |          95.3 |             77.4 |         95.6 |
| hybrid            |                 42.2 |                  58.2 |                 64.2 |                  74.1 |              76.7 |          95.8 |             80.7 |         96.5 |
| hybrid_pt         |                 41.9 |                  59.4 |                 64.6 |                  74.1 |              77.5 |          95.5 |             81.1 |         96.4 |
| hybrid3_pt        |                 42.3 |                  59.1 |                 64.2 |                  74.2 |              77.1 |          95.3 |             80.9 |         96.3 |

### Gold-page recall by native evidence form (%), N = n

| route             |   Figure (n=289) |   Layout (n=628) |   Table (n=494) |   Text (n=1323) |
|:------------------|-----------------:|-----------------:|----------------:|----------------:|
| colqwen           |             80.3 |             70.9 |            83.6 |            81.9 |
| colqwen_need_rrf  |             79.9 |             70.2 |            83.4 |            80.7 |
| pagetext          |             80.3 |             71.7 |            85.6 |            82   |
| pagetext_need_rrf |             79.6 |             72.3 |            84.2 |            80.6 |
| elem              |             77.5 |             68   |            85.8 |            78.7 |
| hybrid            |             79.9 |             72.8 |            86.8 |            82.4 |
| hybrid_pt         |             79.2 |             73.4 |            88.3 |            82.5 |
| hybrid3_pt        |             79.6 |             73.4 |            87.9 |            82.2 |

### Candidate-complete recall by number of gold pages (%), N = n

| route             |   2 gold (n=904) |   3 gold (n=183) |   4-5 gold (n=89) |
|:------------------|-----------------:|-----------------:|------------------:|
| colqwen           |             68   |             50.8 |              33.7 |
| colqwen_need_rrf  |             66.3 |             47.5 |              36   |
| pagetext          |             70   |             47   |              40.4 |
| pagetext_need_rrf |             67.3 |             46.4 |              38.2 |
| elem              |             64.8 |             40.4 |              30.3 |
| hybrid            |             69.1 |             51.9 |              39.3 |
| hybrid_pt         |             70   |             49.2 |              41.6 |
| hybrid3_pt        |             70.2 |             47.5 |              37.1 |

### Gold-page recall by native evidence form (%), N = 10

| route             |   Figure (n=289) |   Layout (n=628) |   Table (n=494) |   Text (n=1323) |
|:------------------|-----------------:|-----------------:|----------------:|----------------:|
| colqwen           |             76.8 |             65.9 |            81.6 |            78.9 |
| colqwen_need_rrf  |             77.2 |             65.4 |            79.8 |            77   |
| pagetext          |             75.8 |             68.3 |            83.4 |            79.6 |
| pagetext_need_rrf |             73.7 |             68.2 |            80.8 |            77.2 |
| elem              |             72.3 |             65.8 |            82.6 |            77.2 |
| hybrid            |             75.8 |             66.6 |            83.2 |            79.4 |
| hybrid_pt         |             75.8 |             68.5 |            84.8 |            79.4 |
| hybrid3_pt        |             76.1 |             68.3 |            83.6 |            79.1 |

### Candidate-complete recall by number of gold pages (%), N = 10

| route             |   2 gold (n=904) |   3 gold (n=183) |   4-5 gold (n=89) |
|:------------------|-----------------:|-----------------:|------------------:|
| colqwen           |             64.5 |             43.2 |              30.3 |
| colqwen_need_rrf  |             62.4 |             39.3 |              29.2 |
| pagetext          |             66.4 |             43.2 |              36   |
| pagetext_need_rrf |             63.1 |             38.8 |              33.7 |
| elem              |             61.5 |             38.3 |              27   |
| hybrid            |             64   |             42.6 |              30.3 |
| hybrid_pt         |             65.7 |             41.5 |              32.6 |
| hybrid3_pt        |             65.7 |             38.8 |              33.7 |

### Paired, multi-page candidate-complete recall

| a                 | b        | N   |    n |   a % |   b % |   diff pp |    ci lo |   ci hi |   W |   L |        p |   dev diff |   test diff |
|:------------------|:---------|:----|-----:|------:|------:|----------:|---------:|--------:|----:|----:|---------:|-----------:|------------:|
| elem              | pagetext | 10  | 1176 |  55.3 |  60.5 |    -5.19  | -7.57    | -3.05   |  44 | 105 | 6.26e-07 |     -5.29  |      -5.13  |
| elem              | pagetext | n   | 1176 |  58.4 |  64.2 |    -5.78  | -8.27    | -3.52   |  48 | 116 | 1.12e-07 |     -7.56  |      -4.88  |
| elem              | colqwen  | 10  | 1176 |  55.3 |  58.6 |    -3.32  | -5.83    | -0.838  |  64 | 103 | 0.00316  |     -2.02  |      -3.98  |
| elem              | colqwen  | n   | 1176 |  58.4 |  62.8 |    -4.34  | -6.96    | -1.87   |  63 | 114 | 0.000155 |     -4.28  |      -4.36  |
| pagetext          | colqwen  | 10  | 1176 |  60.5 |  58.6 |     1.87  |  0.335   |  3.59   |  49 |  27 | 0.0154   |      3.27  |       1.16  |
| pagetext          | colqwen  | n   | 1176 |  64.2 |  62.8 |     1.45  | -0.00198 |  2.99   |  44 |  27 | 0.0568   |      3.27  |       0.513 |
| hybrid_pt         | pagetext | 10  | 1176 |  59.4 |  60.5 |    -1.02  | -2.36    |  0.359  |  25 |  37 | 0.162    |     -1.01  |      -1.03  |
| hybrid_pt         | pagetext | n   | 1176 |  64.6 |  64.2 |     0.425 | -1.15    |  1.92   |  38 |  33 | 0.635    |     -0.756 |       1.03  |
| hybrid_pt         | elem     | 10  | 1176 |  59.4 |  55.3 |     4.17  |  2.43    |  6.08   |  80 |  31 | 3.68e-06 |      4.28  |       4.11  |
| hybrid_pt         | elem     | n   | 1176 |  64.6 |  58.4 |     6.21  |  4.29    |  8.21   |  93 |  20 | 1.93e-12 |      6.8   |       5.91  |
| hybrid            | colqwen  | 10  | 1176 |  58.2 |  58.6 |    -0.425 | -1.99    |  1.21   |  34 |  39 | 0.64     |      0.504 |      -0.899 |
| hybrid            | colqwen  | n   | 1176 |  64.2 |  62.8 |     1.45  |  0       |  2.92   |  48 |  31 | 0.0712   |      0     |       2.18  |
| hybrid3_pt        | pagetext | 10  | 1176 |  59.1 |  60.5 |    -1.36  | -2.8     |  0.0824 |  25 |  41 | 0.064    |     -1.26  |      -1.41  |
| hybrid3_pt        | pagetext | n   | 1176 |  64.2 |  64.2 |     0     | -1.53    |  1.55   |  34 |  34 | 1        |     -2.02  |       1.03  |
| pagetext_need_rrf | pagetext | 10  | 1176 |  57.1 |  60.5 |    -3.4   | -4.94    | -1.94   |  25 |  65 | 2.97e-05 |     -2.77  |      -3.72  |
| pagetext_need_rrf | pagetext | n   | 1176 |  61.8 |  64.2 |    -2.38  | -3.8     | -0.93   |  22 |  50 | 0.00129  |     -4.28  |      -1.41  |
| colqwen_need_rrf  | colqwen  | 10  | 1176 |  56.3 |  58.6 |    -2.3   | -4.05    | -0.545  |  40 |  67 | 0.0116   |     -0.756 |      -3.08  |
| colqwen_need_rrf  | colqwen  | n   | 1176 |  61.1 |  62.8 |    -1.7   | -3.31    | -0.0862 |  34 |  54 | 0.0422   |     -1.01  |      -2.05  |

