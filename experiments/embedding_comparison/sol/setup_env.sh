#!/bin/bash
# ONE-TIME setup on Sol (run on a login node, or interactively; ~20-40 min, mostly the model download).
#   bash sol/setup_env.sh
# Creates the conda env "irac" and downloads the LLM weights to scratch.
set -euo pipefail
ENV_NAME=${ENV_NAME:-irac}
MODEL=${MODEL:-openai/gpt-oss-120b}                     # fallback for smaller GPUs: openai/gpt-oss-20b
export HF_HOME=${HF_HOME:-/scratch/$USER/hf_cache}      # model weights are ~65 GB: keep them off $HOME
mkdir -p "$HF_HOME"

module load mamba/latest
if ! conda env list | grep -q "^$ENV_NAME "; then
  mamba create -y -n "$ENV_NAME" python=3.12
fi
source activate "$ENV_NAME"
pip install -U "vllm>=0.10.2" sentence-transformers networkx leidenalg igraph scikit-learn scipy pandas requests huggingface_hub pypdf json_repair
python -c "import vllm, leidenalg, sentence_transformers; print('env ok, vllm', vllm.__version__)"
# optional: SWI-Prolog, to run the rules-as-Prolog check on Sol (otherwise the .pl files are written and checked elsewhere)
mamba install -y -n "$ENV_NAME" -c conda-forge swi-prolog || echo "swi-prolog not installed (optional)"

hf download "$MODEL" --exclude "original/*" --exclude "metal/*"   # vLLM only needs the top-level weights
echo "setup done. Add 'export HF_HOME=$HF_HOME' to your Slurm script."
