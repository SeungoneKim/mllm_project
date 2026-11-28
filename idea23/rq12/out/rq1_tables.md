# RQ1 tables (written by rq12/report_rq1.py)

## mmlb v2_page_fix_pt

### Selectors (complete-evidence recall %, no-fact pages = mean count of selected pages with no VLM fact)

| selector                       |   multi c@3 |   multi c@5 |   multi recall@5 |   dev c@5 |   test c@5 |   single c@3 |   single c@5 |   no-fact pages @5 |
|:-------------------------------|------------:|------------:|-----------------:|----------:|-----------:|-------------:|-------------:|-------------------:|
| page_rel                       |        39.7 |        53.5 |             71.9 |      56.2 |       52.3 |         82.3 |         87.4 |                3.3 |
| need_rel                       |        36.5 |        49.4 |             69.4 |      50.0 |       49.1 |         81.0 |         85.4 |                3.4 |
| decomp_rrf                     |        34.5 |        49.4 |             69.0 |      51.0 |       48.6 |         81.5 |         86.5 |                3.4 |
| need_cov                       |        41.3 |        55.5 |             73.0 |      58.3 |       54.2 |         83.2 |         87.9 |                3.3 |
| elem_need_rel                  |        32.9 |        46.1 |             67.0 |      47.9 |       45.3 |         78.6 |         82.1 |                3.4 |
| elem_cov_mod                   |        39.0 |        55.2 |             71.7 |      56.2 |       54.7 |         84.8 |         87.9 |                3.3 |
| fact_rel+fill_rel|plain        |        44.5 |        56.8 |             74.0 |      61.5 |       54.7 |         87.2 |         89.2 |                3.0 |
| fact_rel+fill_cov|plain        |        46.5 |        60.3 |             75.7 |      63.5 |       58.9 |         87.2 |         89.4 |                3.0 |
| fact_rel_strict+fill_cov|plain |        45.8 |        59.7 |             75.5 |      61.5 |       58.9 |         87.2 |         89.4 |                3.0 |
| fact_rel_max+fill_cov|plain    |        47.1 |        60.3 |             75.6 |      63.5 |       58.9 |         87.2 |         89.4 |                3.0 |
| fact_cov+fill_rel|plain        |        44.2 |        56.8 |             73.9 |      61.5 |       54.7 |         87.2 |         89.2 |                3.0 |
| fact_cov+fill_cov|plain        |        46.1 |        60.3 |             75.7 |      63.5 |       58.9 |         87.2 |         89.4 |                3.0 |
| fact_rel+fill_rel|full         |        46.1 |        58.4 |             75.3 |      62.5 |       56.5 |         87.0 |         89.2 |                3.0 |
| fact_rel+fill_cov|full         |        49.0 |        62.6 |             77.1 |      66.7 |       60.8 |         87.0 |         89.2 |                3.0 |
| fact_cov+fill_rel|full         |        45.8 |        58.4 |             75.2 |      62.5 |       56.5 |         87.0 |         89.2 |                3.0 |
| fact_cov+fill_cov|full         |        48.7 |        62.6 |             77.1 |      66.7 |       60.8 |         87.0 |         89.2 |                3.0 |

### Relation ablations on fact_cov+fill_cov

| variant                 |   multi c@3 |   multi c@5 |   single c@5 |   page sets changed % (all q, k=3,5) |
|:------------------------|------------:|------------:|-------------:|-------------------------------------:|
| fact_cov+fill_cov|plain |        46.1 |        60.3 |         89.4 |                                  0.0 |
| fact_cov_no_same|plain  |        46.1 |        60.3 |         89.4 |                                  0.0 |
| fact_cov_no_joint|plain |        45.5 |        59.7 |         89.4 |                                  0.7 |
| fact_cov_no_both|plain  |        45.5 |        59.7 |         89.4 |                                  0.7 |
| fact_cov_no_needs|plain |        46.1 |        60.3 |         89.4 |                                  0.0 |
| fact_cov+fill_cov|full  |        48.7 |        62.6 |         89.2 |                                  0.0 |
| fact_cov_no_same|full   |        48.7 |        62.6 |         89.2 |                                  0.0 |
| fact_cov_no_joint|full  |        48.1 |        61.9 |         89.2 |                                  0.9 |
| fact_cov_no_both|full   |        48.1 |        61.9 |         89.2 |                                  0.9 |
| fact_cov_no_needs|full  |        48.7 |        62.6 |         89.2 |                                  0.0 |

## mmlb v2_page_tab_nr

### Selectors (complete-evidence recall %, no-fact pages = mean count of selected pages with no VLM fact)

| selector                       |   multi c@3 |   multi c@5 |   multi recall@5 |   dev c@5 |   test c@5 |   single c@3 |   single c@5 |   no-fact pages @5 |
|:-------------------------------|------------:|------------:|-----------------:|----------:|-----------:|-------------:|-------------:|-------------------:|
| page_rel                       |        39.7 |        53.5 |             71.9 |      56.2 |       52.3 |         82.3 |         87.4 |                3.4 |
| need_rel                       |        35.2 |        51.3 |             71.5 |      51.0 |       51.4 |         83.7 |         87.2 |                3.3 |
| decomp_rrf                     |        32.6 |        49.4 |             69.5 |      51.0 |       48.6 |         82.1 |         85.9 |                3.4 |
| need_cov                       |        40.3 |        55.5 |             72.8 |      58.3 |       54.2 |         83.0 |         87.6 |                3.3 |
| elem_need_rel                  |        33.9 |        47.1 |             68.3 |      42.7 |       49.1 |         79.5 |         83.7 |                3.4 |
| elem_cov_mod                   |        40.0 |        56.8 |             73.6 |      58.3 |       56.1 |         85.9 |         88.7 |                3.2 |
| fact_rel+fill_rel|plain        |        51.3 |        61.0 |             76.7 |      60.4 |       61.2 |         89.0 |         91.0 |                2.9 |
| fact_rel+fill_cov|plain        |        53.2 |        63.5 |             78.2 |      65.6 |       62.6 |         89.4 |         91.2 |                2.9 |
| fact_rel_strict+fill_cov|plain |        52.3 |        62.6 |             77.7 |      63.5 |       62.1 |         89.4 |         91.2 |                3.0 |
| fact_rel_max+fill_cov|plain    |        53.2 |        63.5 |             78.2 |      65.6 |       62.6 |         89.4 |         91.2 |                2.9 |
| fact_cov+fill_rel|plain        |        51.0 |        60.3 |             76.5 |      60.4 |       60.3 |         88.5 |         91.0 |                3.0 |
| fact_cov+fill_cov|plain        |        52.9 |        62.9 |             78.0 |      65.6 |       61.7 |         89.0 |         91.2 |                3.0 |
| fact_rel+fill_rel|full         |        51.9 |        62.6 |             77.7 |      61.5 |       63.1 |         88.7 |         91.0 |                2.9 |
| fact_rel+fill_cov|full         |        55.2 |        65.2 |             78.9 |      67.7 |       64.0 |         89.0 |         91.0 |                2.9 |
| fact_cov+fill_rel|full         |        51.9 |        61.9 |             77.5 |      61.5 |       62.1 |         88.3 |         91.0 |                3.0 |
| fact_cov+fill_cov|full         |        54.8 |        64.5 |             78.7 |      67.7 |       63.1 |         88.5 |         91.0 |                3.0 |

### Relation ablations on fact_cov+fill_cov

| variant                 |   multi c@3 |   multi c@5 |   single c@5 |   page sets changed % (all q, k=3,5) |
|:------------------------|------------:|------------:|-------------:|-------------------------------------:|
| fact_cov+fill_cov|plain |        52.9 |        62.9 |         91.2 |                                  0.0 |
| fact_cov_no_same|plain  |        52.9 |        62.9 |         91.2 |                                  0.0 |
| fact_cov_no_joint|plain |        52.6 |        62.3 |         91.2 |                                  1.3 |
| fact_cov_no_both|plain  |        52.6 |        62.3 |         91.2 |                                  1.3 |
| fact_cov_no_needs|plain |        52.6 |        62.9 |         91.2 |                                  0.1 |
| fact_cov+fill_cov|full  |        54.8 |        64.5 |         90.9 |                                  0.0 |
| fact_cov_no_same|full   |        54.8 |        64.5 |         90.9 |                                  0.0 |
| fact_cov_no_joint|full  |        54.5 |        63.9 |         90.7 |                                  1.5 |
| fact_cov_no_both|full   |        54.5 |        63.9 |         90.7 |                                  1.5 |
| fact_cov_no_needs|full  |        54.5 |        64.5 |         90.9 |                                  0.1 |

## longdocurl v2_page_tab_nr

### Selectors (complete-evidence recall %, no-fact pages = mean count of selected pages with no VLM fact)

| selector                       |   multi c@3 |   multi c@5 |   multi recall@5 |   dev c@5 |   test c@5 |   single c@3 |   single c@5 |   no-fact pages @5 |
|:-------------------------------|------------:|------------:|-----------------:|----------:|-----------:|-------------:|-------------:|-------------------:|
| page_rel                       |        28.6 |        42.9 |             66.6 |      45.6 |       41.5 |         90.2 |         92.6 |                3.3 |
| need_rel                       |        28.3 |        41.4 |             65.5 |      44.6 |       39.8 |         89.3 |         92.0 |                3.3 |
| decomp_rrf                     |        26.8 |        40.6 |             64.9 |      44.3 |       38.6 |         89.0 |         91.8 |                3.3 |
| need_cov                       |        29.8 |        43.1 |             67.2 |      45.8 |       41.7 |         90.0 |         92.6 |                3.3 |
| elem_need_rel                  |        26.9 |        38.2 |             63.5 |      41.1 |       36.7 |         87.3 |         90.0 |                3.3 |
| elem_cov_mod                   |        27.0 |        41.4 |             66.1 |      43.3 |       40.4 |         90.3 |         93.1 |                3.2 |
| fact_rel+fill_rel|plain        |        32.6 |        43.0 |             68.2 |      45.1 |       42.0 |         91.5 |         93.6 |                2.8 |
| fact_rel+fill_cov|plain        |        33.1 |        44.8 |             69.3 |      46.6 |       43.9 |         91.3 |         93.6 |                2.8 |
| fact_rel_strict+fill_cov|plain |        32.9 |        44.6 |             69.3 |      46.1 |       43.8 |         91.0 |         93.6 |                2.9 |
| fact_rel_max+fill_cov|plain    |        32.6 |        44.6 |             69.2 |      46.4 |       43.8 |         91.4 |         93.7 |                2.8 |
| fact_cov+fill_rel|plain        |        32.2 |        42.6 |             68.1 |      44.6 |       41.6 |         91.7 |         93.8 |                2.8 |
| fact_cov+fill_cov|plain        |        32.6 |        44.6 |             69.3 |      45.8 |       43.9 |         91.5 |         93.8 |                2.8 |
| fact_rel+fill_rel|full         |        33.2 |        43.5 |             68.4 |      45.6 |       42.4 |         91.6 |         93.7 |                2.8 |
| fact_rel+fill_cov|full         |        34.0 |        45.0 |             69.3 |      47.6 |       43.6 |         91.4 |         93.7 |                2.8 |
| fact_cov+fill_rel|full         |        32.8 |        43.0 |             68.4 |      45.1 |       42.0 |         91.8 |         93.9 |                2.8 |
| fact_cov+fill_cov|full         |        33.7 |        44.8 |             69.3 |      46.9 |       43.8 |         91.6 |         93.9 |                2.8 |

### Relation ablations on fact_cov+fill_cov

| variant                 |   multi c@3 |   multi c@5 |   single c@5 |   page sets changed % (all q, k=3,5) |
|:------------------------|------------:|------------:|-------------:|-------------------------------------:|
| fact_cov+fill_cov|plain |        32.7 |        44.6 |         93.8 |                                  0.0 |
| fact_cov_no_same|plain  |        32.7 |        44.6 |         93.8 |                                  0.0 |
| fact_cov_no_joint|plain |        32.7 |        44.3 |         93.9 |                                  1.7 |
| fact_cov_no_both|plain  |        32.7 |        44.3 |         93.9 |                                  1.7 |
| fact_cov_no_needs|plain |        32.7 |        44.6 |         93.8 |                                  0.3 |
| fact_cov+fill_cov|full  |        33.7 |        44.8 |         93.9 |                                  0.0 |
| fact_cov_no_same|full   |        33.7 |        44.8 |         93.9 |                                  0.0 |
| fact_cov_no_joint|full  |        33.7 |        44.5 |         94.0 |                                  1.7 |
| fact_cov_no_both|full   |        33.7 |        44.5 |         94.0 |                                  1.7 |
| fact_cov_no_needs|full  |        33.8 |        44.8 |         93.9 |                                  0.3 |

## mmlb v2_page_hyb

### Selectors (complete-evidence recall %, no-fact pages = mean count of selected pages with no VLM fact)

| selector                       |   multi c@3 |   multi c@5 |   multi recall@5 |   dev c@5 |   test c@5 |   single c@3 |   single c@5 |   no-fact pages @5 |
|:-------------------------------|------------:|------------:|-----------------:|----------:|-----------:|-------------:|-------------:|-------------------:|
| page_rel                       |        39.7 |        53.5 |             71.9 |      56.2 |       52.3 |         82.3 |         87.4 |                3.3 |
| need_rel                       |        35.2 |        51.3 |             71.5 |      51.0 |       51.4 |         83.7 |         87.2 |                3.3 |
| decomp_rrf                     |        32.6 |        49.4 |             69.5 |      51.0 |       48.6 |         82.1 |         85.9 |                3.3 |
| need_cov                       |        40.3 |        55.5 |             72.8 |      58.3 |       54.2 |         83.0 |         87.6 |                3.3 |
| elem_need_rel                  |        33.9 |        47.1 |             68.3 |      42.7 |       49.1 |         79.5 |         83.7 |                3.4 |
| elem_cov_mod                   |        40.0 |        56.8 |             73.6 |      58.3 |       56.1 |         85.9 |         88.7 |                3.2 |
| fact_rel+fill_rel|plain        |        50.6 |        61.9 |             78.4 |      61.5 |       62.1 |         87.4 |         90.1 |                2.9 |
| fact_rel+fill_cov|plain        |        51.9 |        64.5 |             79.9 |      67.7 |       63.1 |         87.6 |         91.2 |                2.9 |
| fact_rel_strict+fill_cov|plain |        51.9 |        63.5 |             79.5 |      66.7 |       62.1 |         87.4 |         91.0 |                3.0 |
| fact_rel_max+fill_cov|plain    |        51.6 |        64.2 |             79.8 |      67.7 |       62.6 |         87.6 |         91.2 |                2.9 |
| fact_cov+fill_rel|plain        |        50.0 |        61.0 |             77.8 |      60.4 |       61.2 |         87.4 |         90.1 |                3.0 |
| fact_cov+fill_cov|plain        |        51.3 |        63.5 |             79.3 |      66.7 |       62.1 |         87.6 |         91.2 |                2.9 |
| fact_rel+fill_rel|full         |        50.3 |        63.5 |             79.4 |      62.5 |       64.0 |         87.4 |         89.8 |                2.9 |
| fact_rel+fill_cov|full         |        53.9 |        66.1 |             80.5 |      69.8 |       64.5 |         87.4 |         90.5 |                2.9 |
| fact_cov+fill_rel|full         |        49.7 |        62.6 |             78.8 |      61.5 |       63.1 |         87.4 |         89.8 |                3.0 |
| fact_cov+fill_cov|full         |        53.2 |        65.2 |             79.9 |      68.8 |       63.5 |         87.4 |         90.5 |                2.9 |

