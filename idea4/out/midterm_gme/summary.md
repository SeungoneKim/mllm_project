# Midterm summary: Idea 4 baseline on the full pool

304 questions ({'figure': 89, 'chart': 70, 'text': 65, 'table': 62, 'layout': 18}), retrieval within the document (median 27 pages). Random-ranking MRR: 0.141. Retriever: ColQwen2.5. Fusion: z(question) + z(other), w = 1.

## Proposer quality (type accuracy and draw rate per gold type)

| proposer | type | n | type accuracy | draw rate |
|---|---|---|---|---|
| Claude Opus 5.5 (upper bound) | chart | 70 | 0.89 | 1.00 |
| Claude Opus 5.5 (upper bound) | table | 62 | 0.85 | 0.97 |
| Claude Opus 5.5 (upper bound) | text | 65 | 0.58 | 0.54 |
| Claude Opus 5.5 (upper bound) | figure | 89 | 0.76 | 0.98 |
| Claude Opus 5.5 (upper bound) | layout | 18 | 0.39 | 0.89 |
| Claude Opus 5.5 (upper bound) | all | 304 | 0.75 | 0.88 |
| Claude Opus 5.5 (upper bound) | parse failures | 0 | | |
| Qwen2.5-VL-7B (baseline) | chart | 70 | 0.93 | 1.00 |
| Qwen2.5-VL-7B (baseline) | table | 62 | 0.37 | 0.87 |
| Qwen2.5-VL-7B (baseline) | text | 65 | 0.55 | 0.38 |
| Qwen2.5-VL-7B (baseline) | figure | 89 | 0.39 | 0.84 |
| Qwen2.5-VL-7B (baseline) | layout | 18 | 0.11 | 0.28 |
| Qwen2.5-VL-7B (baseline) | all | 304 | 0.53 | 0.75 |
| Qwen2.5-VL-7B (baseline) | parse failures | 0 | | |

## Claude Opus 5.5 (upper bound) (n = 304)

