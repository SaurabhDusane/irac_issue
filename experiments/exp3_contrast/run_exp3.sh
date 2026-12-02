#!/bin/bash
# Experiment 3 LLM steps. Needs an OpenAI-compatible endpoint in LLM_API_BASE / GEN_MODEL /
# JUDGE_MODEL (run_all.sh sets these for the vLLM server). Resumable: every step caches.
#   1. outcome labels (favourable / unfavourable to the party raising each issue)  ~19k calls
#   2. contrast mining with those labels (no LLM)
#   3. LLM review of mined rules (k-means + LLM-label rules)                         ~300 calls
#   4. issue-level IRAC reasoning on N held-out issues, facts only and + judgment opening, scored vs the court
set -euo pipefail
cd "$(dirname "$0")"
PY=${PY:-python}
V2=${V2:-../embedding_comparison/out/graph_gemini-001_0.9v2_fit}
N_REASON=${N_REASON:-500}
mkdir -p out
[ -f out/issues.jsonl ] || $PY features.py                      # rebuild issue/predicate tables (seconds)
for f in data/*; do [ -e "out/$(basename "$f")" ] || cp "$f" out/; done   # vocabulary + co-clusters from day 1

echo "== exp3 1/4 outcome labels $(date +%T)";   $PY label_outcomes.py
echo "== exp3 2/4 contrast mining $(date +%T)";  $PY contrast.py 200 --llm | head -25
echo "== exp3 3/4 rule review $(date +%T)"
$PY review_rules.py 200 kmeans
[ -f out/contrast_rules_k200_llm.csv ] && $PY review_rules.py 200 llm
echo "== exp3 4/4 IRAC reasoning on $N_REASON held-out issues: facts only vs + judgment opening $(date +%T)"
if [ -f "$V2/rules.jsonl" ]; then
  [ -n "${SKIP_FETCH:-}" ] || $PY fetch_judgments.py --docs ../embedding_comparison/splits/train_val_cases.txt   # skips files already fetched
  $PY reason.py "$V2" --val "$N_REASON" --tag facts > /dev/null
  $PY reason.py "$V2" --val "$N_REASON" --judgment > /dev/null
  for t in facts judgment; do $PY score_reasoning.py "out/reasoning_$t.json" "$V2/rules.jsonl" out; done
else echo "skip: no $V2/rules.jsonl (run the Exp 2 pipeline first)"; fi
echo "EXP3 DONE $(date +%T)"
