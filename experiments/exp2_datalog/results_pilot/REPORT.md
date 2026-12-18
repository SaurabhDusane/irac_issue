# Three-prompt IRAC Boolean-pattern workflow (kit v1.1) — pilot

5 Exp 2 communities (31, 35, 39, 43, 44; team split, train_fit only), 113 IRAC records.
Prompts 1–3 verbatim from the kit (`kit/`); generator Claude 5.5 Sonnet; matching SWI-Prolog.

## Prompts 1–2
- 15 pattern-group families (e.g. sudden-fight Exception 4, mortgagee's lease not binding after
  redemption, coordinate bench must refer rather than overrule, concurrent bona fide need findings
  not disturbed). Source quotes verified verbatim: 87% of families' bindings (100% where given).
- Gate: recurring in >= 2 independent cases, >= 80% verified quotes, not NEEDS_RICHER_REPRESENTATION:
  11 families (1 READY, 8 NEEDS_SOURCE_REVIEW — mostly "admission kind not stated", 2 unlabeled).
- 9 compiled to Horn clauses; pinned registry of 69 typed predicates, 0 arity conflicts.

## Prompt 3 — matching (dev records)
22 clauses, 101 body literals; Prolog and the independent three-valued checker agree 100%.
Checker values over record x pattern: TRUE 13, FALSE 5, UNKNOWN 170.
Exact MILP selection (fewest clauses, then literals, covering the most records): 3 clauses / 9 literals.

## Add-on 1: certified minimal rules (`addons.py minimize`)
All 9 patterns certified OPTIMAL as flat Horn programs: compiled bodies are monotone over
positive / explicit-negative predicates, so the absorbed DNF is the unique irredundant prime-implicant
form. Each clause verified prime and essential; equivalence with the Prompt-2 AST checked over 930
truth assignments. Helper factoring never lowered the lexicographic cost. Prolog matches identical.

## Add-on 2: two-extractor consensus facts (`addons.py consensus`)
Second extractor gcp-deepmind/geminipro3_1 on the same pinned registry and prompt.
Cohen's kappa (record x predicate, TRUE/FALSE/UNKNOWN) = **0.81**; raw agreement 94%; 167 of 199
facts agreed.

| facts | matches | member-pair recall | precision vs members | record coverage |
|---|---|---|---|---|
| Sonnet | 13 | 14.6% | 54% | 11.5% |
| Gemini Pro | 15 | 18.8% | 60% | 13.3% |
| consensus | 12 | 12.5% | 50% | 10.6% |

## Reading
The rules are certified minimal and the facts are reliable (kappa 0.81), so the low coverage is not
noise: rules need 3–6 conditions while the IRAC summaries state ~2 per record (UNKNOWN 170 vs FALSE 5).
As in Exp 3, the lever is grounding Pass B facts on the judgment text, not looser rules.
"Precision vs members" counts matches outside Prompt-1 membership as unexpected; several are genuine
(e.g. other mortgage-lease records) and need review rather than rejection.

## Add-on 3: Pass B facts grounded on the judgment text (`addons.py judgment`)
Judgments fetched from the public Drive folder (96 cases, 0 failures). Same pinned registry, same
certified rules; only the evidence for Pass B changes. Facts still need verbatim quotes (2 rejected).

| evidence | facts (citing judgment) | member-pair recall | precision vs members | record coverage | exact selection |
|---|---|---|---|---|---|
| IRAC summary only | 199 (0) | 14.6% | 54% | 11.5% | 13 records, 3 clauses / 9 literals |
| + judgment opening (realistic) | 268 (84) | **31.3%** | **62.5%** | **21.2%** | 24 records, 18 / 83 |
| + opening + 6 relevant passages (upper bound) | 294 (188) | 37.5% | 69% | 23.0% | 26 records, 17 / 77 |

Diagnosis: ignoring role bindings gives the same recall (31.2%), so the remaining gap is missing
facts, not binding mismatches; most unmatched member pairs miss only 1–2 conditions.

## Add-on 4: targeted second fact pass (`addons.py targeted`)
For every record (member or not) where a clause misses 1–2 conditions, the extractor is asked only
about those conditions (verbatim quote required; UNKNOWN allowed; being asked is not evidence).

| variant | records asked | facts added | member-pair recall | precision vs members | record coverage |
|---|---|---|---|---|---|
| realistic (IRAC + judgment opening) | 47 | 17 | 31.3% → **35.4%** | 62.5% → **65.4%** | 21.2% → 23.0% |
| full judgment (upper bound) | 52 | 31 | 37.5% → **39.6%** | 69.2% → **70.4%** | 23.0% → 23.0% |

No targeted fact contradicted a base fact. Gains are modest: asked directly, the extractor mostly
finds the missing conditions are not stated. So the remaining gap is on the rule side: some Prompt-2
bodies require conditions (e.g. "earlier decision not validly distinguished, reviewed") that most
member judgments never state explicitly. The kit forbids weakening bodies to gain coverage; the
faithful route is its residual-mining iteration (Prompt 1 step 7 / Prompt 3 step 7): lift the
unmatched members into new source-grounded families or alternative routes, then re-select.

## Residual-mining iteration 2 (`residual.py`; kit Prompt 1/3 step 7, paper Step 5)
Residual = records matched by no rule after iteration 1 (realistic facts incl. targeted pass):
87 of 113. Prompt 1 on the residual → 12 new families (all pass the gate); Prompt 2 → 7 compiled
(5 had no compilable AST), registry v2 (+46 predicates, 0 conflicts); 222 new verbatim-quoted facts;
all 7 new patterns certified optimal. Old + new rules matched together in SWI-Prolog.

| community | records | coverage iteration 1 | coverage iteration 2 | minimal library (rules / clauses / literals) |
|---|---|---|---|---|
| 31 | 36 | 2.8% | 2.8% | 1 / 1 / 6 |
| 35 | 23 | 52.2% | 56.5% | 2 / 3 / 9 |
| 39 | 21 | 23.8% | 23.8% | 2 / 7 / 29 |
| 43 | 17 | 29.4% | **47.1%** | 3 / 7 / 27 |
| 44 | 16 | 18.8% | **37.5%** | 3 / 8 / 44 |
| **all** | 113 | 23.0% | **29.2%** | **11 / 26 / 115** |

Iteration 2: member-pair recall 31.9%, precision vs members 69.7%, 10 matches outside Prompt-1
membership (to review). Exact selection: 11 rules — at most 3 per community, within the 5–10 target.
