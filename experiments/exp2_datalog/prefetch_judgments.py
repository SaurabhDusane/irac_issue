"""Fetch (on a machine with internet, e.g. the Sol login node) every judgment run_scale.sh will need:
fit cases of the communities, val cases routed to them (>= 0.90), and near-domain negatives (top 80, >= 0.85).
usage: python prefetch_judgments.py [--dry-run] <comma-separated communities>"""
import os, subprocess, sys
import numpy as np, pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__)); EC = os.path.join(HERE, "..", "embedding_comparison")
sys.path.insert(0, EC)
from load_data import load_emb, load_train  # noqa: E402

DRY = "--dry-run" in sys.argv
comms = [a for a in sys.argv[1:] if a != "--dry-run"][0].split(",")
df = load_train().reset_index(drop=True)
E = load_emb("gemini-001").astype(np.float32); E /= np.linalg.norm(E, axis=1, keepdims=True)
asg = pd.read_csv(os.path.join(EC, "out", "graph_gemini-001_0.9_fit", "assignments.csv"), dtype=str).set_index("node_id")
split = asg.loc[df.node_id, "split"].values; comm = asg.loc[df.node_id, "community"].values
docs = set(df.doc_id[(split == "fit") & np.isin(comm, comms)])
val = np.where(split == "val")[0]; cand = np.where((split == "fit") & ~np.isin(comm, comms))[0]
for c in comms:
    M = E[np.where((split == "fit") & (comm == c))[0]].T
    docs |= set(df.doc_id[val[(E[val] @ M).max(1) >= 0.90]])
    m = (E[cand] @ M).max(1); o = np.argsort(-m)
    docs |= set(df.doc_id[cand[o][m[o] >= 0.85][:80]])
p = os.path.join(HERE, "prefetch_docs.txt"); open(p, "w").write("\n".join(sorted(docs)) + "\n")
print(f"{len(docs)} cases to fetch")
if DRY:
    sys.exit(0)
subprocess.run([sys.executable, os.path.join(HERE, "..", "exp3_contrast", "fetch_judgments.py"), "--docs", p])
