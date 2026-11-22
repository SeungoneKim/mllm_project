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
| Question (text) | chart | 70 | 0.84 | 0.94 | 0.889 | 1 |
| Question (text) | table | 62 | 0.63 | 0.82 | 0.732 | 1 |
| Question (text) | text | 65 | 0.69 | 0.85 | 0.766 | 1 |
| Question (text) | figure | 89 | 0.75 | 0.91 | 0.825 | 1 |
| Question (text) | layout | 18 | 0.50 | 0.72 | 0.626 | 2 |
| Question (text) | all | 304 | 0.72 | 0.88 | 0.796 | 1 |
| HyDE passage as text [claude] | chart | 70 | 0.84 | 0.96 | 0.901 | 1 |
| HyDE passage as text [claude] | table | 62 | 0.74 | 0.92 | 0.814 | 1 |
| HyDE passage as text [claude] | text | 65 | 0.71 | 0.89 | 0.786 | 1 |
| HyDE passage as text [claude] | figure | 89 | 0.69 | 0.90 | 0.783 | 1 |
| HyDE passage as text [claude] | layout | 18 | 0.67 | 0.78 | 0.744 | 1 |
| HyDE passage as text [claude] | all | 304 | 0.74 | 0.91 | 0.815 | 1 |
| Question + HyDE passage as text [claude] | chart | 70 | 0.87 | 0.97 | 0.917 | 1 |
| Question + HyDE passage as text [claude] | table | 62 | 0.71 | 0.92 | 0.805 | 1 |
| Question + HyDE passage as text [claude] | text | 65 | 0.72 | 0.91 | 0.811 | 1 |
| Question + HyDE passage as text [claude] | figure | 89 | 0.72 | 0.91 | 0.814 | 1 |
| Question + HyDE passage as text [claude] | layout | 18 | 0.61 | 0.83 | 0.712 | 1 |
| Question + HyDE passage as text [claude] | all | 304 | 0.75 | 0.92 | 0.829 | 1 |
| Question + HyDE passage rendered [claude] | chart | 70 | 0.86 | 0.97 | 0.916 | 1 |
| Question + HyDE passage rendered [claude] | table | 62 | 0.76 | 0.94 | 0.835 | 1 |
| Question + HyDE passage rendered [claude] | text | 65 | 0.75 | 0.91 | 0.828 | 1 |
| Question + HyDE passage rendered [claude] | figure | 89 | 0.76 | 0.94 | 0.838 | 1 |
| Question + HyDE passage rendered [claude] | layout | 18 | 0.67 | 0.89 | 0.759 | 1 |
| Question + HyDE passage rendered [claude] | all | 304 | 0.78 | 0.94 | 0.849 | 1 |
| Spec as text [claude] | chart | 70 | 0.86 | 0.96 | 0.907 | 1 |
| Spec as text [claude] | table | 62 | 0.79 | 0.95 | 0.856 | 1 |
| Spec as text [claude] | text | 65 | 0.71 | 0.88 | 0.797 | 1 |
| Spec as text [claude] | figure | 89 | 0.78 | 0.88 | 0.828 | 1 |
| Spec as text [claude] | layout | 18 | 0.56 | 0.72 | 0.661 | 1 |
| Spec as text [claude] | all | 304 | 0.77 | 0.90 | 0.835 | 1 |
| Question + spec as text [claude] | chart | 70 | 0.83 | 0.97 | 0.901 | 1 |
| Question + spec as text [claude] | table | 62 | 0.73 | 0.92 | 0.816 | 1 |
| Question + spec as text [claude] | text | 65 | 0.71 | 0.91 | 0.801 | 1 |
| Question + spec as text [claude] | figure | 89 | 0.76 | 0.91 | 0.825 | 1 |
| Question + spec as text [claude] | layout | 18 | 0.50 | 0.83 | 0.644 | 2 |
| Question + spec as text [claude] | all | 304 | 0.74 | 0.92 | 0.825 | 1 |
| Spec drawn (code) [claude] | chart | 70 | 0.81 | 0.94 | 0.876 | 1 |
| Spec drawn (code) [claude] | table | 62 | 0.74 | 0.95 | 0.832 | 1 |
| Spec drawn (code) [claude] | text | 65 | 0.68 | 0.92 | 0.787 | 1 |
| Spec drawn (code) [claude] | figure | 89 | 0.76 | 0.91 | 0.829 | 1 |
| Spec drawn (code) [claude] | layout | 18 | 0.72 | 0.78 | 0.750 | 1 |
| Spec drawn (code) [claude] | all | 304 | 0.75 | 0.92 | 0.827 | 1 |
| Question + code drawing [claude] | chart | 70 | 0.84 | 0.97 | 0.903 | 1 |
| Question + code drawing [claude] | table | 62 | 0.73 | 0.97 | 0.831 | 1 |
| Question + code drawing [claude] | text | 65 | 0.72 | 0.91 | 0.802 | 1 |
| Question + code drawing [claude] | figure | 89 | 0.75 | 0.92 | 0.830 | 1 |
| Question + code drawing [claude] | layout | 18 | 0.56 | 0.78 | 0.681 | 1 |
| Question + code drawing [claude] | all | 304 | 0.75 | 0.93 | 0.832 | 1 |
| Spec generated (Qwen-Image) [claude] | chart | 70 | 0.84 | 0.99 | 0.908 | 1 |
| Spec generated (Qwen-Image) [claude] | table | 62 | 0.74 | 0.92 | 0.821 | 1 |
| Spec generated (Qwen-Image) [claude] | text | 65 | 0.48 | 0.78 | 0.626 | 2 |
| Spec generated (Qwen-Image) [claude] | figure | 89 | 0.65 | 0.84 | 0.742 | 1 |
| Spec generated (Qwen-Image) [claude] | layout | 18 | 0.28 | 0.50 | 0.401 | 7 |
| Spec generated (Qwen-Image) [claude] | all | 304 | 0.65 | 0.86 | 0.751 | 1 |
| Question + generated image [claude] | chart | 70 | 0.84 | 0.97 | 0.907 | 1 |
| Question + generated image [claude] | table | 62 | 0.76 | 0.94 | 0.838 | 1 |
| Question + generated image [claude] | text | 65 | 0.62 | 0.88 | 0.736 | 1 |
| Question + generated image [claude] | figure | 89 | 0.76 | 0.93 | 0.833 | 1 |
| Question + generated image [claude] | layout | 18 | 0.44 | 0.67 | 0.589 | 2 |
| Question + generated image [claude] | all | 304 | 0.73 | 0.91 | 0.816 | 1 |
| Question + generic drawing [claude] | chart | 70 | 0.61 | 0.81 | 0.722 | 1 |
| Question + generic drawing [claude] | table | 62 | 0.55 | 0.87 | 0.688 | 1 |
| Question + generic drawing [claude] | text | 65 | 0.52 | 0.82 | 0.641 | 1 |
| Question + generic drawing [claude] | figure | 89 | 0.53 | 0.81 | 0.657 | 1 |
| Question + generic drawing [claude] | layout | 18 | 0.28 | 0.72 | 0.476 | 2 |
| Question + generic drawing [claude] | all | 304 | 0.54 | 0.82 | 0.664 | 1 |
| Question as image | chart | 70 | 0.80 | 0.96 | 0.868 | 1 |
| Question as image | table | 62 | 0.65 | 0.87 | 0.741 | 1 |
| Question as image | text | 65 | 0.69 | 0.86 | 0.765 | 1 |
| Question as image | figure | 89 | 0.71 | 0.90 | 0.803 | 1 |
| Question as image | layout | 18 | 0.61 | 0.89 | 0.720 | 1 |
| Question as image | all | 304 | 0.71 | 0.90 | 0.792 | 1 |

