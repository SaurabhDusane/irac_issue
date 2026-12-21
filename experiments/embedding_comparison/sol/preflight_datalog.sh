#!/bin/bash
# Run on the Sol LOGIN node from the irac_issue repo root, before `sbatch .../datalog.sbatch`:
#     bash experiments/embedding_comparison/sol/preflight_datalog.sh
# Checks everything the Datalog job needs and prints how to fix anything missing.
COMMS=${COMMS:-31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47}
export HF_HOME=${HF_HOME:-/scratch/$USER/hf_cache}
bad=0
ok()   { echo "  OK      $*"; }
miss() { echo "  MISSING $1"; echo "          fix: $2"; bad=1; }

echo "== 1. repo files"
for f in "irac issues/index.csv" experiments/embedding_comparison/data/emb_gemini-001.f16.npy \
         experiments/embedding_comparison/out/graph_gemini-001_0.9_fit/assignments.csv \
         experiments/embedding_comparison/splits/train_val_cases.txt \
         experiments/exp2_datalog/run_scale.sh experiments/exp2_datalog/chunking.py experiments/exp2_datalog/kit/Prompt_1_Discover_Patterned_IRAC_Groups.txt \
         experiments/embedding_comparison/sol/datalog.sbatch; do
  [ -e "$f" ] && ok "$f" || miss "$f" "upload/unzip the latest branch zip (claude/affectionate-dirac-z4xscw) and run this from its root"
done

echo "== 2. conda env legalai_irac"
module load mamba/latest >/dev/null 2>&1
source activate legalai_irac 2>/dev/null || miss "env legalai_irac" "bash experiments/embedding_comparison/sol/setup_env.sh"
for m in vllm numpy pandas scipy sklearn requests json_repair pypdf networkx; do
  python -c "import $m" 2>/dev/null && ok "python: $m" || miss "python: $m" "pip install $m"
done
command -v swipl >/dev/null && ok "swipl $(swipl --version | awk '{print $3}')" \
  || miss "swipl (SWI-Prolog)" "mamba install -y -n legalai_irac -c conda-forge swi-prolog"

echo "== 3. gpt-oss-120b weights in $HF_HOME"
if ls -d "$HF_HOME"/hub/models--openai--gpt-oss-120b/snapshots/* >/dev/null 2>&1; then
  n=$(ls "$HF_HOME"/hub/models--openai--gpt-oss-120b/snapshots/*/*.safetensors 2>/dev/null | wc -l)
  [ "$n" -ge 10 ] && ok "gpt-oss-120b ($n safetensors shards)" \
    || miss "gpt-oss-120b shards (found $n)" "hf download openai/gpt-oss-120b --exclude 'original/*' --exclude 'metal/*'"
else
  miss "gpt-oss-120b" "hf download openai/gpt-oss-120b --exclude 'original/*' --exclude 'metal/*'"
fi

echo "== 4. judgments (compute nodes may have no internet)"
if python experiments/exp2_datalog/prefetch_judgments.py --dry-run "$COMMS" > /tmp/pf_$$.txt 2>&1; then
  need=$(head -1 /tmp/pf_$$.txt | awk '{print $1}')
  have=$(comm -12 <(sort experiments/exp2_datalog/prefetch_docs.txt) \
                  <(ls experiments/exp3_contrast/out/judgments 2>/dev/null | sed 's/\.txt$//' | sort) | wc -l)
  [ "$have" -ge $((need * 95 / 100)) ] && ok "judgments: $have of $need present" \
    || miss "judgments: only $have of $need present" "python experiments/exp2_datalog/prefetch_judgments.py $COMMS"
else
  miss "prefetch check failed" "see /tmp/pf_$$.txt"
fi

echo "== 5. disk"
df -h "/scratch/$USER" 2>/dev/null | tail -1 | awk '{print "  scratch free: "$4}'

echo
[ $bad = 0 ] && echo "ALL GOOD -> sbatch experiments/embedding_comparison/sol/datalog.sbatch" \
             || echo "Fix the MISSING items above, then run this check again."
