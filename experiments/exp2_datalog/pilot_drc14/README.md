# Pilot: Delhi Rent Control Act 1958, Section 14

The GoPX guide's staged pipeline (vocabulary, rules, execution) on one Act and one section.

| Step | File | LLM |
|---|---|---|
| Case bundle (guide p.5) | `build_bundle.py` -> `bundle/` | no |
| Stage 1: canonical predicate dictionary (p.6) | `pilot.py stage1`, `prompts/stage1_vocabulary.txt` | yes |
| Stage 2: rules from training judgments (p.7) | `pilot.py stage2`, `prompts/stage2_rules.txt` | yes |
| Stage 3: execute, trace, score (p.8-10) | `pilot.py run`, `engine.py` | no |
| Engine self-test on the guide's p.8 example | `demo_test.py` | no |

**Bundle.** 103 training IRACs (91 judgments) whose statute mapping cites s.14 or a sub-part; the
section's 24 clauses ((1) with grounds (a)-(l), and (2)-(11)) from the team's law text. Split by
dispute, 70/20/10, seed 14: train 72 IRACs (16 with a ground decision), val 22 (4), test 9 (2), test
sealed. Phrases: 347 material facts (prediction view) and 723 sentences of the legal principle
(added only in the reconstruction view).

**Outcome labels** (`labels_assistant.csv`): 22 IRACs decide whether a ground under s.14(1) was made
out: 16 `ground_established`, 6 `ground_not_established`. They were read from the conclusions by the
assistant; **lawyer review pending**. The other 81 s.14 IRACs decide other questions (leave to defend,
striking out the defence, s.14A-14D procedures, constitutional validity...) and are
`no_ground_decision`: the rules should abstain on them, so an answer there counts as a false positive.

**Program form.** Stage 2 returns rules as JSON (head `decision(IRAC, clause, outcome)`, body literals
`p(args..., status)` with status established / rejected / unresolved / alleged / recorded). `engine.py`
checks them (declared predicates, arity, allowed outputs, safe negation), executes them with a proof
per conclusion, cross-checks in SWI-Prolog, and writes Soufflé source (`rules.dl`).

**Metrics** (guide p.10), per split: phrase coverage, decision coverage, overall accuracy, answered
accuracy, contradictions, trace validity, with false positives, false negatives and abstentions listed.
A correct answer needs the right outcome and the right s.14(1) clause.

**Not built yet:** the repair prompt and the one-pair-at-a-time merge loop (p.9), and the final test
run (`--final`, once, after everything is frozen).

## Running

```
python build_bundle.py                 # needs ../data_law (python ../law_library.py build)
python demo_test.py                    # engine self-test
python pilot.py stage1                 # LLM: GEN_MODEL / LLM_API_BASE as in embedding_comparison/llm.py
python pilot.py stage2
python pilot.py run                    # writes runs/prediction/REPORT.md
python pilot.py stage1 --view reconstruction   # the same with the court's principle visible
```