### Relation ablations on fact_cov+fill_cov

| variant                 |   multi c@3 |   multi c@5 |   single c@5 |   page sets changed % (all q, k=3,5) |
|:------------------------|------------:|------------:|-------------:|-------------------------------------:|
| fact_cov+fill_cov|plain |        51.3 |        63.5 |         91.2 |                                  0.0 |
| fact_cov_no_same|plain  |        51.3 |        63.5 |         91.2 |                                  0.0 |
| fact_cov_no_joint|plain |        51.3 |        62.9 |         90.9 |                                  0.8 |
| fact_cov_no_both|plain  |        51.3 |        62.9 |         90.9 |                                  0.8 |
| fact_cov_no_needs|plain |        51.3 |        63.5 |         91.2 |                                  0.1 |
| fact_cov+fill_cov|full  |        53.2 |        65.2 |         90.5 |                                  0.0 |
| fact_cov_no_same|full   |        53.2 |        65.2 |         90.5 |                                  0.0 |
| fact_cov_no_joint|full  |        53.2 |        64.5 |         90.3 |                                  0.9 |
| fact_cov_no_both|full   |        53.2 |        64.5 |         90.3 |                                  0.9 |
| fact_cov_no_needs|full  |        53.2 |        65.2 |         90.5 |                                  0.1 |

## longdocurl v2_page_hyb

### Selectors (complete-evidence recall %, no-fact pages = mean count of selected pages with no VLM fact)

| selector                       |   multi c@3 |   multi c@5 |   multi recall@5 |   dev c@5 |   test c@5 |   single c@3 |   single c@5 |   no-fact pages @5 |
|:-------------------------------|------------:|------------:|-----------------:|----------:|-----------:|-------------:|-------------:|-------------------:|
| page_rel                       |        28.6 |        42.9 |             66.6 |      45.6 |       41.5 |         90.2 |         92.6 |                3.2 |
| need_rel                       |        28.3 |        41.4 |             65.5 |      44.6 |       39.8 |         89.3 |         92.0 |                3.3 |
| decomp_rrf                     |        26.8 |        40.6 |             64.9 |      44.3 |       38.6 |         89.0 |         91.8 |                3.3 |
| need_cov                       |        29.8 |        43.1 |             67.2 |      45.8 |       41.7 |         90.0 |         92.6 |                3.2 |
| elem_need_rel                  |        26.9 |        38.2 |             63.5 |      41.1 |       36.7 |         87.3 |         90.0 |                3.4 |
| elem_cov_mod                   |        27.0 |        41.4 |             66.1 |      43.3 |       40.4 |         90.3 |         93.1 |                3.3 |
| fact_rel+fill_rel|plain        |        34.0 |        45.1 |             69.6 |      47.4 |       43.9 |         92.3 |         94.0 |                2.8 |
| fact_rel+fill_cov|plain        |        34.4 |        46.7 |             70.5 |      49.1 |       45.4 |         92.6 |         94.1 |                2.8 |
| fact_rel_strict+fill_cov|plain |        34.4 |        46.9 |             70.7 |      49.1 |       45.7 |         92.4 |         93.9 |                2.9 |
| fact_rel_max+fill_cov|plain    |        34.9 |        46.7 |             70.5 |      49.1 |       45.4 |         92.5 |         94.3 |                2.8 |
| fact_cov+fill_rel|plain        |        34.5 |        45.1 |             69.7 |      47.4 |       44.0 |         92.1 |         94.2 |                2.8 |
| fact_cov+fill_cov|plain        |        34.9 |        46.8 |             70.6 |      48.9 |       45.7 |         92.4 |         94.3 |                2.8 |
| fact_rel+fill_rel|full         |        35.1 |        45.9 |             70.0 |      48.4 |       44.7 |         92.3 |         94.1 |                2.8 |
| fact_rel+fill_cov|full         |        35.3 |        47.5 |             70.8 |      50.4 |       46.1 |         92.6 |         94.2 |                2.8 |
| fact_cov+fill_rel|full         |        35.6 |        45.8 |             70.0 |      48.1 |       44.7 |         92.1 |         94.3 |                2.8 |
| fact_cov+fill_cov|full         |        35.8 |        47.5 |             70.8 |      50.1 |       46.1 |         92.4 |         94.4 |                2.8 |

### Relation ablations on fact_cov+fill_cov

| variant                 |   multi c@3 |   multi c@5 |   single c@5 |   page sets changed % (all q, k=3,5) |
|:------------------------|------------:|------------:|-------------:|-------------------------------------:|
| fact_cov+fill_cov|plain |        34.9 |        46.8 |         94.3 |                                  0.0 |
| fact_cov_no_same|plain  |        34.9 |        46.8 |         94.3 |                                  0.0 |
| fact_cov_no_joint|plain |        34.5 |        46.7 |         94.0 |                                  1.8 |
| fact_cov_no_both|plain  |        34.5 |        46.7 |         94.0 |                                  1.8 |
| fact_cov_no_needs|plain |        34.7 |        46.8 |         94.3 |                                  0.2 |
| fact_cov+fill_cov|full  |        35.8 |        47.4 |         94.4 |                                  0.0 |
| fact_cov_no_same|full   |        35.8 |        47.4 |         94.4 |                                  0.0 |
| fact_cov_no_joint|full  |        35.5 |        47.2 |         94.1 |                                  1.8 |
| fact_cov_no_both|full   |        35.5 |        47.2 |         94.1 |                                  1.8 |
| fact_cov_no_needs|full  |        35.6 |        47.4 |         94.4 |                                  0.3 |

## Confirmatory tests (multi-page complete@5, plain setting, Holm over six)

| bench      | version        | a                       | b                       |    n |   a % |   b % |   diff pp |   ci lo |   ci hi |   W |   L |        p |   changed % | dev W/L   | test W/L   |   holm p |
|:-----------|:---------------|:------------------------|:------------------------|-----:|------:|------:|----------:|--------:|--------:|----:|----:|---------:|------------:|:----------|:-----------|---------:|
| mmlb       | v2_page_fix_pt | fact_cov+fill_cov|plain | fact_rel+fill_cov|plain |  310 |  60.3 |  60.3 |     0     |   0     |  0      |   0 |   0 | 1        |        2.9  | 0/0       | 0/0        |  1       |
| mmlb       | v2_page_fix_pt | fact_cov+fill_cov|plain | fact_rel+fill_rel|plain |  310 |  60.3 |  56.8 |     3.55  |   0     |  6.89   |  19 |   8 | 0.0522   |       71.3  | 6/4       | 13/4       |  0.26    |
| mmlb       | v2_page_fix_pt | need_cov                | need_rel                |  310 |  55.5 |  49.4 |     6.13  |   2.61  |  9.83   |  24 |   5 | 0.000546 |       61.9  | 9/1       | 15/4       |  0.00328 |
| longdocurl | v2_page_tab_nr | fact_cov+fill_cov|plain | fact_rel+fill_cov|plain | 1176 |  44.6 |  44.8 |    -0.255 |  -0.634 |  0.0885 |   1 |   4 | 0.375    |        3.66 | 0/3       | 1/1        |  0.75    |
| longdocurl | v2_page_tab_nr | fact_cov+fill_cov|plain | fact_rel+fill_rel|plain | 1176 |  44.6 |  43   |     1.53  |  -0.34  |  3.44   |  66 |  48 | 0.111    |       68.3  | 17/14     | 49/34      |  0.333   |
| longdocurl | v2_page_tab_nr | need_cov                | need_rel                | 1176 |  43.1 |  41.4 |     1.7   |   0.165 |  3.34   |  58 |  38 | 0.0519   |       66.8  | 16/11     | 42/27      |  0.26    |

## Paired comparisons, mmlb v2_page_fix_pt

### multi-page, k = 5

| a                       | b                              |   n |   a % |   b % |   diff pp |   ci lo |   ci hi |   W |   L |        p |   changed % | dev W/L   | test W/L   |
|:------------------------|:-------------------------------|----:|------:|------:|----------:|--------:|--------:|----:|----:|---------:|------------:|:----------|:-----------|
| fact_cov+fill_cov|plain | fact_rel+fill_cov|plain        | 310 |  60.3 |  60.3 |     0     |   0     |   0     |   0 |   0 | 1        |        2.9  | 0/0       | 0/0        |
| fact_cov+fill_cov|plain | fact_rel+fill_rel|plain        | 310 |  60.3 |  56.8 |     3.55  |   0     |   6.89  |  19 |   8 | 0.0522   |       71.3  | 6/4       | 13/4       |
| need_cov                | need_rel                       | 310 |  55.5 |  49.4 |     6.13  |   2.61  |   9.83  |  24 |   5 | 0.000546 |       61.9  | 9/1       | 15/4       |
| fact_cov+fill_cov|full  | fact_rel+fill_cov|full         | 310 |  62.6 |  62.6 |     0     |   0     |   0     |   0 |   0 | 1        |        2.9  | 0/0       | 0/0        |
| fact_cov+fill_cov|full  | fact_rel+fill_rel|full         | 310 |  62.6 |  58.4 |     4.19  |   1.31  |   7.29  |  18 |   5 | 0.0106   |       66.1  | 6/2       | 12/3       |
| fact_cov+fill_cov|plain | fact_cov+fill_rel|plain        | 310 |  60.3 |  56.8 |     3.55  |   0     |   6.89  |  19 |   8 | 0.0522   |       69.4  | 6/4       | 13/4       |
| fact_cov+fill_cov|full  | fact_cov+fill_rel|full         | 310 |  62.6 |  58.4 |     4.19  |   1.31  |   7.29  |  18 |   5 | 0.0106   |       64.2  | 6/2       | 12/3       |
| fact_cov+fill_cov|plain | fact_rel_strict+fill_cov|plain | 310 |  60.3 |  59.7 |     0.645 |   0     |   1.68  |   2 |   0 | 0.5      |        3.55 | 2/0       | 0/0        |
| fact_cov+fill_cov|plain | fact_rel_max+fill_cov|plain    | 310 |  60.3 |  60.3 |     0     |   0     |   0     |   0 |   0 | 1        |        2.26 | 0/0       | 0/0        |
| fact_rel+fill_cov|plain | fact_rel+fill_rel|plain        | 310 |  60.3 |  56.8 |     3.55  |   0     |   6.89  |  19 |   8 | 0.0522   |       68.4  | 6/4       | 13/4       |
| need_cov                | decomp_rrf                     | 310 |  55.5 |  49.4 |     6.13  |   2.9   |   9.63  |  22 |   3 | 0.000157 |       50    | 8/1       | 14/2       |
| need_rel                | page_rel                       | 310 |  49.4 |  53.5 |    -4.19  |  -7.77  |  -0.605 |  10 |  23 | 0.0351   |       62.9  | 3/9       | 7/14       |
| need_cov                | page_rel                       | 310 |  55.5 |  53.5 |     1.94  |   0.635 |   3.56  |   6 |   0 | 0.0312   |       10.3  | 2/0       | 4/0        |
| elem_cov_mod            | elem_need_rel                  | 310 |  55.2 |  46.1 |     9.03  |   3.96  |  14.1   |  43 |  15 | 0.000307 |       82.3  | 13/5      | 30/10      |
| fact_rel+fill_rel|plain | page_rel                       | 310 |  56.8 |  53.5 |     3.23  |  -1     |   7.47  |  31 |  21 | 0.212    |       89.7  | 12/7      | 19/14      |
| fact_rel+fill_rel|plain | elem_need_rel                  | 310 |  56.8 |  46.1 |    10.6   |   6.6   |  15     |  38 |   5 | 2.5e-07  |       33.9  | 13/0      | 25/5       |
| fact_cov+fill_cov|plain | page_rel                       | 310 |  60.3 |  53.5 |     6.77  |   3.07  |  10.5   |  29 |   8 | 0.000753 |       68.7  | 11/4      | 18/4       |
| fact_cov+fill_cov|full  | page_rel                       | 310 |  62.6 |  53.5 |     9.03  |   5.17  |  12.8   |  36 |   8 | 2.54e-05 |       72.6  | 13/3      | 23/5       |
| fact_cov+fill_cov|plain | fact_rel+fill_q|plain          | 310 |  60.3 |  59.4 |     0.968 |   0     |   2.52  |   3 |   0 | 0.25     |       13.2  | 2/0       | 1/0        |
| fact_cov+fill_cov|full  | fact_rel+fill_q|full           | 310 |  62.6 |  62.3 |     0.323 |   0     |   1.02  |   1 |   0 | 1        |       13.9  | 0/0       | 1/0        |
| fact_rel+fill_q|plain   | page_rel                       | 310 |  59.4 |  53.5 |     5.81  |   1.59  |   9.94  |  28 |  10 | 0.0051   |       66.1  | 11/6      | 17/4       |

### multi-page, k = 5, reader answers from the cache (accuracy difference a - b, W/L, McNemar)

| a                       | b                              |   reader_qwen3vl8b acc diff |   reader_cot_qwen3vl8b acc diff |   reader_cot_qwen3vl32b acc diff | reader_qwen3vl8b W/L    | reader_cot_qwen3vl8b W/L   | reader_cot_qwen3vl32b W/L   |
|:------------------------|:-------------------------------|----------------------------:|--------------------------------:|---------------------------------:|:------------------------|:---------------------------|:----------------------------|
| fact_cov+fill_cov|plain | fact_rel+fill_cov|plain        |                         0   |                            -0.3 |                              0   | 0/0 p=1.000             | 0/1 p=1.000                | 0/0 p=1.000                 |
| fact_cov+fill_cov|plain | fact_rel+fill_rel|plain        |                       nan   |                           nan   |                            nan   | 179 reader jobs missing | 194 reader jobs missing    | 194 reader jobs missing     |
| need_cov                | need_rel                       |                       nan   |                           nan   |                            nan   | 159 reader jobs missing | 166 reader jobs missing    | 166 reader jobs missing     |
| fact_cov+fill_cov|full  | fact_rel+fill_cov|full         |                         0   |                            -0.3 |                              0   | 0/0 p=1.000             | 0/1 p=1.000                | 0/0 p=1.000                 |
| fact_cov+fill_cov|full  | fact_rel+fill_rel|full         |                       nan   |                           nan   |                            nan   | 174 reader jobs missing | 187 reader jobs missing    | 187 reader jobs missing     |
| fact_cov+fill_cov|plain | fact_cov+fill_rel|plain        |                       nan   |                           nan   |                            nan   | 180 reader jobs missing | 197 reader jobs missing    | 197 reader jobs missing     |
| fact_cov+fill_cov|full  | fact_cov+fill_rel|full         |                       nan   |                           nan   |                            nan   | 175 reader jobs missing | 190 reader jobs missing    | 190 reader jobs missing     |
| fact_cov+fill_cov|plain | fact_rel_strict+fill_cov|plain |                       nan   |                           nan   |                            nan   | 2 reader jobs missing   | 2 reader jobs missing      | 2 reader jobs missing       |
| fact_cov+fill_cov|plain | fact_rel_max+fill_cov|plain    |                         0   |                            -0.3 |                              0   | 0/0 p=1.000             | 0/1 p=1.000                | 0/0 p=1.000                 |
| fact_rel+fill_cov|plain | fact_rel+fill_rel|plain        |                       nan   |                           nan   |                            nan   | 179 reader jobs missing | 194 reader jobs missing    | 194 reader jobs missing     |
| need_cov                | decomp_rrf                     |                       nan   |                           nan   |                            nan   | 137 reader jobs missing | 142 reader jobs missing    | 142 reader jobs missing     |
| need_rel                | page_rel                       |                       nan   |                           nan   |                            nan   | 159 reader jobs missing | 166 reader jobs missing    | 166 reader jobs missing     |
| need_cov                | page_rel                       |                         0.6 |                             1.3 |                              1.6 | 3/1 p=0.625             | 8/4 p=0.388                | 7/2 p=0.180                 |
| elem_cov_mod            | elem_need_rel                  |                       nan   |                           nan   |                            nan   | 272 reader jobs missing | 285 reader jobs missing    | 285 reader jobs missing     |
| fact_rel+fill_rel|plain | page_rel                       |                       nan   |                           nan   |                            nan   | 179 reader jobs missing | 194 reader jobs missing    | 194 reader jobs missing     |
| fact_rel+fill_rel|plain | elem_need_rel                  |                       nan   |                           nan   |                            nan   | 271 reader jobs missing | 287 reader jobs missing    | 287 reader jobs missing     |
| fact_cov+fill_cov|plain | page_rel                       |                         4.5 |                             3.9 |                              4.8 | 18/4 p=0.004            | 28/16 p=0.096              | 30/15 p=0.036               |
| fact_cov+fill_cov|full  | page_rel                       |                         4.8 |                             4.5 |                              6.1 | 20/5 p=0.004            | 29/15 p=0.049              | 34/15 p=0.009               |
| fact_cov+fill_cov|plain | fact_rel+fill_q|plain          |                         0   |                            -0.6 |                              0   | 2/2 p=1.000             | 1/3 p=0.625                | 1/1 p=1.000                 |
| fact_cov+fill_cov|full  | fact_rel+fill_q|full           |                         0   |                            -0.3 |                             -0.6 | 3/3 p=1.000             | 2/3 p=1.000                | 1/3 p=0.625                 |
| fact_rel+fill_q|plain   | page_rel                       |                         4.5 |                             4.5 |                              4.8 | 17/3 p=0.003            | 28/14 p=0.044              | 29/14 p=0.032               |