| variant | type | n | R@1 | R@5 | MRR | median rank |
|---|---|---|---|---|---|---|
| Question (text) | chart | 70 | 0.77 | 0.94 | 0.853 | 1 |
| Question (text) | table | 62 | 0.58 | 0.87 | 0.697 | 1 |
| Question (text) | text | 65 | 0.66 | 0.85 | 0.736 | 1 |
| Question (text) | figure | 89 | 0.65 | 0.85 | 0.733 | 1 |
| Question (text) | layout | 18 | 0.61 | 0.78 | 0.696 | 1 |
| Question (text) | all | 304 | 0.66 | 0.87 | 0.751 | 1 |
| HyDE passage as text [claude] | chart | 70 | 0.83 | 0.97 | 0.893 | 1 |
| HyDE passage as text [claude] | table | 62 | 0.69 | 0.92 | 0.794 | 1 |
| HyDE passage as text [claude] | text | 65 | 0.62 | 0.86 | 0.717 | 1 |
| HyDE passage as text [claude] | figure | 89 | 0.63 | 0.85 | 0.722 | 1 |
| HyDE passage as text [claude] | layout | 18 | 0.67 | 0.83 | 0.748 | 1 |
| HyDE passage as text [claude] | all | 304 | 0.69 | 0.89 | 0.777 | 1 |
| Question + HyDE passage as text [claude] | chart | 70 | 0.83 | 0.97 | 0.888 | 1 |
| Question + HyDE passage as text [claude] | table | 62 | 0.69 | 0.94 | 0.795 | 1 |
| Question + HyDE passage as text [claude] | text | 65 | 0.69 | 0.88 | 0.778 | 1 |
| Question + HyDE passage as text [claude] | figure | 89 | 0.69 | 0.88 | 0.764 | 1 |
| Question + HyDE passage as text [claude] | layout | 18 | 0.61 | 0.83 | 0.724 | 1 |
| Question + HyDE passage as text [claude] | all | 304 | 0.72 | 0.91 | 0.800 | 1 |
| Question + HyDE passage rendered [claude] | chart | 70 | 0.83 | 0.97 | 0.888 | 1 |
| Question + HyDE passage rendered [claude] | table | 62 | 0.69 | 0.94 | 0.794 | 1 |
| Question + HyDE passage rendered [claude] | text | 65 | 0.65 | 0.88 | 0.760 | 1 |
| Question + HyDE passage rendered [claude] | figure | 89 | 0.67 | 0.88 | 0.756 | 1 |
| Question + HyDE passage rendered [claude] | layout | 18 | 0.61 | 0.83 | 0.719 | 1 |
| Question + HyDE passage rendered [claude] | all | 304 | 0.70 | 0.91 | 0.793 | 1 |
| Spec as text [claude] | chart | 70 | 0.74 | 0.97 | 0.845 | 1 |
| Spec as text [claude] | table | 62 | 0.74 | 0.94 | 0.828 | 1 |
| Spec as text [claude] | text | 65 | 0.57 | 0.83 | 0.678 | 1 |
| Spec as text [claude] | figure | 89 | 0.63 | 0.85 | 0.728 | 1 |
| Spec as text [claude] | layout | 18 | 0.50 | 0.78 | 0.630 | 2 |
| Spec as text [claude] | all | 304 | 0.66 | 0.89 | 0.759 | 1 |
| Question + spec as text [claude] | chart | 70 | 0.77 | 0.97 | 0.865 | 1 |
| Question + spec as text [claude] | table | 62 | 0.73 | 0.95 | 0.825 | 1 |
| Question + spec as text [claude] | text | 65 | 0.65 | 0.86 | 0.744 | 1 |
| Question + spec as text [claude] | figure | 89 | 0.64 | 0.91 | 0.741 | 1 |
| Question + spec as text [claude] | layout | 18 | 0.61 | 0.78 | 0.714 | 1 |
| Question + spec as text [claude] | all | 304 | 0.69 | 0.91 | 0.786 | 1 |
| Spec drawn (code) [claude] | chart | 70 | 0.79 | 0.96 | 0.862 | 1 |
| Spec drawn (code) [claude] | table | 62 | 0.73 | 0.95 | 0.821 | 1 |
| Spec drawn (code) [claude] | text | 65 | 0.57 | 0.85 | 0.689 | 1 |
| Spec drawn (code) [claude] | figure | 89 | 0.61 | 0.82 | 0.703 | 1 |
| Spec drawn (code) [claude] | layout | 18 | 0.44 | 0.78 | 0.564 | 2 |
| Spec drawn (code) [claude] | all | 304 | 0.65 | 0.88 | 0.752 | 1 |
| Question + code drawing [claude] | chart | 70 | 0.80 | 0.97 | 0.871 | 1 |
| Question + code drawing [claude] | table | 62 | 0.71 | 0.95 | 0.816 | 1 |
| Question + code drawing [claude] | text | 65 | 0.66 | 0.86 | 0.757 | 1 |
| Question + code drawing [claude] | figure | 89 | 0.63 | 0.89 | 0.731 | 1 |
| Question + code drawing [claude] | layout | 18 | 0.50 | 0.78 | 0.633 | 2 |
| Question + code drawing [claude] | all | 304 | 0.68 | 0.91 | 0.780 | 1 |
| Spec generated (Qwen-Image) [claude] | chart | 70 | 0.77 | 0.96 | 0.852 | 1 |
| Spec generated (Qwen-Image) [claude] | table | 62 | 0.69 | 0.94 | 0.796 | 1 |
| Spec generated (Qwen-Image) [claude] | text | 65 | 0.45 | 0.75 | 0.585 | 2 |
| Spec generated (Qwen-Image) [claude] | figure | 89 | 0.55 | 0.78 | 0.668 | 1 |
| Spec generated (Qwen-Image) [claude] | layout | 18 | 0.33 | 0.56 | 0.469 | 3 |
| Spec generated (Qwen-Image) [claude] | all | 304 | 0.60 | 0.83 | 0.707 | 1 |
| Question + generated image [claude] | chart | 70 | 0.81 | 0.94 | 0.875 | 1 |
| Question + generated image [claude] | table | 62 | 0.68 | 0.97 | 0.796 | 1 |
| Question + generated image [claude] | text | 65 | 0.54 | 0.88 | 0.686 | 1 |
| Question + generated image [claude] | figure | 89 | 0.64 | 0.89 | 0.744 | 1 |
| Question + generated image [claude] | layout | 18 | 0.50 | 0.78 | 0.622 | 2 |
| Question + generated image [claude] | all | 304 | 0.66 | 0.91 | 0.765 | 1 |
| Question + generic drawing [claude] | chart | 70 | 0.60 | 0.90 | 0.713 | 1 |
| Question + generic drawing [claude] | table | 62 | 0.31 | 0.63 | 0.468 | 2 |
| Question + generic drawing [claude] | text | 65 | 0.43 | 0.74 | 0.557 | 2 |
| Question + generic drawing [claude] | figure | 89 | 0.36 | 0.73 | 0.521 | 2 |
| Question + generic drawing [claude] | layout | 18 | 0.28 | 0.61 | 0.448 | 3 |
| Question + generic drawing [claude] | all | 304 | 0.41 | 0.74 | 0.558 | 2 |
| Question as image | chart | 70 | 0.77 | 0.93 | 0.846 | 1 |
| Question as image | table | 62 | 0.50 | 0.89 | 0.649 | 2 |
| Question as image | text | 65 | 0.57 | 0.75 | 0.668 | 1 |
| Question as image | figure | 89 | 0.58 | 0.80 | 0.688 | 1 |
| Question as image | layout | 18 | 0.56 | 0.78 | 0.648 | 1 |
| Question as image | all | 304 | 0.61 | 0.84 | 0.710 | 1 |
| GME fused query: question + code drawing [claude] | chart | 70 | 0.77 | 0.94 | 0.851 | 1 |
| GME fused query: question + code drawing [claude] | table | 62 | 0.73 | 0.95 | 0.824 | 1 |
| GME fused query: question + code drawing [claude] | text | 65 | 0.65 | 0.88 | 0.734 | 1 |
| GME fused query: question + code drawing [claude] | figure | 89 | 0.58 | 0.84 | 0.702 | 1 |
| GME fused query: question + code drawing [claude] | layout | 18 | 0.61 | 0.78 | 0.685 | 1 |
| GME fused query: question + code drawing [claude] | all | 304 | 0.67 | 0.89 | 0.767 | 1 |
| GME fused query: question + generated image [claude] | chart | 70 | 0.80 | 0.94 | 0.860 | 1 |
| GME fused query: question + generated image [claude] | table | 62 | 0.71 | 0.95 | 0.815 | 1 |
| GME fused query: question + generated image [claude] | text | 65 | 0.65 | 0.86 | 0.731 | 1 |
| GME fused query: question + generated image [claude] | figure | 89 | 0.64 | 0.85 | 0.729 | 1 |
| GME fused query: question + generated image [claude] | layout | 18 | 0.56 | 0.78 | 0.662 | 1 |
| GME fused query: question + generated image [claude] | all | 304 | 0.69 | 0.89 | 0.773 | 1 |
| GME fused query: question + generic drawing [claude] | chart | 70 | 0.74 | 0.94 | 0.833 | 1 |
| GME fused query: question + generic drawing [claude] | table | 62 | 0.53 | 0.81 | 0.658 | 1 |
| GME fused query: question + generic drawing [claude] | text | 65 | 0.60 | 0.78 | 0.691 | 1 |
| GME fused query: question + generic drawing [claude] | figure | 89 | 0.58 | 0.82 | 0.680 | 1 |
| GME fused query: question + generic drawing [claude] | layout | 18 | 0.56 | 0.78 | 0.664 | 1 |
| GME fused query: question + generic drawing [claude] | all | 304 | 0.61 | 0.84 | 0.712 | 1 |
| GME fused query: question + HyDE rendered [claude] | chart | 70 | 0.84 | 0.97 | 0.895 | 1 |
| GME fused query: question + HyDE rendered [claude] | table | 62 | 0.71 | 0.94 | 0.810 | 1 |
| GME fused query: question + HyDE rendered [claude] | text | 65 | 0.62 | 0.85 | 0.724 | 1 |
| GME fused query: question + HyDE rendered [claude] | figure | 89 | 0.63 | 0.82 | 0.718 | 1 |
| GME fused query: question + HyDE rendered [claude] | layout | 18 | 0.67 | 0.83 | 0.750 | 1 |
| GME fused query: question + HyDE rendered [claude] | all | 304 | 0.69 | 0.88 | 0.781 | 1 |
| GME fused query: question + HyDE passage (one text) [claude] | chart | 70 | 0.84 | 0.97 | 0.894 | 1 |
| GME fused query: question + HyDE passage (one text) [claude] | table | 62 | 0.68 | 0.94 | 0.784 | 1 |
| GME fused query: question + HyDE passage (one text) [claude] | text | 65 | 0.65 | 0.85 | 0.749 | 1 |
| GME fused query: question + HyDE passage (one text) [claude] | figure | 89 | 0.66 | 0.87 | 0.749 | 1 |
| GME fused query: question + HyDE passage (one text) [claude] | layout | 18 | 0.56 | 0.89 | 0.684 | 1 |
| GME fused query: question + HyDE passage (one text) [claude] | all | 304 | 0.70 | 0.90 | 0.786 | 1 |
| GME fused query: question + spec (one text) [claude] | chart | 70 | 0.77 | 0.96 | 0.856 | 1 |
| GME fused query: question + spec (one text) [claude] | table | 62 | 0.68 | 0.94 | 0.792 | 1 |
| GME fused query: question + spec (one text) [claude] | text | 65 | 0.60 | 0.82 | 0.707 | 1 |
| GME fused query: question + spec (one text) [claude] | figure | 89 | 0.64 | 0.85 | 0.733 | 1 |
| GME fused query: question + spec (one text) [claude] | layout | 18 | 0.56 | 0.78 | 0.654 | 1 |
| GME fused query: question + spec (one text) [claude] | all | 304 | 0.66 | 0.88 | 0.763 | 1 |

Paired against Question (text) (all types):

