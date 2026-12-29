# IRAC rule discovery: embeddings, communities, Boolean-pattern Datalog rules

Saurabh Dusane's work for Experiments 2 and 3 on the Indian Supreme Court IRAC data: embed the legal
issues, build a similarity graph and communities, lift recurring patterns into executable
Boolean-pattern Datalog rules (the three-prompt workflow), and evaluate them on held-out issues.

## Folders

| Folder | What it is |
|---|---|
| `experiments/embedding_comparison/` | Steps 1-5 of Experiment 2: embedding models compared, threshold graph, Louvain/Leiden communities, generalised rules, evaluation. `sol/` has the Slurm jobs and setup for ASU Sol |
| `experiments/exp2_datalog/` | Boolean-pattern Datalog rules (three-prompt kit in `kit/`): Prompt 1 families, Prompt 2 Boolean lifting, facts, SWI-Prolog matching, certified minimal rules, induction with near-domain negatives, residual mining, held-out validation |
| `experiments/exp2_patterns/` | Earlier pattern-mining version of Experiment 2 |
| `experiments/exp3_contrast/` | Experiment 3: issue-level co-clustering, contrast rules, judgment fetching, IRAC reasoning |
| `experiments/results_sol_*` | Results of earlier Sol runs (Experiments 2 and 3) |

## Data (not included)

The IRAC files are team data and are not in this folder. The code expects them at
`irac issues/` next to `experiments/` (`train/<doc_id>.json`, `test/`, `index.csv`), as in the team
Drive. The gemini-embedding-001 issue embeddings made here are included
(`experiments/embedding_comparison/data/*.f16.npy`). Judgments are downloaded by
`exp2_datalog/prefetch_judgments.py`; the statute mapping and law text by
`exp2_datalog/law_library.py build` (both from the team Drive).

## Main results (details in each results folder)

* **Mid-size communities (31-47), gpt-oss-120b on Sol:** induced rules with negatives cover 24.7% of
  issues at 85% precision against Prompt-1 membership, 51 rules. Sonnet does much better on the
  communities both models ran (`exp2_datalog/results_scale_oss/`, `results_pilot/`).
* **Big communities (0-13), batches A and B:** Prompt 1 runs in chunks of <= 40 (`chunking.py`).
  Held-out precision matches the mid-size run (53-60%); recall is lower (8-10%)
  (`exp2_datalog/results_big/NOTES.md`).
* **Splitting big communities:** Louvain subcommunities keep same-statute issues together better
  than the embedding split (+0.10 normalised retention on the team's statute mapping, all seeds);
  heat diffusion helps a little; a quantum walk (Schroedinger equation on the graph) does not
  (`exp2_datalog/results_diffusion_statmap/`, `results_diffusion/`).
* **Yes/no conditions:** treating every condition as a per-IRAC yes/no adds 1-9 points of coverage at
  the same precision; most missing matches come from conditions never extracted
  (`exp2_datalog/results_big/NOTES.md`). `condition_check.py` asks about every condition directly.

## Running

Python 3.11+ with numpy, pandas, scipy, scikit-learn, networkx, requests, json_repair; SWI-Prolog
(`swipl`) for matching; vLLM for gpt-oss on Sol. `experiments/embedding_comparison/sol/README.md`
and `setup_env.sh` set up Sol. LLM calls go to the ASU AIML API by default, or to a vLLM server via
`LLM_API_BASE` (`experiments/embedding_comparison/llm.py`).

* Full Datalog pipeline on communities: `exp2_datalog/run_scale.sh <out_dir> <communities> [model]`,
  or on Sol `COMMS=... OUTD=... sbatch experiments/embedding_comparison/sol/datalog.sbatch`
  (options: `CHUNK_METHOD=louvain`, `P2_LAW=1` for statute text in Prompt 2).
* Direct condition checking on finished runs: `OUTDS="out_a out_b" sbatch experiments/embedding_comparison/sol/condcheck.sbatch`.
* Chunking comparison (no LLM calls): `python exp2_datalog/diffusion_split.py` and `diffusion_robustness.py`.
