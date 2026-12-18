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

## Fixing the failures (`fix_failures.py`, `induce.py`)

**1. Prompt 2 specs with no AST (5 residual families).** Sonnet's output was cut off after the atoms.
Re-asking with a 16k budget (or asking only for the AST over the atoms already given) repaired all 5.
All 5 are certified OPTIMAL. New predicates got realistic Pass B facts (IRAC + judgment opening).

**2. Explicit match views (kit: FULL_RECORD_RECOGNITION must be declared).**
REALISTIC = IRAC record + judgment opening. FULL_RECORD adds a targeted whole-judgment pass for every
near-miss condition (1–2 missing), run the same way for members and non-members.
It covered 81 records, added 51 verified facts, and had 0 value conflicts.

**3. Community 31 stuck at 2.8%.** There were two causes:
- *Split predicates:* one finding had two names (`court_found_intention_to_inflict_injury` vs
  `court_inferred_intention…`, `court_found_injury_sufficient…` vs `injury_sufficient…_per_medical_evidence`).
  An LLM merges only same-condition synonyms, and a merge is allowed only when the canonical predicate's
  roles are a subset of the other's (args are projected). That gave 2 merges. On their own they do not move coverage.
- *Over-long conjunctions:* clauses needed 6 co-stated conditions, and some (`no_statutory_exception_found`,
  `no_intervening_negligent_treatment_found`) are almost never written in a record, so they stay UNKNOWN.
  **Prompt 3 minimal rule induction:** each clause keeps the smallest literal subset (≥2 literals) that
  adds **no new matches outside the pattern's members** over all 113 pilot records, maximising member matches.
  Dropped literals are listed in `rules_induced.pl` as *unstated conditions*. These rules **recognise** the
  pattern (MATCH_ONLY); they are not a full statement of the legal test.

| library | view | record coverage | member recall | precision vs members | unexpected | rules / clauses / literals |
|---|---|---|---|---|---|---|
| certified (before) | REALISTIC | 36.3% | 34.4% | 64.6% | 17 | 11 / 21 / 75 |
| certified (before) | FULL_RECORD | 42.5% | 41.1% | 64.9% | 20 | 13 / 25 / 93 |
| **induced** | REALISTIC | **53.1%** | **60.0%** | **73.0%** | 20 | 17 / 29 / **57** |
| **induced** | FULL_RECORD | **61.1%** | **67.8%** | 70.1% | 26 | 18 / 30 / 59 |

Per community (REALISTIC → induced): 31 2.8→13.9%, 35 56.5→73.9%, 39 28.6→66.7%, 43 47.1→64.7%, 44 81.2→81.2%.
The full library shrank from 243 to 67 literals across 21 patterns, all prime and essential.

**Overfitting check (leave-one-case-out):** induce without a case's records, then test on that case.
This gives precision 60.5% and recall 57.8%, against 73.0%/60.0% in-sample.
So recall holds up, while about 12 points of precision come from fitting the pilot records.
Membership labels are Prompt 1's own family assignments, not expert labels.

Example (community 31):
```prolog
% unstated (not required): heat_of_passion_found, no_cruel_or_unusual_conduct_found, no_premeditation_found, no_undue_advantage_found
matches_irac(Case, IRAC, p31_exception4_sudden_fight_applied) :-
    death_caused_in_fight_with_deceased_found(Case, IRAC, Accused, Deceased, Incident),
    sudden_fight_upon_sudden_quarrel_found(Case, IRAC, Incident).
```
Community 31 remains the weakest because many of its 36 records argue *against* Exception 4 or turn on
clause-3 intention. Next steps: a third residual round for 31 and a held-out validation on train_val records.

## Held-out validation on train_val (`heldout.py`, `negatives.py`)

**Setup.** train_val (Edward's split: 1,333 cases) was never used for the graph, families, facts or rules.
- **Routing:** a val issue joins a pilot community if its highest gemini-001 cosine similarity to that
  community's fit issues is ≥ 0.90 (the graph's edge threshold). That gives 32 issues from 27 cases.
  A looser 0.85 sensitivity run gives 509 issues from 373 cases. No val case overlaps a pilot case (asserted).
- **Facts:** realistic Pass B (IRAC + judgment opening, conclusion excluded). The extractor sees predicate
  definitions only, never rules or pattern labels.