Paired against Question (text) (all types):

| variant | n | change in MRR [95% CI] | better / same / worse | Wilcoxon p |
|---|---|---|---|---|
| HyDE passage as text [claude] | 304 | +0.019 [-0.017, +0.056] | 50 / 207 / 47 | 0.257 |
| Question + HyDE passage as text [claude] | 304 | +0.033 [+0.011, +0.056] | 48 / 234 / 22 | 0.000255 |
| Question + HyDE passage rendered [claude] | 304 | +0.052 [+0.029, +0.076] | 49 / 240 / 15 | 1.08e-05 |
| Spec as text [claude] | 304 | +0.039 [+0.008, +0.071] | 49 / 218 / 37 | 0.0985 |
| Question + spec as text [claude] | 304 | +0.028 [+0.007, +0.050] | 45 / 231 / 28 | 0.00113 |
| Spec drawn (code) [claude] | 304 | +0.030 [-0.003, +0.065] | 54 / 205 / 45 | 0.0509 |
| Question + code drawing [claude] | 304 | +0.036 [+0.013, +0.059] | 52 / 225 / 27 | 0.000241 |
| Spec generated (Qwen-Image) [claude] | 304 | -0.045 [-0.084, -0.005] | 51 / 180 / 73 | 0.165 |
| Question + generated image [claude] | 304 | +0.019 [-0.005, +0.045] | 49 / 218 / 37 | 0.0201 |
| Question + generic drawing [claude] | 304 | -0.132 [-0.168, -0.096] | 34 / 169 / 101 | 1.32e-05 |
| Question as image | 304 | -0.004 [-0.023, +0.016] | 31 / 233 / 40 | 0.97 |

Generated-image controls (chart and table questions; Qwen-Image drawings of the transformed specs):

| variant | type | n | R@1 | R@5 | MRR | median rank |
|---|---|---|---|---|---|---|
| Question (text) | chart | 70 | 0.84 | 0.94 | 0.889 | 1 |
| Question (text) | table | 62 | 0.63 | 0.82 | 0.732 | 1 |
| Question (text) | all | 132 | 0.74 | 0.89 | 0.815 | 1 |
| Question + generated image [claude] | chart | 70 | 0.84 | 0.97 | 0.907 | 1 |
| Question + generated image [claude] | table | 62 | 0.76 | 0.94 | 0.838 | 1 |
| Question + generated image [claude] | all | 132 | 0.80 | 0.95 | 0.874 | 1 |
| Q + generated image, other words [claude] | chart | 63 | 0.57 | 0.87 | 0.718 | 1 |
| Q + generated image, other words [claude] | table | 55 | 0.47 | 0.80 | 0.619 | 2 |
| Q + generated image, other words [claude] | all | 118 | 0.53 | 0.84 | 0.672 | 1 |
| Q + generated generic drawing [claude] | chart | 70 | 0.57 | 0.84 | 0.697 | 1 |
| Q + generated generic drawing [claude] | table | 62 | 0.56 | 0.85 | 0.689 | 1 |
| Q + generated generic drawing [claude] | all | 132 | 0.57 | 0.85 | 0.693 | 1 |
| Q + generated other candidate type [claude] | chart | 63 | 0.89 | 0.98 | 0.935 | 1 |
| Q + generated other candidate type [claude] | table | 55 | 0.76 | 0.93 | 0.834 | 1 |
| Q + generated other candidate type [claude] | all | 118 | 0.83 | 0.96 | 0.888 | 1 |

Paired against Question (text) (all types):

| variant | n | change in MRR [95% CI] | better / same / worse | Wilcoxon p |
|---|---|---|---|---|
| Question + generated image [claude] | 132 | +0.059 [+0.022, +0.100] | 26 / 98 / 8 | 0.000171 |
| Q + generated image, other words [claude] | 118 | -0.158 [-0.218, -0.101] | 12 / 66 / 40 | 0.0138 |
| Q + generated generic drawing [claude] | 132 | -0.122 [-0.179, -0.065] | 19 / 71 / 42 | 0.0982 |
| Q + generated other candidate type [claude] | 118 | +0.057 [+0.016, +0.101] | 22 / 90 / 6 | 0.0012 |

Head to head against Q + generated image as proposed:

| variant | n | change in MRR [95% CI] | better / same / worse | Wilcoxon p |
|---|---|---|---|---|
| Q + generated image, other words | 118 | -0.213 [-0.271, -0.156] | 3 / 67 / 48 | 2.39e-08 |
| Q + generated generic drawing | 132 | -0.181 [-0.234, -0.130] | 6 / 74 / 52 | 2.48e-08 |
| Q + generated other candidate type | 118 | +0.002 [-0.021, +0.025] | 4 / 105 / 9 | 0.0698 |

Two candidate types (chart and table questions only):

