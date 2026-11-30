"""Issue-specific precedent retrieval on held-out train_val issues, scored without an LLM.

For each train_val issue q (gold IRAC known) each method returns k train_fit items:
  rag       issue-level RAG: k nearest train_fit issues by issue embedding
  exp2_rule Exp 2 rules: k nearest rule centroids; a rule "contains" its member issues
  cocluster Exp 3: candidates restricted to q's co-cluster (assigned by condition
            overlap, as for a new case with extracted conditions), ranked by embedding
Relevance signals the methods do not use directly:
  cond  shares >= 1 SPECIFIC gold canonical condition with q (conditions used by more
        than MAX_DF train issues, e.g. "second appeal", don't count)
  stat  cites the same statute as q (q must cite one)
Reported: hit@k (any of k relevant) and precision@k, k = 1, 3, 5.

usage: python retrieval_eval.py [k_cocluster=200]
"""
import json, os, sys
from collections import Counter

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "embedding_comparison"))
from load_data import load_emb   # noqa: E402

KC = int(sys.argv[1]) if len(sys.argv) > 1 else 200
MAX_DF = 50
KS = (1, 3, 5)

iss = pd.DataFrame([json.loads(l) for l in open(os.path.join(HERE, "out", "issues.jsonl"))])
P = pd.read_csv(os.path.join(HERE, "out", "predicates.csv"), keep_default_na=False)
canon = pd.read_csv(os.path.join(HERE, "out", "canon.csv"), keep_default_na=False)
P["canon"] = P.text.map(dict(zip(canon.text, canon.canon)))
df_c = P.groupby("canon").node_id.nunique()
specific = set(df_c[(df_c >= 2) & (df_c <= MAX_DF)].index)
conds = P[P.canon.isin(specific)].groupby("node_id").canon.apply(set).to_dict()
iss["conds"] = iss.node_id.map(lambda n: conds.get(n, set()))
iss["stats"] = iss.statutes.map(set)
cc = pd.read_csv(os.path.join(HERE, "out", f"cocluster_k{KC}.csv"))
iss = iss.merge(cc[["node_id", "cocluster", "split"]], on="node_id", how="left")
E = load_emb("gemini-001")
fit = np.nonzero((iss.split == "fit").values)[0]
val = np.nonzero(((iss.split == "val") & (iss.conds.map(len) > 0)).values)[0]
print(f"{len(val)} held-out issues with >=1 specific condition; {len(fit)} train_fit issues", flush=True)

# Exp 2 rules: centroid of train_fit members; a rule covers its members' conditions/statutes
asg = pd.read_csv(os.path.join(HERE, "..", "embedding_comparison", "out", "graph_gemini-001_0.9", "assignments.csv"),
                  dtype={"subcommunity": str})
rules = [json.loads(l) for l in open(os.path.join(HERE, "..", "embedding_comparison", "out", "graph_gemini-001_0.9", "rules.jsonl"))]
is_fit = (iss.split == "fit").values
R_cent, R_conds, R_stats = [], [], []
for r in rules:
    m = (asg.subcommunity.values == r["subcommunity"]) & is_fit
    if not m.any():
        continue
    v = E[m].mean(0); R_cent.append(v / np.linalg.norm(v))
    R_conds.append(set().union(*iss.conds.values[m])); R_stats.append(set().union(*iss.stats.values[m]))
R_cent = np.array(R_cent)


def rel(q, cset, sset):
    return bool(iss.conds.values[q] & cset), (bool(iss.stats.values[q] & sset) if iss.stats.values[q] else None)


res = {m: {k: dict(cond_hit=[], cond_p=[], stat_hit=[], stat_p=[]) for k in KS} for m in ("rag", "exp2_rule", "cocluster")}
Efit = E[fit]
for q in val:
    s = Efit @ E[q]
    s[iss.doc_id.values[fit] == iss.doc_id.values[q]] = -1
    order = fit[np.argsort(-s)[:max(KS)]]
    rs = np.argsort(-(R_cent @ E[q]))[:max(KS)]
    c = iss.cocluster.values[q]
    pool = fit[(iss.cocluster.values[fit] == c)] if c == c and c >= 0 else fit
    sp_ = E[pool] @ E[q]; sp_[iss.doc_id.values[pool] == iss.doc_id.values[q]] = -1
    co = pool[np.argsort(-sp_)[:max(KS)]]
    cand = {"rag": [(iss.conds.values[i], iss.stats.values[i]) for i in order],
            "exp2_rule": [(R_conds[i], R_stats[i]) for i in rs],
            "cocluster": [(iss.conds.values[i], iss.stats.values[i]) for i in co]}
    for m, items in cand.items():
        flags = [rel(q, a, b) for a, b in items]
        for k in KS:
            f = flags[:k]
            res[m][k]["cond_hit"].append(any(x[0] for x in f)); res[m][k]["cond_p"].append(np.mean([x[0] for x in f]))
            if f and f[0][1] is not None:
                res[m][k]["stat_hit"].append(any(x[1] for x in f)); res[m][k]["stat_p"].append(np.mean([x[1] for x in f]))

rows = []
for m in res:
    for k in KS:
        d = res[m][k]
        rows.append(dict(method=m, k=k, **{x: float(np.mean(v)) for x, v in d.items()}, n_cond=len(d["cond_hit"]), n_stat=len(d["stat_hit"])))
T = pd.DataFrame(rows)
os.makedirs(os.path.join(HERE, "results"), exist_ok=True)
T.to_csv(os.path.join(HERE, "results", f"retrieval_eval_k{KC}.csv"), index=False)
print(T.round(3).to_string(index=False))
