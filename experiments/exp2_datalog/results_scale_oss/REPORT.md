# Scaled run: 17 communities on gpt-oss-120b (Sol job 4689305)

Communities 31–47 (all mid-size communities, 15–40 issues; 365 records, 17 independent rule sets).
Model: gpt-oss-120b via vLLM for extraction **and** judging (the ASU budget was exhausted until Jan 1).
The pilot communities (31, 35, 39, 43, 44) are included for a direct model comparison.

## What had to be fixed first (Sol job 4668896 → 4689305)
- gpt-oss wrote bare case numbers (`103100`) instead of record IDs (`103100::issue_2`) in Prompt 1.
  `resolve_p1` maps them back (quote decides when a case has several records). Unicode hyphens and
  `...`-stitched quotes are normalised (each piece must still be verbatim).
  Prompt 1 gate: 10 → **51 of 80** families; quote verification 24% → **93%**; communities with rules 5 → **17**.
- Negatives step crashed on communities without rules (fixed).
- Certification crashed on one pattern whose second route was dropped at compile time (arity mismatch);
  the certifier now compares against the compiled routes and records `routes_dropped_at_compile`.
  Re-run locally on the Sol output: **48 / 48 patterns certified optimal**, 1 route dropped.

## Results (train records, induced + near-domain negatives)

| library | view | coverage | member recall | precision vs members | rules / clauses / literals |
|---|---|---|---|---|---|
| certified | REALISTIC | 6.6% | 6.6% | 80.0% | 21 / 24 / 84 |
| certified | FULL_RECORD | 15.3% | 12.9% | 62.9% | 31 / 42 / 153 |
| **induced** | REALISTIC | **21.9%** | 25.5% | **92.8%** | 50 / 64 / 131 |
| induced | FULL_RECORD | 37.3% | 34.1% | 65.2% | 56 / 70 / 144 |

Leave-one-case-out (induced + negatives): precision 70.1%, recall 22.5%.
Every community has at least one induced rule except 44 (realistic view); see `SCALE_REPORT.md` for the per-community table.

## Sonnet (pilot) vs gpt-oss on the same 5 communities, induced realistic coverage (rules)

| community | Sonnet | gpt-oss |
|---|---|---|
| 31 | 11% (2) | 19% (4) |
| 35 | 74% (3) | 35% (4) |
| 39 | 57% (5) | 19% (2) |
| 43 | 71% (4) | 18% (1) |
| 44 | 81% (2) | 0% (0) |

Sonnet is clearly stronger at Prompts 1–2 (fewer, more reusable patterns). gpt-oss extracts a similar
number of facts per record (2.0 vs 1.8), but its patterns use a much larger registry (239 vs 69 predicates),
so facts rarely line up with rule conditions: 96% of rule-condition checks come back UNKNOWN.

## Held-out (98 val issues from 80 cases, routed at 0.90)
The gpt-oss judge is generous: it marks 66 of 98 val issues as following a pattern (Gemini marked 18 of 32
on the pilot), and on train its precision against Prompt-1 membership is 64% (Gemini 85%).
With that caveat: induced rules + guarded targeted pass reach **64% precision / 22% recall**; plain realistic
facts match very little on val (3–9 matches).

## Next
1. When the ASU budget resets (Jan 1): re-judge val with Gemini from the cached outputs (cheap), and run
   Prompts 1–2 with Sonnet on the 12 new communities (the pilot shows Sonnet's patterns transfer far better).
2. Registry consolidation for gpt-oss runs: merge near-duplicate predicates across communities before Pass B
   (the synonym step merged only 10 of 239).
