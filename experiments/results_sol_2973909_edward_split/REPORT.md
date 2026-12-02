# Sol run 2973909 — Experiments 2 and 3 on the team split (Edward's case_splits.csv)

Split: graph / train_fit 5,334 cases (15,151 issues with rules), validation 1,333 cases (3,817
issues; case 1827795 has no issues), test 286 cases (1,155 issues). Generator and judge:
`openai/gpt-oss-120b` on 1× A100-80GB via vLLM. Embeddings: gemini-embedding-001 (issue text).
Graph: cosine ≥ 0.90, Leiden (subcommunity resolution 2). Run: ~4 h (Exp 2 ~3 h, Exp 3 ~40 min).

## Experiment 2

**Graph (train_fit):** 22,249 edges, 1,025 communities, 1,415 subcommunities with ≥ 2 issues
(756 with ≥ 3), 52% residual.

| rules | count | coherence high / medium / low |
|---|---|---|
| subcommunities with ≥ 3 issues | 756 | 686 / 53 / 17 |
| + split mixed clusters (70 → 110) + 659 two-issue clusters | 1,455 | 1,430 / 16 / 9 |
| − duplicates merged (96 SAME pairs: 79 rules → 21) | **1,397** | 1,372 / 16 / 9 |

Conflict check (1,000 closest pairs): 438 refinement, 322 different, 144 conflict (125 doctrinal shift), 96 same.

**Validation — 3,817 held-out issues, against their real IRAC**

| | this run (team split) | previous run (placeholder 700 cases) |
|---|---|---|
| assigned a rule (τ 0.90) | 50.9% | 54.4% |
| top-1 rule = same legal point | 26.9% (same or related 62.5%) | 28.8% |
| hit@3 | 34.3% | 37.7% |
| answer-or-abstain: accuracy / precision / recall / F1 | 67.3% / 44.3% / 83.8% / **0.58** | 0.59 |
| outcome with rule: right in substance / exact | **82.3% / 30.2%** | 82.2% / 31.1% |
| outcome with nearest precedent | 85.8% / 37.2% | 84.7% / 37.1% |

**Test — 1,155 issues (rule applicability)**

| | all | 2023 | 2024 | 2025 |
|---|---|---|---|---|
| precision@1 | 39.5% | 44.0% | 36.3% | 38.4% |
| hit@3 | 53.1% | | | |

At τ 0.90: answers 35.9% of test issues; accuracy 75.7%, precision 71.1%, recall 64.7%, F1 0.68.

Results are stable across the two splits: the larger validation set changes nothing material.

## Experiment 3

| step | result |
|---|---|
| contrast mining, favourable vs unfavourable (LLM labels) | 1 rule (58,224 tests) — still no conditions that predict who wins |
| contrast mining, outcome type (k-means), reviewed by LLM | **56 of 67 DECIDING (84%)**, 11 topical, 0 wrong |

**Executable IRAC reasoning, 500 held-out issues** (same issues, same retrieved rules; only the
evidence used to ground rule conditions differs; judge gpt-oss-120b)

| evidence | unknown conditions | decided | no rule applies | match | match or partial | correct-direction answers (of 500) |
|---|---|---|---|---|---|---|
| IRAC material facts | 59% | 24.8% | 4.0% | 79.0% | 87.9% | 109 |
| + opening of the judgment | **31%** | **54.0%** | 13.2% | 78.5% | 81.5% | **220** |

Grounding on the judgment opening more than doubles how often the reasoning commits (24.8% →
54%) and doubles correct answers (109 → 220), with full-match accuracy unchanged (79%) and a
modest rise in mismatches (12% → 19%). It also turns more "conditional" cases into a definite
"rule does not apply" (4% → 13%), i.e. the text shows the rule's conditions are not met.
Note: gpt-oss judges "match" far more leniently than Claude Haiku did on the earlier 200-issue run
(79% vs 47–49%); compare variants within a run, not across judges.

## Files
`exp2/` rules.jsonl (1,397), val_summary.json, val_results.csv, test_summary.json, test_pairs.csv,
split/merge logs, conflicts · `exp3/` contrast + rule review, reasoning_{facts,judgment}.(json|md),
*_score.json, *_scored.json · logs.

## Lowering rules into runnable, independently checkable Prolog (`exp3_contrast/to_prolog.py`)

Following the teaching example (`exp3/prolog/teaching_example_yusuf.pl`: the favourable result is
derived from verified premises; removing one premise blocks it), every rule retrieved for the 500
held-out issues was lowered to a Prolog clause over a case argument, and every condition grounded
TRUE from facts + judgment opening became a Prolog fact (FALSE / UNKNOWN: no fact, closed world).

| | |
|---|---|
| rule applications (500 issues × 3 rules) | 1,500 (624 distinct rules, 2,367 facts) |
| conclusions derived by SWI-Prolog | 390 |
| conclusions derived by our Python engine (closed world) | 390 |
| **agreement** | **100%** (0 disagreements, no Prolog errors) |

So each conclusion can be re-derived by a standard logic engine from the listed premises, separately
from the LLM that grounded them. Files: `exp3/prolog/rules_and_facts.pl` (runnable),
`prolog_examples.md` (worked examples with evidence and the court's conclusion), `prolog_check.json`.

Gap to the teaching example: our rules are propositional over one case argument; the example is
relational (Plaintiff, Defendant, Lot, Deed) and separates claims, verified evidence and reviewed
assessments. Lifting predicates to typed arguments and tagging each premise by its source
(claim / evidence / assessment) is the next step toward that form.
