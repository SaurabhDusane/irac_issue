# Running the pipeline on Sol — step by step

One `git clone` of this branch has everything: code, Gemini embeddings
(`data/`, float16), the train_fit / train_val split (`splits/`), and all
train/test IRAC files (`irac issues/`). Nothing else needs copying.

## 1. Get the repo onto Sol (once)

```bash
cd /scratch/$USER
git clone -b claude/affectionate-dirac-z4xscw https://github.com/SaurabhDusane/irac_issue.git
cd irac_issue
```

The repo is private: use a GitHub personal access token as the password, or an
SSH key (`git@github.com:SaurabhDusane/irac_issue.git`). Alternatively download
the branch as a zip from GitHub and `scp` it to Sol.

## 2. Create the environment and download the model (once, ~30 min)

```bash
bash experiments/embedding_comparison/sol/setup_env.sh
```

Creates conda env `irac` (vLLM, Leiden, sentence-transformers, …) and downloads
`openai/gpt-oss-120b` (~65 GB) into `/scratch/$USER/hf_cache`.

## 3. (Optional, 1 min, no GPU) rehearse

```bash
cd experiments/embedding_comparison
module load mamba/latest && source activate irac
python sol/mock_llm.py 8099 &
LLM_API_BASE=http://localhost:8099/v1 GEN_MODEL=mock JUDGE_MODEL=mock WORKERS=32 bash sol/run_fit_pipeline.sh
kill %1
rm -rf out/graph_gemini-001_0.9_fit/rules* out/graph_gemini-001_0.9_fit/eval out/graph_gemini-001_0.9v2_fit   # clear mock outputs!
cd ../..
```

## 4. Submit the real run

In your Slurm script (1 GPU with **80 GB** — A100-80GB or H100 — ~16 CPUs,
~96 GB RAM, ~12 h), from the repo root:

```bash
export HF_HOME=/scratch/$USER/hf_cache
bash experiments/embedding_comparison/sol/run_all.sh
```

`run_all.sh` starts vLLM, checks it answers, runs the five stages
(rules → split + pairs → merge → validation → test) and packs the results.
`llm_pipeline.sbatch` is an example wrapper if you need one.

Smaller GPU (40 GB or less)? Use `MODEL=openai/gpt-oss-20b` (download it in
step 2 with `MODEL=openai/gpt-oss-20b bash sol/setup_env.sh`).

If the job dies or hits the time limit, **resubmit the same script**: every
stage resumes from what it already saved.

## 5. Bring the results back

The run ends with
`experiments/embedding_comparison/sol_results_<jobid>.tar.gz` (rules, review,
validation and test summaries, log). Copy it off Sol (`scp`) or commit the
`val_summary.json` and `eval/summary.json` files.

## What to watch

- `slurm-<jobid>.out`: stage headers `== 1/5 … DONE`
- `experiments/embedding_comparison/logs/vllm_<jobid>.log`: model server
- `experiments/embedding_comparison/logs/pipeline_<jobid>.log`: progress lines

Sol rebuilds the graph from the float16 embeddings, so cluster counts can
differ by ~1% from the float32 build here (e.g. 836 vs 847 subcommunities with
3+ issues).

## Other jobs

- `embed.sbatch`: Qwen3-Embedding 8B/4B (issue-only and issue+facts) on GPU
  plus the no-LLM metrics, if we switch embedding model.
- Without Sol: once the ASU budget resets,
  `GEN_MODEL=openai/gpt5_mini JUDGE_MODEL=aws/claude5_5_haiku bash sol/run_fit_pipeline.sh`.