### multi-page, k = 3

| a                       | b                              |   n |   a % |   b % |   diff pp |   ci lo |   ci hi |   W |   L |        p |   changed % | dev W/L   | test W/L   |
|:------------------------|:-------------------------------|----:|------:|------:|----------:|--------:|--------:|----:|----:|---------:|------------:|:----------|:-----------|
| fact_cov+fill_cov|plain | fact_rel+fill_cov|plain        | 310 |  46.1 |  46.5 |    -0.323 |  -1.53  |   0.667 |   1 |   2 | 1        |        6.13 | 0/1       | 1/1        |
| fact_cov+fill_cov|plain | fact_rel+fill_rel|plain        | 310 |  46.1 |  44.5 |     1.61  |  -1.22  |   4.32  |  13 |   8 | 0.383    |       44.2  | 4/3       | 9/5        |
| need_cov                | need_rel                       | 310 |  41.3 |  36.5 |     4.84  |   0.647 |   8.94  |  25 |  10 | 0.0167   |       51    | 8/6       | 17/4       |
| fact_cov+fill_cov|full  | fact_rel+fill_cov|full         | 310 |  48.7 |  49   |    -0.323 |  -1.53  |   0.667 |   1 |   2 | 1        |        6.13 | 0/1       | 1/1        |
| fact_cov+fill_cov|full  | fact_rel+fill_rel|full         | 310 |  48.7 |  46.1 |     2.58  |  -0.308 |   5.5   |  15 |   7 | 0.134    |       41.9  | 5/3       | 10/4       |
| fact_cov+fill_cov|plain | fact_cov+fill_rel|plain        | 310 |  46.1 |  44.2 |     1.94  |  -0.662 |   4.67  |  12 |   6 | 0.238    |       38.7  | 4/2       | 8/4        |
| fact_cov+fill_cov|full  | fact_cov+fill_rel|full         | 310 |  48.7 |  45.8 |     2.9   |   0.333 |   5.64  |  14 |   5 | 0.0636   |       36.5  | 5/2       | 9/3        |
| fact_cov+fill_cov|plain | fact_rel_strict+fill_cov|plain | 310 |  46.1 |  45.8 |     0.323 |  -1.02  |   1.85  |   3 |   2 | 1        |        5.16 | 2/1       | 1/1        |
| fact_cov+fill_cov|plain | fact_rel_max+fill_cov|plain    | 310 |  46.1 |  47.1 |    -0.968 |  -2.22  |   0     |   0 |   3 | 0.25     |        5.16 | 0/1       | 0/2        |
| fact_rel+fill_cov|plain | fact_rel+fill_rel|plain        | 310 |  46.5 |  44.5 |     1.94  |  -0.662 |   4.67  |  12 |   6 | 0.238    |       38.1  | 4/2       | 8/4        |
| need_cov                | decomp_rrf                     | 310 |  41.3 |  34.5 |     6.77  |   2.64  |  11.4   |  29 |   8 | 0.000753 |       46.8  | 9/5       | 20/3       |
| need_rel                | page_rel                       | 310 |  36.5 |  39.7 |    -3.23  |  -7.19  |   0.651 |  12 |  22 | 0.121    |       53.9  | 5/7       | 7/15       |
| need_cov                | page_rel                       | 310 |  41.3 |  39.7 |     1.61  |  -0.968 |   4.18  |  10 |   5 | 0.302    |       14.2  | 3/3       | 7/2        |
| elem_cov_mod            | elem_need_rel                  | 310 |  39   |  32.9 |     6.13  |   2.57  |  10.2   |  26 |   7 | 0.00132  |       62.6  | 10/5      | 16/2       |
| fact_rel+fill_rel|plain | page_rel                       | 310 |  44.5 |  39.7 |     4.84  |   0     |   9.93  |  38 |  23 | 0.0722   |       78.7  | 18/8      | 20/15      |
| fact_rel+fill_rel|plain | elem_need_rel                  | 310 |  44.5 |  32.9 |    11.6   |   6.97  |  16.2   |  45 |   9 | 7.29e-07 |       42.3  | 17/3      | 28/6       |
| fact_cov+fill_cov|plain | page_rel                       | 310 |  46.1 |  39.7 |     6.45  |   2.23  |  10.6   |  38 |  18 | 0.0105   |       67.7  | 16/5      | 22/13      |
| fact_cov+fill_cov|full  | page_rel                       | 310 |  48.7 |  39.7 |     9.03  |   4.73  |  13.4   |  46 |  18 | 0.000617 |       70.3  | 20/5      | 26/13      |
| fact_cov+fill_cov|plain | fact_rel+fill_q|plain          | 310 |  46.1 |  47.4 |    -1.29  |  -3.45  |   0.633 |   3 |   7 | 0.344    |       18.7  | 1/2       | 2/5        |
| fact_cov+fill_cov|full  | fact_rel+fill_q|full           | 310 |  48.7 |  49.7 |    -0.968 |  -3.26  |   1.26  |   4 |   7 | 0.549    |       19    | 2/2       | 2/5        |
| fact_rel+fill_q|plain   | page_rel                       | 310 |  47.4 |  39.7 |     7.74  |   3.65  |  11.9   |  38 |  14 | 0.0012   |       65.5  | 16/4      | 22/10      |

### single-page control, k = 5

| a                       | b                              |   n |   a % |   b % |   diff pp |   ci lo |   ci hi |   W |   L |        p |   changed % | dev W/L   | test W/L   |
|:------------------------|:-------------------------------|----:|------:|------:|----------:|--------:|--------:|----:|----:|---------:|------------:|:----------|:-----------|
| fact_cov+fill_cov|plain | fact_rel+fill_cov|plain        | 453 |  89.4 |  89.4 |     0     |   0     |    0    |   0 |   0 | 1        |        1.32 | 0/0       | 0/0        |
| fact_cov+fill_cov|plain | fact_rel+fill_rel|plain        | 453 |  89.4 |  89.2 |     0.221 |  -1.28  |    1.65 |   6 |   5 | 1        |       79.5  | 2/1       | 4/4        |
| need_cov                | need_rel                       | 453 |  87.9 |  85.4 |     2.43  |   0.439 |    4.5  |  19 |   8 | 0.0522   |       58.9  | 8/0       | 11/8       |
| fact_cov+fill_cov|full  | fact_rel+fill_cov|full         | 453 |  89.2 |  89.2 |     0     |   0     |    0    |   0 |   0 | 1        |        1.32 | 0/0       | 0/0        |
| fact_cov+fill_cov|full  | fact_rel+fill_rel|full         | 453 |  89.2 |  89.2 |     0     |  -1.57  |    1.47 |   6 |   6 | 1        |       76.2  | 2/1       | 4/5        |
| fact_cov+fill_cov|plain | fact_cov+fill_rel|plain        | 453 |  89.4 |  89.2 |     0.221 |  -1.28  |    1.65 |   6 |   5 | 1        |       78.6  | 2/1       | 4/4        |
| fact_cov+fill_cov|full  | fact_cov+fill_rel|full         | 453 |  89.2 |  89.2 |     0     |  -1.57  |    1.47 |   6 |   6 | 1        |       75.3  | 2/1       | 4/5        |
| fact_cov+fill_cov|plain | fact_rel_strict+fill_cov|plain | 453 |  89.4 |  89.4 |     0     |   0     |    0    |   0 |   0 | 1        |        1.32 | 0/0       | 0/0        |
| fact_cov+fill_cov|plain | fact_rel_max+fill_cov|plain    | 453 |  89.4 |  89.4 |     0     |   0     |    0    |   0 |   0 | 1        |        1.1  | 0/0       | 0/0        |
| fact_rel+fill_cov|plain | fact_rel+fill_rel|plain        | 453 |  89.4 |  89.2 |     0.221 |  -1.28  |    1.65 |   6 |   5 | 1        |       78.1  | 2/1       | 4/4        |
| need_cov                | decomp_rrf                     | 453 |  87.9 |  86.5 |     1.32  |   0.209 |    2.65 |   9 |   3 | 0.146    |       46.6  | 4/0       | 5/3        |
| need_rel                | page_rel                       | 453 |  85.4 |  87.4 |    -1.99  |  -4.06  |    0    |   9 |  18 | 0.122    |       59.6  | 1/7       | 8/11       |
| need_cov                | page_rel                       | 453 |  87.9 |  87.4 |     0.442 |   0     |    1.15 |   2 |   0 | 0.5      |        4.42 | 2/0       | 0/0        |
| elem_cov_mod            | elem_need_rel                  | 453 |  87.9 |  82.1 |     5.74  |   2.84  |    8.72 |  36 |  10 | 0.000156 |       82.8  | 9/1       | 27/9       |
| fact_rel+fill_rel|plain | page_rel                       | 453 |  89.2 |  87.4 |     1.77  |  -1.02  |    4.29 |  22 |  14 | 0.243    |       86.8  | 11/4      | 11/10      |
| fact_rel+fill_rel|plain | elem_need_rel                  | 453 |  89.2 |  82.1 |     7.06  |   4.45  |    9.64 |  35 |   3 | 6.68e-08 |       13.9  | 8/0       | 27/3       |
| fact_cov+fill_cov|plain | page_rel                       | 453 |  89.4 |  87.4 |     1.99  |  -0.636 |    4.24 |  18 |   9 | 0.122    |       70    | 10/2      | 8/7        |
| fact_cov+fill_cov|full  | page_rel                       | 453 |  89.2 |  87.4 |     1.77  |  -0.875 |    4.09 |  18 |  10 | 0.185    |       72.8  | 10/2      | 8/8        |
| fact_cov+fill_cov|plain | fact_rel+fill_q|plain          | 453 |  89.4 |  89.4 |     0     |   0     |    0    |   0 |   0 | 1        |        8.17 | 0/0       | 0/0        |
| fact_cov+fill_cov|full  | fact_rel+fill_q|full           | 453 |  89.2 |  89.2 |     0     |   0     |    0    |   0 |   0 | 1        |        8.39 | 0/0       | 0/0        |
| fact_rel+fill_q|plain   | page_rel                       | 453 |  89.4 |  87.4 |     1.99  |  -0.636 |    4.24 |  18 |   9 | 0.122    |       69.3  | 10/2      | 8/7        |

## Paired comparisons, mmlb v2_page_tab_nr

### multi-page, k = 5

| a                       | b                              |   n |   a % |   b % |   diff pp |   ci lo |   ci hi |   W |   L |        p |   changed % | dev W/L   | test W/L   |
|:------------------------|:-------------------------------|----:|------:|------:|----------:|--------:|--------:|----:|----:|---------:|------------:|:----------|:-----------|
| fact_cov+fill_cov|plain | fact_rel+fill_cov|plain        | 310 |  62.9 |  63.5 |    -0.645 |  -1.67  |    0    |   0 |   2 | 0.5      |        3.55 | 0/0       | 0/2        |
| fact_cov+fill_cov|plain | fact_rel+fill_rel|plain        | 310 |  62.9 |  61   |     1.94  |  -1.33  |    5.17 |  17 |  11 | 0.345    |       69.7  | 8/3       | 9/8        |
| need_cov                | need_rel                       | 310 |  55.5 |  51.3 |     4.19  |   0.333 |    8.25 |  22 |   9 | 0.0294   |       63.2  | 9/2       | 13/7       |
| fact_cov+fill_cov|full  | fact_rel+fill_cov|full         | 310 |  64.5 |  65.2 |    -0.645 |  -1.67  |    0    |   0 |   2 | 0.5      |        3.55 | 0/0       | 0/2        |
| fact_cov+fill_cov|full  | fact_rel+fill_rel|full         | 310 |  64.5 |  62.6 |     1.94  |  -1.38  |    5.23 |  17 |  11 | 0.345    |       67.1  | 8/2       | 9/9        |
| fact_cov+fill_cov|plain | fact_cov+fill_rel|plain        | 310 |  62.9 |  60.3 |     2.58  |  -0.621 |    5.7  |  17 |   9 | 0.169    |       67.1  | 8/3       | 9/6        |
| fact_cov+fill_cov|full  | fact_cov+fill_rel|full         | 310 |  64.5 |  61.9 |     2.58  |  -0.604 |    5.79 |  17 |   9 | 0.169    |       64.5  | 8/2       | 9/7        |
| fact_cov+fill_cov|plain | fact_rel_strict+fill_cov|plain | 310 |  62.9 |  62.6 |     0.323 |  -0.665 |    1.47 |   2 |   1 | 1        |        4.52 | 2/0       | 0/1        |
| fact_cov+fill_cov|plain | fact_rel_max+fill_cov|plain    | 310 |  62.9 |  63.5 |    -0.645 |  -1.67  |    0    |   0 |   2 | 0.5      |        3.23 | 0/0       | 0/2        |
| fact_rel+fill_cov|plain | fact_rel+fill_rel|plain        | 310 |  63.5 |  61   |     2.58  |  -0.621 |    5.7  |  17 |   9 | 0.169    |       66.1  | 8/3       | 9/6        |
| need_cov                | decomp_rrf                     | 310 |  55.5 |  49.4 |     6.13  |   2.74  |    9.97 |  24 |   5 | 0.000546 |       55.2  | 7/0       | 17/5       |
| need_rel                | page_rel                       | 310 |  51.3 |  53.5 |    -2.26  |  -6.53  |    1.55 |  14 |  21 | 0.311    |       63.9  | 4/9       | 10/12      |
| need_cov                | page_rel                       | 310 |  55.5 |  53.5 |     1.94  |   0.633 |    3.54 |   6 |   0 | 0.0312   |       13.2  | 2/0       | 4/0        |
| elem_cov_mod            | elem_need_rel                  | 310 |  56.8 |  47.1 |     9.68  |   5.25  |   14.4  |  43 |  13 | 7.33e-05 |       80.3  | 18/3      | 25/10      |
| fact_rel+fill_rel|plain | page_rel                       | 310 |  61   |  53.5 |     7.42  |   2.41  |   12.6  |  42 |  19 | 0.00444  |       88.7  | 13/9      | 29/10      |
| fact_rel+fill_rel|plain | elem_need_rel                  | 310 |  61   |  47.1 |    13.9   |  10     |   18.3  |  46 |   3 | 6.98e-11 |       32.9  | 17/0      | 29/3       |
| fact_cov+fill_cov|plain | page_rel                       | 310 |  62.9 |  53.5 |     9.35  |   4.89  |   13.7  |  37 |   8 | 1.54e-05 |       68.7  | 12/3      | 25/5       |
| fact_cov+fill_cov|full  | page_rel                       | 310 |  64.5 |  53.5 |    11     |   6.02  |   15.7  |  44 |  10 | 3.39e-06 |       73.5  | 14/3      | 30/7       |
| fact_cov+fill_cov|plain | fact_rel+fill_q|plain          | 310 |  62.9 |  62.6 |     0.323 |  -1.01  |    1.87 |   3 |   2 | 1        |       14.2  | 1/0       | 2/2        |
| fact_cov+fill_cov|full  | fact_rel+fill_q|full           | 310 |  64.5 |  64.2 |     0.323 |  -1.01  |    1.87 |   3 |   2 | 1        |       16.1  | 1/0       | 2/2        |
| fact_rel+fill_q|plain   | page_rel                       | 310 |  62.6 |  53.5 |     9.03  |   4.56  |   13.5  |  36 |   8 | 2.54e-05 |       66.1  | 11/3      | 25/5       |