| variant | n | change in MRR [95% CI] | better / same / worse | Wilcoxon p |
|---|---|---|---|---|
| HyDE passage as text [claude] | 304 | +0.025 [-0.008, +0.061] | 58 / 197 / 49 | 0.0522 |
| Question + HyDE passage as text [claude] | 304 | +0.048 [+0.021, +0.077] | 57 / 221 / 26 | 8.83e-05 |
| Question + HyDE passage rendered [claude] | 304 | +0.041 [+0.014, +0.070] | 55 / 219 / 30 | 0.0011 |
| Spec as text [claude] | 304 | +0.008 [-0.029, +0.046] | 60 / 191 / 53 | 0.235 |
| Question + spec as text [claude] | 304 | +0.034 [+0.008, +0.062] | 56 / 218 / 30 | 0.000384 |
| Spec drawn (code) [claude] | 304 | +0.001 [-0.036, +0.038] | 57 / 187 / 60 | 0.579 |
| Question + code drawing [claude] | 304 | +0.029 [+0.002, +0.057] | 57 / 210 / 37 | 0.00494 |
| Spec generated (Qwen-Image) [claude] | 304 | -0.044 [-0.086, -0.003] | 59 / 165 / 80 | 0.102 |
| Question + generated image [claude] | 304 | +0.014 [-0.016, +0.046] | 58 / 198 / 48 | 0.0703 |
| Question + generic drawing [claude] | 304 | -0.194 [-0.231, -0.159] | 22 / 137 / 145 | 1.52e-17 |
| Question as image | 304 | -0.042 [-0.064, -0.019] | 29 / 207 / 68 | 0.00084 |
| GME fused query: question + code drawing [claude] | 304 | +0.015 [-0.017, +0.046] | 59 / 193 / 52 | 0.152 |
| GME fused query: question + generated image [claude] | 304 | +0.022 [-0.009, +0.053] | 59 / 193 / 52 | 0.285 |
| GME fused query: question + generic drawing [claude] | 304 | -0.039 [-0.065, -0.016] | 33 / 207 / 64 | 0.00162 |
| GME fused query: question + HyDE rendered [claude] | 304 | +0.029 [-0.001, +0.062] | 56 / 206 / 42 | 0.025 |
| GME fused query: question + HyDE passage (one text) [claude] | 304 | +0.034 [+0.005, +0.065] | 63 / 204 / 37 | 0.00737 |
| GME fused query: question + spec (one text) [claude] | 304 | +0.012 [-0.021, +0.045] | 60 / 198 / 46 | 0.119 |

Two candidate types (chart and table questions only):

| variant | type | n | R@1 | R@5 | MRR | median rank |
|---|---|---|---|---|---|---|
| Question (text) | chart | 70 | 0.77 | 0.94 | 0.853 | 1 |
| Question (text) | table | 62 | 0.58 | 0.87 | 0.697 | 1 |
| Question (text) | all | 132 | 0.68 | 0.91 | 0.779 | 1 |
| Question + code drawing [claude] | chart | 70 | 0.80 | 0.97 | 0.871 | 1 |
| Question + code drawing [claude] | table | 62 | 0.71 | 0.95 | 0.816 | 1 |
| Question + code drawing [claude] | all | 132 | 0.76 | 0.96 | 0.845 | 1 |
| Question + other candidate type [claude] | chart | 63 | 0.86 | 0.97 | 0.905 | 1 |
| Question + other candidate type [claude] | table | 55 | 0.71 | 0.95 | 0.816 | 1 |
| Question + other candidate type [claude] | all | 118 | 0.79 | 0.96 | 0.863 | 1 |
| Q + both candidates, per-page max [claude] | chart | 63 | 0.84 | 0.97 | 0.896 | 1 |
| Q + both candidates, per-page max [claude] | table | 55 | 0.69 | 0.96 | 0.812 | 1 |
| Q + both candidates, per-page max [claude] | all | 118 | 0.77 | 0.97 | 0.857 | 1 |
| Q + more peaked candidate [claude] | chart | 63 | 0.84 | 0.98 | 0.899 | 1 |
| Q + more peaked candidate [claude] | table | 55 | 0.69 | 0.96 | 0.810 | 1 |
| Q + more peaked candidate [claude] | all | 118 | 0.77 | 0.97 | 0.858 | 1 |

Paired against Question (text) (all types):

| variant | n | change in MRR [95% CI] | better / same / worse | Wilcoxon p |
|---|---|---|---|---|
| Question + code drawing [claude] | 132 | +0.066 [+0.021, +0.110] | 30 / 91 / 11 | 0.000132 |
| Question + other candidate type [claude] | 118 | +0.072 [+0.026, +0.115] | 24 / 90 / 4 | 0.00046 |
| Q + both candidates, per-page max [claude] | 118 | +0.065 [+0.020, +0.110] | 25 / 87 / 6 | 0.000334 |
| Q + more peaked candidate [claude] | 118 | +0.066 [+0.022, +0.110] | 24 / 88 / 6 | 0.000415 |

Change in MRR of Q + code drawing, split by the proposer's decision:

| subset | n | change in MRR [95% CI] | better / same / worse |
|---|---|---|---|
| type correct | 228 | +0.032 [-0.001, +0.065] | 46 / 153 / 29 |
| type wrong | 76 | +0.017 [-0.022, +0.057] | 11 / 57 / 8 |
| proposer drew | 268 | +0.023 [-0.006, +0.051] | 50 / 187 / 31 |
| proposer did not draw | 36 | +0.072 [-0.004, +0.160] | 7 / 23 / 6 |

Oracle draw-or-not gate (n = 304): question 0.751, Q + code drawing 0.780, best of the two per question 0.815; the drawing hurt on 12.2% of questions.

Perturbations of the code drawing (chart and table questions; change in MRR vs. question):

| variant | type | n | change in MRR [95% CI] | vs. drawing as proposed |
|---|---|---|---|---|
| Question + code drawing | chart | 70 | +0.018 [-0.039, +0.076] |  |
| Question + code drawing | table | 62 | +0.119 [+0.048, +0.198] |  |
| Question + code drawing | all | 132 | +0.066 [+0.021, +0.110] |  |
| Q + drawing, other values | chart | 63 | +0.010 [-0.052, +0.075] | -0.006 [-0.024, +0.005] |
| Q + drawing, other values | table | 55 | +0.111 [+0.037, +0.189] | +0.000 [+0.000, +0.000] |
| Q + drawing, other values | all | 118 | +0.057 [+0.007, +0.109] | -0.003 [-0.013, +0.003] |
| Q + drawing, other colours | chart | 62 | +0.017 [-0.045, +0.084] | +0.001 [-0.023, +0.025] |
| Q + drawing, other colours | all | 64 | +0.017 [-0.044, +0.078] | +0.001 [-0.023, +0.023] |
| Q + drawing, other chart type | chart | 62 | +0.017 [-0.044, +0.083] | +0.001 [-0.023, +0.025] |
| Q + drawing, other chart type | all | 64 | +0.017 [-0.043, +0.078] | +0.001 [-0.023, +0.023] |
| Q + drawing, other words | chart | 63 | -0.119 [-0.195, -0.049] | -0.135 [-0.220, -0.057] |
| Q + drawing, other words | table | 55 | -0.151 [-0.232, -0.071] | -0.262 [-0.352, -0.174] |
| Q + drawing, other words | all | 118 | -0.134 [-0.189, -0.084] | -0.195 [-0.257, -0.134] |

Head to head (change in MRR of the first minus the second):

