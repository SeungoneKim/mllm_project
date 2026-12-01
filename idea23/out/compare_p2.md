| pair | multi c@3 | multi c@5 | single c@3 | single c@5 | tables missed @5 (multi) | multi c@5 dev / test | vs ref @5 (W/L, p) dev | test |
|---|---|---|---|---|---|---|---|---|
| v1_r:coverage | 42.6 | 52.9 | 83.4 | 86.5 | 44.1 | 53.1 / 52.8 | ref | ref |
| v1_r:coverage_mod | 41.9 | 52.9 | 83.7 | 86.8 | 43.1 | 52.1 / 53.3 | 0/1, p=1.00 | 1/0, p=1.00 |
| v1_oracle:coverage_mod | 43.5 | 52.6 | 83.4 | 86.5 | 43.1 | 53.1 / 52.3 | 0/0, p=1.00 | 0/1, p=1.00 |
| v2_page_r:elem_coverage | 40.3 | 52.3 | 83.9 | 87.0 | 42.6 | 54.2 / 51.4 | 7/6, p=1.00 | 3/6, p=0.51 |
| v2_page_r:elem_coverage_mod | 38.1 | 51.9 | 84.5 | 87.4 | 42.1 | 52.1 / 51.9 | 7/8, p=1.00 | 3/5, p=0.73 |
| v2_oracle:elem_coverage_mod | 40.6 | 51.9 | 84.8 | 87.0 | 43.1 | 53.1 / 51.4 | 6/6, p=1.00 | 4/7, p=0.55 |

multi-page questions: 310 (96 dev), single-page: 453
