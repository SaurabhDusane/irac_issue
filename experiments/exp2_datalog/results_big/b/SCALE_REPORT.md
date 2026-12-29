# Boolean-pattern Datalog run: out_big_b

model openai/gpt-oss-120b; communities 9; records 1349; P1 families 279 (recurring+verified 182); compiled patterns 167; registry 654 predicates; Prolog vs checker agreement 1.0

iteration 2 patterns 249; repaired specs 9

| library | view | coverage | member recall | precision vs members | rules / clauses / literals |
|---|---|---|---|---|---|
| certified | REALISTIC | 30.7% | 16.0% | 27.6% | 90 / 106 / 284 |
| certified | FULL_RECORD | 44.2% | 23.3% | 25.1% | 100 / 119 / 330 |
| induced | REALISTIC | 39.2% | 29.1% | 40.8% | 148 / 162 / 314 |
| induced | FULL_RECORD | 53.7% | 37.3% | 33.1% | 147 / 162 / 316 |

leave-one-case-out (induced): {'precision': 0.3604368932038835, 'recall': 0.2793979303857008, 'tp': 297, 'fp': 527, 'fn': 766}

| community | records | certified cov (rules) | induced realistic cov (rules) | induced full cov (rules) |
|---|---|---|---|---|
| 5 | 194 | 14% (6) | 21% (14) | 34% (14) |
| 6 | 163 | 60% (16) | 63% (19) | 81% (20) |
| 7 | 156 | 39% (13) | 48% (19) | 76% (15) |
| 8 | 151 | 13% (11) | 20% (18) | 34% (20) |
| 9 | 150 | 20% (10) | 28% (16) | 43% (16) |
| 10 | 140 | 31% (11) | 39% (15) | 53% (14) |
| 11 | 136 | 78% (6) | 84% (10) | 88% (9) |
| 12 | 132 | 8% (8) | 27% (19) | 36% (19) |
| 13 | 127 | 15% (9) | 27% (18) | 41% (20) |

held-out: 393 val issues (306 cases), judge openai/gpt-oss-120b, judge vs Prompt-1 membership {'pair_agreement': 0.944, 'judge_recall_of_members': 0.83, 'judge_precision_vs_members': 0.312}

| library | val view | precision | recall | F1 |
|---|---|---|---|---|
| certified | realistic | 67.6% | 3.7% | 0.07 |
| induced | realistic | 68.2% | 4.5% | 0.08 |
| certified | targeted + guard | 65.2% | 6.7% | 0.12 |
| induced | targeted + guard | 58.8% | 10.0% | 0.17 |
| induced_neg | targeted + guard | 60.0% | 9.4% | 0.16 |