| comparison | n | change in MRR [95% CI] | better / same / worse | Wilcoxon p |
|---|---|---|---|---|
| Question + code drawing vs Question + spec as text | 304 | -0.006 [-0.020, +0.010] | 24 / 251 / 29 | 0.416 |
| Question + generated image vs Question + code drawing | 304 | -0.015 [-0.036, +0.004] | 31 / 230 / 43 | 0.13 |
| Question + code drawing vs Question + generic drawing | 304 | +0.223 [+0.185, +0.262] | 147 / 134 / 23 | 6.81e-20 |
| Spec drawn (code) vs Spec as text | 304 | -0.007 [-0.027, +0.014] | 39 / 218 / 47 | 0.408 |
| Question + spec as text vs Question + HyDE passage as text | 304 | -0.014 [-0.033, +0.005] | 30 / 234 / 40 | 0.183 |
| Question + code drawing vs Question + HyDE passage as text | 304 | -0.019 [-0.038, -0.000] | 30 / 226 / 48 | 0.0467 |
| Question + HyDE passage rendered vs Question + HyDE passage as text | 304 | -0.007 [-0.018, +0.005] | 15 / 260 / 29 | 0.227 |

Fusion weight curve (MRR):

- Spec drawn (code): w=0: 0.751, w=0.25: 0.768, w=0.5: 0.788, w=0.75: 0.785, w=1: 0.780, w=1.25: 0.774, w=1.5: 0.770, w=1.75: 0.771, w=2: 0.774
- Spec generated (Qwen-Image): w=0: 0.751, w=0.25: 0.773, w=0.5: 0.780, w=0.75: 0.778, w=1: 0.765, w=1.25: 0.758, w=1.5: 0.755, w=1.75: 0.753, w=2: 0.752
- Spec as text: w=0: 0.751, w=0.25: 0.775, w=0.5: 0.784, w=0.75: 0.786, w=1: 0.786, w=1.25: 0.789, w=1.5: 0.785, w=1.75: 0.780, w=2: 0.780

Failures of Q + code drawing (gold page ranked lower than with the question): 37; causes: {'non-chart/table question; look-alike page of the drawn type': 8, 'non-chart/table question': 6, 'look-alike page of the drawn type': 4, 'look-alike page of the drawn type; added words match the winner more': 4, 'type wrong; non-chart/table question; look-alike page of the drawn type; added words match the winner more': 3, 'non-chart/table question; look-alike page of the drawn type; added words match the winner more': 2, 'type wrong; non-chart/table question; look-alike page of the drawn type': 2, 'added words match the winner more': 2, 'question names a page number; non-chart/table question; look-alike page of the drawn type': 1, 'question names a page number; non-chart/table question; look-alike page of the drawn type; added words match the winner more': 1, 'question names a page number; type wrong; non-chart/table question': 1, 'unclear': 1, 'type wrong; non-chart/table question; added words match the winner more': 1, 'type wrong; non-chart/table question': 1} (see failures_claude.csv)

## Qwen2.5-VL-7B (baseline) (n = 304)