### multi-page, k = 5, reader answers from the cache (accuracy difference a - b, W/L, McNemar)

| a                       | b                              |   reader_qwen3vl8b acc diff |   reader_cot_qwen3vl8b acc diff |   reader_cot_qwen3vl32b acc diff | reader_qwen3vl8b W/L    | reader_cot_qwen3vl8b W/L   | reader_cot_qwen3vl32b W/L   |
|:------------------------|:-------------------------------|----------------------------:|--------------------------------:|---------------------------------:|:------------------------|:---------------------------|:----------------------------|
| fact_cov+fill_cov|plain | fact_rel+fill_cov|plain        |                         0   |                            -0.3 |                             -0.3 | 0/0 p=1.000             | 0/1 p=1.000                | 0/1 p=1.000                 |
| fact_cov+fill_cov|plain | fact_rel+fill_rel|plain        |                       nan   |                           nan   |                            nan   | 177 reader jobs missing | 187 reader jobs missing    | 187 reader jobs missing     |
| need_cov                | need_rel                       |                       nan   |                           nan   |                            nan   | 167 reader jobs missing | 175 reader jobs missing    | 175 reader jobs missing     |
| fact_cov+fill_cov|full  | fact_rel+fill_cov|full         |                         0   |                            -0.3 |                             -0.3 | 0/0 p=1.000             | 0/1 p=1.000                | 0/1 p=1.000                 |
| fact_cov+fill_cov|full  | fact_rel+fill_rel|full         |                       nan   |                           nan   |                            nan   | 177 reader jobs missing | 187 reader jobs missing    | 187 reader jobs missing     |
| fact_cov+fill_cov|plain | fact_cov+fill_rel|plain        |                       nan   |                           nan   |                            nan   | 180 reader jobs missing | 190 reader jobs missing    | 190 reader jobs missing     |
| fact_cov+fill_cov|full  | fact_cov+fill_rel|full         |                       nan   |                           nan   |                            nan   | 180 reader jobs missing | 190 reader jobs missing    | 190 reader jobs missing     |
| fact_cov+fill_cov|plain | fact_rel_strict+fill_cov|plain |                       nan   |                           nan   |                            nan   | 3 reader jobs missing   | 4 reader jobs missing      | 4 reader jobs missing       |
| fact_cov+fill_cov|plain | fact_rel_max+fill_cov|plain    |                       nan   |                           nan   |                            nan   | 1 reader jobs missing   | 1 reader jobs missing      | 1 reader jobs missing       |
| fact_rel+fill_cov|plain | fact_rel+fill_rel|plain        |                       nan   |                           nan   |                            nan   | 177 reader jobs missing | 187 reader jobs missing    | 187 reader jobs missing     |
| need_cov                | decomp_rrf                     |                       nan   |                           nan   |                            nan   | 155 reader jobs missing | 157 reader jobs missing    | 157 reader jobs missing     |
| need_rel                | page_rel                       |                       nan   |                           nan   |                            nan   | 167 reader jobs missing | 175 reader jobs missing    | 175 reader jobs missing     |
| need_cov                | page_rel                       |                         0.3 |                             0.3 |                              1.6 | 2/1 p=1.000             | 6/5 p=1.000                | 7/2 p=0.180                 |
| elem_cov_mod            | elem_need_rel                  |                       nan   |                           nan   |                            nan   | 258 reader jobs missing | 267 reader jobs missing    | 267 reader jobs missing     |
| fact_rel+fill_rel|plain | page_rel                       |                       nan   |                           nan   |                            nan   | 177 reader jobs missing | 187 reader jobs missing    | 187 reader jobs missing     |
| fact_rel+fill_rel|plain | elem_need_rel                  |                       nan   |                           nan   |                            nan   | 265 reader jobs missing | 275 reader jobs missing    | 275 reader jobs missing     |
| fact_cov+fill_cov|plain | page_rel                       |                         2.3 |                             4.5 |                              6.1 | 15/8 p=0.210            | 29/15 p=0.049              | 31/12 p=0.005               |
| fact_cov+fill_cov|full  | page_rel                       |                         1.9 |                             5.2 |                              5.8 | 15/9 p=0.307            | 30/14 p=0.023              | 33/15 p=0.013               |
| fact_cov+fill_cov|plain | fact_rel+fill_q|plain          |                        -1.3 |                             0.3 |                              0.6 | 1/5 p=0.219             | 3/2 p=1.000                | 4/2 p=0.688                 |
| fact_cov+fill_cov|full  | fact_rel+fill_q|full           |                        -1.9 |                             0.3 |                             -0.3 | 0/6 p=0.031             | 3/2 p=1.000                | 3/4 p=1.000                 |
| fact_rel+fill_q|plain   | page_rel                       |                         3.5 |                             4.2 |                              5.5 | 16/5 p=0.027            | 26/13 p=0.053              | 28/11 p=0.009               |

### multi-page, k = 3

| a                       | b                              |   n |   a % |   b % |   diff pp |   ci lo |   ci hi |   W |   L |        p |   changed % | dev W/L   | test W/L   |
|:------------------------|:-------------------------------|----:|------:|------:|----------:|--------:|--------:|----:|----:|---------:|------------:|:----------|:-----------|
| fact_cov+fill_cov|plain | fact_rel+fill_cov|plain        | 310 |  52.9 |  53.2 |    -0.323 |  -1.36  |    0.68 |   1 |   2 | 1        |        5.16 | 0/1       | 1/1        |
| fact_cov+fill_cov|plain | fact_rel+fill_rel|plain        | 310 |  52.9 |  51.3 |     1.61  |  -1.29  |    4.76 |  14 |   9 | 0.405    |       43.9  | 4/2       | 10/7       |
| need_cov                | need_rel                       | 310 |  40.3 |  35.2 |     5.16  |   1.62  |    8.94 |  24 |   8 | 0.007    |       50.3  | 8/3       | 16/5       |
| fact_cov+fill_cov|full  | fact_rel+fill_cov|full         | 310 |  54.8 |  55.2 |    -0.323 |  -1.36  |    0.68 |   1 |   2 | 1        |        5.16 | 0/1       | 1/1        |
| fact_cov+fill_cov|full  | fact_rel+fill_rel|full         | 310 |  54.8 |  51.9 |     2.9   |  -0.313 |    6.13 |  15 |   6 | 0.0784   |       39    | 4/2       | 11/4       |
| fact_cov+fill_cov|plain | fact_cov+fill_rel|plain        | 310 |  52.9 |  51   |     1.94  |  -0.669 |    4.76 |  13 |   7 | 0.263    |       39.7  | 4/1       | 9/6        |
| fact_cov+fill_cov|full  | fact_cov+fill_rel|full         | 310 |  54.8 |  51.9 |     2.9   |   0     |    5.92 |  14 |   5 | 0.0636   |       35.2  | 4/1       | 10/4       |
| fact_cov+fill_cov|plain | fact_rel_strict+fill_cov|plain | 310 |  52.9 |  52.3 |     0.645 |  -0.617 |    2.03 |   3 |   1 | 0.625    |        5.16 | 2/1       | 1/0        |
| fact_cov+fill_cov|plain | fact_rel_max+fill_cov|plain    | 310 |  52.9 |  53.2 |    -0.323 |  -1.02  |    0    |   0 |   1 | 1        |        3.87 | 0/0       | 0/1        |
| fact_rel+fill_cov|plain | fact_rel+fill_rel|plain        | 310 |  53.2 |  51.3 |     1.94  |  -0.669 |    4.76 |  13 |   7 | 0.263    |       38.7  | 4/1       | 9/6        |
| need_cov                | decomp_rrf                     | 310 |  40.3 |  32.6 |     7.74  |   3.46  |   12.3  |  33 |   9 | 0.000272 |       49    | 9/5       | 24/4       |
| need_rel                | page_rel                       | 310 |  35.2 |  39.7 |    -4.52  |  -8.28  |   -1.1  |   9 |  23 | 0.0201   |       53.5  | 2/7       | 7/16       |
| need_cov                | page_rel                       | 310 |  40.3 |  39.7 |     0.645 |  -1.67  |    2.95 |   8 |   6 | 0.791    |       20    | 2/2       | 6/4        |
| elem_cov_mod            | elem_need_rel                  | 310 |  40   |  33.9 |     6.13  |   2.25  |   10.4  |  28 |   9 | 0.00256  |       61    | 10/2      | 18/7       |
| fact_rel+fill_rel|plain | page_rel                       | 310 |  51.3 |  39.7 |    11.6   |   6.42  |   16.9  |  52 |  16 | 1.41e-05 |       76.5  | 20/6      | 32/10      |
| fact_rel+fill_rel|plain | elem_need_rel                  | 310 |  51.3 |  33.9 |    17.4   |  12.9   |   22.4  |  58 |   4 | 2.59e-13 |       41.9  | 22/1      | 36/3       |
| fact_cov+fill_cov|plain | page_rel                       | 310 |  52.9 |  39.7 |    13.2   |   8.39  |   18.2  |  52 |  11 | 1.67e-07 |       67.1  | 19/3      | 33/8       |
| fact_cov+fill_cov|full  | page_rel                       | 310 |  54.8 |  39.7 |    15.2   |  10.2   |   20.1  |  58 |  11 | 7.56e-09 |       70.6  | 21/3      | 37/8       |
| fact_cov+fill_cov|plain | fact_rel+fill_q|plain          | 310 |  52.9 |  52.9 |     0     |  -1.94  |    1.95 |   5 |   5 | 1        |       17.7  | 0/1       | 5/4        |
| fact_cov+fill_cov|full  | fact_rel+fill_q|full           | 310 |  54.8 |  55.2 |    -0.323 |  -2.19  |    1.61 |   4 |   5 | 1        |       18.4  | 0/1       | 4/4        |
| fact_rel+fill_q|plain   | page_rel                       | 310 |  52.9 |  39.7 |    13.2   |   8.36  |   18.4  |  52 |  11 | 1.67e-07 |       64.5  | 20/3      | 32/8       |

### single-page control, k = 5

| a                       | b                              |   n |   a % |   b % |   diff pp |   ci lo |   ci hi |   W |   L |        p |   changed % | dev W/L   | test W/L   |
|:------------------------|:-------------------------------|----:|------:|------:|----------:|--------:|--------:|----:|----:|---------:|------------:|:----------|:-----------|
| fact_cov+fill_cov|plain | fact_rel+fill_cov|plain        | 453 |  91.2 |  91.2 |     0     |   0     |   0     |   0 |   0 | 1        |       0.662 | 0/0       | 0/0        |
| fact_cov+fill_cov|plain | fact_rel+fill_rel|plain        | 453 |  91.2 |  90.9 |     0.221 |  -1.29  |   1.66  |   7 |   6 | 1        |      78.6   | 2/2       | 5/4        |
| need_cov                | need_rel                       | 453 |  87.6 |  87.2 |     0.442 |  -1.79  |   2.69  |  16 |  14 | 0.856    |      62.7   | 4/3       | 12/11      |
| fact_cov+fill_cov|full  | fact_rel+fill_cov|full         | 453 |  90.9 |  90.9 |     0     |   0     |   0     |   0 |   0 | 1        |       0.662 | 0/0       | 0/0        |
| fact_cov+fill_cov|full  | fact_rel+fill_rel|full         | 453 |  90.9 |  90.9 |     0     |  -1.54  |   1.49  |   7 |   7 | 1        |      77.3   | 2/2       | 5/5        |
| fact_cov+fill_cov|plain | fact_cov+fill_rel|plain        | 453 |  91.2 |  90.9 |     0.221 |  -1.29  |   1.66  |   7 |   6 | 1        |      78.1   | 2/2       | 5/4        |
| fact_cov+fill_cov|full  | fact_cov+fill_rel|full         | 453 |  90.9 |  90.9 |     0     |  -1.54  |   1.49  |   7 |   7 | 1        |      76.8   | 2/2       | 5/5        |
| fact_cov+fill_cov|plain | fact_rel_strict+fill_cov|plain | 453 |  91.2 |  91.2 |     0     |   0     |   0     |   0 |   0 | 1        |       1.1   | 0/0       | 0/0        |
| fact_cov+fill_cov|plain | fact_rel_max+fill_cov|plain    | 453 |  91.2 |  91.2 |     0     |   0     |   0     |   0 |   0 | 1        |       0.442 | 0/0       | 0/0        |
| fact_rel+fill_cov|plain | fact_rel+fill_rel|plain        | 453 |  91.2 |  90.9 |     0.221 |  -1.29  |   1.66  |   7 |   6 | 1        |      77.9   | 2/2       | 5/4        |
| need_cov                | decomp_rrf                     | 453 |  87.6 |  85.9 |     1.77  |   0.205 |   3.61  |  14 |   6 | 0.115    |      48.8   | 6/1       | 8/5        |
| need_rel                | page_rel                       | 453 |  87.2 |  87.4 |    -0.221 |  -2.48  |   2.06  |  15 |  16 | 1        |      62.9   | 4/4       | 11/12      |
| need_cov                | page_rel                       | 453 |  87.6 |  87.4 |     0.221 |   0     |   0.745 |   1 |   0 | 1        |       6.4   | 1/0       | 0/0        |
| elem_cov_mod            | elem_need_rel                  | 453 |  88.7 |  83.7 |     5.08  |   2.23  |   7.88  |  33 |  10 | 0.000606 |      82.3   | 9/2       | 24/8       |
| fact_rel+fill_rel|plain | page_rel                       | 453 |  90.9 |  87.4 |     3.53  |   0.467 |   6.77  |  30 |  14 | 0.0226   |      88.3   | 13/5      | 17/9       |
| fact_rel+fill_rel|plain | elem_need_rel                  | 453 |  90.9 |  83.7 |     7.28  |   4.76  |   9.65  |  34 |   1 | 2.1e-09  |      13.7   | 10/1      | 24/0       |
| fact_cov+fill_cov|plain | page_rel                       | 453 |  91.2 |  87.4 |     3.75  |   0.718 |   6.92  |  25 |   8 | 0.00455  |      70.2   | 11/3      | 14/5       |
| fact_cov+fill_cov|full  | page_rel                       | 453 |  90.9 |  87.4 |     3.53  |   0.475 |   6.75  |  25 |   9 | 0.00904  |      73.5   | 11/3      | 14/6       |
| fact_cov+fill_cov|plain | fact_rel+fill_q|plain          | 453 |  91.2 |  91.4 |    -0.221 |  -0.703 |   0     |   0 |   1 | 1        |       8.39  | 0/1       | 0/0        |
| fact_cov+fill_cov|full  | fact_rel+fill_q|full           | 453 |  90.9 |  91.2 |    -0.221 |  -0.703 |   0     |   0 |   1 | 1        |       9.49  | 0/1       | 0/0        |
| fact_rel+fill_q|plain   | page_rel                       | 453 |  91.4 |  87.4 |     3.97  |   1.08  |   7.11  |  25 |   7 | 0.0021   |      68.9   | 11/2      | 14/5       |

