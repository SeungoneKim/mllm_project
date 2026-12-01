# Stage-wise trace of gold evidence (written by rq12/stagewise.py)

Configuration on both benchmarks: v2_page_tab_nr, selector evidence_cont_tab0.25, k = 5, reader Qwen3-VL-8B reasoning first (reader_cot_qwen3vl8b). Multi-page questions only. 'Fact on page' means the VLM cites the page in at least one fact; whether that fact is correct is not checked here.

## Stages

|                                                     |   mmlb v2_page_tab_nr |   longdocurl v2_page_tab_nr |   mmlb v2_page_hyb |   longdocurl v2_page_hyb |
|:----------------------------------------------------|----------------------:|----------------------------:|-------------------:|-------------------------:|
| questions                                           |                 310.0 |                      1176.0 |              310.0 |                   1176.0 |
| gold pages                                          |                 744.0 |                      2734.0 |              744.0 |                   2734.0 |
| median doc pages                                    |                  30.0 |                        84.0 |               30.0 |                     84.0 |
| gold pages, median raw ColQwen rank                 |                   3.0 |                         3.0 |                3.0 |                      3.0 |
| gold pages ranked > 20 (%)                          |                  11.4 |                        14.1 |               11.4 |                     14.1 |
| top-k complete@5 (%)                                |                  53.5 |                        42.9 |               53.5 |                     42.9 |
| candidate-complete (%)                              |                  72.9 |                        58.4 |               75.8 |                     64.6 |
| gold pages in candidates (%)                        |                  82.7 |                        77.4 |               84.5 |                     81.1 |
| fact on gold page | in candidates (%)               |                  72.0 |                        70.3 |               71.4 |                     68.1 |
| all gold pages have a fact | candidate-complete (%) |                  51.8 |                        39.7 |               51.5 |                     37.1 |
| facts on non-gold candidate pages per question      |                   0.9 |                         1.2 |                0.8 |                      1.2 |
| selected | fact on gold page (%)                    |                  96.4 |                        96.9 |               97.8 |                     97.0 |
| selected | in candidates, no fact (%)               |                  70.3 |                        63.5 |               66.7 |                     60.2 |
| complete@5 | candidate-complete (%)                 |                  86.7 |                        75.8 |               84.3 |                     73.0 |
| complete@5 (%)                                      |                  64.5 |                        44.8 |               65.2 |                     47.4 |
| reader answers cached                               |                 310.0 |                      1176.0 |              310.0 |                   1176.0 |
| accuracy | complete (%)                             |                  54.0 |                        71.2 |               53.5 |                     69.2 |
| accuracy | incomplete (%)                           |                  21.8 |                        55.6 |               24.1 |                     56.8 |
| accuracy, gold pages (%)                            |                  51.3 |                        68.4 |               51.3 |                     68.4 |

## Where each question is lost (% of multi-page questions)

|                                                 |   mmlb v2_page_tab_nr |   longdocurl v2_page_tab_nr |   mmlb v2_page_hyb |   longdocurl v2_page_hyb |
|:------------------------------------------------|----------------------:|----------------------------:|-------------------:|-------------------------:|
| complete                                        |                  64.5 |                        44.8 |               65.2 |                     47.4 |
| a gold page never reaches the candidates        |                  25.8 |                        41.1 |               22.9 |                     35.1 |
| all in candidates, a gold page gets no fact     |                   8.1 |                        12.6 |               10.6 |                     15.8 |
| every gold page has a fact, one is not selected |                   1.6 |                         1.5 |                1.3 |                      1.6 |
| complete but wrong answer (% of all)            |                  29.7 |                        12.9 |               30.3 |                     14.6 |