| variant | type | n | R@1 | R@5 | MRR | median rank |
|---|---|---|---|---|---|---|
| Question (text) | chart | 70 | 0.77 | 0.94 | 0.853 | 1 |
| Question (text) | table | 62 | 0.58 | 0.87 | 0.697 | 1 |
| Question (text) | text | 65 | 0.66 | 0.85 | 0.736 | 1 |
| Question (text) | figure | 89 | 0.65 | 0.85 | 0.733 | 1 |
| Question (text) | layout | 18 | 0.61 | 0.78 | 0.696 | 1 |
| Question (text) | all | 304 | 0.66 | 0.87 | 0.751 | 1 |
| HyDE passage as text [qwen7b] | chart | 70 | 0.71 | 0.91 | 0.803 | 1 |
| HyDE passage as text [qwen7b] | table | 62 | 0.44 | 0.84 | 0.608 | 2 |
| HyDE passage as text [qwen7b] | text | 65 | 0.57 | 0.82 | 0.676 | 1 |
| HyDE passage as text [qwen7b] | figure | 89 | 0.60 | 0.81 | 0.692 | 1 |
| HyDE passage as text [qwen7b] | layout | 18 | 0.28 | 0.83 | 0.547 | 2 |
| HyDE passage as text [qwen7b] | all | 304 | 0.57 | 0.84 | 0.689 | 1 |
| Question + HyDE passage as text [qwen7b] | chart | 70 | 0.77 | 0.91 | 0.840 | 1 |
| Question + HyDE passage as text [qwen7b] | table | 62 | 0.56 | 0.85 | 0.693 | 1 |
| Question + HyDE passage as text [qwen7b] | text | 65 | 0.65 | 0.82 | 0.727 | 1 |
| Question + HyDE passage as text [qwen7b] | figure | 89 | 0.63 | 0.84 | 0.716 | 1 |
| Question + HyDE passage as text [qwen7b] | layout | 18 | 0.56 | 0.83 | 0.678 | 1 |
| Question + HyDE passage as text [qwen7b] | all | 304 | 0.65 | 0.86 | 0.740 | 1 |
| Question + HyDE passage rendered [qwen7b] | chart | 70 | 0.73 | 0.93 | 0.828 | 1 |
| Question + HyDE passage rendered [qwen7b] | table | 62 | 0.56 | 0.87 | 0.684 | 1 |
| Question + HyDE passage rendered [qwen7b] | text | 65 | 0.62 | 0.80 | 0.703 | 1 |
| Question + HyDE passage rendered [qwen7b] | figure | 89 | 0.63 | 0.83 | 0.714 | 1 |
| Question + HyDE passage rendered [qwen7b] | layout | 18 | 0.50 | 0.83 | 0.636 | 2 |
| Question + HyDE passage rendered [qwen7b] | all | 304 | 0.63 | 0.86 | 0.727 | 1 |
| Spec as text [qwen7b] | chart | 70 | 0.71 | 0.96 | 0.823 | 1 |
| Spec as text [qwen7b] | table | 62 | 0.48 | 0.82 | 0.641 | 2 |
| Spec as text [qwen7b] | text | 65 | 0.58 | 0.77 | 0.677 | 1 |
| Spec as text [qwen7b] | figure | 89 | 0.55 | 0.82 | 0.664 | 1 |
| Spec as text [qwen7b] | layout | 18 | 0.56 | 0.78 | 0.660 | 1 |
| Spec as text [qwen7b] | all | 304 | 0.58 | 0.84 | 0.698 | 1 |
| Question + spec as text [qwen7b] | chart | 70 | 0.74 | 0.94 | 0.839 | 1 |
| Question + spec as text [qwen7b] | table | 62 | 0.55 | 0.85 | 0.683 | 1 |
| Question + spec as text [qwen7b] | text | 65 | 0.65 | 0.80 | 0.717 | 1 |
| Question + spec as text [qwen7b] | figure | 89 | 0.64 | 0.85 | 0.727 | 1 |
| Question + spec as text [qwen7b] | layout | 18 | 0.56 | 0.78 | 0.677 | 1 |
| Question + spec as text [qwen7b] | all | 304 | 0.64 | 0.86 | 0.739 | 1 |
| Spec drawn (code) [qwen7b] | chart | 70 | 0.71 | 0.94 | 0.815 | 1 |
| Spec drawn (code) [qwen7b] | table | 62 | 0.52 | 0.85 | 0.662 | 1 |
| Spec drawn (code) [qwen7b] | text | 65 | 0.48 | 0.75 | 0.603 | 2 |
| Spec drawn (code) [qwen7b] | figure | 89 | 0.52 | 0.78 | 0.638 | 1 |
| Spec drawn (code) [qwen7b] | layout | 18 | 0.44 | 0.78 | 0.568 | 2 |
| Spec drawn (code) [qwen7b] | all | 304 | 0.55 | 0.83 | 0.672 | 1 |
| Question + code drawing [qwen7b] | chart | 70 | 0.76 | 0.94 | 0.841 | 1 |
| Question + code drawing [qwen7b] | table | 62 | 0.60 | 0.84 | 0.704 | 1 |
| Question + code drawing [qwen7b] | text | 65 | 0.58 | 0.78 | 0.681 | 1 |
| Question + code drawing [qwen7b] | figure | 89 | 0.62 | 0.82 | 0.705 | 1 |
| Question + code drawing [qwen7b] | layout | 18 | 0.61 | 0.78 | 0.689 | 1 |
| Question + code drawing [qwen7b] | all | 304 | 0.64 | 0.84 | 0.730 | 1 |
| Spec generated (Qwen-Image) [qwen7b] | chart | 70 | 0.73 | 0.93 | 0.826 | 1 |
| Spec generated (Qwen-Image) [qwen7b] | table | 62 | 0.48 | 0.82 | 0.636 | 2 |
| Spec generated (Qwen-Image) [qwen7b] | text | 65 | 0.42 | 0.71 | 0.544 | 2 |
| Spec generated (Qwen-Image) [qwen7b] | figure | 89 | 0.48 | 0.72 | 0.613 | 2 |
| Spec generated (Qwen-Image) [qwen7b] | layout | 18 | 0.39 | 0.56 | 0.455 | 5 |
| Spec generated (Qwen-Image) [qwen7b] | all | 304 | 0.52 | 0.78 | 0.643 | 1 |
| Question + generated image [qwen7b] | chart | 70 | 0.77 | 0.96 | 0.848 | 1 |
| Question + generated image [qwen7b] | table | 62 | 0.55 | 0.82 | 0.681 | 1 |
| Question + generated image [qwen7b] | text | 65 | 0.57 | 0.80 | 0.674 | 1 |
| Question + generated image [qwen7b] | figure | 89 | 0.58 | 0.83 | 0.698 | 1 |
| Question + generated image [qwen7b] | layout | 18 | 0.50 | 0.72 | 0.615 | 2 |
| Question + generated image [qwen7b] | all | 304 | 0.61 | 0.85 | 0.719 | 1 |
| Question + generic drawing [qwen7b] | chart | 70 | 0.51 | 0.84 | 0.664 | 1 |
| Question + generic drawing [qwen7b] | table | 62 | 0.23 | 0.63 | 0.432 | 3 |
| Question + generic drawing [qwen7b] | text | 65 | 0.37 | 0.72 | 0.522 | 2 |
| Question + generic drawing [qwen7b] | figure | 89 | 0.35 | 0.70 | 0.505 | 2 |
| Question + generic drawing [qwen7b] | layout | 18 | 0.22 | 0.61 | 0.414 | 3 |
| Question + generic drawing [qwen7b] | all | 304 | 0.36 | 0.72 | 0.525 | 2 |
| Question as image | chart | 70 | 0.77 | 0.93 | 0.846 | 1 |
| Question as image | table | 62 | 0.50 | 0.89 | 0.649 | 2 |
| Question as image | text | 65 | 0.57 | 0.75 | 0.668 | 1 |
| Question as image | figure | 89 | 0.58 | 0.80 | 0.688 | 1 |
| Question as image | layout | 18 | 0.56 | 0.78 | 0.648 | 1 |
| Question as image | all | 304 | 0.61 | 0.84 | 0.710 | 1 |
| GME fused query: question + code drawing [qwen7b] | chart | 70 | 0.76 | 0.91 | 0.834 | 1 |
| GME fused query: question + code drawing [qwen7b] | table | 62 | 0.58 | 0.87 | 0.702 | 1 |
| GME fused query: question + code drawing [qwen7b] | text | 65 | 0.55 | 0.80 | 0.666 | 1 |
| GME fused query: question + code drawing [qwen7b] | figure | 89 | 0.60 | 0.81 | 0.692 | 1 |
| GME fused query: question + code drawing [qwen7b] | layout | 18 | 0.56 | 0.83 | 0.671 | 1 |
| GME fused query: question + code drawing [qwen7b] | all | 304 | 0.62 | 0.85 | 0.720 | 1 |
| GME fused query: question + generated image [qwen7b] | chart | 70 | 0.74 | 0.93 | 0.832 | 1 |
| GME fused query: question + generated image [qwen7b] | table | 62 | 0.60 | 0.85 | 0.716 | 1 |
| GME fused query: question + generated image [qwen7b] | text | 65 | 0.58 | 0.82 | 0.691 | 1 |
| GME fused query: question + generated image [qwen7b] | figure | 89 | 0.63 | 0.81 | 0.715 | 1 |
| GME fused query: question + generated image [qwen7b] | layout | 18 | 0.44 | 0.78 | 0.569 | 2 |
| GME fused query: question + generated image [qwen7b] | all | 304 | 0.63 | 0.85 | 0.728 | 1 |
| GME fused query: question + generic drawing [qwen7b] | chart | 70 | 0.71 | 0.91 | 0.801 | 1 |
| GME fused query: question + generic drawing [qwen7b] | table | 62 | 0.42 | 0.81 | 0.588 | 2 |
| GME fused query: question + generic drawing [qwen7b] | text | 65 | 0.54 | 0.74 | 0.643 | 1 |
| GME fused query: question + generic drawing [qwen7b] | figure | 89 | 0.52 | 0.79 | 0.630 | 1 |
| GME fused query: question + generic drawing [qwen7b] | layout | 18 | 0.44 | 0.72 | 0.579 | 2 |
| GME fused query: question + generic drawing [qwen7b] | all | 304 | 0.54 | 0.81 | 0.661 | 1 |
| GME fused query: question + HyDE rendered [qwen7b] | chart | 70 | 0.74 | 0.94 | 0.841 | 1 |
| GME fused query: question + HyDE rendered [qwen7b] | table | 62 | 0.53 | 0.90 | 0.678 | 1 |
| GME fused query: question + HyDE rendered [qwen7b] | text | 65 | 0.63 | 0.77 | 0.711 | 1 |
| GME fused query: question + HyDE rendered [qwen7b] | figure | 89 | 0.63 | 0.80 | 0.709 | 1 |
| GME fused query: question + HyDE rendered [qwen7b] | layout | 18 | 0.56 | 0.83 | 0.666 | 1 |
| GME fused query: question + HyDE rendered [qwen7b] | all | 304 | 0.63 | 0.85 | 0.731 | 1 |
| GME fused query: question + HyDE passage (one text) [qwen7b] | chart | 70 | 0.77 | 0.94 | 0.851 | 1 |
| GME fused query: question + HyDE passage (one text) [qwen7b] | table | 62 | 0.61 | 0.85 | 0.715 | 1 |
| GME fused query: question + HyDE passage (one text) [qwen7b] | text | 65 | 0.65 | 0.80 | 0.727 | 1 |
| GME fused query: question + HyDE passage (one text) [qwen7b] | figure | 89 | 0.66 | 0.84 | 0.732 | 1 |
| GME fused query: question + HyDE passage (one text) [qwen7b] | layout | 18 | 0.50 | 0.83 | 0.639 | 2 |
| GME fused query: question + HyDE passage (one text) [qwen7b] | all | 304 | 0.66 | 0.86 | 0.749 | 1 |
| GME fused query: question + spec (one text) [qwen7b] | chart | 70 | 0.77 | 0.93 | 0.851 | 1 |
| GME fused query: question + spec (one text) [qwen7b] | table | 62 | 0.55 | 0.84 | 0.682 | 1 |
| GME fused query: question + spec (one text) [qwen7b] | text | 65 | 0.66 | 0.82 | 0.737 | 1 |
| GME fused query: question + spec (one text) [qwen7b] | figure | 89 | 0.64 | 0.83 | 0.725 | 1 |
| GME fused query: question + spec (one text) [qwen7b] | layout | 18 | 0.56 | 0.78 | 0.659 | 1 |
| GME fused query: question + spec (one text) [qwen7b] | all | 304 | 0.65 | 0.85 | 0.744 | 1 |