| variant | type | n | R@1 | R@5 | MRR | median rank |
|---|---|---|---|---|---|---|
| Question (text) | chart | 70 | 0.84 | 0.94 | 0.889 | 1 |
| Question (text) | table | 62 | 0.63 | 0.82 | 0.732 | 1 |
| Question (text) | all | 132 | 0.74 | 0.89 | 0.815 | 1 |
| Question + code drawing [claude] | chart | 70 | 0.84 | 0.97 | 0.903 | 1 |
| Question + code drawing [claude] | table | 62 | 0.73 | 0.97 | 0.831 | 1 |
| Question + code drawing [claude] | all | 132 | 0.79 | 0.97 | 0.869 | 1 |
| Question + other candidate type [claude] | chart | 63 | 0.89 | 0.98 | 0.935 | 1 |
| Question + other candidate type [claude] | table | 55 | 0.75 | 0.96 | 0.833 | 1 |
| Question + other candidate type [claude] | all | 118 | 0.82 | 0.97 | 0.888 | 1 |
| Q + both candidates, per-page max [claude] | chart | 63 | 0.89 | 0.98 | 0.936 | 1 |
| Q + both candidates, per-page max [claude] | table | 55 | 0.73 | 0.98 | 0.830 | 1 |
| Q + both candidates, per-page max [claude] | all | 118 | 0.81 | 0.98 | 0.886 | 1 |
| Q + more peaked candidate [claude] | chart | 63 | 0.89 | 0.98 | 0.935 | 1 |
| Q + more peaked candidate [claude] | table | 55 | 0.73 | 0.98 | 0.835 | 1 |
| Q + more peaked candidate [claude] | all | 118 | 0.81 | 0.98 | 0.889 | 1 |

Paired against Question (text) (all types):

| variant | n | change in MRR [95% CI] | better / same / worse | Wilcoxon p |
|---|---|---|---|---|
| Question + code drawing [claude] | 132 | +0.054 [+0.015, +0.097] | 26 / 97 / 9 | 0.000171 |
| Question + other candidate type [claude] | 118 | +0.057 [+0.015, +0.101] | 22 / 89 / 7 | 0.000985 |
| Q + both candidates, per-page max [claude] | 118 | +0.056 [+0.010, +0.103] | 22 / 89 / 7 | 0.000468 |
| Q + more peaked candidate [claude] | 118 | +0.058 [+0.012, +0.105] | 21 / 89 / 8 | 0.00151 |

Change in MRR of Q + code drawing, split by the proposer's decision:

| subset | n | change in MRR [95% CI] | better / same / worse |
|---|---|---|---|
| type correct | 228 | +0.039 [+0.014, +0.067] | 37 / 170 / 21 |
| type wrong | 76 | +0.028 [-0.016, +0.075] | 15 / 55 / 6 |
| proposer drew | 268 | +0.032 [+0.007, +0.057] | 46 / 197 / 25 |
| proposer did not draw | 36 | +0.063 [+0.011, +0.126] | 6 / 28 / 2 |

Oracle draw-or-not gate (n = 304): question 0.796, Q + code drawing 0.832, best of the two per question 0.855; the drawing hurt on 8.9% of questions.

Perturbations of the code drawing (chart and table questions; change in MRR vs. question):

| variant | type | n | change in MRR [95% CI] | vs. drawing as proposed |
|---|---|---|---|---|
| Question + code drawing | chart | 70 | +0.014 [-0.031, +0.060] |  |
| Question + code drawing | table | 62 | +0.099 [+0.030, +0.175] |  |
| Question + code drawing | all | 132 | +0.054 [+0.015, +0.097] |  |
| Q + drawing, other values | chart | 63 | +0.003 [-0.045, +0.052] | +0.010 [-0.005, +0.030] |
| Q + drawing, other values | table | 55 | +0.095 [+0.019, +0.176] | -0.003 [-0.008, +0.000] |
| Q + drawing, other values | all | 118 | +0.046 [+0.001, +0.092] | +0.004 [-0.005, +0.014] |
| Q + drawing, other colours | chart | 62 | -0.003 [-0.047, +0.039] | +0.004 [+0.000, +0.012] |
| Q + drawing, other colours | all | 64 | -0.011 [-0.055, +0.032] | +0.004 [+0.000, +0.012] |
| Q + drawing, other chart type | chart | 62 | -0.008 [-0.054, +0.035] | -0.001 [-0.008, +0.004] |
| Q + drawing, other chart type | all | 64 | -0.015 [-0.063, +0.028] | -0.001 [-0.007, +0.004] |
| Q + drawing, other words | chart | 63 | -0.184 [-0.264, -0.106] | -0.177 [-0.256, -0.100] |
| Q + drawing, other words | table | 55 | -0.132 [-0.221, -0.038] | -0.231 [-0.317, -0.140] |
| Q + drawing, other words | all | 118 | -0.160 [-0.219, -0.100] | -0.202 [-0.260, -0.142] |

Head to head (change in MRR of the first minus the second):

| comparison | n | change in MRR [95% CI] | better / same / worse | Wilcoxon p |
|---|---|---|---|---|
| Question + code drawing vs Question + spec as text | 304 | +0.008 [-0.006, +0.022] | 27 / 256 / 21 | 0.155 |
| Question + generated image vs Question + code drawing | 304 | -0.017 [-0.035, +0.002] | 24 / 247 / 33 | 0.0974 |
| Question + code drawing vs Question + generic drawing | 304 | +0.168 [+0.135, +0.202] | 114 / 169 / 21 | 2.64e-14 |
| Spec drawn (code) vs Spec as text | 304 | -0.009 [-0.030, +0.012] | 27 / 236 / 41 | 0.757 |
| Question + spec as text vs Question + HyDE passage as text | 304 | -0.005 [-0.027, +0.018] | 33 / 243 / 28 | 0.734 |
| Question + code drawing vs Question + HyDE passage as text | 304 | +0.003 [-0.021, +0.026] | 37 / 236 / 31 | 0.548 |
| Question + HyDE passage rendered vs Question + HyDE passage as text | 304 | +0.019 [+0.007, +0.032] | 31 / 260 / 13 | 0.0108 |

Fusion weight curve (MRR):

- Spec drawn (code): w=0: 0.796, w=0.25: 0.815, w=0.5: 0.823, w=0.75: 0.829, w=1: 0.832, w=1.25: 0.839, w=1.5: 0.841, w=1.75: 0.840, w=2: 0.842
- Spec generated (Qwen-Image): w=0: 0.796, w=0.25: 0.812, w=0.5: 0.827, w=0.75: 0.823, w=1: 0.816, w=1.25: 0.809, w=1.5: 0.803, w=1.75: 0.802, w=2: 0.800
- Spec as text: w=0: 0.796, w=0.25: 0.816, w=0.5: 0.821, w=0.75: 0.824, w=1: 0.825, w=1.25: 0.827, w=1.5: 0.828, w=1.75: 0.831, w=2: 0.829

