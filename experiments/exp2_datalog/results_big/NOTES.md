# Big communities, batches A and B (gpt-oss-120b on Sol)

Jobs 4748788 (A: communities 0-4, 1,365 issues) and 4749090 (B: communities 5-13, 1,349 issues).
Both ran with the embedding split (B was submitted before the Louvain option existed). Full run
outputs stay on Sol (`exp2_datalog/out_big_a`, `out_big_b`); this folder keeps the summaries.

| | A (0-4) | B (5-13) | mid-size 31-47 (job 4698925) |
|---|---|---|---|
| Prompt-1 families / passed gate / compiled | 310 / 169 / 163 | 279 / 182 / 167 | |
| induced+neg, realistic: coverage | 30.5% | 39.2% | 24.7% |
| induced+neg, realistic: precision vs members | 43.2% | 40.8% | 85.4% |
| same, counting only matches in the family's own chunk | 72% | 66% | (no chunks) |
| rules in the minimal library | 130 | 148 | 51 |
| held-out val, induced + guarded targeted: precision / recall | 52.8% / 8.0% | 58.8% / 10.0% | 56.7% / 21.0% |

**Precision vs members understates big communities.** Prompt 1 labels members only inside the
chunk it saw. 33% (A) and 38% (B) of all induced matches are to issues in other chunks, which
could never have been labelled members. Counting only same-chunk matches gives 72% / 66%. The blind
held-out judge (same model) gives the same precision as for the mid-size communities. What drops
is recall (8-10% vs 21%), and the library is large (26-30 rules per community vs the 5-10 target).

**No family was merged across chunks** in either batch (`families N -> N after merge`). The old
rule (card TF-IDF >= 0.55) was set on fake-model text; real gpt-oss cards for the same test score
0.22-0.43, and cards for the same test with the opposite outcome score just as high. On 60
hand-labelled cross-chunk pairs (33 same test, 27 not), card TF-IDF >= 0.22 AND member-centroid
cosine >= 0.95, with complete linkage, merges 14 pairs on the A/B chunk answers, all 14 the same
test (589 -> 575 families). chunking.py uses this rule from batch C on. Merging is a small lever:
duplicates across chunks are only ~2-5% of families.

## Yes/no conditions instead of predicates with arguments (`yesno_match.py`)

Same runs, same extracted facts, no LLM calls. "yes/no" drops every argument, so a condition holds
for an IRAC if any TRUE fact for it exists (the team's Boolean fact patterns work this way).
Induced+negatives library; matches counted inside the rule's own community; judge = the runs' blind
gpt-oss judge (heldout/judge).

| batch | split / view | coverage args -> yes/no | judge precision | judge recall |
|---|---|---|---|---|
| A | train, realistic | 28.6% -> 34.4% | 75% -> 74% | 10% -> 12% |
| A | train, full record | 43.7% -> 52.7% | 65% -> 64% | 14% -> 19% |
| A | val, targeted + guard | 19.8% -> 24.2% | 63% -> 61% | 7% -> 9% |
| B | train, realistic | 39.2% -> 41.1% | 66% -> 66% | 18% -> 19% |
| B | train, full record | 53.7% -> 56.1% | 58% -> 59% | 25% -> 27% |
| B | val, targeted + guard | 20.1% -> 21.1% | 60% -> 61% | 9% -> 10% |

Dropping arguments is a free, small gain (+1 to +9 points coverage, precision unchanged, no
contradicting facts). It is not the main reason recall is low: on held-out issues the realistic
view covers only 6-10% with or without arguments, because the conditions are never extracted as
TRUE or FALSE at all. Asking for the near-miss conditions directly (the targeted pass) is what
lifts val coverage to ~20%. The team's matcher asks every condition of every pattern directly
for every IRAC; that is the bigger lever, and it needs LLM calls.
