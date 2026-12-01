# P1.2 on longdocurl: v2_page_hyb against v2_page_tab_nr (written by rq12/report_p12.py)

- v2_page_hyb: 11,771 visual tokens per question shown to the VLM, 2267 questions with facts, 3.2 facts per question with facts
- v2_page_tab_nr: 11,768 visual tokens per question shown to the VLM, 2266 questions with facts, 3.3 facts per question with facts
- v2_page_hyb: candidate-complete 64.6% (multi), 96.4% (single)
- v2_page_tab_nr: candidate-complete 58.4% (multi), 95.6% (single)

## Complete-evidence recall, same selector on both candidate sets

| selector              |   k | set     |    n |   v2_page_hyb % |   v2_page_tab_nr % |   diff pp |   ci lo |   ci hi |   W |   L |       p |   dev diff |   test diff |
|:----------------------|----:|:--------|-----:|----------------:|-------------------:|----------:|--------:|--------:|----:|----:|--------:|-----------:|------------:|
| topk                  |   5 | multi   | 1176 |            42.9 |               42.9 |     0     |   0     |    0    |   0 |   0 | 1       |       0    |       0     |
| topk                  |   5 | control | 1091 |            92.6 |               92.6 |     0     |   0     |    0    |   0 |   0 | 1       |       0    |       0     |
| topk                  |   3 | multi   | 1176 |            28.6 |               28.6 |     0     |   0     |    0    |   0 |   0 | 1       |       0    |       0     |
| topk                  |   3 | control | 1091 |            90.2 |               90.2 |     0     |   0     |    0    |   0 |   0 | 1       |       0    |       0     |
| coverage              |   5 | multi   | 1176 |            43.1 |               43.1 |     0     |   0     |    0    |   0 |   0 | 1       |       0    |       0     |
| coverage              |   5 | control | 1091 |            92.6 |               92.6 |     0     |   0     |    0    |   0 |   0 | 1       |       0    |       0     |
| coverage              |   3 | multi   | 1176 |            29.8 |               29.8 |     0     |   0     |    0    |   0 |   0 | 1       |       0    |       0     |
| coverage              |   3 | control | 1091 |            90   |               90   |     0     |   0     |    0    |   0 |   0 | 1       |       0    |       0     |
| elem_coverage_mod     |   5 | multi   | 1176 |            41.4 |               41.4 |     0     |   0     |    0    |   0 |   0 | 1       |       0    |       0     |
| elem_coverage_mod     |   5 | control | 1091 |            93.1 |               93.1 |     0     |   0     |    0    |   0 |   0 | 1       |       0    |       0     |
| elem_coverage_mod     |   3 | multi   | 1176 |            27   |               27   |     0     |   0     |    0    |   0 |   0 | 1       |       0    |       0     |
| elem_coverage_mod     |   3 | control | 1091 |            90.3 |               90.3 |     0     |   0     |    0    |   0 |   0 | 1       |       0    |       0     |
| evidence              |   5 | multi   | 1176 |            46.8 |               44.6 |     2.21  |   0.777 |    3.71 |  54 |  28 | 0.00544 |       3.02 |       1.8   |
| evidence              |   5 | control | 1091 |            94.3 |               93.8 |     0.55  |  -0.267 |    1.46 |  13 |   7 | 0.263   |       1.62 |       0     |
| evidence              |   3 | multi   | 1176 |            34.9 |               32.7 |     2.21  |   0.867 |    3.62 |  52 |  26 | 0.00433 |       2.77 |       1.93  |
| evidence              |   3 | control | 1091 |            92.4 |               91.5 |     0.917 |  -0.184 |    2.03 |  22 |  12 | 0.121   |       2.43 |       0.139 |
| evidence_cont         |   5 | multi   | 1176 |            47.2 |               44.9 |     2.3   |   0.856 |    3.82 |  56 |  29 | 0.00451 |       3.02 |       1.93  |
| evidence_cont         |   5 | control | 1091 |            94.2 |               93.7 |     0.55  |  -0.267 |    1.46 |  13 |   7 | 0.263   |       1.62 |       0     |
| evidence_cont         |   3 | multi   | 1176 |            35.3 |               33.2 |     2.13  |   0.77  |    3.5  |  52 |  27 | 0.00655 |       2.77 |       1.8   |
| evidence_cont         |   3 | control | 1091 |            92.3 |               91.4 |     0.917 |  -0.187 |    2.05 |  23 |  13 | 0.132   |       2.16 |       0.277 |
| evidence_cont_tab0.25 |   5 | multi   | 1176 |            47.4 |               44.8 |     2.64  |   1.2   |    4.15 |  59 |  28 | 0.00117 |       3.27 |       2.31  |
| evidence_cont_tab0.25 |   5 | control | 1091 |            94.4 |               93.9 |     0.55  |  -0.267 |    1.46 |  13 |   7 | 0.263   |       1.62 |       0     |
| evidence_cont_tab0.25 |   3 | multi   | 1176 |            35.8 |               33.7 |     2.13  |   0.772 |    3.43 |  55 |  30 | 0.00884 |       2.52 |       1.93  |
| evidence_cont_tab0.25 |   3 | control | 1091 |            92.4 |               91.6 |     0.825 |  -0.269 |    1.93 |  22 |  13 | 0.175   |       2.16 |       0.139 |

## Reader accuracy on the multi-page questions, k = 5 (cached answers)

| reader               | selector              |   v2_page_hyb % |   v2_page_tab_nr % |   W |   L |     p |
|:---------------------|:----------------------|----------------:|-------------------:|----:|----:|------:|
| reader_qwen3vl8b     | evidence              |            61.6 |               61.6 |  25 |  25 | 1     |
| reader_qwen3vl8b     | evidence_cont_tab0.25 |            61.9 |               61.7 |  28 |  26 | 0.892 |
| reader_cot_qwen3vl8b | evidence              |            62.5 |               63.1 |  33 |  40 | 0.483 |
| reader_cot_qwen3vl8b | evidence_cont_tab0.25 |            62.7 |               62.6 |  39 |  38 | 1     |

