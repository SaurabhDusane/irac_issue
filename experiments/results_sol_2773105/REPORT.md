# Sol run 2773105 — Experiments 2 and 3 on train_fit (gpt-oss-120b via vLLM, 1× A100-80GB)

Run: 2026-11-30 16:27 → 22:08 MST (5 h 40 min). Generator and judge: `openai/gpt-oss-120b`
unless noted. Embeddings: gemini-embedding-001 (issue text). Split: train_fit 5,967 cases /
16,955 issues; train_val 700 cases / 2,013 issues (placeholder random split, seed 42); test
286 cases / 1,155 issues (issue text only).

## Experiment 2

**Graph (train_fit only):** cosine ≥ 0.90, Leiden (resolution 1, subcommunity resolution 2):
26,978 edges, 1,158 communities, 1,596 subcommunities with ≥ 2 issues (836 with ≥ 3), 51% residual.

**Rules**

| stage | rules | coherence (high / medium / low) |
|---|---|---|
| subcommunities with ≥ 3 issues | 836 | 782 / 36 / 18 |
| + split mixed clusters (54 → 82 groups) + 760 two-issue clusters | 1,624 | 1,606 / 5 / 13 |
| − duplicates merged (117 SAME pairs: 108 rules → 35) | **1,551** | 1,534 / 4 / 13 |

Conflict check on 1,000 closest rule pairs: 455 refinement, 320 different, 117 same, 108
conflict (83 judged a doctrinal shift over time, 20 a fact distinction, 5 inconsistent).
Note gpt-oss rates far more rules "high" than Claude Sonnet did on the full-train build (94% vs 59%).

**Validation — 2,013 held-out train_val issues against their real IRAC**

| | |
|---|---|
| assigned a rule (top-1 similarity ≥ 0.90) | 54.4% |
| top-1 rule tests the same legal point as the gold rule | 28.8% (same or related: 63.9%) |
| hit@3 (same point) | 37.7% |
| answer-or-abstain at τ 0.90: accuracy / precision / recall / F1 | 66.2% / 45.3% / 85.8% / **0.59** |
| outcome from facts + assigned rule: right in substance / exact | **82.2% / 31.1%** |
| same predictor with the nearest precedent instead of the rule | 84.7% / 37.1% |

**Test — 1,155 issues (rule applicability, no gold conclusions)**

| | all | 2023 | 2024 | 2025 |
|---|---|---|---|---|
| precision@1 (APPLIES) | 41.6% | 45.1% | 38.3% | 41.9% |
| hit@3 (APPLIES) | 56.5% | 60.1% | 53.2% | 56.6% |
| hit@3 incl. partial | 69.1% | 74.1% | 65.0% | 68.8% |

Answer-or-abstain at τ 0.90: answers 37.5% of test issues; accuracy 74.8%, precision 71.8%,
recall 64.8%. At τ 0.92: precision 87.4%, answers 18.5%.

## Experiment 3

| step | result |
|---|---|
| LLM outcome labels (18,968 issues) | favourable 55.6%, unfavourable 42.6%, mixed 1.3%, unclear 0.5%; raised mostly by appellant / State / tenant / accused / landlord |
| contrast mining, outcome = favourable vs unfavourable | **0 rules** survive FDR 0.10 (61,618 tests; 510 at p < 0.01, about chance level) |
| LLM review of the 174 day-1 rules (outcome = outcome type, k-means) | **143 DECIDING (82%)**, 29 TOPICAL, 2 WRONG |
| issue-level IRAC reasoning, 200 held-out issues (top-3 rules, LLM grounds each condition, code evaluates) | decides 24.5%, conditional on unknown facts 74%, no rule applies 1.5%; 58.8% of grounded conditions UNKNOWN |
| decided conclusions vs court (judge: Claude 5.5 Haiku, 49 issues) | MATCH 49%, MATCH or PARTIAL **92%**, MISMATCH 8% |

## What this says

1. **Rules are competitive with the team's numbers** (F1 0.59 vs 0.25, outcome-in-substance 82%
   vs 76%), with different judges, so treat comparisons as indicative.
2. **Rules do not beat the nearest precedent on outcome** (82% vs 85%), the same as leave-one-out.
   Their value is compression (~1,551 checkable rules for 16,955 issues) and explicit reasoning, not accuracy.
3. **Shared legal conditions predict the kind of outcome, not who wins.** Contrast patterns that
   separate outcome types are mostly genuine deciding conditions (82%), but no pattern separates
   favourable from unfavourable rulings for the party raising the issue.
4. **Executable reasoning is precise when it commits but rarely commits.** When a rule fires, the
   conclusion agrees with the court 92% of the time (49% fully); but 59% of rule conditions cannot
   be decided from the extracted material facts, so 74% of issues stay conditional. The bottleneck is
   the facts available to ground the conditions (the judgment text, not the IRAC summary), and rule
   conditions that are more specific than the facts recorded.

## Files

