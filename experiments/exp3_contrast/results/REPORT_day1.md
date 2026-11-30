# Experiment 3 — day 1 (no chat-LLM calls; ASU budget exhausted until Dec 1)

Data: 6,668 train cases / 18,968 issues with gold IRAC rules (if/then over named
predicates). train_fit = 5,967 cases, train_val = 700 held-out cases (placeholder split).

## 1. Executable rules (`rule_engine.py`)

Safe parser (Python `ast` whitelist, no `eval`) for `and / or / not / ()` rules, plus
evaluation with unknown facts, a human-readable trace, polarity of each condition,
and **counterfactuals** (smallest sets of condition flips that change the outcome).

| | |
|---|---|
| gold rules parsed | 18,960 / 18,968 (99.96%, after repairing missing operators) |
| conditions per rule | mean 3.6, median 3, max 12 |
| negated conditions | 2.6% of 67,820 — gold rules are mostly plain conjunctions |

## 2. Shared vocabulary of legal conditions (`canonicalize.py`)

64,056 distinct predicate texts (name + definition) embedded with gemini-embedding-001
and merged into near-cliques (Leiden CPM, cosine ≥ 0.88). Modularity-based merging was
rejected: it chained whole topics into 1,000–3,000-member "conditions".

| | |
|---|---|
| canonical conditions | 27,883 (largest 17 variants; 12,169 singletons) |
| used by ≥ 3 issues | 7,949, covering 58% of all condition literals |
| quality | samples in `canon_samples.md`: mostly true paraphrases (9 phrasings of "party died while suit pending"); some loose merges (plaintiff vs defendant died) |

## 3. Spectral co-clustering (`cocluster.py`, fit on train_fit only)

Issue × legal-condition matrix (canonical conditions with sign + cited statutes,
soft links to the 5 nearest shared conditions, TF-IDF weighted): 16,953 issues × 7,271
features. Held-out issues are assigned afterwards by feature overlap.

| | k=200 | k=500 | Exp 2 subcommunities (reference) |
|---|---|---|---|
| co-cluster size (median / max) | 80 / 177 | 32 / 102 | 3 / 159 |
| semantic coherence (mean issue-embedding cosine) | 0.797 | 0.802 | 0.889 |
| random groups of same size | 0.754 | 0.754 | – |
| ARI vs Exp 2 subcommunities | 0.09 | 0.09 | – |
| train_val issues assigned | 88% | 88% | – |

Co-clusters are coherent beyond chance but looser than the embedding-based Exp 2
clusters (expected: Exp 2 clusters on the embeddings themselves). With hard features
only (≈2.7 shared conditions per issue) coherence was barely above random (0.78 vs 0.755).

## 4. Contrast pattern mining (`contrast.py`)

Within each co-cluster: itemsets of 1–2 conditions, Fisher exact test against the
outcome direction, Benjamini–Hochberg FDR 0.10, confidence ≥ 0.75; rules are checked on
held-out train_val issues.

**Outcome direction matters.**
- *Negation-lexicon label* (outcome name contains not/denied/barred/…): **0 rules** survive;
  tests at p<0.01 are at chance level. The label does not track the legal question.
- *Data-driven label* (2-means on the gold outcome-predicate embeddings inside each
  co-cluster, fitted on train_fit):

| | k=200 | k=500 |
|---|---|---|
| candidate rules (FDR 0.10) | **175** in 48 co-clusters (57 two-condition) | 55 in 17 |
| median confidence / lift | 0.93 / 2.1 | 1.00 / 2.4 |
| **held-out accuracy** (train_val issues matching a rule) | **74.7%** (n=297) | 73.8% (n=126) |
| baseline: cluster's majority outcome on the same issues | 35.0% | 50.8% |

What the outcome groups mean (examples): co-cluster 159 splits *appeal proceeds* vs
*appeal abates*; co-cluster 70 splits *culpable homicide / not murder* vs *murder upheld*.

Examples of mined rules (k=200):
- IF appellant dies during appeal AND substitution not timely → appeal abates (conf 0.81, n=21)
- IF sudden unpremeditated fight → not murder (conf 1.00, n=16)  — the sudden-fight exception
- IF arbitration clause covers dispute → dispute referable to arbitration (conf 0.79, n=29)
- IF notice-validity ground not raised below → challenge fails (k=500, conf 1.00, n=16)

Some patterns are topical rather than deciding (e.g. "appeal against death sentence" →
sentence-outcome group): they describe the sub-question, not the fact that decides it.
These need the expert / LLM review step.

## 5. Issue-level IRAC reasoning (`reason.py`)

Per issue: retrieve top-3 rules → LLM grounds each condition on the facts
(TRUE/FALSE/UNKNOWN + evidence) → **code** evaluates the rule → conclusion with trace,
unresolved questions (UNKNOWN conditions that decide it), counterfactual flips, and
arguments for each side. Tested end to end with a mock LLM; real runs need Sol or the API.
First observation: retrieval is the weak link (a marriage-dissolution issue retrieved
Article 136 / second-appeal rules), which the precedent-retrieval metric should measure.

## Next (needs LLM calls: Sol gpt-oss or ASU after Dec 1)

1. Proper outcome labels: favourable / unfavourable to the party raising each issue.
2. LLM review of the 175 contrast rules: deciding condition vs topical; merge duplicates.
3. Run `reason.py` on train_val and compare against the court's conclusion; baselines:
   issue-level RAG (nearest precedent, 84% outcome accuracy in Exp 2) and Graph-RAG.
4. Full re-extraction (party arguments, precedents, reasoning) needs the judgment PDFs.

## 6. Issue-specific precedent retrieval on held-out issues (`retrieval_eval.py`, no LLM)

1,989 train_val issues with ≥1 specific gold condition; candidates from train_fit only.
Relevance = shares a specific canonical condition (used by 2–50 issues) / cites the same statute.

| method | cond hit@1 | cond hit@3 | cond hit@5 | statute hit@1 | statute hit@5 |
|---|---|---|---|---|---|
| issue-level RAG (nearest precedents) | 28.1% | 42.9% | 49.8% | 38.0% | 61.2% |
| Exp 2 generalised rules (1 rule = its member precedents) | 44.2% | 56.6% | 60.6% | 54.8% | 70.4% |
| Exp 3 co-cluster, then nearest | 17.6% | 28.2% | 34.2% | 32.2% | 51.7% |

Size-matched check: a top-1 rule holds 19 precedents on average (median 15). Giving RAG
the same number of precedents, RAG finds a shared specific condition 61.9% of the time vs
44.2% for the rule. So rules **compress** ~15 precedents into one checkable statement at
a cost in recall; they do not retrieve better per precedent. Co-cluster restriction hurts
retrieval (noisy assignment by condition overlap): co-clusters are useful for contrast
mining, not as a retrieval filter.

## 7. Ready to run once an LLM is available

- `label_outcomes.py`: favourable / unfavourable to the party raising each issue (≈19k short calls), then `contrast.py <k> --llm`.
- `review_rules.py`: DECIDING / TOPICAL / WRONG for each mined rule, rewriting deciding ones as executable rules (≈175 calls).
- `reason.py <graph_dir> --val N`: full issue-level IRAC on held-out issues vs the court's conclusion.
