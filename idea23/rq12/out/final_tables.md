# Final report tables (written by rq12/report_final.py)

Multi-page complete@5 (%) unless marked; accuracy is the share of multi-page questions answered correctly from the 5 pages. Readers: 7B Qwen2.5-VL-7B, 8B Qwen3-VL-8B, 32B Qwen3-VL-32B-FP8; -R reasoning first. A dash: not run, or not every question cached.

## Retrieval ladder (k = 5)

| stage | selector | MMLB multi | MMLB test | MMLB single | 7B | 8B-R | 32B-R | LDU multi | LDU single | LDU 8B | LDU 8B-R |
|---|---|---|---|---|---|---|---|---|---|---|---|
| midterm | Top-$k$ (M3DocRAG) | 51.3 | 51.4 | 86.3 | 24.2 | -- | -- | 42.2 | 92.8 | 61.5 | 61.2 |
| midterm | v0: coverage over needs | 52.9 | 52.8 | 86.5 | 24.5 | -- | -- | 43.0 | 93.2 | 61.1 | 61.4 |
| midterm | v1: + expected forms | 52.9 | 53.3 | 86.8 | 24.2 | -- | -- | -- | -- | -- | -- |
| midterm | v2: crops, VLM facts | 53.9 | 53.7 | 88.3 | 26.8 | -- | -- | -- | -- | -- | -- |
| midterm | v2$_\text{page}$: whole pages | 57.1 | 56.1 | 88.7 | 27.4 | -- | -- | -- | -- | -- | -- |
| final | whole pages, rebuilt index | 57.7 | 55.6 | 89.2 | 26.5 | -- | -- | -- | -- | -- | -- |
| final | + continuation pages | 59.0 | 57.0 | 89.2 | 26.5 | -- | -- | -- | -- | -- | -- |
| final | + table text in fill-up | 61.0 | 59.3 | 89.2 | 26.1 | -- | -- | -- | -- | -- | -- |
| final | + page text channel | 62.6 | 60.7 | 89.2 | 26.1 | 41.9 | 50.3 | -- | -- | -- | -- |
| final | + table-aware candidates | 64.5 | 63.1 | 90.9 | -- | 42.6 | 50.0 | 44.8 | 93.9 | 61.7 | 62.6 |
| final | + hybrid candidates | 65.2 | 63.6 | 90.5 | -- | 43.2 | 49.4 | 47.4 | 94.4 | 61.9 | 62.7 |
| ref | Matched top-$k$ | 53.5 | 52.3 | 87.4 | 24.2 | 37.4 | 44.2 | 42.9 | 92.6 | 60.5 | 61.4 |
| ref | Coverage over needs | 55.5 | 54.2 | 87.6 | -- | 37.7 | 45.8 | 43.1 | 92.6 | -- | -- |
| ref | Facts, ranked independently | 65.5 | 64.0 | 90.7 | -- | 42.3 | 49.7 | 47.7 | 94.4 | 61.9 | 63.3 |
| ref | Gold pages | 100 | 100 | 100 | 32.9 | 51.3 | 56.5 | 100 | 100 | 69.1 | 68.4 |

## Matched selectors on v2_page_hyb (k = 5)

### mmlb

| selector | multi | test | single | 8B | 8B-R | 32B-R |
|---|---|---|---|---|---|---|
| Matched top-$k$ | 53.5 | 52.3 | 87.4 | 26.1 | 37.4 | 44.2 |
| Coverage over needs | 55.5 | 54.2 | 87.6 | 26.5 | 37.7 | 45.8 |
| Facts, ranked independently | 65.5 | 64.0 | 90.7 | 30.0 | 42.3 | 49.7 |
| Facts, set coverage | 65.2 | 63.6 | 90.5 | 27.7 | 43.2 | 49.4 |
| Gold pages | 100 | 100 | 100 | 34.8 | 51.3 | 56.5 |

### longdocurl