- **Labels:** a blind judge from another model family (Gemini 3.1 Pro) reads each full record and the community's
  pattern cards, and lists the patterns the record actually follows.
  **Judge check on the 113 pilot records:** 95.2% pair agreement with Prompt 1 membership
  (judge recall of members 93.3%, precision 84.8%).

**Induction negatives.** The first held-out run showed induced rules over-generalising: in community 44, a rule
dropped its scope conditions ("second appeal", "rent eviction proceeding"). Inside the pilot those never separated
anything. So induction now also forbids new matches on **400 near-domain fit negatives**
(issues from other communities with similarity ≥ 0.85 to a pilot community, 647 facts). Val stays untouched.

| library | train vs judge P / R | **val @0.90** P / R / F1 (32 issues) | val @0.85 P / R / F1 (509 issues) | literals |
|---|---|---|---|---|
| certified | 79.2 / 38.4 | 83.3 / 22.7 / 0.36 | 54.5 / 16.7 / 0.26 | 243 |
| induced | 79.7 / 59.6 | 75.0 / **40.9** / **0.53** | 36.1 / 36.1 / 0.36 | 67 |
| induced + negatives | 79.2 / 57.6 | **80.0** / 36.4 / 0.50 | **56.2** / 25.0 / 0.35 | 74 |

**Reading.**
- On truly held-out issues routed the way the graph routes, the rules keep their precision
  (80% for induced + negatives vs 79% in-sample). Recall drops from about 58% to about 36%.
- The recall gap is mostly missing facts. Val facts come only from the IRAC record + judgment opening; train
  records also had the targeted and judgment passes.
- At looser routing (0.85), only 30 of 509 val issues follow any pilot pattern (judge). Plain induction then
  loses precision (36%), mostly from community 44's broad rule. Negatives restore it to 56%, matching the certified library.
- **Recommended library: induced + negatives.** It has about 1/3 the literals of the certified library, 1.6× its val
  recall at 0.90, and the same precision.
- **Caveats:** the val set at 0.90 is small (22 judged pattern-pairs), so the intervals are wide. Labels come from an LLM
  judge, not experts. Communities 43 and 44 get no val matches at 0.85: their val neighbours use different
  predicates (no shared facts), which points to the next step, running the targeted fact pass on val near-misses.

## Targeted fact pass on held-out val (`val_targeted.py`)

**What it does.** For every routed val issue, label-blind: each clause of the three libraries that the issue misses
by 1–2 conditions triggers a lookup of those conditions in the issue's **whole judgment** (BM25 passages per
predicate, verbatim quotes, existing values never overwritten). This is the FULL_RECORD view.

**First run: problem found.** The new false positives (mostly community 39) came from passages about **cited
precedents and general statements of law**. A judgment that quotes another case's facts looked like evidence for
this case. **Fix: a case-specific guard** in the targeted prompt. A fact must concern this record's own parties,
proceedings and issue. Cited cases, counsel's arguments, hypotheticals and general propositions are excluded.

Val @0.90 routing (32 issues, 22 judged pattern-pairs), P / R / F1:

| library | realistic | targeted (unguarded) | **targeted + guard** |
|---|---|---|---|
| certified | 83.3 / 22.7 / 0.36 | 66.7 / 27.3 / 0.39 | 63.6 / 31.8 / 0.42 |
| induced | 75.0 / 40.9 / 0.53 | 62.5 / 68.2 / 0.65 | 65.0 / 59.1 / 0.62 |
| **induced + negatives** | 80.0 / 36.4 / 0.50 | 56.0 / 63.6 / 0.60 | **63.6 / 63.6 / 0.64** |

Val @0.85 routing (509 issues, only 36 judged pairs): the targeted pass **hurts**. Induced + negatives goes from
56.2/25.0 realistic to 23.4/50.0 even with the guard, and certified falls to 17.9/19.4. Most of these issues follow
no pilot pattern. When conditions are searched for across a whole judgment, some get found, and the rule fires.

**Operating points (induced + negatives):**
- *High precision:* route at ≥ 0.90, realistic facts → **80% precision, 36% recall**.
- *Balanced:* route at ≥ 0.90, plus the guarded targeted pass → **64% / 64% (F1 0.64)**. On train the same library
  reaches 79/58 vs the judge, so the val gap is now mainly in precision, not recall.
- *Do not* run the targeted pass on loosely routed issues: rule-aware fact search needs confident routing first.

Caveat as before: the 0.90 val set is small (22 pairs), and labels come from an LLM judge.