## Paired comparisons, longdocurl v2_page_tab_nr

### multi-page, k = 5

| a                       | b                              |    n |   a % |   b % |   diff pp |   ci lo |   ci hi |   W |   L |        p |   changed % | dev W/L   | test W/L   |
|:------------------------|:-------------------------------|-----:|------:|------:|----------:|--------:|--------:|----:|----:|---------:|------------:|:----------|:-----------|
| fact_cov+fill_cov|plain | fact_rel+fill_cov|plain        | 1176 |  44.6 |  44.8 |    -0.255 | -0.634  |  0.0885 |   1 |   4 | 0.375    |        3.66 | 0/3       | 1/1        |
| fact_cov+fill_cov|plain | fact_rel+fill_rel|plain        | 1176 |  44.6 |  43   |     1.53  | -0.34   |  3.44   |  66 |  48 | 0.111    |       68.3  | 17/14     | 49/34      |
| need_cov                | need_rel                       | 1176 |  43.1 |  41.4 |     1.7   |  0.165  |  3.34   |  58 |  38 | 0.0519   |       66.8  | 16/11     | 42/27      |
| fact_cov+fill_cov|full  | fact_rel+fill_cov|full         | 1176 |  44.8 |  45   |    -0.17  | -0.587  |  0.244  |   2 |   4 | 0.688    |        3.74 | 0/3       | 2/1        |
| fact_cov+fill_cov|full  | fact_rel+fill_rel|full         | 1176 |  44.8 |  43.5 |     1.36  | -0.336  |  3.23   |  60 |  44 | 0.141    |       66.2  | 17/12     | 43/32      |
| fact_cov+fill_cov|plain | fact_cov+fill_rel|plain        | 1176 |  44.6 |  42.6 |     1.96  |  0.0882 |  3.92   |  68 |  45 | 0.038    |       66.1  | 17/12     | 51/33      |
| fact_cov+fill_cov|full  | fact_cov+fill_rel|full         | 1176 |  44.8 |  43   |     1.79  |  0.0916 |  3.63   |  62 |  41 | 0.0482   |       63.9  | 17/10     | 45/31      |
| fact_cov+fill_cov|plain | fact_rel_strict+fill_cov|plain | 1176 |  44.6 |  44.6 |     0     | -0.424  |  0.367  |   3 |   3 | 1        |        3.74 | 1/2       | 2/1        |
| fact_cov+fill_cov|plain | fact_rel_max+fill_cov|plain    | 1176 |  44.6 |  44.6 |    -0.085 | -0.363  |  0.178  |   1 |   2 | 1        |        3.23 | 0/2       | 1/0        |
| fact_rel+fill_cov|plain | fact_rel+fill_rel|plain        | 1176 |  44.8 |  43   |     1.79  |  0      |  3.64   |  65 |  44 | 0.0549   |       64.6  | 17/11     | 48/33      |
| need_cov                | decomp_rrf                     | 1176 |  43.1 |  40.6 |     2.55  |  0.898  |  4.4    |  59 |  29 | 0.00182  |       57.7  | 19/13     | 40/16      |
| need_rel                | page_rel                       | 1176 |  41.4 |  42.9 |    -1.45  | -3.11   |  0.0824 |  42 |  59 | 0.111    |       67    | 13/17     | 29/42      |
| need_cov                | page_rel                       | 1176 |  43.1 |  42.9 |     0.255 | -0.531  |  1.08   |  11 |   8 | 0.648    |       10.4  | 3/2       | 8/6        |
| elem_cov_mod            | elem_need_rel                  | 1176 |  41.4 |  38.2 |     3.23  |  1.12   |  5.49   | 100 |  62 | 0.00352  |       80.7  | 28/19     | 72/43      |
| fact_rel+fill_rel|plain | page_rel                       | 1176 |  43   |  42.9 |     0.17  | -2.8    |  2.82   |  96 |  94 | 0.942    |       87.5  | 28/30     | 68/64      |
| fact_rel+fill_rel|plain | elem_need_rel                  | 1176 |  43   |  38.2 |     4.85  |  2.94   |  6.86   |  77 |  20 | 4.59e-09 |       34.6  | 23/7      | 54/13      |
| fact_cov+fill_cov|plain | page_rel                       | 1176 |  44.6 |  42.9 |     1.7   | -0.61   |  3.94   |  83 |  63 | 0.116    |       73.5  | 26/25     | 57/38      |
| fact_cov+fill_cov|full  | page_rel                       | 1176 |  44.8 |  42.9 |     1.96  | -0.363  |  4.24   |  90 |  67 | 0.0788   |       77.9  | 31/26     | 59/41      |
| fact_cov+fill_cov|plain | fact_rel+fill_q|plain          | 1176 |  44.6 |  45.2 |    -0.595 | -1.15   | -0.0722 |   2 |   9 | 0.0654   |       14.8  | 1/4       | 1/5        |
| fact_cov+fill_cov|full  | fact_rel+fill_q|full           | 1176 |  44.8 |  45.3 |    -0.51  | -1.11   |  0.0836 |   3 |   9 | 0.146    |       13.6  | 1/4       | 2/5        |
| fact_rel+fill_q|plain   | page_rel                       | 1176 |  45.2 |  42.9 |     2.3   |  0.0801 |  4.54   |  84 |  57 | 0.0282   |       71.3  | 25/21     | 59/36      |

### multi-page, k = 5, reader answers from the cache (accuracy difference a - b, W/L, McNemar)

| a                       | b                              |   reader_qwen3vl8b acc diff |   reader_cot_qwen3vl8b acc diff |   reader_cot_qwen3vl32b acc diff | reader_qwen3vl8b W/L     | reader_cot_qwen3vl8b W/L   |   reader_cot_qwen3vl32b W/L |
|:------------------------|:-------------------------------|----------------------------:|--------------------------------:|---------------------------------:|:-------------------------|:---------------------------|----------------------------:|
| fact_cov+fill_cov|plain | fact_rel+fill_cov|plain        |                         0.3 |                             0.1 |                              nan | 7/3 p=0.344              | 5/4 p=1.000                |                         nan |
| fact_cov+fill_cov|plain | fact_rel+fill_rel|plain        |                       nan   |                           nan   |                              nan | 686 reader jobs missing  | 686 reader jobs missing    |                         nan |
| need_cov                | need_rel                       |                       nan   |                           nan   |                              nan | 751 reader jobs missing  | 751 reader jobs missing    |                         nan |
| fact_cov+fill_cov|full  | fact_rel+fill_cov|full         |                         0.3 |                            -0.1 |                              nan | 7/4 p=0.549              | 5/6 p=1.000                |                         nan |
| fact_cov+fill_cov|full  | fact_rel+fill_rel|full         |                       nan   |                           nan   |                              nan | 669 reader jobs missing  | 669 reader jobs missing    |                         nan |
| fact_cov+fill_cov|plain | fact_cov+fill_rel|plain        |                       nan   |                           nan   |                              nan | 703 reader jobs missing  | 703 reader jobs missing    |                         nan |
| fact_cov+fill_cov|full  | fact_cov+fill_rel|full         |                       nan   |                           nan   |                              nan | 685 reader jobs missing  | 685 reader jobs missing    |                         nan |
| fact_cov+fill_cov|plain | fact_rel_strict+fill_cov|plain |                       nan   |                           nan   |                              nan | 17 reader jobs missing   | 17 reader jobs missing     |                         nan |
| fact_cov+fill_cov|plain | fact_rel_max+fill_cov|plain    |                       nan   |                           nan   |                              nan | 7 reader jobs missing    | 7 reader jobs missing      |                         nan |
| fact_rel+fill_cov|plain | fact_rel+fill_rel|plain        |                       nan   |                           nan   |                              nan | 686 reader jobs missing  | 686 reader jobs missing    |                         nan |
| need_cov                | decomp_rrf                     |                       nan   |                           nan   |                              nan | 652 reader jobs missing  | 652 reader jobs missing    |                         nan |
| need_rel                | page_rel                       |                       nan   |                           nan   |                              nan | 666 reader jobs missing  | 666 reader jobs missing    |                         nan |
| need_cov                | page_rel                       |                       nan   |                           nan   |                              nan | 91 reader jobs missing   | 91 reader jobs missing     |                         nan |
| elem_cov_mod            | elem_need_rel                  |                       nan   |                           nan   |                              nan | 1043 reader jobs missing | 1043 reader jobs missing   |                         nan |
| fact_rel+fill_rel|plain | page_rel                       |                       nan   |                           nan   |                              nan | 686 reader jobs missing  | 686 reader jobs missing    |                         nan |
| fact_rel+fill_rel|plain | elem_need_rel                  |                       nan   |                           nan   |                              nan | 1043 reader jobs missing | 1043 reader jobs missing   |                         nan |
| fact_cov+fill_cov|plain | page_rel                       |                         1.1 |                             1.7 |                              nan | 45/32 p=0.171            | 76/56 p=0.098              |                         nan |
| fact_cov+fill_cov|full  | page_rel                       |                         1.2 |                             1.2 |                              nan | 49/35 p=0.156            | 78/64 p=0.275              |                         nan |
| fact_cov+fill_cov|plain | fact_rel+fill_q|plain          |                         0.5 |                             0.2 |                              nan | 11/5 p=0.210             | 12/10 p=0.832              |                         nan |
| fact_cov+fill_cov|full  | fact_rel+fill_q|full           |                         0.1 |                            -0.1 |                              nan | 8/7 p=1.000              | 10/11 p=1.000              |                         nan |
| fact_rel+fill_q|plain   | page_rel                       |                         0.6 |                             1.5 |                              nan | 45/38 p=0.510            | 74/56 p=0.136              |                         nan |

### multi-page, k = 3

| a                       | b                              |    n |   a % |   b % |   diff pp |   ci lo |   ci hi |   W |   L |        p |   changed % | dev W/L   | test W/L   |
|:------------------------|:-------------------------------|-----:|------:|------:|----------:|--------:|--------:|----:|----:|---------:|------------:|:----------|:-----------|
| fact_cov+fill_cov|plain | fact_rel+fill_cov|plain        | 1176 |  32.7 |  33.1 |    -0.425 |  -1.06  |   0.185 |   4 |   9 | 0.267    |        7.57 | 1/4       | 3/5        |
| fact_cov+fill_cov|plain | fact_rel+fill_rel|plain        | 1176 |  32.7 |  32.6 |     0.085 |  -1.48  |   1.61  |  39 |  38 | 1        |       42    | 14/11     | 25/27      |
| need_cov                | need_rel                       | 1176 |  29.8 |  28.3 |     1.45  |   0     |   2.95  |  45 |  28 | 0.0604   |       44.5  | 21/12     | 24/16      |
| fact_cov+fill_cov|full  | fact_rel+fill_cov|full         | 1176 |  33.7 |  34   |    -0.34  |  -0.947 |   0.267 |   4 |   8 | 0.388    |        7.57 | 1/4       | 3/4        |
| fact_cov+fill_cov|full  | fact_rel+fill_rel|full         | 1176 |  33.7 |  33.2 |     0.51  |  -1.1   |   2.14  |  40 |  34 | 0.561    |       39    | 14/12     | 26/22      |
| fact_cov+fill_cov|plain | fact_cov+fill_rel|plain        | 1176 |  32.7 |  32.2 |     0.425 |  -0.957 |   1.82  |  35 |  30 | 0.62     |       35.5  | 13/7      | 22/23      |
| fact_cov+fill_cov|full  | fact_cov+fill_rel|full         | 1176 |  33.7 |  32.8 |     0.85  |  -0.558 |   2.27  |  36 |  26 | 0.253    |       32.5  | 13/8      | 23/18      |
| fact_cov+fill_cov|plain | fact_rel_strict+fill_cov|plain | 1176 |  32.7 |  32.9 |    -0.255 |  -0.911 |   0.357 |   5 |   8 | 0.581    |        6.72 | 1/5       | 4/3        |
| fact_cov+fill_cov|plain | fact_rel_max+fill_cov|plain    | 1176 |  32.7 |  32.6 |     0.085 |  -0.382 |   0.647 |   4 |   3 | 1        |        5.1  | 0/1       | 4/2        |
| fact_rel+fill_cov|plain | fact_rel+fill_rel|plain        | 1176 |  33.1 |  32.6 |     0.51  |  -0.852 |   1.85  |  35 |  29 | 0.532    |       34.4  | 13/7      | 22/22      |
| need_cov                | decomp_rrf                     | 1176 |  29.8 |  26.8 |     2.98  |   1.4   |   4.63  |  56 |  21 | 8.22e-05 |       41.1  | 21/10     | 35/11      |
| need_rel                | page_rel                       | 1176 |  28.3 |  28.6 |    -0.255 |  -1.9   |   1.34  |  39 |  42 | 0.824    |       48    | 11/18     | 28/24      |
| need_cov                | page_rel                       | 1176 |  29.8 |  28.6 |     1.19  |   0.267 |   2.16  |  21 |   7 | 0.0125   |       15.8  | 5/3       | 16/4       |
| elem_cov_mod            | elem_need_rel                  | 1176 |  27   |  26.9 |     0.17  |  -1.86  |   2.05  |  68 |  66 | 0.931    |       62.5  | 21/21     | 47/45      |
| fact_rel+fill_rel|plain | page_rel                       | 1176 |  32.6 |  28.6 |     4     |   1.51  |   6.66  | 114 |  67 | 0.00059  |       75.4  | 39/25     | 75/42      |
| fact_rel+fill_rel|plain | elem_need_rel                  | 1176 |  32.6 |  26.9 |     5.7   |   3.73  |   7.64  |  94 |  27 | 7.14e-10 |       42.7  | 24/8      | 70/19      |
| fact_cov+fill_cov|plain | page_rel                       | 1176 |  32.7 |  28.6 |     4.08  |   1.73  |   6.47  | 103 |  55 | 0.000166 |       65.7  | 35/18     | 68/37      |
| fact_cov+fill_cov|full  | page_rel                       | 1176 |  33.7 |  28.6 |     5.1   |   2.71  |   7.46  | 111 |  51 | 2.77e-06 |       68.6  | 37/18     | 74/33      |
| fact_cov+fill_cov|plain | fact_rel+fill_q|plain          | 1176 |  32.7 |  33.8 |    -1.11  |  -2.03  |  -0.172 |   7 |  20 | 0.0192   |       17.9  | 3/6       | 4/14       |
| fact_cov+fill_cov|full  | fact_rel+fill_q|full           | 1176 |  33.7 |  34.4 |    -0.68  |  -1.53  |   0.174 |   8 |  16 | 0.152    |       16.7  | 2/7       | 6/9        |
| fact_rel+fill_q|plain   | page_rel                       | 1176 |  33.8 |  28.6 |     5.19  |   2.84  |   7.47  | 112 |  51 | 2.01e-06 |       63.7  | 37/17     | 75/34      |

