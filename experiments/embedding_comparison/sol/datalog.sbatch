#!/bin/bash
# Boolean-pattern Datalog pipeline (exp2_datalog/run_scale.sh) on gpt-oss-120b via vLLM.
# Submit from the repo root:   cd /scratch/$USER/legal-ai/update-3/irac_issue && sbatch experiments/embedding_comparison/sol/datalog.sbatch
# Resumable: if it times out or dies, submit it again and every stage continues from its cache.
#SBATCH -J irac-datalog
#SBATCH -p public
#SBATCH -q public
#SBATCH --gres=gpu:a100:1          # gpt-oss-120b needs an 80 GB GPU
#SBATCH -c 16
#SBATCH --mem=96G
#SBATCH -t 0-16:00:00
#SBATCH -o slurm_irac.%j.out
#SBATCH -e slurm_irac.%j.out

set -eo pipefail
echo "Starting at $(date) on $(hostname)"
cd "${SLURM_SUBMIT_DIR:-$PWD}"
[ -d experiments/exp2_datalog ] || { echo "Submit this from the irac_issue repo root"; exit 1; }

module load mamba/latest
source activate legalai_irac
export HF_HOME=/scratch/$USER/hf_cache

# gpt-oss-120b does not fit on a 40 GB A100
MEM=$(nvidia-smi --query-gpu=memory.total --format=csv,noheader,nounits | head -1)
echo "GPU: $(nvidia-smi --query-gpu=name --format=csv,noheader | head -1) ($MEM MiB)"
[ "$MEM" -ge 70000 ] || { echo "Got a ${MEM} MiB GPU; need 80 GB. Resubmit (or add --constraint for an 80 GB A100)."; exit 1; }

# Communities 31-47 = the 17 mid-size communities (pilot 31,35,39,43,44 + 12 new).
# Big communities (>40 issues: 0-30, 4,036 issues) run Prompt 1 in chunks of <=40 (chunking.py).
# Run them as three batches of ~1,350 issues, each in its own output folder. Batch A uses the
# embedding split; B and C use Louvain subcommunities (CHUNK_METHOD=louvain, see results_diffusion/):
#   COMMS=0,1,2,3,4 OUTD=out_big_a sbatch experiments/embedding_comparison/sol/datalog.sbatch
#   CHUNK_METHOD=louvain COMMS=5,6,7,8,9,10,11,12,13 OUTD=out_big_b sbatch experiments/embedding_comparison/sol/datalog.sbatch
#   CHUNK_METHOD=louvain COMMS=14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30 OUTD=out_big_c sbatch experiments/embedding_comparison/sol/datalog.sbatch
# (prefetch their judgments on the login node first: python experiments/exp2_datalog/prefetch_judgments.py <COMMS>)
export MODE=exp2_datalog SKIP_ENV=1 WORKERS=32
export COMMS=${COMMS:-31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47}
export OUTD=${OUTD:-out_scale_oss}
export CHUNK_METHOD=${CHUNK_METHOD:-embed}
# Each job gets its own free port for vLLM: two jobs on one node must never share a server
export PORT=${PORT:-$(python -c 'import socket; s = socket.socket(); s.bind(("", 0)); print(s.getsockname()[1])')}
echo "communities $COMMS -> exp2_datalog/$OUTD, chunking $CHUNK_METHOD, vLLM port $PORT"
bash experiments/embedding_comparison/sol/run_all.sh

echo "Completed at $(date)"