- `exp2/`: rules.jsonl (1,551 rules), val_summary.json, val_results.csv, test_summary.json, test_pairs.csv, split/merge logs, conflict summary
- `exp3/`: outcome_labels.jsonl, contrast_k200_llm_summary.json, rule_review_k200_kmeans.(md|jsonl), reasoning.md, reasoning_score.json, reasoning_scored.json
- logs: pipeline_2773105.log, exp3_2773105.log

## Follow-up (Dec 1, judge: Claude 5.5 Haiku, no new grounding calls)

Why does executable reasoning commit on only 24.5% of issues?

| variant | decided | agrees with court (match / match or partial) |
|---|---|---|
| open world (UNKNOWN stays unknown) — as run on Sol | 24.5% | 49% / 92% |
| closed world (UNKNOWN treated as FALSE, like an unproven fact) | 29.0% | 53% / 91% |
| negation as failure: top rule does not fire ⇒ predict the opposite of its conclusion (142 issues) | — | 40% not comparable (retrieved rule is about another question); of the rest 16% match, 31% match or partial, **69% the court reached the rule's conclusion anyway** |

Reading: when a rule "does not fire" because its conditions are not in the facts, the court
usually *did* reach the rule's conclusion, i.e. the conditions were true in the case but are
missing from the extracted material facts. The executable logic is not the weak point;
**fact extraction is** (plus retrieval for ~40% of issues). Grounding conditions on the
judgment text, or extracting facts per rule condition, is the next lever — not more
permissive reasoning. Scripts: `exp3_contrast/closed_world.py`, `exp3_contrast/negation_as_failure.py`.

## Baselines for the Exp 3 research question: issue-level RAG and Graph-RAG (Dec 1)

Same 200 held-out train_val issues as the executable IRAC run. Generator and judge: Claude
5.5 Haiku for both baselines (the executable system grounded conditions with gpt-oss-120b; its
conclusions were judged by Haiku). Every system gets the same neutral legal question (the top
retrieved rule's question) plus the issue's material facts; none sees the held-out principle or
conclusion. (A first run that showed the predictor the train `legal_issue` text, which is
phrased as the court's holding, scored RAG 81% full match: leakage. Kept as
`exp3/graph_rag_*_LEAKY_issue_text.json`, not reported.)

- **issue-level RAG**: 5 nearest train_fit precedents (issue, principle, conclusion)
- **Graph-RAG** (local search): 3 nearest precedents as seeds, one-hop expansion on the 0.90
  train_fit similarity graph (≤ 10 precedents by similarity) + the matching generalised rule as
  community summary

| | coverage | full match | match or partial |
|---|---|---|---|
| issue-level RAG (all 200) | 100% | 51.5% | 86.5% |
| Graph-RAG (all 200) | 100% | 53.0% | 87.5% |
| executable IRAC | 24.5% | — | — |
| *on the 49 issues where executable IRAC decides:* | | | |
| executable IRAC | | 49% | **92%** |
| issue-level RAG | | **71%** | 94% |
| Graph-RAG | | 65% | 90% |

Reading:
1. Graph-RAG ≈ issue-level RAG (+1.5 pts full match overall; within noise at n=200).
2. Where executable IRAC commits, it gets the direction right as often as RAG (92% vs 94%
   match-or-partial) but matches the exact outcome less often (49% vs 71%): its conclusion is
   the generalised rule's outcome, coarser than a conclusion written for the specific issue.
3. RAG answers every issue; executable IRAC answers a quarter. Its advantages are an explicit,
   checkable trace, counterfactuals and named unresolved questions — not accuracy or coverage.
   Closing the coverage gap depends on fact extraction (see the follow-up above).

Script: `exp3_contrast/graph_rag_eval.py`; rows: `exp3/graph_rag_rows.json`; summary: `exp3/graph_rag_score.json`.

## Grounding conditions on the judgment text (Dec 1)

Judgment PDFs fetched from the public Drive folder (`exp3_contrast/fetch_judgments.py`; 168
judgments for these issues, 0 failures). Same 200 issues and the same retrieved rules as the Sol
run; only the evidence used to ground each rule condition changes. Grounding + judging: Claude 5.5 Haiku.

| evidence | unknown conditions | issues decided | full match | match or partial | correct-direction answers (of 200) |
|---|---|---|---|---|---|
| IRAC material facts only | 63% | 21.5% | 47% | 91% | 39 |
| + opening of the judgment (header, history, facts, arguments; first 30%, ≤ 12k chars) | 44% | **39.0%** | 44% | 87% | **68** |
| + 6 most relevant passages of the whole judgment (BM25; includes the court's findings — upper bound) | 39% | 44.0% | 49% | 88% | 77 |

Reading: the opening of the judgment, which a new case would also offer, nearly doubles how often
the executable reasoning commits (21.5% → 39%) at almost the same accuracy (91% → 87% right
direction). Most of the gain from the full judgment (upper bound 44%) is already in the opening.
The remaining gap to RAG's 100% coverage is retrieval (~40% of issues get a rule on a different
question) and conditions no text speaks to. Script: `exp3_contrast/reground.py`;
results: `exp3/reground_score.json` (and `reground_score_pilot10.json`).