### single-page control, k = 5

| a                       | b                              |    n |   a % |   b % |   diff pp |   ci lo |   ci hi |   W |   L |        p |   changed % | dev W/L   | test W/L   |
|:------------------------|:-------------------------------|-----:|------:|------:|----------:|--------:|--------:|----:|----:|---------:|------------:|:----------|:-----------|
| fact_cov+fill_cov|plain | fact_rel+fill_cov|plain        | 1091 |  93.8 |  93.6 |    0.183  |  0      |   0.47  |   2 |   0 | 0.5      |       0.917 | 0/0       | 2/0        |
| fact_cov+fill_cov|plain | fact_rel+fill_rel|plain        | 1091 |  93.8 |  93.6 |    0.183  | -0.496  |   0.93  |   9 |   7 | 0.804    |      78.6   | 3/3       | 6/4        |
| need_cov                | need_rel                       | 1091 |  92.6 |  92   |    0.55   | -0.267  |   1.47  |  14 |   8 | 0.286    |      64     | 4/2       | 10/6       |
| fact_cov+fill_cov|full  | fact_rel+fill_cov|full         | 1091 |  93.9 |  93.7 |    0.183  |  0      |   0.47  |   2 |   0 | 0.5      |       0.917 | 0/0       | 2/0        |
| fact_cov+fill_cov|full  | fact_rel+fill_rel|full         | 1091 |  93.9 |  93.7 |    0.183  | -0.461  |   0.87  |   8 |   6 | 0.791    |      74.7   | 2/3       | 6/3        |
| fact_cov+fill_cov|plain | fact_cov+fill_rel|plain        | 1091 |  93.8 |  93.8 |    0      | -0.697  |   0.75  |   7 |   7 | 1        |      77.8   | 3/3       | 4/4        |
| fact_cov+fill_cov|full  | fact_cov+fill_rel|full         | 1091 |  93.9 |  93.9 |    0      | -0.645  |   0.716 |   6 |   6 | 1        |      74.1   | 2/3       | 4/3        |
| fact_cov+fill_cov|plain | fact_rel_strict+fill_cov|plain | 1091 |  93.8 |  93.6 |    0.183  | -0.172  |   0.543 |   3 |   1 | 0.625    |       1.01  | 0/0       | 3/1        |
| fact_cov+fill_cov|plain | fact_rel_max+fill_cov|plain    | 1091 |  93.8 |  93.7 |    0.0917 |  0      |   0.282 |   1 |   0 | 1        |       0.825 | 0/0       | 1/0        |
| fact_rel+fill_cov|plain | fact_rel+fill_rel|plain        | 1091 |  93.6 |  93.6 |    0      | -0.697  |   0.75  |   7 |   7 | 1        |      77.7   | 3/3       | 4/4        |
| need_cov                | decomp_rrf                     | 1091 |  92.6 |  91.8 |    0.733  |  0      |   1.61  |  13 |   5 | 0.0963   |      54.2   | 4/1       | 9/4        |
| need_rel                | page_rel                       | 1091 |  92   |  92.6 |   -0.55   | -1.44   |   0.19  |   8 |  14 | 0.286    |      64.9   | 2/3       | 6/11       |
| need_cov                | page_rel                       | 1091 |  92.6 |  92.6 |    0      | -0.366  |   0.367 |   2 |   2 | 1        |       5.22  | 1/0       | 1/2        |
| elem_cov_mod            | elem_need_rel                  | 1091 |  93.1 |  90   |    3.12   |  1.62   |   4.75  |  47 |  13 | 1.21e-05 |      82.4   | 13/4      | 34/9       |
| fact_rel+fill_rel|plain | page_rel                       | 1091 |  93.6 |  92.6 |    1.01   | -0.157  |   2.22  |  28 |  17 | 0.135    |      87.3   | 7/6       | 21/11      |
| fact_rel+fill_rel|plain | elem_need_rel                  | 1091 |  93.6 |  90   |    3.57   |  2.24   |   5.03  |  46 |   7 | 4e-08    |      12.4   | 11/1      | 35/6       |
| fact_cov+fill_cov|plain | page_rel                       | 1091 |  93.8 |  92.6 |    1.19   |  0.0937 |   2.41  |  25 |  12 | 0.047    |      67.1   | 5/4       | 20/8       |
| fact_cov+fill_cov|full  | page_rel                       | 1091 |  93.9 |  92.6 |    1.28   |  0.187  |   2.49  |  25 |  11 | 0.0288   |      75.3   | 5/4       | 20/7       |
| fact_cov+fill_cov|plain | fact_rel+fill_q|plain          | 1091 |  93.8 |  93.9 |   -0.0917 | -0.482  |   0.283 |   2 |   3 | 1        |       8.62  | 0/2       | 2/1        |
| fact_cov+fill_cov|full  | fact_rel+fill_q|full           | 1091 |  93.9 |  94   |   -0.0917 | -0.482  |   0.283 |   2 |   3 | 1        |       7.52  | 0/2       | 2/1        |
| fact_rel+fill_q|plain   | page_rel                       | 1091 |  93.9 |  92.6 |    1.28   |  0.26   |   2.41  |  24 |  10 | 0.0243   |      64.3   | 5/2       | 19/8       |

## Paired comparisons, mmlb v2_page_hyb

### multi-page, k = 5

| a                       | b                              |   n |   a % |   b % |   diff pp |   ci lo |   ci hi |   W |   L |        p |   changed % | dev W/L   | test W/L   |
|:------------------------|:-------------------------------|----:|------:|------:|----------:|--------:|--------:|----:|----:|---------:|------------:|:----------|:-----------|
| fact_cov+fill_cov|plain | fact_rel+fill_cov|plain        | 310 |  63.5 |  64.5 |    -0.968 |  -2.12  |   0     |   0 |   3 | 0.25     |        3.23 | 0/1       | 0/2        |
| fact_cov+fill_cov|plain | fact_rel+fill_rel|plain        | 310 |  63.5 |  61.9 |     1.61  |  -1.96  |   5.35  |  17 |  12 | 0.458    |       70.6  | 8/3       | 9/9        |
| need_cov                | need_rel                       | 310 |  55.5 |  51.3 |     4.19  |   0.333 |   8.25  |  22 |   9 | 0.0294   |       63.2  | 9/2       | 13/7       |
| fact_cov+fill_cov|full  | fact_rel+fill_cov|full         | 310 |  65.2 |  66.1 |    -0.968 |  -2.12  |   0     |   0 |   3 | 0.25     |        3.23 | 0/1       | 0/2        |
| fact_cov+fill_cov|full  | fact_rel+fill_rel|full         | 310 |  65.2 |  63.5 |     1.61  |  -1.98  |   5.39  |  17 |  12 | 0.458    |       67.1  | 8/2       | 9/10       |
| fact_cov+fill_cov|plain | fact_cov+fill_rel|plain        | 310 |  63.5 |  61   |     2.58  |  -0.647 |   5.9   |  17 |   9 | 0.169    |       68.7  | 8/2       | 9/7        |
| fact_cov+fill_cov|full  | fact_cov+fill_rel|full         | 310 |  65.2 |  62.6 |     2.58  |  -0.652 |   5.84  |  17 |   9 | 0.169    |       65.2  | 8/1       | 9/8        |
| fact_cov+fill_cov|plain | fact_rel_strict+fill_cov|plain | 310 |  63.5 |  63.5 |     0     |  -1.27  |   1.29  |   2 |   2 | 1        |        3.23 | 1/1       | 1/1        |
| fact_cov+fill_cov|plain | fact_rel_max+fill_cov|plain    | 310 |  63.5 |  64.2 |    -0.645 |  -1.64  |   0     |   0 |   2 | 0.5      |        2.9  | 0/1       | 0/1        |
| fact_rel+fill_cov|plain | fact_rel+fill_rel|plain        | 310 |  64.5 |  61.9 |     2.58  |  -0.647 |   5.9   |  17 |   9 | 0.169    |       67.4  | 8/2       | 9/7        |
| need_cov                | decomp_rrf                     | 310 |  55.5 |  49.4 |     6.13  |   2.74  |   9.97  |  24 |   5 | 0.000546 |       55.2  | 7/0       | 17/5       |
| need_rel                | page_rel                       | 310 |  51.3 |  53.5 |    -2.26  |  -6.53  |   1.55  |  14 |  21 | 0.311    |       63.9  | 4/9       | 10/12      |
| need_cov                | page_rel                       | 310 |  55.5 |  53.5 |     1.94  |   0.633 |   3.54  |   6 |   0 | 0.0312   |       13.2  | 2/0       | 4/0        |
| elem_cov_mod            | elem_need_rel                  | 310 |  56.8 |  47.1 |     9.68  |   5.25  |  14.4   |  43 |  13 | 7.33e-05 |       80.3  | 18/3      | 25/10      |
| fact_rel+fill_rel|plain | page_rel                       | 310 |  61.9 |  53.5 |     8.39  |   3.32  |  13.3   |  41 |  15 | 0.000686 |       88.1  | 14/9      | 27/6       |
| fact_rel+fill_rel|plain | elem_need_rel                  | 310 |  61.9 |  47.1 |    14.8   |  10.6   |  19.2   |  47 |   1 | 3.48e-13 |       34.2  | 18/0      | 29/1       |
| fact_cov+fill_cov|plain | page_rel                       | 310 |  63.5 |  53.5 |    10     |   6     |  14.1   |  38 |   7 | 3.12e-06 |       67.7  | 14/4      | 24/3       |
| fact_cov+fill_cov|full  | page_rel                       | 310 |  65.2 |  53.5 |    11.6   |   7.21  |  15.9   |  45 |   9 | 7.29e-07 |       73.2  | 16/4      | 29/5       |
| fact_cov+fill_cov|plain | fact_rel+fill_q|plain          | 310 |  63.5 |  63.9 |    -0.323 |  -1.45  |   0.692 |   2 |   3 | 1        |       14.5  | 1/1       | 1/2        |
| fact_cov+fill_cov|full  | fact_rel+fill_q|full           | 310 |  65.2 |  65.5 |    -0.323 |  -1.45  |   0.692 |   2 |   3 | 1        |       17.1  | 1/1       | 1/2        |
| fact_rel+fill_q|plain   | page_rel                       | 310 |  63.9 |  53.5 |    10.3   |   6.3   |  14.2   |  36 |   4 | 1.86e-07 |       64.8  | 13/3      | 23/1       |

### multi-page, k = 5, reader answers from the cache (accuracy difference a - b, W/L, McNemar)

| a                       | b                              |   reader_qwen3vl8b acc diff |   reader_cot_qwen3vl8b acc diff |   reader_cot_qwen3vl32b acc diff | reader_qwen3vl8b W/L    | reader_cot_qwen3vl8b W/L   | reader_cot_qwen3vl32b W/L   |
|:------------------------|:-------------------------------|----------------------------:|--------------------------------:|---------------------------------:|:------------------------|:---------------------------|:----------------------------|
| fact_cov+fill_cov|plain | fact_rel+fill_cov|plain        |                        -0.6 |                             0.6 |                              0   | 0/2 p=0.500             | 3/1 p=0.625                | 1/1 p=1.000                 |
| fact_cov+fill_cov|plain | fact_rel+fill_rel|plain        |                       nan   |                           nan   |                            nan   | 181 reader jobs missing | 191 reader jobs missing    | 191 reader jobs missing     |
| need_cov                | need_rel                       |                       nan   |                           nan   |                            nan   | 167 reader jobs missing | 175 reader jobs missing    | 175 reader jobs missing     |
| fact_cov+fill_cov|full  | fact_rel+fill_cov|full         |                        -0.6 |                             0.6 |                              0   | 0/2 p=0.500             | 3/1 p=0.625                | 1/1 p=1.000                 |
| fact_cov+fill_cov|full  | fact_rel+fill_rel|full         |                       nan   |                           nan   |                            nan   | 178 reader jobs missing | 188 reader jobs missing    | 188 reader jobs missing     |
| fact_cov+fill_cov|plain | fact_cov+fill_rel|plain        |                       nan   |                           nan   |                            nan   | 185 reader jobs missing | 195 reader jobs missing    | 195 reader jobs missing     |
| fact_cov+fill_cov|full  | fact_cov+fill_rel|full         |                       nan   |                           nan   |                            nan   | 182 reader jobs missing | 192 reader jobs missing    | 192 reader jobs missing     |
| fact_cov+fill_cov|plain | fact_rel_strict+fill_cov|plain |                       nan   |                           nan   |                            nan   | 4 reader jobs missing   | 4 reader jobs missing      | 4 reader jobs missing       |
| fact_cov+fill_cov|plain | fact_rel_max+fill_cov|plain    |                       nan   |                           nan   |                            nan   | 1 reader jobs missing   | 1 reader jobs missing      | 1 reader jobs missing       |
| fact_rel+fill_cov|plain | fact_rel+fill_rel|plain        |                       nan   |                           nan   |                            nan   | 181 reader jobs missing | 191 reader jobs missing    | 191 reader jobs missing     |
| need_cov                | decomp_rrf                     |                       nan   |                           nan   |                            nan   | 155 reader jobs missing | 157 reader jobs missing    | 157 reader jobs missing     |
| need_rel                | page_rel                       |                       nan   |                           nan   |                            nan   | 167 reader jobs missing | 175 reader jobs missing    | 175 reader jobs missing     |
| need_cov                | page_rel                       |                         0.3 |                             0.3 |                              1.6 | 2/1 p=1.000             | 6/5 p=1.000                | 7/2 p=0.180                 |
| elem_cov_mod            | elem_need_rel                  |                       nan   |                           nan   |                            nan   | 258 reader jobs missing | 267 reader jobs missing    | 267 reader jobs missing     |
| fact_rel+fill_rel|plain | page_rel                       |                       nan   |                           nan   |                            nan   | 181 reader jobs missing | 191 reader jobs missing    | 191 reader jobs missing     |
| fact_rel+fill_rel|plain | elem_need_rel                  |                       nan   |                           nan   |                            nan   | 273 reader jobs missing | 283 reader jobs missing    | 283 reader jobs missing     |
| fact_cov+fill_cov|plain | page_rel                       |                         1.9 |                             4.5 |                              5.5 | 14/8 p=0.286            | 29/15 p=0.049              | 30/13 p=0.014               |
| fact_cov+fill_cov|full  | page_rel                       |                         1.6 |                             5.8 |                              5.2 | 14/9 p=0.405            | 31/13 p=0.010              | 33/17 p=0.033               |
| fact_cov+fill_cov|plain | fact_rel+fill_q|plain          |                        -1.9 |                             0.6 |                              0.3 | 0/6 p=0.031             | 5/3 p=0.727                | 3/2 p=1.000                 |
| fact_cov+fill_cov|full  | fact_rel+fill_q|full           |                        -2.3 |                             1   |                             -0.3 | 0/7 p=0.016             | 6/3 p=0.508                | 3/4 p=1.000                 |
| fact_rel+fill_q|plain   | page_rel                       |                         3.9 |                             3.9 |                              5.2 | 17/5 p=0.017            | 26/14 p=0.081              | 28/12 p=0.017               |

