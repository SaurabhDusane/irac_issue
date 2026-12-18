"""Hybrid assignment: keep the deterministic Boolean-pattern match as a filter (which rules CAN apply),
rank the matching rules by embedding similarity to the case, and judge on the same 300-case sample.

usage: python hybrid.py <rules.jsonl> <out_dir>
"""
import json, os, re, sys
from collections import Counter
from concurrent.futures import ThreadPoolExecutor

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "embedding_comparison"))
from llm import JUDGE_MODEL, WORKERS, chat              # noqa: E402
from load_data import load_emb, load_train              # noqa: E402
from make_split import val_cases                        # noqa: E402
from patterns import Matcher, case_text                 # noqa: E402
from val_compare import MATCH                           # noqa: E402
from load_data import DATA                              # noqa: E402


def main(rules_path, out_dir):
    rules = {r["subcommunity"]: r for r in map(json.loads, open(rules_path)) if "error" not in r}
    P = {x["rule"]: x for x in map(json.loads, open(os.path.join(out_dir, "patterns.jsonl")))}
    df = load_train(); E = load_emb("gemini-001")
    row = {n: i for i, n in enumerate(df.node_id)}
    is_val = df.doc_id.isin(val_cases()).values
    cent = {}
    for rid, r in rules.items():
        m = [row[n] for n in r.get("covered_members", []) if n in row and not is_val[row[n]]]
        if m:
            v = E[m].mean(0); cent[rid] = v / np.linalg.norm(v)
    raw = {}
    def rec(i):
        d = df.doc_id[i]
        if d not in raw:
            raw[d] = json.load(open(os.path.join(DATA, "train", f"{d}.json")))["issues"]
        return raw[d][df.issue_no[i] - 1]
    T = pd.read_csv(os.path.join(out_dir, "val_compare.csv"), dtype=str)
    idx = [row[n] for n in T.node_id]
    M = Matcher([case_text(rec(i)) for i in idx])
    match = {k: set() for k in range(len(idx))}
    for rid, x in P.items():
        for k in M.pattern(x["final"]["pattern"]):
            match[k].add(rid)
    hyb = []
    for k, i in enumerate(idx):
        cand = [rid for rid in match[k] if rid in cent]
        hyb.append(max(cand, key=lambda rid: float(cent[rid] @ E[i])) if cand else None)
    T["hybrid_rule"] = hyb
    known = {(r.node_id, r.pattern_rule): r.pattern_label for r in T.itertuples()}
    known.update({(r.node_id, r.embedding_rule): r.embedding_label for r in T.itertuples()})
    def judge(node, rid):
        if (node, rid) in known:
            return known[(node, rid)]
        r = df.set_index("node_id").loc[node]
        g = json.load(open(os.path.join(DATA, "train", f"{r.doc_id}.json")))["issues"][int(r.issue_no) - 1]
        ru = rules[rid]
        p = MATCH.format(issue=g["legal_issue"], principle=g.get("legal_principle"), gif=g["rule"]["if"], gthen=g["rule"]["then"],
                         question=ru["legal_question"], rif=ru["rule"]["if"], rthen=ru["rule"]["then"], definition=ru["definition"])
        for _ in range(4):
            try:
                m = re.search(r"(SAME_POINT|RELATED|DIFFERENT)", chat([{"role": "user", "content": p}], model=JUDGE_MODEL, max_tokens=1024, timeout=180).upper())
                if m:
                    return m.group(1)
            except Exception:
                pass
    with ThreadPoolExecutor(WORKERS) as ex:
        T["hybrid_label"] = list(ex.map(lambda a: judge(*a) if a[1] else None, zip(T.node_id, T.hybrid_rule)))
    T.to_csv(os.path.join(out_dir, "val_compare.csv"), index=False)
    def rate(col):
        c = Counter(T[col].dropna()); k = sum(c.values())
        return dict(same_point=c["SAME_POINT"] / k, same_or_related=(c["SAME_POINT"] + c["RELATED"]) / k, n=k)
    res = json.load(open(os.path.join(out_dir, "val_compare_summary.json")))
    res["hybrid_pattern_filter_embedding_rank"] = rate("hybrid_label")
    res["hybrid_same_rule_as_embedding"] = float((T.hybrid_rule == T.embedding_rule).mean())
    json.dump(res, open(os.path.join(out_dir, "val_compare_summary.json"), "w"), indent=1)
    print(json.dumps(res, indent=1))


if __name__ == "__main__":
    main(*sys.argv[1:3])