Paired against Question (text) (all types):

| variant | n | change in MRR [95% CI] | better / same / worse | Wilcoxon p |
|---|---|---|---|---|
| HyDE passage as text [qwen7b] | 304 | -0.063 [-0.089, -0.035] | 33 / 189 / 82 | 3.86e-05 |
| Question + HyDE passage as text [qwen7b] | 304 | -0.012 [-0.027, +0.004] | 26 / 231 / 47 | 0.029 |
| Question + HyDE passage rendered [qwen7b] | 304 | -0.024 [-0.041, -0.007] | 31 / 220 / 53 | 0.0371 |
| Spec as text [qwen7b] | 304 | -0.053 [-0.082, -0.025] | 40 / 183 / 81 | 0.00125 |
| Question + spec as text [qwen7b] | 304 | -0.012 [-0.030, +0.004] | 31 / 224 / 49 | 0.0883 |
| Spec drawn (code) [qwen7b] | 304 | -0.080 [-0.108, -0.050] | 35 / 185 / 84 | 0.000125 |
| Question + code drawing [qwen7b] | 304 | -0.021 [-0.039, -0.005] | 31 / 225 / 48 | 0.0481 |
| Spec generated (Qwen-Image) [qwen7b] | 304 | -0.109 [-0.146, -0.074] | 41 / 160 / 103 | 1.32e-06 |
| Question + generated image [qwen7b] | 304 | -0.032 [-0.053, -0.013] | 33 / 217 / 54 | 0.0805 |
| Question + generic drawing [qwen7b] | 304 | -0.227 [-0.263, -0.192] | 22 / 118 / 164 | 1.99e-19 |
| Question as image | 304 | -0.042 [-0.064, -0.019] | 29 / 207 / 68 | 0.00084 |
| GME fused query: question + code drawing [qwen7b] | 304 | -0.032 [-0.053, -0.010] | 37 / 208 / 59 | 0.0185 |
| GME fused query: question + generated image [qwen7b] | 304 | -0.023 [-0.047, -0.000] | 39 / 207 / 58 | 0.0449 |
| GME fused query: question + generic drawing [qwen7b] | 304 | -0.091 [-0.118, -0.065] | 28 / 183 / 93 | 7.16e-08 |
| GME fused query: question + HyDE rendered [qwen7b] | 304 | -0.020 [-0.042, -0.000] | 35 / 218 / 51 | 0.15 |
| GME fused query: question + HyDE passage (one text) [qwen7b] | 304 | -0.002 [-0.020, +0.016] | 31 / 230 / 43 | 0.103 |
| GME fused query: question + spec (one text) [qwen7b] | 304 | -0.008 [-0.029, +0.013] | 38 / 217 / 49 | 0.117 |

Two candidate types (chart and table questions only):

| variant | type | n | R@1 | R@5 | MRR | median rank |
|---|---|---|---|---|---|---|
| Question (text) | chart | 70 | 0.77 | 0.94 | 0.853 | 1 |
| Question (text) | table | 62 | 0.58 | 0.87 | 0.697 | 1 |
| Question (text) | all | 132 | 0.68 | 0.91 | 0.779 | 1 |
| Question + code drawing [qwen7b] | chart | 70 | 0.76 | 0.94 | 0.841 | 1 |
| Question + code drawing [qwen7b] | table | 62 | 0.60 | 0.84 | 0.704 | 1 |
| Question + code drawing [qwen7b] | all | 132 | 0.68 | 0.89 | 0.777 | 1 |
| Question + other candidate type [qwen7b] | chart | 65 | 0.77 | 0.97 | 0.856 | 1 |
| Question + other candidate type [qwen7b] | table | 52 | 0.54 | 0.83 | 0.676 | 1 |
| Question + other candidate type [qwen7b] | all | 117 | 0.67 | 0.91 | 0.776 | 1 |
| Q + both candidates, per-page max [qwen7b] | chart | 65 | 0.77 | 0.95 | 0.859 | 1 |
| Q + both candidates, per-page max [qwen7b] | table | 52 | 0.60 | 0.85 | 0.702 | 1 |
| Q + both candidates, per-page max [qwen7b] | all | 117 | 0.69 | 0.91 | 0.789 | 1 |
| Q + more peaked candidate [qwen7b] | chart | 65 | 0.77 | 0.97 | 0.857 | 1 |
| Q + more peaked candidate [qwen7b] | table | 52 | 0.56 | 0.85 | 0.686 | 1 |
| Q + more peaked candidate [qwen7b] | all | 117 | 0.68 | 0.91 | 0.781 | 1 |

Paired against Question (text) (all types):

| variant | n | change in MRR [95% CI] | better / same / worse | Wilcoxon p |
|---|---|---|---|---|
| Question + code drawing [qwen7b] | 132 | -0.003 [-0.025, +0.020] | 15 / 104 / 13 | 0.878 |
| Question + other candidate type [qwen7b] | 117 | -0.015 [-0.043, +0.012] | 13 / 90 / 14 | 0.711 |
| Q + both candidates, per-page max [qwen7b] | 117 | -0.002 [-0.029, +0.024] | 11 / 96 / 10 | 0.642 |
| Q + more peaked candidate [qwen7b] | 117 | -0.010 [-0.039, +0.018] | 14 / 90 / 13 | 0.99 |

Change in MRR of Q + code drawing, split by the proposer's decision:

| subset | n | change in MRR [95% CI] | better / same / worse |
|---|---|---|---|
| type correct | 161 | -0.030 [-0.060, -0.000] | 17 / 117 / 27 |
| type wrong | 143 | -0.012 [-0.028, +0.002] | 14 / 108 / 21 |
| proposer drew | 229 | -0.009 [-0.029, +0.008] | 27 / 171 / 31 |
| proposer did not draw | 75 | -0.058 [-0.098, -0.023] | 4 / 54 / 17 |

Oracle draw-or-not gate (n = 304): question 0.751, Q + code drawing 0.730, best of the two per question 0.766; the drawing hurt on 15.8% of questions.

Perturbations of the code drawing (chart and table questions; change in MRR vs. question):