### multi-page, k = 3

| a                       | b                              |   n |   a % |   b % |   diff pp |   ci lo |   ci hi |   W |   L |        p |   changed % | dev W/L   | test W/L   |
|:------------------------|:-------------------------------|----:|------:|------:|----------:|--------:|--------:|----:|----:|---------:|------------:|:----------|:-----------|
| fact_cov+fill_cov|plain | fact_rel+fill_cov|plain        | 310 |  51.3 |  51.9 |    -0.645 |  -1.97  |   0.627 |   1 |   3 | 0.625    |        5.81 | 0/1       | 1/2        |
| fact_cov+fill_cov|plain | fact_rel+fill_rel|plain        | 310 |  51.3 |  50.6 |     0.645 |  -2.45  |   3.88  |  12 |  10 | 0.832    |       41.9  | 6/2       | 6/8        |
| need_cov                | need_rel                       | 310 |  40.3 |  35.2 |     5.16  |   1.62  |   8.94  |  24 |   8 | 0.007    |       50.3  | 8/3       | 16/5       |
| fact_cov+fill_cov|full  | fact_rel+fill_cov|full         | 310 |  53.2 |  53.9 |    -0.645 |  -1.97  |   0.627 |   1 |   3 | 0.625    |        5.81 | 0/1       | 1/2        |
| fact_cov+fill_cov|full  | fact_rel+fill_rel|full         | 310 |  53.2 |  50.3 |     2.9   |  -0.341 |   6.33  |  16 |   7 | 0.0931   |       39.7  | 8/2       | 8/5        |
| fact_cov+fill_cov|plain | fact_cov+fill_rel|plain        | 310 |  51.3 |  50   |     1.29  |  -1.54  |   4.12  |  11 |   7 | 0.481    |       36.8  | 6/1       | 5/6        |
| fact_cov+fill_cov|full  | fact_cov+fill_rel|full         | 310 |  53.2 |  49.7 |     3.55  |   0.673 |   6.62  |  15 |   4 | 0.0192   |       34.5  | 8/1       | 7/3        |
| fact_cov+fill_cov|plain | fact_rel_strict+fill_cov|plain | 310 |  51.3 |  51.9 |    -0.645 |  -1.65  |   0     |   0 |   2 | 0.5      |        5.16 | 0/1       | 0/1        |
| fact_cov+fill_cov|plain | fact_rel_max+fill_cov|plain    | 310 |  51.3 |  51.6 |    -0.323 |  -1.02  |   0     |   0 |   1 | 1        |        3.87 | 0/0       | 0/1        |
| fact_rel+fill_cov|plain | fact_rel+fill_rel|plain        | 310 |  51.9 |  50.6 |     1.29  |  -1.54  |   4.12  |  11 |   7 | 0.481    |       36.1  | 6/1       | 5/6        |
| need_cov                | decomp_rrf                     | 310 |  40.3 |  32.6 |     7.74  |   3.46  |  12.3   |  33 |   9 | 0.000272 |       49    | 9/5       | 24/4       |
| need_rel                | page_rel                       | 310 |  35.2 |  39.7 |    -4.52  |  -8.28  |  -1.1   |   9 |  23 | 0.0201   |       53.5  | 2/7       | 7/16       |
| need_cov                | page_rel                       | 310 |  40.3 |  39.7 |     0.645 |  -1.67  |   2.95  |   8 |   6 | 0.791    |       20    | 2/2       | 6/4        |
| elem_cov_mod            | elem_need_rel                  | 310 |  40   |  33.9 |     6.13  |   2.25  |  10.4   |  28 |   9 | 0.00256  |       61    | 10/2      | 18/7       |
| fact_rel+fill_rel|plain | page_rel                       | 310 |  50.6 |  39.7 |    11     |   5.84  |  16.1   |  51 |  17 | 4.45e-05 |       78.1  | 18/7      | 33/10      |
| fact_rel+fill_rel|plain | elem_need_rel                  | 310 |  50.6 |  33.9 |    16.8   |  12.4   |  21.6   |  56 |   4 | 9.08e-13 |       44.2  | 20/2      | 36/2       |
| fact_cov+fill_cov|plain | page_rel                       | 310 |  51.3 |  39.7 |    11.6   |   6.69  |  16.6   |  50 |  14 | 7.07e-06 |       67.7  | 19/4      | 31/10      |
| fact_cov+fill_cov|full  | page_rel                       | 310 |  53.2 |  39.7 |    13.5   |   8.7   |  18.5   |  55 |  13 | 2.75e-07 |       72.3  | 22/4      | 33/9       |
| fact_cov+fill_cov|plain | fact_rel+fill_q|plain          | 310 |  51.3 |  51.6 |    -0.323 |  -2.66  |   2.03  |   5 |   6 | 1        |       19    | 1/1       | 4/5        |
| fact_cov+fill_cov|full  | fact_rel+fill_q|full           | 310 |  53.2 |  53.2 |     0     |  -2.23  |   2.22  |   6 |   6 | 1        |       20    | 3/1       | 3/5        |
| fact_rel+fill_q|plain   | page_rel                       | 310 |  51.6 |  39.7 |    11.9   |   7.05  |  16.8   |  49 |  12 | 1.97e-06 |       64.8  | 18/3      | 31/9       |

### single-page control, k = 5

| a                       | b                              |   n |   a % |   b % |   diff pp |   ci lo |   ci hi |   W |   L |        p |   changed % | dev W/L   | test W/L   |
|:------------------------|:-------------------------------|----:|------:|------:|----------:|--------:|--------:|----:|----:|---------:|------------:|:----------|:-----------|
| fact_cov+fill_cov|plain | fact_rel+fill_cov|plain        | 453 |  91.2 |  91.2 |     0     |   0     |   0     |   0 |   0 | 1        |       0.662 | 0/0       | 0/0        |
| fact_cov+fill_cov|plain | fact_rel+fill_rel|plain        | 453 |  91.2 |  90.1 |     1.1   |  -0.449 |   2.78  |  10 |   5 | 0.302    |      79     | 4/0       | 6/5        |
| need_cov                | need_rel                       | 453 |  87.6 |  87.2 |     0.442 |  -1.79  |   2.69  |  16 |  14 | 0.856    |      62.7   | 4/3       | 12/11      |
| fact_cov+fill_cov|full  | fact_rel+fill_cov|full         | 453 |  90.5 |  90.5 |     0     |   0     |   0     |   0 |   0 | 1        |       0.662 | 0/0       | 0/0        |
| fact_cov+fill_cov|full  | fact_rel+fill_rel|full         | 453 |  90.5 |  89.8 |     0.662 |  -0.933 |   2.34  |   9 |   6 | 0.607    |      76.8   | 4/0       | 5/6        |
| fact_cov+fill_cov|plain | fact_cov+fill_rel|plain        | 453 |  91.2 |  90.1 |     1.1   |  -0.449 |   2.78  |  10 |   5 | 0.302    |      78.6   | 4/0       | 6/5        |
| fact_cov+fill_cov|full  | fact_cov+fill_rel|full         | 453 |  90.5 |  89.8 |     0.662 |  -0.933 |   2.34  |   9 |   6 | 0.607    |      76.4   | 4/0       | 5/6        |
| fact_cov+fill_cov|plain | fact_rel_strict+fill_cov|plain | 453 |  91.2 |  90.9 |     0.221 |   0     |   0.706 |   1 |   0 | 1        |       1.1   | 0/0       | 1/0        |
| fact_cov+fill_cov|plain | fact_rel_max+fill_cov|plain    | 453 |  91.2 |  91.2 |     0     |   0     |   0     |   0 |   0 | 1        |       0.662 | 0/0       | 0/0        |
| fact_rel+fill_cov|plain | fact_rel+fill_rel|plain        | 453 |  91.2 |  90.1 |     1.1   |  -0.449 |   2.78  |  10 |   5 | 0.302    |      78.4   | 4/0       | 6/5        |
| need_cov                | decomp_rrf                     | 453 |  87.6 |  85.9 |     1.77  |   0.205 |   3.61  |  14 |   6 | 0.115    |      48.8   | 6/1       | 8/5        |
| need_rel                | page_rel                       | 453 |  87.2 |  87.4 |    -0.221 |  -2.48  |   2.06  |  15 |  16 | 1        |      62.9   | 4/4       | 11/12      |
| need_cov                | page_rel                       | 453 |  87.6 |  87.4 |     0.221 |   0     |   0.745 |   1 |   0 | 1        |       6.4   | 1/0       | 0/0        |
| elem_cov_mod            | elem_need_rel                  | 453 |  88.7 |  83.7 |     5.08  |   2.23  |   7.88  |  33 |  10 | 0.000606 |      82.3   | 9/2       | 24/8       |
| fact_rel+fill_rel|plain | page_rel                       | 453 |  90.1 |  87.4 |     2.65  |  -0.648 |   6.31  |  27 |  15 | 0.0884   |      88.7   | 11/6      | 16/9       |
| fact_rel+fill_rel|plain | elem_need_rel                  | 453 |  90.1 |  83.7 |     6.4   |   3.82  |   8.97  |  31 |   2 | 1.31e-07 |      13     | 7/1       | 24/1       |
| fact_cov+fill_cov|plain | page_rel                       | 453 |  91.2 |  87.4 |     3.75  |   0.683 |   7.08  |  24 |   7 | 0.00333  |      70.2   | 11/2      | 13/5       |
| fact_cov+fill_cov|full  | page_rel                       | 453 |  90.5 |  87.4 |     3.09  |   0     |   6.68  |  23 |   9 | 0.0201   |      73.1   | 11/2      | 12/7       |
| fact_cov+fill_cov|plain | fact_rel+fill_q|plain          | 453 |  91.2 |  91.4 |    -0.221 |  -1.05  |   0.462 |   1 |   2 | 1        |       9.49  | 0/1       | 1/1        |
| fact_cov+fill_cov|full  | fact_rel+fill_q|full           | 453 |  90.5 |  90.7 |    -0.221 |  -1.05  |   0.462 |   1 |   2 | 1        |      10.4   | 0/1       | 1/1        |
| fact_rel+fill_q|plain   | page_rel                       | 453 |  91.4 |  87.4 |     3.97  |   1.1   |   7.38  |  23 |   5 | 0.000912 |      69.3   | 11/1      | 12/4       |

## Paired comparisons, longdocurl v2_page_hyb

### multi-page, k = 5

| a                       | b                              |    n |   a % |   b % |   diff pp |   ci lo |   ci hi |   W |   L |        p |   changed % | dev W/L   | test W/L   |
|:------------------------|:-------------------------------|-----:|------:|------:|----------:|--------:|--------:|----:|----:|---------:|------------:|:----------|:-----------|
| fact_cov+fill_cov|plain | fact_rel+fill_cov|plain        | 1176 |  46.8 |  46.7 |     0.085 | -0.419  |  0.581  |   5 |   4 | 1        |        4    | 1/2       | 4/2        |
| fact_cov+fill_cov|plain | fact_rel+fill_rel|plain        | 1176 |  46.8 |  45.1 |     1.7   | -0.0862 |  3.52   |  64 |  44 | 0.067    |       67.9  | 16/10     | 48/34      |
| need_cov                | need_rel                       | 1176 |  43.1 |  41.4 |     1.7   |  0.165  |  3.34   |  58 |  38 | 0.0519   |       66.8  | 16/11     | 42/27      |
| fact_cov+fill_cov|full  | fact_rel+fill_cov|full         | 1176 |  47.4 |  47.5 |    -0.085 | -0.524  |  0.345  |   3 |   4 | 1        |        4.25 | 1/2       | 2/2        |
| fact_cov+fill_cov|full  | fact_rel+fill_rel|full         | 1176 |  47.4 |  45.9 |     1.53  | -0.0809 |  3.26   |  58 |  40 | 0.0854   |       65.3  | 17/10     | 41/30      |
| fact_cov+fill_cov|plain | fact_cov+fill_rel|plain        | 1176 |  46.8 |  45.2 |     1.62  | -0.242  |  3.47   |  60 |  41 | 0.0728   |       64.7  | 15/9      | 45/32      |
| fact_cov+fill_cov|full  | fact_cov+fill_rel|full         | 1176 |  47.4 |  45.8 |     1.62  |  0      |  3.35   |  56 |  37 | 0.0614   |       61.9  | 16/8      | 40/29      |
| fact_cov+fill_cov|plain | fact_rel_strict+fill_cov|plain | 1176 |  46.8 |  46.9 |    -0.085 | -0.713  |  0.584  |   7 |   8 | 1        |        4.85 | 2/3       | 5/5        |
| fact_cov+fill_cov|plain | fact_rel_max+fill_cov|plain    | 1176 |  46.8 |  46.7 |     0.085 | -0.417  |  0.563  |   5 |   4 | 1        |        3.91 | 1/2       | 4/2        |
| fact_rel+fill_cov|plain | fact_rel+fill_rel|plain        | 1176 |  46.7 |  45.1 |     1.62  | -0.158  |  3.45   |  59 |  40 | 0.0699   |       63.9  | 15/8      | 44/32      |
| need_cov                | decomp_rrf                     | 1176 |  43.1 |  40.6 |     2.55  |  0.898  |  4.4    |  59 |  29 | 0.00182  |       57.7  | 19/13     | 40/16      |
| need_rel                | page_rel                       | 1176 |  41.4 |  42.9 |    -1.45  | -3.11   |  0.0824 |  42 |  59 | 0.111    |       67    | 13/17     | 29/42      |
| need_cov                | page_rel                       | 1176 |  43.1 |  42.9 |     0.255 | -0.531  |  1.08   |  11 |   8 | 0.648    |       10.4  | 3/2       | 8/6        |
| elem_cov_mod            | elem_need_rel                  | 1176 |  41.4 |  38.2 |     3.23  |  1.12   |  5.49   | 100 |  62 | 0.00352  |       80.7  | 28/19     | 72/43      |
| fact_rel+fill_rel|plain | page_rel                       | 1176 |  45.1 |  42.9 |     2.21  | -0.498  |  4.75   | 106 |  80 | 0.0665   |       86.1  | 31/24     | 75/56      |
| fact_rel+fill_rel|plain | elem_need_rel                  | 1176 |  45.1 |  38.2 |     6.89  |  4.84   |  9.19   | 102 |  21 | 5.82e-14 |       35.7  | 33/8      | 69/13      |
| fact_cov+fill_cov|plain | page_rel                       | 1176 |  46.8 |  42.9 |     3.91  |  1.45   |  6.22   |  95 |  49 | 0.000157 |       72.7  | 29/16     | 66/33      |
| fact_cov+fill_cov|full  | page_rel                       | 1176 |  47.4 |  42.9 |     4.59  |  2.21   |  6.83   | 106 |  52 | 2.09e-05 |       77.4  | 35/17     | 71/35      |
| fact_cov+fill_cov|plain | fact_rel+fill_q|plain          | 1176 |  46.8 |  46.9 |    -0.085 | -0.8    |  0.625  |   8 |   9 | 1        |       15.6  | 3/3       | 5/6        |
| fact_cov+fill_cov|full  | fact_rel+fill_q|full           | 1176 |  47.4 |  47.7 |    -0.255 | -0.913  |  0.416  |   6 |   9 | 0.607    |       14.6  | 2/3       | 4/6        |
| fact_rel+fill_q|plain   | page_rel                       | 1176 |  46.9 |  42.9 |     4     |  1.79   |  6.21   |  93 |  46 | 8.27e-05 |       70.3  | 27/14     | 66/32      |

