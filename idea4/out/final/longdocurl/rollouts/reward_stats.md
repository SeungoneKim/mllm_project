# Reward statistics (w = 1.0, delta = 0.05, K = 8 + greedy)

Measured on LongDocURL train and dev with ColQwen2.5. r = RR(gold) with question + query minus RR(gold) with the question alone; the best-ranked gold page counts.

## Code drawing of the spec (proposer.PROMPT)

### train (1871 questions)

- MRR question alone: 0.788
- MRR question + greedy (prompted Qwen, always fused, w as given): 0.797 (mean r +0.009; up 256, same 1407, down 208)
- MRR question + best of greedy and K samples (selected with gold, an upper bound): 0.885
- Mean gain of best-of-K over greedy, in r: +0.088; best-of-K beats greedy on 430 of 1871 questions
- Mean r over all parsed samples: -0.016; parse rate of sampled outputs 0.861; greedy parse rate 0.999

- Type accuracy: greedy 0.591; share of questions where some spec has a correct type 0.797

| delta | share r(y*) > delta (draw) | share d = 0 |
|---|---|---|
| 0.0 | 0.254 | 0.746 |
| 0.02 | 0.247 | 0.753 |
| 0.05 (used) | 0.235 | 0.765 |
| 0.1 | 0.215 | 0.785 |
| 0.2 | 0.179 | 0.821 |

Per gold type:

| gold_type   |   n |   mrr_q |   mrr_greedy |   mrr_best |   draw_share |
|:------------|----:|--------:|-------------:|-----------:|-------------:|
| figure      | 144 |   0.807 |        0.808 |      0.873 |        0.188 |
| layout      | 236 |   0.599 |        0.633 |      0.791 |        0.432 |
| several     | 714 |   0.82  |        0.83  |      0.911 |        0.207 |
| table       | 379 |   0.815 |        0.829 |      0.9   |        0.203 |
| text        | 398 |   0.809 |        0.801 |      0.885 |        0.214 |

Single page, one type (635 questions, the midterm's setting): MRR question 0.804, question + greedy 0.804.

### dev (441 questions)

- MRR question alone: 0.784
- MRR question + greedy (prompted Qwen, always fused, w as given): 0.819 (mean r +0.035; up 76, same 326, down 39)
- MRR question + best of greedy and K samples (selected with gold, an upper bound): 0.880
- Mean gain of best-of-K over greedy, in r: +0.060; best-of-K beats greedy on 87 of 441 questions
- Mean r over all parsed samples: -0.002; parse rate of sampled outputs 0.863; greedy parse rate 1.000

- Type accuracy: greedy 0.531; share of questions where some spec has a correct type 0.751

| delta | share r(y*) > delta (draw) | share d = 0 |
|---|---|---|
| 0.0 | 0.259 | 0.741 |
| 0.02 | 0.240 | 0.760 |
| 0.05 (used) | 0.224 | 0.776 |
| 0.1 | 0.200 | 0.800 |
| 0.2 | 0.177 | 0.823 |

Per gold type:

| gold_type   |   n |   mrr_q |   mrr_greedy |   mrr_best |   draw_share |
|:------------|----:|--------:|-------------:|-----------:|-------------:|
| figure      |  39 |   0.802 |        0.825 |      0.846 |        0.179 |
| layout      |  59 |   0.548 |        0.631 |      0.714 |        0.373 |
| several     | 136 |   0.854 |        0.885 |      0.949 |        0.213 |
| table       | 118 |   0.834 |        0.877 |      0.92  |        0.203 |
| text        |  89 |   0.759 |        0.764 |      0.844 |        0.191 |

Single page, one type (171 questions, the midterm's setting): MRR question 0.807, question + greedy 0.844.

## HyDE passage as text (hyde.PROMPT; control)

### train (1871 questions)

- MRR question alone: 0.788
- MRR question + greedy (prompted Qwen, always fused, w as given): 0.792 (mean r +0.004; up 200, same 1463, down 208)
- MRR question + best of greedy and K samples (selected with gold, an upper bound): 0.870
- Mean gain of best-of-K over greedy, in r: +0.078; best-of-K beats greedy on 414 of 1871 questions
- Mean r over all parsed samples: -0.009; parse rate of sampled outputs 0.890; greedy parse rate 0.990

| delta | share r(y*) > delta (draw) | share d = 0 |
|---|---|---|
| 0.0 | 0.229 | 0.771 |
| 0.02 | 0.213 | 0.787 |
| 0.05 (used) | 0.195 | 0.805 |
| 0.1 | 0.177 | 0.823 |
| 0.2 | 0.144 | 0.856 |

Per gold type:

| gold_type   |   n |   mrr_q |   mrr_greedy |   mrr_best |   draw_share |
|:------------|----:|--------:|-------------:|-----------:|-------------:|
| figure      | 144 |   0.807 |        0.782 |      0.858 |        0.132 |
| layout      | 236 |   0.599 |        0.629 |      0.76  |        0.403 |
| several     | 714 |   0.82  |        0.823 |      0.892 |        0.168 |
| table       | 379 |   0.815 |        0.809 |      0.879 |        0.148 |
| text        | 398 |   0.809 |        0.818 |      0.891 |        0.188 |

Single page, one type (635 questions, the midterm's setting): MRR question 0.804, question + greedy 0.802.

### dev (441 questions)

- MRR question alone: 0.784
- MRR question + greedy (prompted Qwen, always fused, w as given): 0.794 (mean r +0.010; up 60, same 343, down 38)
- MRR question + best of greedy and K samples (selected with gold, an upper bound): 0.866
- Mean gain of best-of-K over greedy, in r: +0.072; best-of-K beats greedy on 93 of 441 questions
- Mean r over all parsed samples: -0.002; parse rate of sampled outputs 0.895; greedy parse rate 0.982

| delta | share r(y*) > delta (draw) | share d = 0 |
|---|---|---|
| 0.0 | 0.238 | 0.762 |
| 0.02 | 0.218 | 0.782 |
| 0.05 (used) | 0.200 | 0.800 |
| 0.1 | 0.175 | 0.825 |
| 0.2 | 0.150 | 0.850 |

Per gold type:

| gold_type   |   n |   mrr_q |   mrr_greedy |   mrr_best |   draw_share |
|:------------|----:|--------:|-------------:|-----------:|-------------:|
| figure      |  39 |   0.802 |        0.817 |      0.843 |        0.103 |
| layout      |  59 |   0.548 |        0.57  |      0.737 |        0.441 |
| several     | 136 |   0.854 |        0.854 |      0.93  |        0.184 |
| table       | 118 |   0.834 |        0.853 |      0.902 |        0.169 |
| text        |  89 |   0.759 |        0.764 |      0.819 |        0.146 |

Single page, one type (171 questions, the midterm's setting): MRR question 0.807, question + greedy 0.829.

