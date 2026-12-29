#!/bin/bash
# Direct condition checking (exp2_datalog/condition_check.py) on finished Datalog runs, with gpt-oss-120b via vLLM.
# Submit from the repo root, naming the finished output folders (inside experiments/exp2_datalog):
#   OUTDS="out_big_a out_big_b" sbatch experiments/embedding_comparison/sol/condcheck.sbatch
# Pilot first if you like:  CC_LIMIT=40 OUTDS=out_big_a sbatch ...   (40 train + 40 val IRACs, ~10 min after vLLM is up)
# Resumable: answers are cached per IRAC; resubmit after a timeout and it continues.
#SBATCH -J irac-condcheck
#SBATCH -p public
#SBATCH -q public
#SBATCH --gres=gpu:a100:1
#SBATCH -c 16
#SBATCH --mem=96G
#SBATCH -t 0-12:00:00
#SBATCH -o slurm_condcheck.%j.out
#SBATCH -e slurm_condcheck.%j.out

set -eo pipefail
echo "Starting at $(date) on $(hostname)"
cd "${SLURM_SUBMIT_DIR:-$PWD}"
[ -d experiments/exp2_datalog ] || { echo "Submit this from the irac_issue repo root"; exit 1; }
[ -n "${OUTDS:-}" ] || { echo "Set OUTDS, e.g. OUTDS=\"out_big_a out_big_b\""; exit 1; }
module load mamba/latest
source activate legalai_irac
export HF_HOME=/scratch/$USER/hf_cache
MEM=$(nvidia-smi --query-gpu=memory.total --format=csv,noheader,nounits | head -1)
[ "$MEM" -ge 70000 ] || { echo "Got a ${MEM} MiB GPU; need 80 GB. Resubmit."; exit 1; }

MODEL=${MODEL:-openai/gpt-oss-120b}
PORT=${PORT:-$(python -c 'import socket; s = socket.socket(); s.bind(("", 0)); print(s.getsockname()[1])')}
TAG=${SLURM_JOB_ID:-$(date +%Y%m%d_%H%M)}
mkdir -p experiments/embedding_comparison/logs
echo "runs: $OUTDS | model $MODEL | vLLM port $PORT | CC_LIMIT=${CC_LIMIT:-all}"
vllm serve "$MODEL" --port "$PORT" --max-model-len 65536 --gpu-memory-utilization 0.92 \
    > "experiments/embedding_comparison/logs/vllm_cc_$TAG.log" 2>&1 &
VLLM=$!
trap 'kill $VLLM 2>/dev/null || true' EXIT
for i in $(seq 1 120); do
  curl -s --noproxy '*' "http://localhost:$PORT/v1/models" >/dev/null && break
  kill -0 $VLLM 2>/dev/null || { echo "vLLM died"; tail -30 "experiments/embedding_comparison/logs/vllm_cc_$TAG.log"; exit 1; }
  sleep 10
done
export LLM_API_BASE="http://localhost:$PORT/v1" GEN_MODEL="$MODEL" WORKERS=${WORKERS:-32}
export NO_PROXY="localhost,127.0.0.1,${NO_PROXY:-}" no_proxy="localhost,127.0.0.1,${no_proxy:-}"
cd experiments/exp2_datalog
for o in $OUTDS; do
  echo "== $(date +%H:%M) condition check on $o"
  python condition_check.py "$o" "$MODEL" 2>&1 | grep -v -E "^Warning|Singleton" | tee -a "../embedding_comparison/logs/condcheck_$TAG.log"
done
tar -czf "../embedding_comparison/sol_results_condcheck_$TAG.tar.gz" $(for o in $OUTDS; do echo "$o/condcheck/cc_summary.json $o/condcheck/cc_facts_train.json $o/condcheck/cc_facts_val.json"; done)
echo "DONE -> experiments/embedding_comparison/sol_results_condcheck_$TAG.tar.gz (log: logs/condcheck_$TAG.log) at $(date)"