| variant | type | n | change in MRR [95% CI] | vs. drawing as proposed |
|---|---|---|---|---|
| Question + code drawing | chart | 70 | -0.011 [-0.051, +0.028] |  |
| Question + code drawing | table | 62 | +0.007 [-0.011, +0.031] |  |
| Question + code drawing | all | 132 | -0.003 [-0.025, +0.020] |  |
| Q + drawing, other values | chart | 65 | -0.017 [-0.061, +0.024] | -0.005 [-0.023, +0.005] |
| Q + drawing, other values | table | 52 | +0.001 [-0.014, +0.017] | -0.010 [-0.029, +0.001] |
| Q + drawing, other values | all | 117 | -0.009 [-0.035, +0.013] | -0.007 [-0.021, +0.002] |
| Q + drawing, other colours | chart | 65 | -0.020 [-0.063, +0.022] | -0.008 [-0.024, +0.000] |
| Q + drawing, other colours | table | 29 | -0.005 [-0.020, +0.007] | -0.003 [-0.009, +0.000] |
| Q + drawing, other colours | all | 94 | -0.015 [-0.045, +0.012] | -0.006 [-0.019, +0.000] |
| Q + drawing, other chart type | chart | 65 | +0.005 [-0.033, +0.041] | +0.017 [+0.000, +0.041] |
| Q + drawing, other chart type | table | 29 | +0.021 [-0.014, +0.065] | +0.023 [+0.000, +0.063] |
| Q + drawing, other chart type | all | 94 | +0.010 [-0.016, +0.039] | +0.019 [+0.002, +0.037] |
| Q + drawing, other words | chart | 65 | -0.166 [-0.250, -0.080] | -0.154 [-0.241, -0.067] |
| Q + drawing, other words | table | 52 | -0.193 [-0.280, -0.101] | -0.203 [-0.296, -0.109] |
| Q + drawing, other words | all | 117 | -0.178 [-0.242, -0.112] | -0.176 [-0.241, -0.111] |

Head to head (change in MRR of the first minus the second):

| comparison | n | change in MRR [95% CI] | better / same / worse | Wilcoxon p |
|---|---|---|---|---|
| Question + code drawing vs Question + spec as text | 304 | -0.009 [-0.025, +0.006] | 32 / 229 / 43 | 0.184 |
| Question + generated image vs Question + code drawing | 304 | -0.011 [-0.029, +0.007] | 43 / 224 / 37 | 0.352 |
| Question + code drawing vs Question + generic drawing | 304 | +0.205 [+0.171, +0.241] | 157 / 121 / 26 | 2.2e-19 |
| Spec drawn (code) vs Spec as text | 304 | -0.026 [-0.051, -0.002] | 49 / 187 / 68 | 0.0865 |
| Question + spec as text vs Question + HyDE passage as text | 304 | -0.001 [-0.018, +0.015] | 39 / 226 / 39 | 0.921 |
| Question + code drawing vs Question + HyDE passage as text | 304 | -0.010 [-0.026, +0.007] | 33 / 225 / 46 | 0.163 |
| Question + HyDE passage rendered vs Question + HyDE passage as text | 304 | -0.013 [-0.025, +0.000] | 34 / 230 / 40 | 0.556 |

Fusion weight curve (MRR):

- Spec drawn (code): w=0: 0.751, w=0.25: 0.747, w=0.5: 0.748, w=0.75: 0.737, w=1: 0.730, w=1.25: 0.721, w=1.5: 0.720, w=1.75: 0.718, w=2: 0.716
- Spec generated (Qwen-Image): w=0: 0.751, w=0.25: 0.748, w=0.5: 0.739, w=0.75: 0.724, w=1: 0.719, w=1.25: 0.707, w=1.5: 0.704, w=1.75: 0.700, w=2: 0.697
- Spec as text: w=0: 0.751, w=0.25: 0.748, w=0.5: 0.750, w=0.75: 0.749, w=1: 0.739, w=1.25: 0.733, w=1.5: 0.729, w=1.75: 0.726, w=2: 0.724

Failures of Q + code drawing (gold page ranked lower than with the question): 48; causes: {'type wrong; non-chart/table question': 11, 'non-chart/table question; look-alike page of the drawn type': 9, 'non-chart/table question; look-alike page of the drawn type; added words match the winner more': 6, 'non-chart/table question': 3, 'look-alike page of the drawn type; added words match the winner more': 3, 'type wrong; non-chart/table question; look-alike page of the drawn type': 3, 'look-alike page of the drawn type': 3, 'unclear': 3, 'question names a page number; type wrong; non-chart/table question; look-alike page of the drawn type': 2, 'type wrong': 2, 'type wrong; look-alike page of the drawn type': 1, 'type wrong; non-chart/table question; added words match the winner more': 1, 'type wrong; look-alike page of the drawn type; added words match the winner more': 1} (see failures_qwen7b.csv)

## Proposers head to head

Q + code drawing, Claude minus Qwen2.5-VL-7B on the 304 common questions: +0.050 [+0.024, +0.079], better / same / worse 66 / 204 / 34, Wilcoxon p = 4.62e-05.

## Real evidence crops (inventory boxes, gold page)

207 questions whose gold page has an inventory element of the gold type ({'figure': 60, 'table': 57, 'chart': 45, 'text': 45}). The same region gives three queries: its pixels, its OCR text, and its pixels with the words painted out.