| selector | multi | test | single | 8B | 8B-R |
|---|---|---|---|---|---|
| Matched top-$k$ | 42.9 | 41.5 | 92.6 | 60.5 | 61.4 |
| Coverage over needs | 43.1 | 41.7 | 92.6 | -- | -- |
| Facts, ranked independently | 47.7 | 46.3 | 94.4 | 61.9 | 63.3 |
| Facts, set coverage | 47.4 | 46.1 | 94.4 | 61.9 | 62.7 |
| Gold pages | 100 | 100 | 100 | 69.1 | 68.4 |

## Headline comparisons (A minus B, Holm over the rows of this table)

| bench | comparison | metric | A | B | diff | 95% CI | W / L | p | Holm p |
|---|---|---|---|---|---|---|---|---|---|
| mmlb | final vs matched top-k | complete@5, multi | 65.2 | 53.5 | +11.6 | +7.2 to +15.9 | 45 / 9 | <0.001 | <0.001 |
| mmlb | final vs matched top-k | accuracy 8B-R | 43.2 | 37.4 | +5.8 | +1.8 to +10.0 | 31 / 13 | 0.010 | 0.067 |
| mmlb | final vs matched top-k | accuracy 32B-R | 49.4 | 44.2 | +5.2 | +1.2 to +9.7 | 33 / 17 | 0.033 | 0.197 |
| mmlb | set coverage vs independent ranking of the facts | complete@5, multi | 65.2 | 65.5 | -0.3 | -1.4 to +0.7 | 2 / 3 | 1.000 | 1.000 |
| mmlb | set coverage vs independent ranking of the facts | accuracy 32B-R | 49.4 | 49.7 | -0.3 | -1.9 to +1.4 | 3 / 4 | 1.000 | 1.000 |
| longdocurl | final vs matched top-k | complete@5, multi | 47.4 | 42.9 | +4.6 | +2.2 to +6.8 | 106 / 52 | <0.001 | <0.001 |
| longdocurl | final vs matched top-k | accuracy 8B-R | 62.7 | 61.4 | +1.3 | -0.6 to +3.2 | 78 / 63 | 0.238 | 1.000 |
| longdocurl | set coverage vs independent ranking of the facts | complete@5, multi | 47.4 | 47.7 | -0.3 | -0.9 to +0.4 | 6 / 9 | 0.607 | 1.000 |
| longdocurl | set coverage vs independent ranking of the facts | accuracy 8B-R | 62.7 | 63.3 | -0.6 | -1.3 to +0.1 | 9 / 16 | 0.230 | 1.000 |
| longdocurl | hybrid vs element-route candidates | complete@5, multi | 47.4 | 44.8 | +2.6 | +1.2 to +4.1 | 59 / 28 | 0.001 | 0.009 |

Single-page control, final vs matched top-k:
- mmlb: +3.1 (+0.0 to +6.7), 23 / 9, p = 0.020
- longdocurl: +1.8 (+0.9 to +3.0), 26 / 6, p = <0.001

## Gold pages missed by form (MMLongBench-Doc, multi, k = 5, %)

| selector | Text (186) | Layout (49) | Table (195) | Chart (103) | Figure (208) |
|---|---|---|---|---|---|
| Top-$k$ (M3DocRAG) | 30.1 | 24.5 | 46.2 | 29.1 | 31.7 |
| Top-$k$, page text channel | 31.2 | 22.4 | 35.4 | 30.1 | 33.2 |
| v2_page (midterm) | 28.5 | 22.4 | 37.4 | 21.4 | 31.7 |
| Final | 26.9 | 22.4 | 18.5 | 21.4 | 29.8 |

## Where each multi-page question is lost (v2_page_hyb, k = 5, % of questions)

| | mmlb | longdocurl |
|---|---|---|
| complete | 65.2 | 47.4 |
| a gold page never reaches the candidates | 22.9 | 35.1 |
| all in candidates, a gold page gets no fact | 10.6 | 15.8 |
| every gold page has a fact, one is not selected | 1.3 | 1.6 |
| 8B-R accuracy, complete | 53.5 | 69.2 |
| 8B-R accuracy, incomplete | 24.1 | 56.8 |
| 8B-R accuracy, gold pages | 51.3 | 68.4 |
