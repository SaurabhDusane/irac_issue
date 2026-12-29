# Boolean-pattern Datalog run: out_big_a

model openai/gpt-oss-120b; communities 5; records 1365; P1 families 310 (recurring+verified 169); compiled patterns 163; registry 629 predicates; Prolog vs checker agreement 1.0

iteration 2 patterns 216; repaired specs 0

| library | view | coverage | member recall | precision vs members | rules / clauses / literals |
|---|---|---|---|---|---|
| certified | REALISTIC | 25.2% | 13.5% | 34.3% | 89 / 105 / 310 |
| certified | FULL_RECORD | 38.7% | 16.5% | 24.3% | 100 / 120 / 358 |
| induced | REALISTIC | 30.5% | 20.1% | 43.2% | 130 / 153 / 316 |
| induced | FULL_RECORD | 47.5% | 25.2% | 30.4% | 144 / 171 / 350 |

leave-one-case-out (induced): {'precision': 0.3944099378881988, 'recall': 0.2247787610619469, 'tp': 254, 'fp': 390, 'fn': 876}

| community | records | certified cov (rules) | induced realistic cov (rules) | induced full cov (rules) |
|---|---|---|---|---|
| 0 | 405 | 18% (14) | 21% (23) | 40% (31) |
| 1 | 323 | 20% (22) | 29% (37) | 47% (43) |
| 2 | 217 | 29% (19) | 32% (22) | 52% (21) |
| 3 | 210 | 23% (21) | 31% (29) | 46% (29) |
| 4 | 210 | 45% (13) | 48% (19) | 60% (20) |

held-out: 389 val issues (289 cases), judge openai/gpt-oss-120b, judge vs Prompt-1 membership {'pair_agreement': 0.951, 'judge_recall_of_members': 0.811, 'judge_precision_vs_members': 0.246}

| library | val view | precision | recall | F1 |
|---|---|---|---|---|
| certified | realistic | 21.9% | 0.7% | 0.01 |
| induced | realistic | 43.1% | 2.3% | 0.04 |
| certified | targeted + guard | 52.4% | 3.5% | 0.07 |
| induced | targeted + guard | 52.8% | 8.0% | 0.14 |
| induced_neg | targeted + guard | 50.0% | 6.8% | 0.12 |
