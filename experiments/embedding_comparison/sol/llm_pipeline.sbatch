#!/bin/bash
# Example Slurm wrapper. Replace the #SBATCH lines with the ones from your own working Sol script.
#SBATCH -J irac-llm
#SBATCH -p general
#SBATCH -q public
#SBATCH -G a100:1          # needs 80 GB GPU memory for gpt-oss-120b (A100-80GB or H100)
#SBATCH -c 16
#SBATCH --mem=96G
#SBATCH -t 0-12:00:00
#SBATCH -o slurm-%j.out
bash experiments/embedding_comparison/sol/run_all.sh
