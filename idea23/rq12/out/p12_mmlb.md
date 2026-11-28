# P1.2 on mmlb: v2_page_hyb against v2_page_tab_nr (written by rq12/report_p12.py)

- v2_page_hyb: 10,270 visual tokens per question shown to the VLM, 753 questions with facts, 2.4 facts per question with facts
- v2_page_tab_nr: 10,270 visual tokens per question shown to the VLM, 752 questions with facts, 2.4 facts per question with facts
- v2_page_hyb: candidate-complete 75.8% (multi), 94.3% (single)
- v2_page_tab_nr: candidate-complete 72.9% (multi), 94.9% (single)

## Complete-evidence recall, same selector on both candidate sets

| selector              |   k | set     |   n |   v2_page_hyb % |   v2_page_tab_nr % |   diff pp |   ci lo |   ci hi |   W |   L |     p |   dev diff |   test diff |
|:----------------------|----:|:--------|----:|----------------:|-------------------:|----------:|--------:|--------:|----:|----:|------:|-----------:|------------:|
| topk                  |   5 | multi   | 310 |            53.5 |               53.5 |     0     |    0    |   0     |   0 |   0 | 1     |      0     |       0     |
| topk                  |   5 | control | 453 |            87.4 |               87.4 |     0     |    0    |   0     |   0 |   0 | 1     |      0     |       0     |
| topk                  |   3 | multi   | 310 |            39.7 |               39.7 |     0     |    0    |   0     |   0 |   0 | 1     |      0     |       0     |
| topk                  |   3 | control | 453 |            82.3 |               82.3 |     0     |    0    |   0     |   0 |   0 | 1     |      0     |       0     |
| coverage              |   5 | multi   | 310 |            55.5 |               55.5 |     0     |    0    |   0     |   0 |   0 | 1     |      0     |       0     |
| coverage              |   5 | control | 453 |            87.6 |               87.6 |     0     |    0    |   0     |   0 |   0 | 1     |      0     |       0     |
| coverage              |   3 | multi   | 310 |            40.3 |               40.3 |     0     |    0    |   0     |   0 |   0 | 1     |      0     |       0     |
| coverage              |   3 | control | 453 |            83   |               83   |     0     |    0    |   0     |   0 |   0 | 1     |      0     |       0     |
| elem_coverage_mod     |   5 | multi   | 310 |            56.8 |               56.8 |     0     |    0    |   0     |   0 |   0 | 1     |      0     |       0     |
| elem_coverage_mod     |   5 | control | 453 |            88.7 |               88.7 |     0     |    0    |   0     |   0 |   0 | 1     |      0     |       0     |
| elem_coverage_mod     |   3 | multi   | 310 |            40   |               40   |     0     |    0    |   0     |   0 |   0 | 1     |      0     |       0     |
| elem_coverage_mod     |   3 | control | 453 |            85.9 |               85.9 |     0     |    0    |   0     |   0 |   0 | 1     |      0     |       0     |
| evidence              |   5 | multi   | 310 |            63.5 |               62.9 |     0.645 |   -1.66 |   3.01  |   8 |   6 | 0.791 |      1.04  |       0.467 |
| evidence              |   5 | control | 453 |            91.2 |               91.2 |     0     |   -1.49 |   1.55  |   6 |   6 | 1     |      0.649 |      -0.334 |
| evidence              |   3 | multi   | 310 |            51.3 |               52.9 |    -1.61  |   -4.75 |   1.5   |  10 |  15 | 0.424 |     -1.04  |      -1.87  |
| evidence              |   3 | control | 453 |            87.6 |               89   |    -1.32  |   -3.16 |   0.458 |   8 |  14 | 0.286 |      0     |      -2.01  |
| evidence_cont         |   5 | multi   | 310 |            64.8 |               64.2 |     0.645 |   -1.66 |   3.01  |   8 |   6 | 0.791 |      1.04  |       0.467 |
| evidence_cont         |   5 | control | 453 |            91.2 |               91.2 |     0     |   -1.49 |   1.55  |   6 |   6 | 1     |      0.649 |      -0.334 |
| evidence_cont         |   3 | multi   | 310 |            52.6 |               54.5 |    -1.94  |   -5.09 |   1.25  |  10 |  16 | 0.327 |     -1.04  |      -2.34  |
| evidence_cont         |   3 | control | 453 |            87.6 |               89   |    -1.32  |   -3.16 |   0.458 |   8 |  14 | 0.286 |      0     |      -2.01  |
| evidence_cont_tab0.25 |   5 | multi   | 310 |            65.2 |               64.5 |     0.645 |   -1.66 |   3.01  |   8 |   6 | 0.791 |      1.04  |       0.467 |
| evidence_cont_tab0.25 |   5 | control | 453 |            90.5 |               90.9 |    -0.442 |   -2.03 |   1.24  |   6 |   8 | 0.791 |      0.649 |      -1     |
| evidence_cont_tab0.25 |   3 | multi   | 310 |            53.2 |               54.8 |    -1.61  |   -4.71 |   1.52  |  11 |  16 | 0.442 |      0     |      -2.34  |
| evidence_cont_tab0.25 |   3 | control | 453 |            87.4 |               88.5 |    -1.1   |   -2.92 |   0.673 |   8 |  13 | 0.383 |      0     |      -1.67  |

## Reader accuracy on the multi-page questions, k = 5 (cached answers)

| reader                | selector              |   v2_page_hyb % |   v2_page_tab_nr % |   W |   L |     p |
|:----------------------|:----------------------|----------------:|-------------------:|----:|----:|------:|
| reader_qwen3vl8b      | evidence              |            28.1 |               28.4 |   4 |   5 | 1     |
| reader_qwen3vl8b      | evidence_cont_tab0.25 |            27.7 |               28.1 |   4 |   5 | 1     |
| reader_cot_qwen3vl8b  | evidence              |            41.9 |               41.9 |   7 |   7 | 1     |
| reader_cot_qwen3vl8b  | evidence_cont_tab0.25 |            43.2 |               42.6 |   9 |   7 | 0.804 |
| reader_cot_qwen3vl32b | evidence              |            49.7 |               50.3 |   8 |  10 | 0.815 |
| reader_cot_qwen3vl32b | evidence_cont_tab0.25 |            49.4 |               50   |   9 |  11 | 0.824 |

