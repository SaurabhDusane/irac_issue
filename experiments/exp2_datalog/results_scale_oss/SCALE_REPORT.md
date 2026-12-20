# Boolean-pattern Datalog run: out_scale_oss2

model openai/gpt-oss-120b; communities 17; records 365; P1 families 80 (recurring+verified 51); compiled patterns 48; registry 239 predicates; Prolog vs checker agreement 1.0

iteration 2 patterns 73; repaired specs 3

| library | view | coverage | member recall | precision vs members | rules / clauses / literals |
|---|---|---|---|---|---|
| certified | REALISTIC | 6.6% | 6.6% | 80.0% | 21 / 24 / 84 |
| certified | FULL_RECORD | 15.3% | 12.9% | 62.9% | 31 / 42 / 153 |
| induced | REALISTIC | 21.9% | 25.5% | 92.8% | 50 / 64 / 131 |
| induced | FULL_RECORD | 37.3% | 34.1% | 65.2% | 56 / 70 / 144 |

leave-one-case-out (induced): {'precision': 0.7010309278350515, 'recall': 0.2251655629139073, 'tp': 68, 'fp': 29, 'fn': 234}

| community | records | certified cov (rules) | induced realistic cov (rules) | induced full cov (rules) |
|---|---|---|---|---|
| 31 | 36 | 14% (3) | 19% (4) | 42% (5) |
| 32 | 34 | 6% (2) | 24% (5) | 26% (5) |
| 33 | 29 | 10% (3) | 17% (4) | 28% (4) |
| 34 | 26 | 12% (3) | 19% (4) | 50% (5) |
| 35 | 23 | 13% (2) | 35% (4) | 61% (4) |
| 36 | 22 | 14% (3) | 46% (6) | 59% (6) |
| 37 | 21 | 0% (0) | 14% (3) | 24% (2) |
| 38 | 21 | 5% (1) | 33% (4) | 43% (5) |
| 39 | 21 | 5% (1) | 19% (2) | 29% (2) |
| 40 | 18 | 6% (1) | 22% (2) | 28% (3) |
| 41 | 18 | 0% (0) | 22% (3) | 56% (3) |
| 42 | 18 | 0% (0) | 11% (1) | 28% (2) |
| 43 | 17 | 0% (0) | 18% (1) | 24% (2) |
| 44 | 16 | 0% (0) | 0% (0) | 6% (1) |
| 45 | 15 | 0% (0) | 33% (3) | 53% (3) |
| 46 | 15 | 7% (1) | 27% (3) | 53% (2) |
| 47 | 15 | 7% (1) | 7% (1) | 20% (2) |

held-out: 98 val issues (80 cases), judge openai/gpt-oss-120b, judge vs Prompt-1 membership {'pair_agreement': 0.888, 'judge_recall_of_members': 0.858, 'judge_precision_vs_members': 0.643}

| library | val view | precision | recall | F1 |
|---|---|---|---|---|
| certified | realistic | 100.0% | 1.2% | 0.02 |
| induced | realistic | 100.0% | 3.7% | 0.07 |
| certified | targeted + guard | 100.0% | 3.7% | 0.07 |
| induced | targeted + guard | 64.3% | 22.2% | 0.33 |
| induced_neg | targeted + guard | 66.7% | 9.9% | 0.17 |