Failures of Q + code drawing (gold page ranked lower than with the question): 27; causes: {'non-chart/table question; look-alike page of the drawn type': 5, 'look-alike page of the drawn type; added words match the winner more': 3, 'non-chart/table question': 3, 'type wrong; non-chart/table question; look-alike page of the drawn type': 2, 'question names a page number; non-chart/table question': 2, 'added words match the winner more': 2, 'look-alike page of the drawn type': 2, 'non-chart/table question; look-alike page of the drawn type; added words match the winner more': 2, 'question names a page number; type wrong; non-chart/table question': 1, 'type wrong; non-chart/table question; look-alike page of the drawn type; added words match the winner more': 1, 'question names a page number; non-chart/table question; look-alike page of the drawn type': 1, 'type wrong; look-alike page of the drawn type': 1, 'type wrong; added words match the winner more': 1, 'non-chart/table question; added words match the winner more': 1} (see failures_claude.csv)

## Qwen2.5-VL-7B (baseline) (n = 304)

| variant | type | n | R@1 | R@5 | MRR | median rank |
|---|---|---|---|---|---|---|
| Question (text) | chart | 70 | 0.84 | 0.94 | 0.889 | 1 |
| Question (text) | table | 62 | 0.63 | 0.82 | 0.732 | 1 |
| Question (text) | text | 65 | 0.69 | 0.85 | 0.766 | 1 |
| Question (text) | figure | 89 | 0.75 | 0.91 | 0.825 | 1 |
| Question (text) | layout | 18 | 0.50 | 0.72 | 0.626 | 2 |
| Question (text) | all | 304 | 0.72 | 0.88 | 0.796 | 1 |
| HyDE passage as text [qwen7b] | chart | 70 | 0.71 | 0.90 | 0.799 | 1 |
| HyDE passage as text [qwen7b] | table | 62 | 0.58 | 0.79 | 0.687 | 1 |
| HyDE passage as text [qwen7b] | text | 65 | 0.72 | 0.89 | 0.793 | 1 |
| HyDE passage as text [qwen7b] | figure | 89 | 0.70 | 0.87 | 0.778 | 1 |
| HyDE passage as text [qwen7b] | layout | 18 | 0.50 | 0.83 | 0.660 | 2 |
| HyDE passage as text [qwen7b] | all | 304 | 0.67 | 0.86 | 0.760 | 1 |
| Question + HyDE passage as text [qwen7b] | chart | 70 | 0.80 | 0.93 | 0.854 | 1 |
| Question + HyDE passage as text [qwen7b] | table | 62 | 0.61 | 0.85 | 0.720 | 1 |
| Question + HyDE passage as text [qwen7b] | text | 65 | 0.69 | 0.88 | 0.770 | 1 |
| Question + HyDE passage as text [qwen7b] | figure | 89 | 0.73 | 0.88 | 0.799 | 1 |
| Question + HyDE passage as text [qwen7b] | layout | 18 | 0.56 | 0.83 | 0.685 | 1 |
| Question + HyDE passage as text [qwen7b] | all | 304 | 0.70 | 0.88 | 0.783 | 1 |
| Question + HyDE passage rendered [qwen7b] | chart | 70 | 0.77 | 0.99 | 0.862 | 1 |
| Question + HyDE passage rendered [qwen7b] | table | 62 | 0.65 | 0.85 | 0.746 | 1 |
| Question + HyDE passage rendered [qwen7b] | text | 65 | 0.69 | 0.88 | 0.764 | 1 |
| Question + HyDE passage rendered [qwen7b] | figure | 89 | 0.78 | 0.90 | 0.833 | 1 |
| Question + HyDE passage rendered [qwen7b] | layout | 18 | 0.67 | 0.83 | 0.747 | 1 |
| Question + HyDE passage rendered [qwen7b] | all | 304 | 0.72 | 0.90 | 0.802 | 1 |
| Spec as text [qwen7b] | chart | 70 | 0.83 | 0.93 | 0.885 | 1 |
| Spec as text [qwen7b] | table | 62 | 0.60 | 0.85 | 0.711 | 1 |
| Spec as text [qwen7b] | text | 65 | 0.68 | 0.86 | 0.750 | 1 |
| Spec as text [qwen7b] | figure | 89 | 0.66 | 0.85 | 0.761 | 1 |
| Spec as text [qwen7b] | layout | 18 | 0.44 | 0.61 | 0.560 | 2 |
| Spec as text [qwen7b] | all | 304 | 0.68 | 0.86 | 0.765 | 1 |
| Question + spec as text [qwen7b] | chart | 70 | 0.84 | 0.94 | 0.894 | 1 |
| Question + spec as text [qwen7b] | table | 62 | 0.65 | 0.85 | 0.744 | 1 |
| Question + spec as text [qwen7b] | text | 65 | 0.69 | 0.85 | 0.755 | 1 |
| Question + spec as text [qwen7b] | figure | 89 | 0.72 | 0.90 | 0.800 | 1 |
| Question + spec as text [qwen7b] | layout | 18 | 0.50 | 0.78 | 0.622 | 2 |
| Question + spec as text [qwen7b] | all | 304 | 0.71 | 0.88 | 0.790 | 1 |
| Spec drawn (code) [qwen7b] | chart | 70 | 0.70 | 0.91 | 0.796 | 1 |
| Spec drawn (code) [qwen7b] | table | 62 | 0.53 | 0.90 | 0.693 | 1 |
| Spec drawn (code) [qwen7b] | text | 65 | 0.62 | 0.83 | 0.703 | 1 |
| Spec drawn (code) [qwen7b] | figure | 89 | 0.67 | 0.82 | 0.755 | 1 |
| Spec drawn (code) [qwen7b] | layout | 18 | 0.50 | 0.72 | 0.608 | 2 |
| Spec drawn (code) [qwen7b] | all | 304 | 0.63 | 0.86 | 0.732 | 1 |
| Question + code drawing [qwen7b] | chart | 70 | 0.83 | 0.93 | 0.876 | 1 |
| Question + code drawing [qwen7b] | table | 62 | 0.61 | 0.87 | 0.730 | 1 |
| Question + code drawing [qwen7b] | text | 65 | 0.74 | 0.85 | 0.782 | 1 |
| Question + code drawing [qwen7b] | figure | 89 | 0.72 | 0.91 | 0.800 | 1 |
| Question + code drawing [qwen7b] | layout | 18 | 0.56 | 0.72 | 0.651 | 1 |
| Question + code drawing [qwen7b] | all | 304 | 0.72 | 0.88 | 0.791 | 1 |
| Spec generated (Qwen-Image) [qwen7b] | chart | 70 | 0.81 | 0.93 | 0.863 | 1 |
| Spec generated (Qwen-Image) [qwen7b] | table | 62 | 0.48 | 0.81 | 0.630 | 2 |
| Spec generated (Qwen-Image) [qwen7b] | text | 65 | 0.32 | 0.68 | 0.472 | 3 |
| Spec generated (Qwen-Image) [qwen7b] | figure | 89 | 0.56 | 0.80 | 0.673 | 1 |
| Spec generated (Qwen-Image) [qwen7b] | layout | 18 | 0.28 | 0.50 | 0.397 | 5 |
| Spec generated (Qwen-Image) [qwen7b] | all | 304 | 0.54 | 0.79 | 0.649 | 1 |
| Question + generated image [qwen7b] | chart | 70 | 0.83 | 0.94 | 0.881 | 1 |
| Question + generated image [qwen7b] | table | 62 | 0.60 | 0.85 | 0.721 | 1 |
| Question + generated image [qwen7b] | text | 65 | 0.63 | 0.85 | 0.722 | 1 |
| Question + generated image [qwen7b] | figure | 89 | 0.72 | 0.92 | 0.799 | 1 |
| Question + generated image [qwen7b] | layout | 18 | 0.44 | 0.72 | 0.569 | 2 |
| Question + generated image [qwen7b] | all | 304 | 0.68 | 0.88 | 0.772 | 1 |
| Question + generic drawing [qwen7b] | chart | 70 | 0.49 | 0.84 | 0.657 | 2 |
| Question + generic drawing [qwen7b] | table | 62 | 0.42 | 0.82 | 0.583 | 2 |
| Question + generic drawing [qwen7b] | text | 65 | 0.48 | 0.78 | 0.606 | 2 |
| Question + generic drawing [qwen7b] | figure | 89 | 0.48 | 0.80 | 0.630 | 2 |
| Question + generic drawing [qwen7b] | layout | 18 | 0.33 | 0.72 | 0.495 | 3 |
| Question + generic drawing [qwen7b] | all | 304 | 0.46 | 0.81 | 0.614 | 2 |
| Question as image | chart | 70 | 0.80 | 0.96 | 0.868 | 1 |
| Question as image | table | 62 | 0.65 | 0.87 | 0.741 | 1 |
| Question as image | text | 65 | 0.69 | 0.86 | 0.765 | 1 |
| Question as image | figure | 89 | 0.71 | 0.90 | 0.803 | 1 |
| Question as image | layout | 18 | 0.61 | 0.89 | 0.720 | 1 |
| Question as image | all | 304 | 0.71 | 0.90 | 0.792 | 1 |

