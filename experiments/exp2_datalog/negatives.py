"""Near-domain negatives for rule induction (fit split only; val stays untouched).

For each pilot community c, take fit-split issues from OTHER communities (or residuals) whose highest
cosine similarity to c's issues is >= 0.85, up to N per community (most similar first). Extract realistic
Pass B facts (IRAC + judgment opening) for c's predicates. induce.py then forbids induced clauses from
matching any of them unless the original (certified) clause already did.

usage: python negatives.py <out_dir> [model] [per_community]
"""
import hashlib, json, os, sys
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
EC = os.path.join(HERE, "..", "embedding_comparison")
sys.path.insert(0, HERE); sys.path.insert(0, EC)
import addons as A                     # noqa: E402
import pipeline as P                   # noqa: E402
from fix_failures import ask           # noqa: E402
from llm import WORKERS                # noqa: E402
from load_data import load_emb, load_train   # noqa: E402


def main(out, model, n):
    comp, recs, _, _ = A.load(out)
    comp = dict(comp); comp.update(json.load(open(os.path.join(out, "compiled_iter2.json"))))
    reg = json.load(open(os.path.join(out, "predicate_registry_v2.json")))["predicates"]
    comms = sorted({v["community"] for v in recs.values()}, key=int)
    nd = os.path.join(out, "negatives"); os.makedirs(nd, exist_ok=True)
    df = load_train().reset_index(drop=True)
    E = load_emb("gemini-001").astype(np.float32); E /= np.linalg.norm(E, axis=1, keepdims=True)
    asg = pd.read_csv(os.path.join(EC, "out", "graph_gemini-001_0.9_fit", "assignments.csv"), dtype=str).set_index("node_id")
    split = asg.loc[df.node_id, "split"].values; comm = asg.loc[df.node_id, "community"].values
    cand = np.where((split == "fit") & ~np.isin(comm, comms))[0]
    N, raw = {}, {}
    for c in comms:
        m = (E[cand] @ E[np.where((split == "fit") & (comm == c))[0]].T).max(1)
        order = np.argsort(-m)
        for i in cand[order][m[order] >= 0.85][:n]:
            doc, k = df.doc_id[i], int(df.issue_no[i])
            rid = f"{doc}::issue_{k - 1}"
            if rid in recs or rid in N:
                continue
            if doc not in raw:
                raw[doc] = json.load(open(os.path.join(P.DATA, "train", f"{doc}.json")))["issues"]
            N[rid] = dict(case=f"c{doc}", irac=f"i{k - 1}", community=c, doc=doc, spans=P.record_spans(raw[doc][k - 1]))
    print(f"negatives: {len(N)}", dict(pd.Series([v['community'] for v in N.values()]).value_counts()), flush=True)
    open(os.path.join(nd, "docs.txt"), "w").write("\n".join(sorted({v["doc"] for v in N.values()})) + "\n")
    os.system(f"{sys.executable} {os.path.join(HERE, '..', 'exp3_contrast', 'fetch_judgments.py')} --docs {nd}/docs.txt > {nd}/fetch.log 2>&1")
    cpreds = defaultdict(set)
    for x in comp.values():
        cpreds.setdefault(x["community"], set()).update(p for r in x["clauses"] for p, _, _ in r)

    SC = P.CH.scoped_preds(comp, list(N), {r: v["community"] for r, v in N.items()})
    def pb(rid):
        preds = SC[rid]
        key = hashlib.md5(json.dumps(preds).encode()).hexdigest()[:8]
        path = os.path.join(nd, "facts", f"{P.pl_atom(rid)}_{key}.json")
        spans = {k: v for k, v in N[rid]["spans"].items() if k != "CONCLUSION"}
        spans.update(A.judgment_spans(N[rid]["doc"], "", False))
        if os.path.exists(path):
            return rid, spans, json.load(open(path))
        r = {p: {"roles": reg[p]["roles"], "types": reg[p]["types"], "meaning": reg[p]["meaning"]} for p in preds}
        block = f"RECORD {rid}\n" + "\n".join(f"  [{k}] {v}" for k, v in spans.items())
        res = ask(model, P.PB_SYSTEM, f"PINNED REGISTRY irac_registry_v2 (arguments after Case, IRAC):\n{json.dumps(r)}\n\n"
                  f"{block[:30000]}\n\n" + P.PB_FORMAT.format(), 6000)
        os.makedirs(os.path.dirname(path), exist_ok=True); json.dump(res, open(path, "w"), indent=1)
        return rid, spans, res
    N = {r: v for r, v in N.items() if cpreds[v["community"]]}       # communities without rules need no negatives
    with ThreadPoolExecutor(WORKERS) as ex:
        outs = list(ex.map(pb, sorted(N)))
    facts = []
    for rid, spans, res in outs:
        for f in res.get("facts", []) if isinstance(res, dict) else []:
            p = P.pl_atom(f.get("predicate"))
            if p in reg and len(f.get("args", [])) == len(reg[p]["roles"]) and f.get("value") in ("TRUE", "FALSE") \
                    and P.quote_ok(spans, f.get("span_id"), f.get("quote")):
                facts.append(dict(rid=rid, pred=p, args=[P.pl_atom(a) for a in f["args"]], value=f["value"],
                                  span=f["span_id"], quote=f["quote"]))
    json.dump(dict(records={r: dict(v, spans=None) for r, v in N.items()}, facts=facts),
              open(os.path.join(nd, "negatives.json"), "w"), indent=1)
    print(f"negative facts: {len(facts)} on {len({f['rid'] for f in facts})} records")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else "aws/claude5_5_sonnet",
         int(sys.argv[3]) if len(sys.argv) > 3 else 80)
