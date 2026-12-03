#!/bin/bash
# Experiment 2 rules as executable, checkable logic, on ALL held-out validation issues.
# Reuses the Exp 2 rules already built (out/graph_gemini-001_0.9v2_fit/rules.jsonl): no pipeline rerun.
#   1. ground each retrieved rule's conditions on the issue's facts + opening of the judgment (LLM)
#   2. lower rules + grounded conditions to Prolog; derive conclusions in SWI-Prolog (if installed)
#      and check they equal the Python engine's
#   3. score the derived conclusions against the court's conclusion (LLM judge)
# Resumable per stage. Needs LLM_API_BASE / GEN_MODEL / JUDGE_MODEL (run_all.sh sets them).
set -euo pipefail
cd "$(dirname "$0")/.."
PY=${PY:-python}
V2=out/graph_gemini-001_0.9v2_fit
N_VAL=${N_VAL:-100000}                     # all validation issues
[ -f "$V2/rules.jsonl" ] || { echo "no $V2/rules.jsonl: run the Exp 2 pipeline first"; exit 1; }
E3=../exp3_contrast
[ -n "${SKIP_FETCH:-}" ] || $PY $E3/fetch_judgments.py --docs splits/train_val_cases.txt
echo "== exp2-prolog 1/3 grounding (all validation issues) $(date +%T)"
[ -f $E3/out/reasoning_exp2_all.json ] || $PY $E3/reason.py "$V2" --val "$N_VAL" --judgment --tag exp2_all > /dev/null
echo "== exp2-prolog 2/3 lowering to Prolog + check $(date +%T)"
mkdir -p $E3/out/exp2_prolog
$PY $E3/to_prolog.py --kb "$V2/rules.jsonl" $E3/out/exp2_prolog/exp2_rules.pl
$PY $E3/to_prolog.py $E3/out/reasoning_exp2_all.json "$V2/rules.jsonl" $E3/out/exp2_prolog
echo "== exp2-prolog 3/3 scoring vs the court $(date +%T)"
$PY $E3/score_reasoning.py $E3/out/reasoning_exp2_all.json "$V2/rules.jsonl" $E3/out/exp2_prolog
echo "EXP2-PROLOG DONE $(date +%T)"
