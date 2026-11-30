"""Merge case-specific predicates into a shared vocabulary of canonical legal conditions.

Every distinct predicate text (name + definition) is embedded; texts whose cosine
similarity is >= TAU are linked (top-K neighbours) and Leiden (CPM objective,
resolution TAU) groups them into near-cliques = canonical conditions. Writes out/canon.csv (text -> canonical id, label) and a
sample of merges for eyeballing (out/canon_samples.md).

usage: python canonicalize.py [tau=0.90]
"""
import json, random, sys
from collections import Counter

import igraph as ig
import leidenalg as la
import numpy as np
import pandas as pd

TAU = float(sys.argv[1]) if len(sys.argv) > 1 else 0.90
K = 15

E = np.load("out/emb_pred.npy").astype(np.float32)
texts = json.load(open("out/emb_pred_texts.json"))
n = len(texts)
src, dst, w = [], [], []
for a in range(0, n, 4096):
    S = E[a:a + 4096] @ E.T
    rows = np.arange(a, min(a + 4096, n))
    S[np.arange(len(rows)), rows] = -1
    idx = np.argpartition(-S, K, axis=1)[:, :K]
    val = np.take_along_axis(S, idx, 1)
    ii, kk = np.nonzero(val >= TAU)
    src += rows[ii].tolist(); dst += idx[ii, kk].tolist(); w += val[ii, kk].tolist()
G = ig.Graph(n=n, edges=list(zip(src, dst)))
G.es["weight"] = w
G.simplify(combine_edges="max")
# CPM: a group must have average pairwise weight > TAU over ALL its pairs (missing edges count 0),
# i.e. near-cliques of mutually similar conditions. Modularity-based Leiden chained topics into
# 1,000-3,000-member "conditions" (e.g. everything about tenancy), which is not a legal condition.
part = la.find_partition(G, la.CPMVertexPartition, weights="weight", resolution_parameter=TAU, seed=42)
cid = np.array(part.membership)

# label each canonical condition by its most frequent predicate name
P = pd.read_csv("out/predicates.csv", keep_default_na=False)
freq = Counter(P.text)
canon = pd.DataFrame(dict(text=texts, canon=cid, freq=[freq[t] for t in texts]))
canon["name"] = [t.split(":")[0] for t in texts]
label = canon.sort_values("freq", ascending=False).groupby("canon").name.first()
canon["label"] = canon.canon.map(label)
canon.to_csv("out/canon.csv", index=False)

sizes = canon.groupby("canon").freq.sum()
P["canon"] = P.text.map(dict(zip(canon.text, canon.canon)))
used_by = P.groupby("canon").node_id.nunique()
csz = canon.groupby("canon").size()
summary = dict(tau=TAU, largest_condition=int(csz.max()), conditions_ge2_variants=int((csz >= 2).sum()), distinct_predicate_texts=n, canonical_conditions=int(cid.max() + 1),
               singletons=int((canon.groupby("canon").size() == 1).sum()),
               canonical_used_by_ge3_issues=int((used_by >= 3).sum()),
               literals_covered_by_ge3_issue_conditions=float(P.canon.map(used_by).ge(3).mean()))
json.dump(summary, open("out/canon_summary.json", "w"), indent=1)
print(json.dumps(summary, indent=1))

rng = random.Random(0)
big = [c for c, s in canon.groupby("canon").size().items() if 3 <= s <= 60]
with open("out/canon_samples.md", "w") as f:
    f.write(f"# Canonical conditions (tau={TAU}) — random samples\n\n")
    for c in rng.sample(big, min(15, len(big))):
        g = canon[canon.canon == c]
        f.write(f"## {label[c]} ({len(g)} variants, {int(used_by.get(c, 0))} issues)\n\n")
        for t in g.text.sample(min(6, len(g)), random_state=0):
            f.write(f"- {t[:220]}\n")
        f.write("\n")