Paired against Question (text) (all types):

| variant | n | change in MRR [95% CI] | better / same / worse | Wilcoxon p |
|---|---|---|---|---|
| HyDE passage as text [qwen7b] | 304 | -0.036 [-0.064, -0.009] | 24 / 223 / 57 | 0.00113 |
| Question + HyDE passage as text [qwen7b] | 304 | -0.014 [-0.031, +0.002] | 19 / 247 / 38 | 0.101 |
| Question + HyDE passage rendered [qwen7b] | 304 | +0.006 [-0.010, +0.022] | 33 / 240 / 31 | 0.52 |
| Spec as text [qwen7b] | 304 | -0.031 [-0.055, -0.006] | 33 / 219 / 52 | 0.149 |
| Question + spec as text [qwen7b] | 304 | -0.006 [-0.023, +0.011] | 30 / 240 / 34 | 0.876 |
| Spec drawn (code) [qwen7b] | 304 | -0.064 [-0.095, -0.035] | 30 / 204 / 70 | 0.000658 |
| Question + code drawing [qwen7b] | 304 | -0.006 [-0.024, +0.013] | 32 / 235 / 37 | 0.514 |
| Spec generated (Qwen-Image) [qwen7b] | 304 | -0.147 [-0.187, -0.108] | 32 / 164 / 108 | 2.97e-08 |
| Question + generated image [qwen7b] | 304 | -0.024 [-0.045, -0.005] | 31 / 223 / 50 | 0.218 |
| Question + generic drawing [qwen7b] | 304 | -0.183 [-0.222, -0.146] | 31 / 144 / 129 | 5.54e-09 |
| Question as image | 304 | -0.004 [-0.023, +0.016] | 31 / 233 / 40 | 0.97 |

Generated-image controls (chart and table questions; Qwen-Image drawings of the transformed specs):

| variant | type | n | R@1 | R@5 | MRR | median rank |
|---|---|---|---|---|---|---|
| Question (text) | chart | 70 | 0.84 | 0.94 | 0.889 | 1 |
| Question (text) | table | 62 | 0.63 | 0.82 | 0.732 | 1 |
| Question (text) | all | 132 | 0.74 | 0.89 | 0.815 | 1 |
| Question + generated image [qwen7b] | chart | 70 | 0.83 | 0.94 | 0.881 | 1 |
| Question + generated image [qwen7b] | table | 62 | 0.60 | 0.85 | 0.721 | 1 |
| Question + generated image [qwen7b] | all | 132 | 0.72 | 0.90 | 0.806 | 1 |
| Q + generated image, other words [qwen7b] | chart | 65 | 0.52 | 0.82 | 0.644 | 1 |
| Q + generated image, other words [qwen7b] | table | 52 | 0.44 | 0.79 | 0.595 | 2 |
| Q + generated image, other words [qwen7b] | all | 117 | 0.49 | 0.80 | 0.623 | 2 |
| Q + generated generic drawing [qwen7b] | chart | 70 | 0.56 | 0.83 | 0.670 | 1 |
| Q + generated generic drawing [qwen7b] | table | 62 | 0.37 | 0.77 | 0.553 | 2 |
| Q + generated generic drawing [qwen7b] | all | 132 | 0.47 | 0.80 | 0.615 | 2 |
| Q + generated other candidate type [qwen7b] | chart | 65 | 0.83 | 0.97 | 0.895 | 1 |
| Q + generated other candidate type [qwen7b] | table | 52 | 0.65 | 0.85 | 0.741 | 1 |
| Q + generated other candidate type [qwen7b] | all | 117 | 0.75 | 0.91 | 0.827 | 1 |

Paired against Question (text) (all types):