### multi-page, k = 5, reader answers from the cache (accuracy difference a - b, W/L, McNemar)

| a                       | b                              |   reader_qwen3vl8b acc diff |   reader_cot_qwen3vl8b acc diff |   reader_cot_qwen3vl32b acc diff | reader_qwen3vl8b W/L     | reader_cot_qwen3vl8b W/L   |   reader_cot_qwen3vl32b W/L |
|:------------------------|:-------------------------------|----------------------------:|--------------------------------:|---------------------------------:|:-------------------------|:---------------------------|----------------------------:|
| fact_cov+fill_cov|plain | fact_rel+fill_cov|plain        |                         0.1 |                            -0.3 |                              nan | 4/3 p=1.000              | 3/6 p=0.508                |                         nan |
| fact_cov+fill_cov|plain | fact_rel+fill_rel|plain        |                       nan   |                           nan   |                              nan | 662 reader jobs missing  | 662 reader jobs missing    |                         nan |
| need_cov                | need_rel                       |                       nan   |                           nan   |                              nan | 751 reader jobs missing  | 751 reader jobs missing    |                         nan |
| fact_cov+fill_cov|full  | fact_rel+fill_cov|full         |                         0.1 |                            -0.3 |                              nan | 4/3 p=1.000              | 4/8 p=0.388                |                         nan |
| fact_cov+fill_cov|full  | fact_rel+fill_rel|full         |                       nan   |                           nan   |                              nan | 642 reader jobs missing  | 642 reader jobs missing    |                         nan |
| fact_cov+fill_cov|plain | fact_cov+fill_rel|plain        |                       nan   |                           nan   |                              nan | 670 reader jobs missing  | 670 reader jobs missing    |                         nan |
| fact_cov+fill_cov|full  | fact_cov+fill_rel|full         |                       nan   |                           nan   |                              nan | 650 reader jobs missing  | 650 reader jobs missing    |                         nan |
| fact_cov+fill_cov|plain | fact_rel_strict+fill_cov|plain |                       nan   |                           nan   |                              nan | 15 reader jobs missing   | 15 reader jobs missing     |                         nan |
| fact_cov+fill_cov|plain | fact_rel_max+fill_cov|plain    |                       nan   |                           nan   |                              nan | 5 reader jobs missing    | 5 reader jobs missing      |                         nan |
| fact_rel+fill_cov|plain | fact_rel+fill_rel|plain        |                       nan   |                           nan   |                              nan | 662 reader jobs missing  | 662 reader jobs missing    |                         nan |
| need_cov                | decomp_rrf                     |                       nan   |                           nan   |                              nan | 652 reader jobs missing  | 652 reader jobs missing    |                         nan |
| need_rel                | page_rel                       |                       nan   |                           nan   |                              nan | 666 reader jobs missing  | 666 reader jobs missing    |                         nan |
| need_cov                | page_rel                       |                       nan   |                           nan   |                              nan | 91 reader jobs missing   | 91 reader jobs missing     |                         nan |
| elem_cov_mod            | elem_need_rel                  |                       nan   |                           nan   |                              nan | 1043 reader jobs missing | 1043 reader jobs missing   |                         nan |
| fact_rel+fill_rel|plain | page_rel                       |                       nan   |                           nan   |                              nan | 662 reader jobs missing  | 662 reader jobs missing    |                         nan |
| fact_rel+fill_rel|plain | elem_need_rel                  |                       nan   |                           nan   |                              nan | 1028 reader jobs missing | 1028 reader jobs missing   |                         nan |
| fact_cov+fill_cov|plain | page_rel                       |                         1.1 |                             1.1 |                              nan | 48/35 p=0.187            | 73/60 p=0.298              |                         nan |
| fact_cov+fill_cov|full  | page_rel                       |                         1.4 |                             1.3 |                              nan | 51/35 p=0.105            | 78/63 p=0.238              |                         nan |
| fact_cov+fill_cov|plain | fact_rel+fill_q|plain          |                         0   |                            -0.3 |                              nan | 9/9 p=1.000              | 12/15 p=0.701              |                         nan |
| fact_cov+fill_cov|full  | fact_rel+fill_q|full           |                         0   |                            -0.6 |                              nan | 8/8 p=1.000              | 9/16 p=0.230               |                         nan |
| fact_rel+fill_q|plain   | page_rel                       |                         1.1 |                             1.4 |                              nan | 46/33 p=0.177            | 75/59 p=0.195              |                         nan |

### multi-page, k = 3

| a                       | b                              |    n |   a % |   b % |   diff pp |   ci lo |   ci hi |   W |   L |        p |   changed % | dev W/L   | test W/L   |
|:------------------------|:-------------------------------|-----:|------:|------:|----------:|--------:|--------:|----:|----:|---------:|------------:|:----------|:-----------|
| fact_cov+fill_cov|plain | fact_rel+fill_cov|plain        | 1176 |  34.9 |  34.4 |     0.51  |  0      |   1.07  |   9 |   3 | 0.146    |        8.67 | 4/2       | 5/1        |
| fact_cov+fill_cov|plain | fact_rel+fill_rel|plain        | 1176 |  34.9 |  34   |     0.85  | -0.656  |   2.26  |  42 |  32 | 0.295    |       43.3  | 17/13     | 25/19      |
| need_cov                | need_rel                       | 1176 |  29.8 |  28.3 |     1.45  |  0      |   2.95  |  45 |  28 | 0.0604   |       44.5  | 21/12     | 24/16      |
| fact_cov+fill_cov|full  | fact_rel+fill_cov|full         | 1176 |  35.8 |  35.3 |     0.51  |  0      |   1.07  |   9 |   3 | 0.146    |        8.59 | 4/2       | 5/1        |
| fact_cov+fill_cov|full  | fact_rel+fill_rel|full         | 1176 |  35.8 |  35.1 |     0.68  | -0.708  |   1.92  |  38 |  30 | 0.396    |       39.5  | 16/15     | 22/15      |
| fact_cov+fill_cov|plain | fact_cov+fill_rel|plain        | 1176 |  34.9 |  34.5 |     0.34  | -1.11   |   1.69  |  34 |  30 | 0.708    |       35.8  | 13/12     | 21/18      |
| fact_cov+fill_cov|full  | fact_cov+fill_rel|full         | 1176 |  35.8 |  35.6 |     0.17  | -1.11   |   1.35  |  30 |  28 | 0.896    |       32.5  | 12/14     | 18/14      |
| fact_cov+fill_cov|plain | fact_rel_strict+fill_cov|plain | 1176 |  34.9 |  34.4 |     0.51  |  0.0818 |   0.988 |   8 |   2 | 0.109    |        8.08 | 3/2       | 5/0        |
| fact_cov+fill_cov|plain | fact_rel_max+fill_cov|plain    | 1176 |  34.9 |  34.9 |     0     | -0.503  |   0.546 |   6 |   6 | 1        |        6.55 | 2/4       | 4/2        |
| fact_rel+fill_cov|plain | fact_rel+fill_rel|plain        | 1176 |  34.4 |  34   |     0.34  | -1.1    |   1.63  |  33 |  29 | 0.704    |       34.6  | 13/11     | 20/18      |
| need_cov                | decomp_rrf                     | 1176 |  29.8 |  26.8 |     2.98  |  1.4    |   4.63  |  56 |  21 | 8.22e-05 |       41.1  | 21/10     | 35/11      |
| need_rel                | page_rel                       | 1176 |  28.3 |  28.6 |    -0.255 | -1.9    |   1.34  |  39 |  42 | 0.824    |       48    | 11/18     | 28/24      |
| need_cov                | page_rel                       | 1176 |  29.8 |  28.6 |     1.19  |  0.267  |   2.16  |  21 |   7 | 0.0125   |       15.8  | 5/3       | 16/4       |
| elem_cov_mod            | elem_need_rel                  | 1176 |  27   |  26.9 |     0.17  | -1.86   |   2.05  |  68 |  66 | 0.931    |       62.5  | 21/21     | 47/45      |
| fact_rel+fill_rel|plain | page_rel                       | 1176 |  34   |  28.6 |     5.44  |  2.8    |   8.08  | 124 |  60 | 2.74e-06 |       74.4  | 45/21     | 79/39      |
| fact_rel+fill_rel|plain | elem_need_rel                  | 1176 |  34   |  26.9 |     7.14  |  5.05   |   9.26  | 107 |  23 | 3.79e-14 |       44.2  | 34/8      | 73/15      |
| fact_cov+fill_cov|plain | page_rel                       | 1176 |  34.9 |  28.6 |     6.29  |  3.87   |   8.8   | 122 |  48 | 1.28e-08 |       64.8  | 44/16     | 78/32      |
| fact_cov+fill_cov|full  | page_rel                       | 1176 |  35.8 |  28.6 |     7.23  |  4.72   |   9.67  | 132 |  47 | 1.55e-10 |       68.4  | 47/18     | 85/29      |
| fact_cov+fill_cov|plain | fact_rel+fill_q|plain          | 1176 |  34.9 |  34.9 |    -0.085 | -0.974  |   0.828 |  15 |  16 | 1        |       19.5  | 8/5       | 7/11       |
| fact_cov+fill_cov|full  | fact_rel+fill_q|full           | 1176 |  35.8 |  36   |    -0.17  | -0.997  |   0.664 |  14 |  16 | 0.856    |       18.1  | 6/8       | 8/8        |
| fact_rel+fill_q|plain   | page_rel                       | 1176 |  34.9 |  28.6 |     6.38  |  3.98   |   8.74  | 120 |  45 | 4.57e-09 |       62.1  | 40/15     | 80/30      |

### single-page control, k = 5

| a                       | b                              |    n |   a % |   b % |   diff pp |   ci lo |   ci hi |   W |   L |        p |   changed % | dev W/L   | test W/L   |
|:------------------------|:-------------------------------|-----:|------:|------:|----------:|--------:|--------:|----:|----:|---------:|------------:|:----------|:-----------|
| fact_cov+fill_cov|plain | fact_rel+fill_cov|plain        | 1091 |  94.3 |  94.1 |    0.183  |  0      |   0.487 |   2 |   0 | 0.5      |       0.733 | 1/0       | 1/0        |
| fact_cov+fill_cov|plain | fact_rel+fill_rel|plain        | 1091 |  94.3 |  94   |    0.275  | -0.412  |   1.05  |   9 |   6 | 0.607    |      78.5   | 5/2       | 4/4        |
| need_cov                | need_rel                       | 1091 |  92.6 |  92   |    0.55   | -0.267  |   1.47  |  14 |   8 | 0.286    |      64     | 4/2       | 10/6       |
| fact_cov+fill_cov|full  | fact_rel+fill_cov|full         | 1091 |  94.4 |  94.2 |    0.183  |  0      |   0.487 |   2 |   0 | 0.5      |       0.733 | 1/0       | 1/0        |
| fact_cov+fill_cov|full  | fact_rel+fill_rel|full         | 1091 |  94.4 |  94.1 |    0.275  | -0.379  |   0.962 |   8 |   5 | 0.581    |      74.4   | 4/2       | 4/3        |
| fact_cov+fill_cov|plain | fact_cov+fill_rel|plain        | 1091 |  94.3 |  94.2 |    0.0917 | -0.56   |   0.833 |   7 |   6 | 1        |      77.7   | 4/2       | 3/4        |
| fact_cov+fill_cov|full  | fact_cov+fill_rel|full         | 1091 |  94.4 |  94.3 |    0.0917 | -0.49   |   0.779 |   6 |   5 | 1        |      73.7   | 3/2       | 3/3        |
| fact_cov+fill_cov|plain | fact_rel_strict+fill_cov|plain | 1091 |  94.3 |  93.9 |    0.458  |  0.0912 |   0.921 |   5 |   0 | 0.0625   |       1.28  | 2/0       | 3/0        |
| fact_cov+fill_cov|plain | fact_rel_max+fill_cov|plain    | 1091 |  94.3 |  94.3 |    0      |  0      |   0     |   0 |   0 | 1        |       0.642 | 0/0       | 0/0        |
| fact_rel+fill_cov|plain | fact_rel+fill_rel|plain        | 1091 |  94.1 |  94   |    0.0917 | -0.56   |   0.833 |   7 |   6 | 1        |      77.7   | 4/2       | 3/4        |
| need_cov                | decomp_rrf                     | 1091 |  92.6 |  91.8 |    0.733  |  0      |   1.61  |  13 |   5 | 0.0963   |      54.2   | 4/1       | 9/4        |
| need_rel                | page_rel                       | 1091 |  92   |  92.6 |   -0.55   | -1.44   |   0.19  |   8 |  14 | 0.286    |      64.9   | 2/3       | 6/11       |
| need_cov                | page_rel                       | 1091 |  92.6 |  92.6 |    0      | -0.366  |   0.367 |   2 |   2 | 1        |       5.22  | 1/0       | 1/2        |
| elem_cov_mod            | elem_need_rel                  | 1091 |  93.1 |  90   |    3.12   |  1.62   |   4.75  |  47 |  13 | 1.21e-05 |      82.4   | 13/4      | 34/9       |
| fact_rel+fill_rel|plain | page_rel                       | 1091 |  94   |  92.6 |    1.47   |  0.178  |   2.79  |  30 |  14 | 0.0226   |      87.2   | 9/5       | 21/9       |
| fact_rel+fill_rel|plain | elem_need_rel                  | 1091 |  94   |  90   |    4.03   |  2.62   |   5.55  |  49 |   5 | 3.89e-10 |      13.3   | 14/1      | 35/4       |
| fact_cov+fill_cov|plain | page_rel                       | 1091 |  94.3 |  92.6 |    1.74   |  0.746  |   2.91  |  26 |   7 | 0.00132  |      67.3   | 7/0       | 19/7       |
| fact_cov+fill_cov|full  | page_rel                       | 1091 |  94.4 |  92.6 |    1.83   |  0.868  |   3     |  26 |   6 | 0.000535 |      75.3   | 7/0       | 19/6       |
| fact_cov+fill_cov|plain | fact_rel+fill_q|plain          | 1091 |  94.3 |  94.2 |    0.0917 | -0.3    |   0.529 |   3 |   2 | 1        |       8.52  | 1/0       | 2/2        |
| fact_cov+fill_cov|full  | fact_rel+fill_q|full           | 1091 |  94.4 |  94.4 |    0      | -0.365  |   0.378 |   2 |   2 | 1        |       7.52  | 1/0       | 1/2        |
| fact_rel+fill_q|plain   | page_rel                       | 1091 |  94.2 |  92.6 |    1.65   |  0.599  |   2.83  |  26 |   8 | 0.00294  |      64.3   | 7/1       | 19/7       |

