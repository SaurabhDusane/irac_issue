"""Spectral co-clustering of legal issues x legal conditions, fitted on train_fit only.

Columns: canonical conditions (with sign: "c123" needed true, "~c123" needed false)
and cited statutes, each kept if used by >= MIN_DF train_fit issues.
Rows: train_fit issues with >= 1 such feature. train_val issues are assigned to
the co-cluster whose column set they overlap most (never used for fitting).

Quality is checked with signals the co-clustering never saw:
  * semantic coherence: mean cosine of the issues' gemini embeddings within a
    co-cluster vs. random groups of the same size;
  * agreement (ARI) with the Experiment 2 Louvain subcommunities.

usage: python cocluster.py [k=200]
"""
import json, os, sys
from collections import Counter

import numpy as np
import pandas as pd
import scipy.sparse as sp
from sklearn.cluster import SpectralCoclustering
from sklearn.metrics import adjusted_rand_score

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "embedding_comparison"))
from load_data import load_emb   # noqa: E402
from make_split import val_cases  # noqa: E402

K = int(sys.argv[1]) if len(sys.argv) > 1 else 200
SOFT = "--hard" not in sys.argv     # soft: link each predicate to its 5 nearest shared conditions too
MIN_DF = 3

iss = pd.DataFrame([json.loads(l) for l in open("out/issues.jsonl")])
P = pd.read_csv("out/predicates.csv", keep_default_na=False)
canon = pd.read_csv("out/canon.csv", keep_default_na=False)
P["canon"] = P.text.map(dict(zip(canon.text, canon.canon)))
P["feat"] = np.where(P.polarity < 0, "~c", "c") + P.canon.astype(str)
feats = P.groupby("node_id").feat.apply(set).to_dict()
for _, r in iss.iterrows():
    feats.setdefault(r.node_id, set()).update(f"s:{s}" for s in r.statutes)
iss["feats"] = iss.node_id.map(lambda x: feats.get(x, set()))
iss["is_val"] = iss.doc_id.astype(str).isin(val_cases())

fit = iss[~iss.is_val]
df_count = Counter(f for fs in fit.feats for f in fs)
vocab = sorted(f for f, c in df_count.items() if c >= MIN_DF)
col = {f: j for j, f in enumerate(vocab)}

# feature weights per issue: hard features weight 1; soft links (sim >= 0.80 to a shared
# condition's centroid, top 5) weight = similarity
wfeats = {n: {f: 1.0 for f in fs} for n, fs in zip(iss.node_id, iss.feats)}
if SOFT:
    PE = np.load("out/emb_pred.npy").astype(np.float32)
    ptexts = json.load(open("out/emb_pred_texts.json")); prow = {t: i for i, t in enumerate(ptexts)}
    cond_ids = sorted({int(f.lstrip("~c")) for f in vocab if not f.startswith("s:")})
    canon_rows = canon[canon.canon.isin(cond_ids)]
    cent = np.zeros((len(cond_ids), PE.shape[1]), np.float32); cpos = {c: k for k, c in enumerate(cond_ids)}
    for c, g in canon_rows.groupby("canon"):
        v = PE[[prow[t] for t in g.text]].mean(0); cent[cpos[c]] = v / np.linalg.norm(v)
    Q = PE[[prow[t] for t in P.text]]
    for a0 in range(0, len(Q), 8192):
        S = Q[a0:a0 + 8192] @ cent.T
        top = np.argpartition(-S, 5, axis=1)[:, :5]
        for r_, (node, pol) in enumerate(zip(P.node_id.values[a0:a0 + 8192], P.polarity.values[a0:a0 + 8192])):
            for j in top[r_]:
                sim = float(S[r_, j])
                if sim >= 0.80:
                    f = ("~c" if pol < 0 else "c") + str(cond_ids[j])
                    if f in col:
                        wfeats[node][f] = max(wfeats[node].get(f, 0), sim)
