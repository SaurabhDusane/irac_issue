# Boolean-pattern Datalog run: out_scale_oss2

model openai/gpt-oss-120b; communities 17; records 365; P1 families 80 (recurring+verified 51); compiled patterns 48; registry 239 predicates; Prolog vs checker agreement 1.0

iteration 2 patterns 73; repaired specs 3

| library | view | coverage | member recall | precision vs members | rules / clauses / literals |
|---|---|---|---|---|---|
| certified | REALISTIC | 11.5% | 10.3% | 72.1% | 29 / 39 / 146 |
| certified | FULL_RECORD | 18.9% | 14.9% | 60.8% | 36 / 50 / 189 |
| induced | REALISTIC | 24.7% | 27.2% | 85.4% | 51 / 66 / 135 |
| induced | FULL_RECORD | 38.4% | 34.1% | 64.4% | 56 / 69 / 142 |

leave-one-case-out (induced): {'precision': 0.652542372881356, 'recall': 0.25496688741721857, 'tp': 77, 'fp': 41, 'fn': 225}

| community | records | certified cov (rules) | induced realistic cov (rules) | induced full cov (rules) |
|---|---|---|---|---|
| 31 | 36 | 19% (3) | 22% (4) | 44% (5) |
| 32 | 34 | 12% (3) | 29% (6) | 35% (6) |
| 33 | 29 | 14% (3) | 21% (4) | 31% (4) |
| 34 | 26 | 19% (3) | 35% (4) | 58% (5) |
| 35 | 23 | 17% (3) | 39% (4) | 65% (4) |
| 36 | 22 | 23% (4) | 46% (6) | 59% (6) |
| 37 | 21 | 0% (0) | 10% (2) | 14% (2) |
| 38 | 21 | 19% (3) | 33% (4) | 43% (5) |
| 39 | 21 | 5% (1) | 24% (2) | 33% (2) |
| 40 | 18 | 11% (1) | 22% (2) | 28% (3) |
| 41 | 18 | 6% (1) | 28% (3) | 50% (2) |
| 42 | 18 | 0% (0) | 17% (2) | 33% (3) |
| 43 | 17 | 0% (0) | 18% (1) | 24% (2) |
| 44 | 16 | 0% (0) | 0% (0) | 6% (1) |
| 45 | 15 | 13% (1) | 27% (2) | 40% (2) |
| 46 | 15 | 7% (1) | 20% (3) | 47% (2) |
| 47 | 15 | 13% (2) | 13% (2) | 20% (2) |

held-out: 98 val issues (80 cases), judge openai/gpt-oss-120b, judge vs Prompt-1 membership {'pair_agreement': 0.888, 'judge_recall_of_members': 0.858, 'judge_precision_vs_members': 0.643}

| library | val view | precision | recall | F1 |
|---|---|---|---|---|
| certified | realistic | 100.0% | 1.2% | 0.02 |
| induced | realistic | 100.0% | 4.9% | 0.09 |
| certified | targeted + guard | 100.0% | 4.9% | 0.09 |
| induced | targeted + guard | 56.7% | 21.0% | 0.31 |
| induced_neg | targeted + guard | 64.3% | 11.1% | 0.19 |
