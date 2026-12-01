# Tables after the midterm (python tables_post.py)

## Retrieval steps (complete evidence at k = 5, %)

| Selector | Multi | Dev | Test | Single | vs. top-k | p |
|---|---|---|---|---|---|---|
| Top-k (M3DocRAG) | 51.3 | 51.0 | 51.4 | 86.3 | -- | -- |
| v0: need coverage | 52.9 | 53.1 | 52.8 | 86.5 | 6/1 | 0.125 |
| v2: element coverage, expected form | 51.9 | 52.1 | 51.9 | 87.4 | 15/13 | 0.851 |
| VLM facts from whole pages | 57.7 | 62.5 | 55.6 | 89.2 | 31/11 | 0.003 |
| + page a table continues on | 59.0 | 63.5 | 57.0 | 89.2 | 35/11 | <0.001 |
| + table text in the fill-up | 61.0 | 64.6 | 59.3 | 89.2 | 42/12 | <0.001 |
| + page text channel | 62.6 | 66.7 | 60.7 | 89.2 | 46/11 | <0.001 |
| + statement needs, table headings and rows for the VLM's candidates | 64.5 | 67.7 | 63.1 | 90.9 | 54/13 | <0.001 |
| Top-k, page text channel | 53.5 | 56.2 | 52.3 | 87.4 | 12/5 | 0.143 |

## Gold pages missed, by evidence form (multi, k = 5, %)

| Selector | Text (186) | Layout (49) | Table (195) | Chart (103) | Figure (208) |
|---|---|---|---|---|---|
| Top-k (M3DocRAG) | 30.1 | 24.5 | 46.2 | 29.1 | 31.7 |
| v0: need coverage | 30.1 | 24.5 | 44.1 | 29.1 | 31.2 |
| v2: element coverage, expected form | 30.1 | 28.6 | 42.1 | 28.2 | 32.7 |
| VLM facts from whole pages | 28.0 | 20.4 | 33.3 | 19.4 | 34.1 |
| + page a table continues on | 28.0 | 20.4 | 31.3 | 19.4 | 34.1 |
| + table text in the fill-up | 28.0 | 20.4 | 27.7 | 19.4 | 33.7 |
| + page text channel | 27.4 | 20.4 | 26.2 | 18.4 | 33.7 |
| + statement needs, table headings and rows for the VLM's candidates | 26.9 | 30.6 | 17.9 | 19.4 | 34.6 |

## Reader accuracy (multi-page, k = 5, %)

| Pages | Qwen2.5-VL-7B | Qwen3-VL-8B | Qwen3-VL-32B | Qwen3-VL-8B, reasons first | Qwen3-VL-32B, reasons first |
|---|---|---|---|---|---|
| Top-k | 24.2 | 26.1 | 31.9 | 37.4 | 44.2 |
| Need coverage | 24.5 | 26.8 | 33.2 | 38.7 | 45.8 |
| VLM evidence | 26.1 | 30.6 | 37.1 | 41.3 | 49.0 |
| Best selector | 26.1 | 31.0 | 37.7 | 41.9 | 50.3 |
| Gold pages | 32.9 | 34.8 | 41.6 | 51.3 | 56.5 |
| Best vs. top-k (W/L, p) | 14/8, 0.286 | 20/5, 0.004 | 25/7, 0.002 | 29/15, 0.049 | 34/15, 0.009 |

## Cost

| Step | Model | Per | GPU s | Input tokens | Note |
|---|---|---|---|---|---|
| Read the candidate pages for facts | Qwen3-VL-8B | question | 6.2 | 10,334 | 10.5 pages |
| Answer from 5 pages | Qwen3-VL-32B (FP8) | question | 3.3 | 3,221 | -- |
| Answer from 5 pages, reasoning first | Qwen3-VL-8B | question | -- | 3,379 | -- |
| Answer from 5 pages, reasoning first | Qwen3-VL-32B (FP8) | question | 19.3 | 3,379 | -- |
