"""Contrast pattern mining inside each co-cluster: which combinations of legal
conditions / statutes separate one outcome direction from the other?

Outcome direction (placeholder until the LLM polarity labels exist): the gold
rule's outcome predicate is marked NEGATIVE if its name negates something
(not, denied, barred, invalid, unavailable, ...) and POSITIVE otherwise. Inside
a co-cluster (issues on related legal questions) this separates e.g.
"exemption_denied" from "exemption_allowed".

Mining (train_fit only): itemsets of size 1-2 over features with support >= 3
in the cluster; Fisher exact test of the itemset vs outcome direction;
Benjamini-Hochberg FDR 0.10 over all tests; keep confidence >= 0.75.
Each surviving pattern becomes a candidate rule
    IF <conditions> THEN outcome direction  (support, confidence, lift, q-value).

Held-out check: on train_val issues assigned to the same co-cluster that contain
the pattern, the rule's predicted direction vs. their actual direction,
compared with simply predicting the cluster's majority direction.

usage: python contrast.py [k=200]
"""
import itertools, json, re, sys
from collections import Counter

import numpy as np
import pandas as pd
from scipy.stats import fisher_exact

K = int(sys.argv[1]) if len(sys.argv) > 1 else 200
NEG = re.compile(r"(^|_)(not|no|non|never|neither|nor|without|lacks?|lacking|cannot|cant|fails?|failed|denied|deny|"
                 r"denial|barred|bar|invalid|invalidated|invalidity|void|voidable|rejected|reject|unavailable|"
                 r"inadmissible|unenforceable|ineligible|unlawful|illegal|unconstitutional|ultra_vires|excluded|"
                 r"untenable|unsustainable|refused|refusal|dismissed|dismissal|quashed|quash|set_aside|"
                 r"disallowed|precluded|abated|lapsed|time_barred|insufficient|unproved|unproven|not_proved)(_|$)")


def direction(then):
    return -1 if NEG.search(then.lower()) else 1


def bh(p):
    p = np.asarray(p); n = len(p)
    if n == 0:
        return p
    order = np.argsort(p); q = np.empty(n)
    q[order] = np.minimum.accumulate((p[order] * n / np.arange(1, n + 1))[::-1])[::-1]
    return np.minimum(q, 1)


iss = pd.DataFrame([json.loads(l) for l in open("out/issues.jsonl")])
iss["dir"] = iss.then.map(direction)
P = pd.read_csv("out/predicates.csv", keep_default_na=False)
canon = pd.read_csv("out/canon.csv", keep_default_na=False)
P["canon"] = P.text.map(dict(zip(canon.text, canon.canon)))
P["feat"] = np.where(P.polarity < 0, "~c", "c") + P.canon.astype(str)
label = canon.groupby("canon").label.first().to_dict()
feats = P.groupby("node_id").feat.apply(set).to_dict()
for _, r in iss.iterrows():
    feats.setdefault(r.node_id, set()).update(f"s:{s}" for s in r.statutes)
iss["feats"] = iss.node_id.map(lambda x: feats.get(x, set()))
if "--hard" not in sys.argv:          # soft-linked conditions from cocluster.py (paraphrases count together)
    soft = json.load(open(f"out/cocluster_k{K}_issue_feats.json"))
    iss["feats"] = iss.node_id.map(lambda x: set(soft.get(x, [])) | feats.get(x, set()))
cc = pd.read_csv(f"out/cocluster_k{K}.csv")
iss = iss.merge(cc[["node_id", "cocluster", "split"]], on="node_id", how="left")
OUTCOME = "kmeans" if "--kmeans" in sys.argv else "llm" if "--llm" in sys.argv else "lexicon"
if OUTCOME == "llm":
    # favourable / unfavourable to the party raising the issue (label_outcomes.py); others dropped
    lab = {j["node_id"]: j["outcome"] for j in map(json.loads, open("out/outcome_labels.jsonl"))}
    iss["dir"] = iss.node_id.map(lambda n: {"FAVOURABLE": 1, "UNFAVOURABLE": -1}.get(lab.get(n)))
    iss = iss.dropna(subset=["dir"])
if OUTCOME == "kmeans":
    # data-driven outcome direction: inside each co-cluster, split the gold outcome predicates
    # into two groups by meaning (2-means on their embeddings, fitted on train_fit only);
    # val issues get the nearer centroid.
    from sklearn.cluster import KMeans
    TE = np.load("out/emb_then.npy").astype(np.float32)
    trow = {t: i for i, t in enumerate(json.load(open("out/emb_then_texts.json")))}
    ttext = iss.then.str.replace("_", " ") + np.where(iss.then_def != "", ": " + iss.then_def, "")
    V = TE[[trow[t] for t in ttext]]
    for c in iss.cocluster.dropna().unique():
        fm = ((iss.cocluster == c) & (iss.split == "fit")).values
        if fm.sum() < 8:
            continue
        km = KMeans(2, n_init=5, random_state=0).fit(V[fm])
        m = (iss.cocluster == c).values
        iss.loc[m, "dir"] = np.where(km.predict(V[m]) == 0, 1, -1)