| variant | n | change in MRR [95% CI] | better / same / worse | Wilcoxon p |
|---|---|---|---|---|
| Question + generated image [qwen7b] | 132 | -0.009 [-0.040, +0.020] | 16 / 101 / 15 | 0.457 |
| Q + generated image, other words [qwen7b] | 117 | -0.204 [-0.275, -0.132] | 15 / 53 / 49 | 0.000409 |
| Q + generated generic drawing [qwen7b] | 132 | -0.200 [-0.257, -0.145] | 14 / 63 / 55 | 0.000477 |
| Q + generated other candidate type [qwen7b] | 117 | +0.000 [-0.030, +0.030] | 18 / 91 / 8 | 0.0151 |

Head to head against Q + generated image as proposed:

| variant | n | change in MRR [95% CI] | better / same / worse | Wilcoxon p |
|---|---|---|---|---|
| Q + generated image, other words | 117 | -0.200 [-0.271, -0.130] | 11 / 53 / 53 | 6.82e-07 |
| Q + generated generic drawing | 132 | -0.191 [-0.249, -0.132] | 10 / 68 / 54 | 3.96e-06 |
| Q + generated other candidate type | 117 | +0.004 [-0.026, +0.033] | 13 / 92 / 12 | 0.967 |

Two candidate types (chart and table questions only):

| variant | type | n | R@1 | R@5 | MRR | median rank |
|---|---|---|---|---|---|---|
| Question (text) | chart | 70 | 0.84 | 0.94 | 0.889 | 1 |
| Question (text) | table | 62 | 0.63 | 0.82 | 0.732 | 1 |
| Question (text) | all | 132 | 0.74 | 0.89 | 0.815 | 1 |
| Question + code drawing [qwen7b] | chart | 70 | 0.83 | 0.93 | 0.876 | 1 |
| Question + code drawing [qwen7b] | table | 62 | 0.61 | 0.87 | 0.730 | 1 |
| Question + code drawing [qwen7b] | all | 132 | 0.73 | 0.90 | 0.807 | 1 |
| Question + other candidate type [qwen7b] | chart | 65 | 0.85 | 0.97 | 0.902 | 1 |
| Question + other candidate type [qwen7b] | table | 52 | 0.62 | 0.83 | 0.721 | 1 |
| Question + other candidate type [qwen7b] | all | 117 | 0.74 | 0.91 | 0.822 | 1 |
| Q + both candidates, per-page max [qwen7b] | chart | 65 | 0.85 | 0.95 | 0.900 | 1 |
| Q + both candidates, per-page max [qwen7b] | table | 52 | 0.60 | 0.83 | 0.713 | 1 |
| Q + both candidates, per-page max [qwen7b] | all | 117 | 0.74 | 0.90 | 0.816 | 1 |
| Q + more peaked candidate [qwen7b] | chart | 65 | 0.85 | 0.94 | 0.899 | 1 |
| Q + more peaked candidate [qwen7b] | table | 52 | 0.58 | 0.85 | 0.704 | 1 |
| Q + more peaked candidate [qwen7b] | all | 117 | 0.73 | 0.90 | 0.812 | 1 |

Paired against Question (text) (all types):

| variant | n | change in MRR [95% CI] | better / same / worse | Wilcoxon p |
|---|---|---|---|---|
| Question + code drawing [qwen7b] | 132 | -0.008 [-0.035, +0.021] | 14 / 105 / 13 | 0.461 |
| Question + other candidate type [qwen7b] | 117 | -0.005 [-0.036, +0.027] | 15 / 93 / 9 | 0.05 |
| Q + both candidates, per-page max [qwen7b] | 117 | -0.010 [-0.043, +0.022] | 13 / 96 / 8 | 0.0525 |
| Q + more peaked candidate [qwen7b] | 117 | -0.014 [-0.049, +0.019] | 12 / 93 / 12 | 0.205 |

Change in MRR of Q + code drawing, split by the proposer's decision:

| subset | n | change in MRR [95% CI] | better / same / worse |
|---|---|---|---|
| type correct | 161 | -0.001 [-0.021, +0.017] | 19 / 126 / 16 |
| type wrong | 143 | -0.011 [-0.045, +0.020] | 13 / 109 / 21 |
| proposer drew | 229 | -0.010 [-0.032, +0.013] | 23 / 181 / 25 |
| proposer did not draw | 75 | +0.006 [-0.013, +0.030] | 9 / 54 / 12 |

Oracle draw-or-not gate (n = 304): question 0.796, Q + code drawing 0.791, best of the two per question 0.820; the drawing hurt on 12.2% of questions.

Perturbations of the code drawing (chart and table questions; change in MRR vs. question):

| variant | type | n | change in MRR [95% CI] | vs. drawing as proposed |
|---|---|---|---|---|
| Question + code drawing | chart | 70 | -0.013 [-0.049, +0.024] |  |
| Question + code drawing | table | 62 | -0.002 [-0.047, +0.042] |  |
| Question + code drawing | all | 132 | -0.008 [-0.035, +0.021] |  |
| Q + drawing, other values | chart | 65 | -0.014 [-0.041, +0.001] | +0.007 [-0.001, +0.023] |
| Q + drawing, other values | table | 52 | -0.000 [-0.052, +0.052] | +0.002 [-0.002, +0.010] |
| Q + drawing, other values | all | 117 | -0.008 [-0.036, +0.018] | +0.005 [-0.001, +0.016] |
| Q + drawing, other colours | chart | 65 | -0.022 [-0.053, -0.000] | -0.000 [-0.002, +0.002] |
| Q + drawing, other colours | table | 29 | -0.035 [-0.123, +0.051] | +0.000 [+0.000, +0.000] |
| Q + drawing, other colours | all | 94 | -0.026 [-0.057, +0.006] | -0.000 [-0.002, +0.001] |
| Q + drawing, other chart type | chart | 65 | -0.015 [-0.045, +0.006] | +0.007 [-0.015, +0.030] |
| Q + drawing, other chart type | table | 29 | -0.011 [-0.083, +0.065] | +0.024 [+0.000, +0.063] |
| Q + drawing, other chart type | all | 94 | -0.014 [-0.041, +0.015] | +0.012 [-0.006, +0.030] |
| Q + drawing, other words | chart | 65 | -0.249 [-0.352, -0.151] | -0.228 [-0.329, -0.128] |
| Q + drawing, other words | table | 52 | -0.179 [-0.257, -0.102] | -0.176 [-0.254, -0.101] |
| Q + drawing, other words | all | 117 | -0.218 [-0.285, -0.147] | -0.205 [-0.272, -0.140] |

