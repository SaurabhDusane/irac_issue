# Boolean fact patterns for Experiment 2 (method of "Beyond the Black Box", Trivedi et al. 2026)

Rules: the 1,397 Exp 2 rules (team split; Sol run 2973909). Lifting / refinement: Claude 5.5 Haiku.
Matching: deterministic (lower-cased, light suffix stemming; a pattern matches when every phrase
group has a phrase in the case's issue + material facts). Judge for held-out checks: Claude 5.5 Haiku.

## Lifting, exception handling, coverage

1,375 patterns (22 rules had no usable output); avg 3.5 groups, 16 phrases per pattern; 688 refined.

| | member recall | precision vs members | coverage train_fit | coverage held-out validation |
|---|---|---|---|---|
| iteration 1 (lifting) | 99.2% | 51.2% | **84.7%** | **80.1%** |
| final (after exception handling) | 89.8% | 64.1% | 72.3% | 64.0% |

Precision vs members is a lower bound: a pattern also matches cases that share the legal point but
sit in a neighbouring cluster.

## Held-out: does the selected rule test the case's own legal point? (300 matched validation cases)

| rule selection | same legal point | same or related |
|---|---|---|
| fact pattern (most precise matching pattern) | 6.7% | 58.7% |
| fact pattern filter + embedding rank | 9.0% | 63.3% |
| embedding retrieval (Exp 2 top-1) | **13.0%** | **78.3%** |

Phrase patterns give broad, fully checkable coverage, but one phrase pattern per sub-cluster is too
lexical: the right rule's pattern often does not match the new case's wording. This supports the
next step: a few general rules per community over typed fact predicates (Datalog), selected for
coverage and accuracy (three-prompt workflow), rather than one phrase pattern per sub-cluster.