def name(f):
    if f.startswith("s:"):
        return f"statute[{f[2:]}]"
    neg = f.startswith("~"); c = int(f.lstrip("~c"))
    return ("not " if neg else "") + str(label.get(c, f))


tests = []
for c, g in iss[(iss.split == "fit") & (iss.cocluster >= 0)].groupby("cocluster"):
    n_pos, n_neg = int((g.dir > 0).sum()), int((g.dir < 0).sum())
    if len(g) < 15 or min(n_pos, n_neg) < 4:
        continue
    sup = Counter(f for fs in g.feats for f in fs)
    single = [f for f, s in sup.items() if s >= 3]
    top = [f for f, _ in sorted(((f, sup[f]) for f in single), key=lambda x: -x[1])[:40]]
    itemsets = [(f,) for f in single] + list(itertools.combinations(top, 2))
    for its in itemsets:
        has = g.feats.map(lambda fs: all(f in fs for f in its)).values
        if has.sum() < 3:
            continue
        a, b = int(((g.dir > 0) & has).sum()), int(((g.dir < 0) & has).sum())
        c_, d = n_pos - a, n_neg - b
        p = fisher_exact([[a, b], [c_, d]])[1]
        pred = 1 if a >= b else -1
        conf = max(a, b) / (a + b)
        base = (n_pos if pred > 0 else n_neg) / len(g)
        tests.append(dict(cocluster=int(c), itemset=its, support=a + b, pred=pred, confidence=conf,
                          lift=conf / base, p=p, cluster_size=len(g), cluster_pos=n_pos, cluster_neg=n_neg))

T = pd.DataFrame(tests)
T["q"] = bh(T.p.values)
R = T[(T.q <= 0.10) & (T.confidence >= 0.75)].copy()
# drop pairs that add nothing over a significant single feature with the same prediction
singles = {(r.cocluster, r.itemset[0], r.pred) for r in R.itertuples() if len(r.itemset) == 1}
if len(R):
    R = R[[len(r.itemset) == 1 or not any((r.cocluster, f, r.pred) in singles for f in r.itemset) for r in R.itertuples()]]
R = R.sort_values(["q", "support"], ascending=[True, False]) if len(R) else R

# held-out check on train_val
val = iss[(iss.split == "val") & (iss.cocluster >= 0)]
maj = iss[iss.split == "fit"].groupby("cocluster").dir.agg(lambda s: 1 if (s > 0).mean() >= 0.5 else -1).to_dict()
hits = []
for r in R.itertuples():
    v = val[(val.cocluster == r.cocluster) & val.feats.map(lambda fs: all(f in fs for f in r.itemset))]
    for d in v.dir:
        hits.append(dict(rule_correct=d == r.pred, majority_correct=d == maj[r.cocluster]))
H = pd.DataFrame(hits)

R = R.copy(); R["rule"] = ["IF " + " AND ".join(name(f) for f in r.itemset) + f" THEN {'POSITIVE' if r.pred > 0 else 'NEGATIVE'} outcome"
             for r in R.itertuples()]
R.drop(columns=["itemset"]).to_csv(f"out/contrast_rules_k{K}_{OUTCOME}.csv", index=False)
mixed = iss[iss.split == "fit"].groupby("cocluster").dir.agg(lambda s: min((s > 0).sum(), (s < 0).sum()) >= 4)
summary = dict(k=K, outcome=OUTCOME, soft_features="--hard" not in sys.argv, min_p=float(T.p.min()) if len(T) else None,
               tests_p_below_0_01=int((T.p < 0.01).sum()) if len(T) else 0,
               outcome_label={"lexicon": "negation lexicon on the gold outcome predicate", "kmeans": "2-means on outcome-predicate embeddings per co-cluster", "llm": "LLM: favourable/unfavourable to the party raising the issue"}[OUTCOME],
               fit_negative_share=float((iss[iss.split == "fit"].dir < 0).mean()),
               coclusters_with_both_outcomes=int(mixed.sum()), tests=len(T), rules=len(R),
               rules_single=int((R.rule.str.count(" AND ") == 0).sum()) if len(R) else 0,
               coclusters_with_rules=int(R.cocluster.nunique()) if len(R) else 0,
               median_confidence=float(R.confidence.median()) if len(R) else None,
               median_lift=float(R.lift.median()) if len(R) else None,
               heldout_applications=int(len(H)),
               heldout_rule_accuracy=float(H.rule_correct.mean()) if len(H) else None,
               heldout_majority_accuracy=float(H.majority_correct.mean()) if len(H) else None)
json.dump(summary, open(f"out/contrast_k{K}_{OUTCOME}_summary.json", "w"), indent=1)
# example outcomes of each group per co-cluster (input for review_rules.py)
groups = {}
for c, g in iss[iss.split == "fit"].groupby("cocluster"):
    groups[str(int(c))] = {lab_: g[g.dir == d].then.head(6).str.replace("_", " ").tolist()
                           for d, lab_ in ((1, "POSITIVE"), (-1, "NEGATIVE"))}
json.dump(groups, open(f"out/outcome_groups_k{K}_{OUTCOME}.json", "w"), indent=1)
print(json.dumps(summary, indent=1))
print(R[["cocluster", "support", "confidence", "lift", "q", "rule"]].head(15).to_string(max_colwidth=140))