Head to head (change in MRR of the first minus the second):

| comparison | n | change in MRR [95% CI] | better / same / worse | Wilcoxon p |
|---|---|---|---|---|
| Question + code drawing vs Question + spec as text | 304 | +0.001 [-0.016, +0.016] | 31 / 245 / 28 | 0.668 |
| Question + generated image vs Question + code drawing | 304 | -0.019 [-0.038, -0.001] | 33 / 231 / 40 | 0.419 |
| Question + code drawing vs Question + generic drawing | 304 | +0.177 [+0.143, +0.215] | 130 / 145 / 29 | 1.1e-11 |
| Spec drawn (code) vs Spec as text | 304 | -0.033 [-0.061, -0.008] | 33 / 210 / 61 | 0.00848 |
| Question + spec as text vs Question + HyDE passage as text | 304 | +0.007 [-0.011, +0.028] | 37 / 237 / 30 | 0.438 |
| Question + code drawing vs Question + HyDE passage as text | 304 | +0.008 [-0.014, +0.031] | 45 / 222 / 37 | 0.401 |
| Question + HyDE passage rendered vs Question + HyDE passage as text | 304 | +0.019 [+0.002, +0.037] | 49 / 230 / 25 | 0.00865 |

Fusion weight curve (MRR):

- Spec drawn (code): w=0: 0.796, w=0.25: 0.799, w=0.5: 0.794, w=0.75: 0.791, w=1: 0.791, w=1.25: 0.786, w=1.5: 0.780, w=1.75: 0.782, w=2: 0.783
- Spec generated (Qwen-Image): w=0: 0.796, w=0.25: 0.792, w=0.5: 0.788, w=0.75: 0.779, w=1: 0.772, w=1.25: 0.762, w=1.5: 0.755, w=1.75: 0.748, w=2: 0.744
- Spec as text: w=0: 0.796, w=0.25: 0.794, w=0.5: 0.793, w=0.75: 0.795, w=1: 0.790, w=1.25: 0.793, w=1.5: 0.789, w=1.75: 0.782, w=2: 0.782

Failures of Q + code drawing (gold page ranked lower than with the question): 37; causes: {'type wrong; non-chart/table question': 6, 'type wrong; non-chart/table question; look-alike page of the drawn type': 5, 'look-alike page of the drawn type; added words match the winner more': 4, 'non-chart/table question; look-alike page of the drawn type': 4, 'non-chart/table question; look-alike page of the drawn type; added words match the winner more': 3, 'type wrong; look-alike page of the drawn type': 2, 'type wrong; look-alike page of the drawn type; added words match the winner more': 2, 'unclear': 2, 'added words match the winner more': 1, 'question names a page number; type wrong; non-chart/table question; look-alike page of the drawn type': 1, 'type wrong; non-chart/table question; look-alike page of the drawn type; added words match the winner more': 1, 'question names a page number; type wrong; non-chart/table question': 1, 'type wrong; non-chart/table question; added words match the winner more': 1, 'type wrong': 1, 'non-chart/table question': 1, 'non-chart/table question; added words match the winner more': 1, 'type wrong; added words match the winner more': 1} (see failures_qwen7b.csv)

## Proposers head to head

Q + code drawing, Claude minus Qwen2.5-VL-7B on the 304 common questions: +0.042 [+0.016, +0.068], better / same / worse 53 / 226 / 25, Wilcoxon p = 1.79e-05.

## Real evidence crops (inventory boxes, gold page)

207 questions whose gold page has an inventory element of the gold type ({'figure': 60, 'table': 57, 'chart': 45, 'text': 45}). The same region gives three queries: its pixels, its OCR text, and its pixels with the words painted out.

| variant | type | n | R@1 | R@5 | MRR | median rank |
|---|---|---|---|---|---|---|
| Question (text) | chart | 45 | 0.89 | 1.00 | 0.933 | 1 |
| Question (text) | table | 57 | 0.65 | 0.84 | 0.747 | 1 |
| Question (text) | text | 45 | 0.73 | 0.87 | 0.800 | 1 |
| Question (text) | figure | 60 | 0.70 | 0.90 | 0.787 | 1 |
| Question (text) | all | 207 | 0.73 | 0.90 | 0.811 | 1 |
| Real crop, OCR text [crop] | chart | 39 | 0.82 | 0.95 | 0.873 | 1 |
| Real crop, OCR text [crop] | table | 55 | 0.93 | 0.98 | 0.952 | 1 |
| Real crop, OCR text [crop] | text | 44 | 0.75 | 0.91 | 0.809 | 1 |
| Real crop, OCR text [crop] | figure | 38 | 0.76 | 0.92 | 0.821 | 1 |
| Real crop, OCR text [crop] | all | 176 | 0.82 | 0.94 | 0.870 | 1 |
| Real crop (pixels) [crop] | chart | 45 | 0.91 | 1.00 | 0.949 | 1 |
| Real crop (pixels) [crop] | table | 57 | 1.00 | 1.00 | 1.000 | 1 |
| Real crop (pixels) [crop] | text | 45 | 0.80 | 0.96 | 0.865 | 1 |
| Real crop (pixels) [crop] | figure | 60 | 0.88 | 0.97 | 0.924 | 1 |
| Real crop (pixels) [crop] | all | 207 | 0.90 | 0.98 | 0.937 | 1 |
| Real crop, words painted out [crop] | chart | 45 | 0.53 | 0.78 | 0.646 | 1 |
| Real crop, words painted out [crop] | table | 57 | 0.32 | 0.46 | 0.388 | 9 |
| Real crop, words painted out [crop] | text | 45 | 0.29 | 0.44 | 0.390 | 8 |
| Real crop, words painted out [crop] | figure | 60 | 0.77 | 0.95 | 0.848 | 1 |
| Real crop, words painted out [crop] | all | 207 | 0.49 | 0.67 | 0.578 | 2 |
| Question + crop OCR text [crop] | chart | 39 | 0.87 | 0.97 | 0.923 | 1 |
| Question + crop OCR text [crop] | table | 55 | 0.93 | 0.98 | 0.949 | 1 |
| Question + crop OCR text [crop] | text | 44 | 0.84 | 0.95 | 0.888 | 1 |
| Question + crop OCR text [crop] | figure | 38 | 0.84 | 0.95 | 0.900 | 1 |
| Question + crop OCR text [crop] | all | 176 | 0.88 | 0.97 | 0.918 | 1 |
| Question + real crop [crop] | chart | 45 | 1.00 | 1.00 | 1.000 | 1 |
| Question + real crop [crop] | table | 57 | 0.96 | 1.00 | 0.982 | 1 |
| Question + real crop [crop] | text | 45 | 0.91 | 0.98 | 0.947 | 1 |
| Question + real crop [crop] | figure | 60 | 0.90 | 0.98 | 0.933 | 1 |
| Question + real crop [crop] | all | 207 | 0.94 | 0.99 | 0.964 | 1 |
| Question + crop without words [crop] | chart | 45 | 0.80 | 0.96 | 0.868 | 1 |
| Question + crop without words [crop] | table | 57 | 0.60 | 0.82 | 0.698 | 1 |
| Question + crop without words [crop] | text | 45 | 0.49 | 0.87 | 0.648 | 2 |
| Question + crop without words [crop] | figure | 60 | 0.82 | 0.97 | 0.869 | 1 |
| Question + crop without words [crop] | all | 207 | 0.68 | 0.90 | 0.774 | 1 |
| Question + code drawing [claude] | chart | 45 | 0.89 | 1.00 | 0.937 | 1 |
| Question + code drawing [claude] | table | 57 | 0.77 | 0.98 | 0.861 | 1 |
| Question + code drawing [claude] | text | 45 | 0.76 | 0.91 | 0.826 | 1 |
| Question + code drawing [claude] | figure | 60 | 0.72 | 0.92 | 0.809 | 1 |
| Question + code drawing [claude] | all | 207 | 0.78 | 0.95 | 0.855 | 1 |
| Question + code drawing [qwen7b] | chart | 45 | 0.87 | 0.96 | 0.906 | 1 |
| Question + code drawing [qwen7b] | table | 57 | 0.63 | 0.88 | 0.743 | 1 |
| Question + code drawing [qwen7b] | text | 45 | 0.80 | 0.84 | 0.831 | 1 |
| Question + code drawing [qwen7b] | figure | 60 | 0.67 | 0.90 | 0.760 | 1 |
| Question + code drawing [qwen7b] | all | 207 | 0.73 | 0.89 | 0.803 | 1 |