| variant | type | n | R@1 | R@5 | MRR | median rank |
|---|---|---|---|---|---|---|
| Question (text) | chart | 45 | 0.78 | 0.93 | 0.852 | 1 |
| Question (text) | table | 57 | 0.61 | 0.88 | 0.717 | 1 |
| Question (text) | text | 45 | 0.71 | 0.87 | 0.777 | 1 |
| Question (text) | figure | 60 | 0.62 | 0.85 | 0.704 | 1 |
| Question (text) | all | 207 | 0.67 | 0.88 | 0.756 | 1 |
| Real crop, OCR text [crop] | chart | 39 | 0.69 | 0.85 | 0.764 | 1 |
| Real crop, OCR text [crop] | table | 55 | 0.89 | 0.96 | 0.914 | 1 |
| Real crop, OCR text [crop] | text | 44 | 0.52 | 0.82 | 0.670 | 1 |
| Real crop, OCR text [crop] | figure | 38 | 0.58 | 0.74 | 0.657 | 1 |
| Real crop, OCR text [crop] | all | 176 | 0.69 | 0.85 | 0.764 | 1 |
| Real crop (pixels) [crop] | chart | 45 | 0.78 | 0.98 | 0.873 | 1 |
| Real crop (pixels) [crop] | table | 57 | 0.93 | 1.00 | 0.953 | 1 |
| Real crop (pixels) [crop] | text | 45 | 0.64 | 0.84 | 0.747 | 1 |
| Real crop (pixels) [crop] | figure | 60 | 0.72 | 0.92 | 0.817 | 1 |
| Real crop (pixels) [crop] | all | 207 | 0.77 | 0.94 | 0.851 | 1 |
| Real crop, words painted out [crop] | chart | 45 | 0.40 | 0.71 | 0.540 | 2 |
| Real crop, words painted out [crop] | table | 57 | 0.19 | 0.44 | 0.319 | 10 |
| Real crop, words painted out [crop] | text | 45 | 0.18 | 0.40 | 0.306 | 9 |
| Real crop, words painted out [crop] | figure | 60 | 0.65 | 0.85 | 0.750 | 1 |
| Real crop, words painted out [crop] | all | 207 | 0.37 | 0.61 | 0.489 | 3 |
| Question + crop OCR text [crop] | chart | 39 | 0.85 | 0.97 | 0.905 | 1 |
| Question + crop OCR text [crop] | table | 55 | 0.84 | 1.00 | 0.902 | 1 |
| Question + crop OCR text [crop] | text | 44 | 0.70 | 0.91 | 0.812 | 1 |
| Question + crop OCR text [crop] | figure | 38 | 0.68 | 0.84 | 0.759 | 1 |
| Question + crop OCR text [crop] | all | 176 | 0.77 | 0.94 | 0.849 | 1 |
| Question + real crop [crop] | chart | 45 | 0.84 | 0.98 | 0.912 | 1 |
| Question + real crop [crop] | table | 57 | 0.95 | 1.00 | 0.966 | 1 |
| Question + real crop [crop] | text | 45 | 0.78 | 0.96 | 0.843 | 1 |
| Question + real crop [crop] | figure | 60 | 0.75 | 0.95 | 0.830 | 1 |
| Question + real crop [crop] | all | 207 | 0.83 | 0.97 | 0.888 | 1 |
| Question + crop without words [crop] | chart | 45 | 0.71 | 0.82 | 0.776 | 1 |
| Question + crop without words [crop] | table | 57 | 0.44 | 0.68 | 0.552 | 2 |
| Question + crop without words [crop] | text | 45 | 0.49 | 0.82 | 0.627 | 2 |
| Question + crop without words [crop] | figure | 60 | 0.70 | 0.93 | 0.793 | 1 |
| Question + crop without words [crop] | all | 207 | 0.58 | 0.82 | 0.687 | 1 |
| Question + code drawing [claude] | chart | 45 | 0.82 | 0.98 | 0.880 | 1 |
| Question + code drawing [claude] | table | 57 | 0.74 | 0.96 | 0.836 | 1 |
| Question + code drawing [claude] | text | 45 | 0.67 | 0.89 | 0.768 | 1 |
| Question + code drawing [claude] | figure | 60 | 0.60 | 0.87 | 0.700 | 1 |
| Question + code drawing [claude] | all | 207 | 0.70 | 0.92 | 0.791 | 1 |
| Question + code drawing [qwen7b] | chart | 45 | 0.76 | 0.93 | 0.841 | 1 |
| Question + code drawing [qwen7b] | table | 57 | 0.63 | 0.84 | 0.725 | 1 |
| Question + code drawing [qwen7b] | text | 45 | 0.64 | 0.82 | 0.729 | 1 |
| Question + code drawing [qwen7b] | figure | 60 | 0.57 | 0.82 | 0.669 | 1 |
| Question + code drawing [qwen7b] | all | 207 | 0.64 | 0.85 | 0.735 | 1 |

Paired against Question (text) (all types):

| variant | n | change in MRR [95% CI] | better / same / worse | Wilcoxon p |
|---|---|---|---|---|
| Real crop, OCR text [crop] | 176 | +0.016 [-0.057, +0.084] | 45 / 87 / 44 | 0.944 |
| Real crop (pixels) [crop] | 207 | +0.096 [+0.039, +0.156] | 57 / 112 / 38 | 0.00083 |
| Real crop, words painted out [crop] | 207 | -0.267 [-0.333, -0.202] | 28 / 65 / 114 | 5.78e-13 |
| Question + crop OCR text [crop] | 176 | +0.101 [+0.055, +0.145] | 44 / 115 / 17 | 6.98e-05 |
| Question + real crop [crop] | 207 | +0.132 [+0.088, +0.178] | 59 / 136 / 12 | 1.89e-09 |
| Question + crop without words [crop] | 207 | -0.069 [-0.116, -0.021] | 33 / 110 / 64 | 0.00287 |
| Question + code drawing [claude] | 207 | +0.035 [+0.006, +0.065] | 39 / 147 / 21 | 0.000719 |
| Question + code drawing [qwen7b] | 207 | -0.021 [-0.043, +0.000] | 24 / 153 / 30 | 0.455 |

Head to head on these questions (first minus second):

| comparison | type | n | change in MRR [95% CI] | better / same / worse | Wilcoxon p |
|---|---|---|---|---|---|
| Real crop (pixels) [crop] vs Real crop, OCR text [crop] | chart | 39 | +0.120 [+0.024, +0.228] | 9 / 28 / 2 | 0.00967 |
| Real crop (pixels) [crop] vs Real crop, OCR text [crop] | table | 55 | +0.038 [+0.002, +0.087] | 4 / 50 / 1 | 0.104 |
| Real crop (pixels) [crop] vs Real crop, OCR text [crop] | text | 44 | +0.071 [+0.017, +0.134] | 9 / 31 / 4 | 0.275 |
| Real crop (pixels) [crop] vs Real crop, OCR text [crop] | figure | 38 | +0.250 [+0.127, +0.380] | 16 / 20 / 2 | 0.000437 |
| Real crop (pixels) [crop] vs Real crop, OCR text [crop] | all | 176 | +0.110 [+0.069, +0.155] | 38 / 129 / 9 | 2.89e-06 |
| Question + real crop [crop] vs Question + crop OCR text [crop] | all | 176 | +0.051 [+0.021, +0.083] | 25 / 144 / 7 | 0.0013 |
| Real crop, words painted out [crop] vs Question (text) | all | 207 | -0.267 [-0.333, -0.202] | 28 / 65 / 114 | 5.78e-13 |
| Real crop (pixels) [crop] vs Question (text) | all | 207 | +0.096 [+0.039, +0.156] | 57 / 112 / 38 | 0.00083 |
| Real crop, OCR text [crop] vs Question (text) | all | 176 | +0.016 [-0.057, +0.084] | 45 / 87 / 44 | 0.944 |
| Question + code drawing [claude] vs Question + real crop [crop] | all | 207 | -0.097 [-0.134, -0.059] | 12 / 148 / 47 | 1.16e-06 |
| Question + code drawing [qwen7b] vs Question + real crop [crop] | all | 207 | -0.154 [-0.197, -0.111] | 9 / 137 / 61 | 1.61e-10 |

Hard subset: the 68 of these questions where the question alone does not rank the gold page first.

| variant | n | MRR | R@1 | R@5 |
|---|---|---|---|---|
| Question (text) | 68 | 0.257 | 0.00 | 0.63 |
| Real crop, OCR text [crop] | 60 | 0.701 | 0.63 | 0.80 |
| Real crop (pixels) [crop] | 68 | 0.795 | 0.74 | 0.87 |
| Real crop, words painted out [crop] | 68 | 0.336 | 0.22 | 0.41 |
| Question + crop OCR text [crop] | 60 | 0.636 | 0.47 | 0.83 |
| Question + real crop [crop] | 68 | 0.725 | 0.60 | 0.91 |
| Question + crop without words [crop] | 68 | 0.372 | 0.24 | 0.54 |
| Question + code drawing [claude] | 68 | 0.430 | 0.21 | 0.76 |
| Question + code drawing [qwen7b] | 68 | 0.277 | 0.06 | 0.54 |

## Oracle crop (Part A items)

n = 19, R@1 = 0.95, MRR = 0.974

