THREE-PROMPT IRAC BOOLEAN PATTERN WORKFLOW - VERSION 1.1

1. Prompt 1: discover source-mapped recurring IRAC groups and English logical slots.
2. Prompt 2: use handcrafted few-shot examples to lift those groups into typed
   Boolean specifications; preserve correlated routes and unknown states.
3. Prompt 3: induce a shared executable matcher library, check it, then minimize
   clause count and fully counted body size under fixed semantic constraints.

These are post-clustering experiment prompts. They do not replace the existing
two extraction prompts or modify the pinned legal kit. Prompt 3 matches IRAC
patterns; a pattern match is not automatically a legal finding or Court order.

DEFAULT OPTIMIZATION
Faithful coverage, zero unsupported matches and preserved source constraints
are required. Then minimize lexicographically: clauses, total body literals,
longest body. Count every new helper/guard/adapter. These measures can trade off;
do not call a greedy or LLM-generated solution a proven global minimum.

EXAMPLES
handcrafted_few_shots.pl and check_few_shots.py exercise independent OR slots,
correlated complete routes, correct Case/IRAC/person/property bindings and
explicit negatives. They are a hypothetical record-matching grammar, not law.
Run:
  python check_few_shots.py
  python check_few_shots.py --swipl <path-to-swipl>
The checker tests 81 simple and 729 correlated three-valued assignments, plus
explicit negative/unknown behavior; the Prolog example checks nine membership
pairs. It does not induce or optimize rules on real IRAC records.

SOURCE BASIS
Adapted to legal IRAC records from the staged theme extraction and symbolic
pattern lifting described in Figures 3-4 of Beyond_the_Black_Box.pdf supplied
by the user. No paper text or real-case outcome is an instruction or automatic
legal authority. Existing IRAC source/admission/scope checks remain necessary.

VERSION 1.1 EXTENSION
Prompt 1 classifies evidence versus imported assessments and specifies separate
targets. Prompt 2 separates Boolean matching from authorized argument support.
Prompt 3 retains MATCH_ONLY and adds MATCH_AND_ARGUMENT_SUPPORT, with narrowly
scoped sufficiency and explicit imported assessments. Fictional decision outputs
require an explicit teaching decision policy. No actual Court order is inferred.
The Yusuf worked example is synthetic; no new real-case results are claimed.

COORDINATED FACT/RULE SCHEMA
Prompt 1 retains schema-independent semantic proposition records. Prompt 2
proposes typed Boolean atoms and registry deltas. Prompt 3 first resolves/pins
the candidate predicate schema and rule plan, then instantiates case facts and
compiles shared clauses against that same registry. Validation precedes
minimization. For large corpora the fact pass can be batched separately against
the frozen schema without adding a fourth core workflow prompt.
Joint_Output_Contract_Example.json is an empty example response shape, not a
validated JSON Schema or a successful execution report.