Paired against Question (text) (all types):

| variant | n | change in MRR [95% CI] | better / same / worse | Wilcoxon p |
|---|---|---|---|---|
| Real crop, OCR text [crop] | 176 | +0.065 [+0.001, +0.125] | 41 / 108 / 27 | 0.114 |
| Real crop (pixels) [crop] | 207 | +0.127 [+0.079, +0.177] | 50 / 142 / 15 | 2.12e-06 |
| Real crop, words painted out [crop] | 207 | -0.233 [-0.300, -0.170] | 27 / 88 / 92 | 2.06e-10 |
| Question + crop OCR text [crop] | 176 | +0.112 [+0.069, +0.156] | 41 / 128 / 7 | 1.69e-05 |
| Question + real crop [crop] | 207 | +0.154 [+0.117, +0.198] | 52 / 154 / 1 | 3.06e-10 |
| Question + crop without words [crop] | 207 | -0.037 [-0.075, +0.001] | 35 / 131 / 41 | 0.598 |
| Question + code drawing [claude] | 207 | +0.044 [+0.019, +0.073] | 36 / 156 / 15 | 0.000422 |
| Question + code drawing [qwen7b] | 207 | -0.008 [-0.032, +0.013] | 22 / 160 / 25 | 0.745 |

Head to head on these questions (first minus second):

| comparison | type | n | change in MRR [95% CI] | better / same / worse | Wilcoxon p |
|---|---|---|---|---|---|
| Real crop (pixels) [crop] vs Real crop, OCR text [crop] | chart | 39 | +0.068 [+0.018, +0.135] | 5 / 34 / 0 | 0.0422 |
| Real crop (pixels) [crop] vs Real crop, OCR text [crop] | table | 55 | +0.048 [+0.009, +0.101] | 4 / 51 / 0 | 0.0656 |
| Real crop (pixels) [crop] vs Real crop, OCR text [crop] | text | 44 | +0.053 [-0.019, +0.135] | 7 / 33 / 4 | 0.0592 |
| Real crop (pixels) [crop] vs Real crop, OCR text [crop] | figure | 38 | +0.179 [+0.076, +0.290] | 9 / 29 / 0 | 0.00742 |
| Real crop (pixels) [crop] vs Real crop, OCR text [crop] | all | 176 | +0.082 [+0.046, +0.119] | 25 / 147 / 4 | 2.52e-05 |
| Question + real crop [crop] vs Question + crop OCR text [crop] | all | 176 | +0.057 [+0.030, +0.087] | 20 / 154 / 2 | 0.00016 |
| Real crop, words painted out [crop] vs Question (text) | all | 207 | -0.233 [-0.300, -0.170] | 27 / 88 / 92 | 2.06e-10 |
| Real crop (pixels) [crop] vs Question (text) | all | 207 | +0.127 [+0.079, +0.177] | 50 / 142 / 15 | 2.12e-06 |
| Real crop, OCR text [crop] vs Question (text) | all | 176 | +0.065 [+0.001, +0.125] | 41 / 108 / 27 | 0.114 |
| Question + code drawing [claude] vs Question + real crop [crop] | all | 207 | -0.110 [-0.145, -0.077] | 3 / 161 / 43 | 2.02e-08 |
| Question + code drawing [qwen7b] vs Question + real crop [crop] | all | 207 | -0.162 [-0.206, -0.122] | 3 / 151 / 53 | 3.02e-10 |

Hard subset: the 55 of these questions where the question alone does not rank the gold page first.

| variant | n | MRR | R@1 | R@5 |
|---|---|---|---|---|
| Question (text) | 55 | 0.288 | 0.00 | 0.62 |
| Real crop, OCR text [crop] | 48 | 0.842 | 0.79 | 0.96 |
| Real crop (pixels) [crop] | 55 | 0.889 | 0.85 | 0.95 |
| Real crop, words painted out [crop] | 55 | 0.400 | 0.31 | 0.47 |
| Question + crop OCR text [crop] | 48 | 0.766 | 0.65 | 0.90 |
| Question + real crop [crop] | 55 | 0.875 | 0.80 | 0.96 |
| Question + crop without words [crop] | 55 | 0.461 | 0.31 | 0.67 |
| Question + code drawing [claude] | 55 | 0.508 | 0.27 | 0.82 |
| Question + code drawing [qwen7b] | 55 | 0.338 | 0.11 | 0.62 |

## Oracle crop (Part A items)

n = 19, R@1 = 1.00, MRR = 1.000

