# Prompt 1 as I run it (three-prompt IRAC kit v1.1)

**System prompt:** the kit's `Prompt_1_Discover_Patterned_IRAC_Groups.txt`, **unchanged** (attached).
**User message:** built per community/subcommunity (15-40 records per call) from the template below.
**Accounting is done in Python** (`prompt1_gate.py`), not by the model: the output format asks only for
the top families with member IDs and verbatim quotes, and the code verifies quotes, applies the gate and
computes the residual. (Rule 8 of the kit prompt, "account for every input record", is still in the system
prompt, but nothing downstream relies on the model doing it.)

## User message template

```
CLUSTER <community_id> (development partition). Frozen registry: none yet. No prior families.
Independent matter groups: one per case (the number before '::'); different cases are
independent matters unless the records themselves say they are related appeals.
Every record_id you write must be the FULL record ID as printed after RECORD (e.g. 103100::issue_2),
never the bare case number.

<record block 1>

<record block 2>
...

<OUTPUT FORMAT below>
```

Each record block (capped at 1,800 characters; IDs are `<case_id>::issue_<k>`, k zero-based):

```
RECORD 1173740::issue_3  (case / independent matter group: 1173740)
  [ISSUE] <legal_issue>
  [F1] <material_facts[0]>
  [F2] <material_facts[1]>
  ...
  [PRINCIPLE] <legal_principle>
  [CONCLUSION] <conclusion>
```

## Output format (appended to the user message)

```
MACHINE OUTPUT FORMAT (required; return ONLY this JSON)
Return at most 10 families, ranked by independent support. Source span IDs are the bracketed
labels in each record ([ISSUE], [F1].., [PRINCIPLE], [CONCLUSION]); every quote must be copied
verbatim (a contiguous substring) from that span.
{"families": [{
  "family_id": "short_snake_id", "precise_label": "...", "abstract_issue": "...",
  "governing_rule_or_test": "...", "task_kind": "MATCH_ONLY", "legal_scope": "...",
  "mandatory_slots": [{"slot_id": "S1", "english": "..."}],
  "independent_alternative_slots": [{"slot_id": "A1", "alternatives": ["...", "..."]}],
  "complete_correlated_routes": [{"route_id": "R1", "slot_ids": ["..."]}],
  "explicit_negative_conditions": [{"slot_id": "N1", "english": "..."}],
  "exceptions": ["..."], "factor_combination_policy": "...",
  "typed_role_map": {"Role": "type"},
  "member_record_ids": ["..."], "nonmember_record_ids": ["..."],
  "per_member_slot_bindings": [{"record_id": "...", "slot_id": "...", "span_id": "F2",
      "quote": "verbatim text", "kind": "allegation|document_content|document_authentication|admitted_fact|legal_qualification|intermediate_assessment"}],
  "assessment_distribution": "...", "unresolved_requirements": ["..."],
  "readiness": "READY_FOR_BOOLEAN_LIFT|NEEDS_SOURCE_REVIEW|NEEDS_RICHER_REPRESENTATION"}]}
```

## Gate (in `prompt1_gate.py`)
A family goes on to Prompt 2 only if:
- it has members from **>= 2 different cases** (independent matters),
- **>= 80 %** of its `per_member_slot_bindings` quotes are verbatim in the cited span
  (whitespace, quote marks and unicode hyphens normalised; a quote stitched with `...` passes only if every piece is verbatim),
- `readiness` is not `NEEDS_RICHER_REPRESENTATION`, and it has >= 2 member records.

Record IDs are resolved first (some models write the bare case number). The **residual** = records in no passing
family; I run a second Prompt 1 round on the residual only, telling the model the existing families and covered IDs.

## Settings that worked
- 15-40 records per call; max 10 families; max_tokens 16,000 for Prompt 1.
- Claude Sonnet: 11 of 15 families passed the gate on 5 communities. gpt-oss-120b: 51 of 80 on 17 communities,
  but only after the ID resolution (before it: 10 of 80).
- For larger groups (e.g. 280 IRACs): sub-cluster by embedding into chunks of ~30-40, run Prompt 1 per chunk,
  then merge duplicate families across chunks before Prompt 2.
