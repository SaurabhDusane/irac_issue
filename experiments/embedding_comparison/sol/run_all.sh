#!/bin/bash
# The whole Sol run in one script: start vLLM, check it, run the pipeline, pack the results.
# Call it from your Slurm job (1 GPU with 80 GB for gpt-oss-120b, ~16 CPUs, ~96 GB RAM, ~12 h):
#     bash experiments/embedding_comparison/sol/run_all.sh
# Resumable: if the job dies, resubmit and every stage continues from its cached output.
#
# Optional env: MODE=exp2_datalog (Boolean-pattern Datalog pipeline, exp2_datalog/run_scale.sh, on COMMS),
#               MODE=exp2_prolog (only: Exp 2 rules as Prolog on all validation issues, reusing built rules),
#               RUN_EXP3=1 (also run Experiment 3 LLM steps on the same server),
#               MODEL (default openai/gpt-oss-120b), PORT (8000), WORKERS (32),
#               ENV_NAME (irac), HF_HOME (/scratch/$USER/hf_cache), SKIP_ENV=1 if you activate the env yourself
set -euo pipefail
cd "$(dirname "$0")/.."                                   # experiments/embedding_comparison
MODEL=${MODEL:-openai/gpt-oss-120b}
PORT=${PORT:-8000}
export HF_HOME=${HF_HOME:-/scratch/$USER/hf_cache}
TAG=${SLURM_JOB_ID:-$(date +%Y%m%d_%H%M)}
mkdir -p logs

if [ -z "${SKIP_ENV:-}" ]; then module load mamba/latest; source activate "${ENV_NAME:-irac}"; fi

echo "== checks"
for f in data/emb_gemini-001.f16.npy data/emb_gemini-001_test.f16.npy splits/train_val_cases.txt "../../irac issues/index.csv"; do
  [ -e "$f" ] || { echo "MISSING $f (clone the branch claude/affectionate-dirac-z4xscw)"; exit 1; }
done
nvidia-smi --query-gpu=name,memory.total --format=csv,noheader || { echo "no GPU visible"; exit 1; }

echo "== starting vLLM ($MODEL) on port $PORT"
[ "${MODE:-all}" = "exp2_datalog" ] && MAXLEN=${MAXLEN:-65536}
vllm serve "$MODEL" --port "$PORT" --max-model-len ${MAXLEN:-32768} --gpu-memory-utilization 0.92 > "logs/vllm_$TAG.log" 2>&1 &
VLLM=$!
trap 'kill $VLLM 2>/dev/null || true' EXIT
for i in $(seq 1 120); do                                 # up to 20 min for weights to load
  curl -s --noproxy '*' "http://localhost:$PORT/v1/models" >/dev/null && break
  kill -0 $VLLM 2>/dev/null || { echo "vLLM died, see logs/vllm_$TAG.log"; tail -30 "logs/vllm_$TAG.log"; exit 1; }
  sleep 10
done
curl -s --noproxy '*' "http://localhost:$PORT/v1/models" >/dev/null || { echo "vLLM not up after 20 min"; exit 1; }

export LLM_API_BASE="http://localhost:$PORT/v1" GEN_MODEL="$MODEL" JUDGE_MODEL="$MODEL"
export WORKERS=${WORKERS:-32} NO_PROXY="localhost,127.0.0.1,${NO_PROXY:-}" no_proxy="localhost,127.0.0.1,${no_proxy:-}"
echo "== LLM check"; python llm.py

if [ "${MODE:-all}" = "exp2_datalog" ]; then
  command -v swipl >/dev/null || { echo "swipl missing: mamba install -y -n <env> -c conda-forge swi-prolog"; exit 1; }
  python -c "import json_repair, scipy" || { echo "pip install json_repair scipy"; exit 1; }
  COMMS=${COMMS:-31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47}
  OUTD=${OUTD:-out_scale_oss}
  echo "== Boolean-pattern Datalog pipeline on communities $COMMS -> exp2_datalog/$OUTD"
  PY=python JUDGE="$MODEL" bash ../exp2_datalog/run_scale.sh "$OUTD" "$COMMS" "$MODEL" 2>&1 | tee "logs/exp2_datalog_$TAG.log"
  python ../exp2_datalog/scale_report.py ../exp2_datalog/$OUTD | tee "logs/exp2_datalog_report_$TAG.txt" || true
  ( cd ../exp2_datalog && tar -czf "../embedding_comparison/sol_results_datalog_$TAG.tar.gz" \
      --exclude="$OUTD/_run_*.pl" --exclude="$OUTD/*/_run_*.pl" "$OUTD" )
  echo "DONE -> experiments/embedding_comparison/sol_results_datalog_$TAG.tar.gz (logs in logs/exp2_datalog_$TAG.log)"
  exit 0
fi

if [ "${MODE:-all}" = "exp2_prolog" ]; then
  echo "== Exp 2 rules as Prolog on all validation issues (MODE=exp2_prolog: pipeline and Exp 3 skipped)"
  bash sol/run_exp2_prolog.sh 2>&1 | tee "logs/exp2_prolog_$TAG.log"
  tar -czf "sol_results_exp2_prolog_$TAG.tar.gz" ../exp3_contrast/out/exp2_prolog ../exp3_contrast/out/reasoning_exp2_all.json \
      ../exp3_contrast/out/reasoning_exp2_all.md "logs/exp2_prolog_$TAG.log" 2>/dev/null || true
  echo "DONE -> experiments/embedding_comparison/sol_results_exp2_prolog_$TAG.tar.gz"
  exit 0
fi

echo "== pipeline"
bash sol/run_fit_pipeline.sh 2>&1 | tee "logs/pipeline_$TAG.log"

if [ -n "${RUN_EXP3:-}" ]; then
  echo "== experiment 3 LLM steps"
  bash ../exp3_contrast/run_exp3.sh 2>&1 | tee "logs/exp3_$TAG.log"
fi

echo "== packing results"
V2=out/graph_gemini-001_0.9v2_fit
tar -czf "sol_results_$TAG.tar.gz" \
  out/graph_gemini-001_0.9_fit/summary.json \
  $V2/rules.jsonl $V2/rules_review.md $V2/split_log.json $V2/merge_log.json \
  $V2/val/val_summary.json $V2/val/val_results.csv \
  $V2/eval/summary.json $V2/eval/pairs.csv $V2/eval/rule_conflicts_summary.json \
  "logs/pipeline_$TAG.log" \
  ../exp3_contrast/out/outcome_labels.jsonl ../exp3_contrast/out/contrast_k200_llm_summary.json \
  ../exp3_contrast/out/contrast_rules_k200_llm.csv ../exp3_contrast/out/rule_review_k200_*.md \
  ../exp3_contrast/out/rule_review_k200_*.jsonl ../exp3_contrast/out/reasoning_*.md ../exp3_contrast/out/reasoning_*.json \
  "logs/exp3_$TAG.log" 2>/dev/null || true
echo "DONE -> experiments/embedding_comparison/sol_results_$TAG.tar.gz"