fit = fit[fit.node_id.map(lambda n: any(f in col for f in wfeats[n]))].copy()
rows, cols, vals = [], [], []
for i, n in enumerate(fit.node_id):
    for f, w in wfeats[n].items():
        if f in col:
            rows.append(i); cols.append(col[f]); vals.append(w)
X = sp.csr_matrix((vals, (rows, cols)), shape=(len(fit), len(vocab)))
idf = np.log(X.shape[0] / (1 + np.asarray((X > 0).sum(0)).ravel()))
X = X @ sp.diags(np.maximum(idf, 0.1))           # down-weight ubiquitous conditions
keep_c = np.asarray(X.sum(0)).ravel() > 0
X = X[:, keep_c]; vocab = [v for v, k in zip(vocab, keep_c) if k]
print(f"matrix {X.shape[0]} issues x {X.shape[1]} features ({X.nnz} nonzeros); k={K}", flush=True)

model = SpectralCoclustering(n_clusters=K, random_state=42, svd_method="arpack")
model.fit(X)
fit["cocluster"] = model.row_labels_
col_cluster = model.column_labels_

# assign held-out val issues by overlap with each co-cluster's columns
col_sets = {c: {vocab[j] for j in np.nonzero(col_cluster == c)[0]} for c in range(K)}
def assign(fs):
    best = max(range(K), key=lambda c: len(fs & col_sets[c]))
    return best if fs & col_sets[best] else -1
val = iss[iss.is_val].copy()
val["cocluster"] = val.node_id.map(lambda n: assign(set(wfeats[n])))

out = pd.concat([fit[["node_id", "doc_id", "cocluster"]].assign(split="fit"),
                 val[["node_id", "doc_id", "cocluster"]].assign(split="val")])
out.to_csv(f"out/cocluster_k{K}.csv", index=False)
json.dump({n: sorted(w) for n, w in wfeats.items()}, open(f"out/cocluster_k{K}_issue_feats.json", "w"))
json.dump({str(c): sorted(s) for c, s in col_sets.items()}, open(f"out/cocluster_k{K}_columns.json", "w"))

# --- quality checks that use information the co-clustering never saw
E = load_emb("gemini-001")
node_idx = {n: i for i, n in enumerate(iss.node_id)}           # same row order as the embeddings
rng = np.random.default_rng(0)
def mean_cos(idx):
    V = E[idx]; S = V @ V.T
    return (S.sum() - len(idx)) / (len(idx) * (len(idx) - 1))
coh, base, sizes = [], [], []
all_idx = np.array([node_idx[n] for n in fit.node_id])
for c, g in fit.groupby("cocluster"):
    idx = np.array([node_idx[n] for n in g.node_id]); sizes.append(len(idx))
    if len(idx) < 3:
        continue
    sub = rng.choice(idx, min(len(idx), 300), replace=False)
    coh.append(mean_cos(sub)); base.append(mean_cos(rng.choice(all_idx, len(sub), replace=False)))
exp2 = pd.read_csv("../embedding_comparison/out/graph_gemini-001_0.9/assignments.csv", dtype={"subcommunity": str})
m = fit.merge(exp2[["node_id", "subcommunity"]], on="node_id")
m = m[m.subcommunity != "-1"]
sizes = np.array(sizes)
summary = dict(k=K, soft_features=SOFT, nonzeros=int(X.nnz), fit_issues_in_matrix=int(X.shape[0]), fit_issues_total=int((~iss.is_val).sum()),
               features=int(X.shape[1]), cluster_size_median=float(np.median(sizes)), cluster_size_max=int(sizes.max()),
               clusters_ge20=int((sizes >= 20).sum()),
               semantic_coherence=float(np.mean(coh)), random_group_coherence=float(np.mean(base)),
               ari_vs_exp2_subcommunities=float(adjusted_rand_score(m.cocluster, m.subcommunity)),
               val_assigned_share=float((val.cocluster >= 0).mean()))
json.dump(summary, open(f"out/cocluster_k{K}_summary.json", "w"), indent=1)
print(json.dumps(summary, indent=1))
