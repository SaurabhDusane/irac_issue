"""Held-out check of Boolean fact patterns vs Exp 2 embedding retrieval.

For a random sample of validation cases that a fact pattern matched, one judge compares (a) the
rule chosen by the pattern and (b) the rule chosen by embedding retrieval (Exp 2 top-1) with the
case's own gold rule: SAME_POINT / RELATED / DIFFERENT (prompt from validate.py).

usage: python val_compare.py <rules.jsonl> <val_results.csv> <out_dir> [n=300]
"""
import json, os, random, re, sys
from collections import Counter
from concurrent.futures import ThreadPoolExecutor

import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "embedding_comparison"))
from llm import JUDGE_MODEL, WORKERS, chat        # noqa: E402
from load_data import DATA, load_train            # noqa: E402
from validate import MATCH                        # noqa: E402


def main(rules_path, val_results, out_dir, n=300):
    rules = {r["subcommunity"]: r for r in map(json.loads, open(rules_path)) if "error" not in r}
    A = pd.read_csv(os.path.join(out_dir, "val_pattern_assignment.csv"), dtype=str)
    V = pd.read_csv(val_results, dtype={"top1_rule": str})
    A = A.merge(V[["node_id", "top1_rule", "top1_sim"]], on="node_id", how="left")
    covered = A[A.pattern_rule.notna()]
    sample = covered.sample(min(n, len(covered)), random_state=0)
    df = load_train().set_index("node_id")

    def gold(node):
        r = df.loc[node]
        return json.load(open(os.path.join(DATA, "train", f"{r.doc_id}.json")))["issues"][int(r.issue_no) - 1]

    def judge(node, rid):
        g, r = gold(node), rules[rid]
        p = MATCH.format(issue=g["legal_issue"], principle=g.get("legal_principle"), gif=g["rule"]["if"],
                         gthen=g["rule"]["then"], question=r["legal_question"], rif=r["rule"]["if"],
                         rthen=r["rule"]["then"], definition=r["definition"])
        for _ in range(4):
            try:
                m = re.search(r"(SAME_POINT|RELATED|DIFFERENT)", chat([{"role": "user", "content": p}],
                                                                   model=JUDGE_MODEL, max_tokens=1024, timeout=180).upper())
                if m:
                    return m.group(1)
            except Exception:
                pass

    jobs = [(r.node_id, r.pattern_rule) for r in sample.itertuples()] + \
           [(r.node_id, r.top1_rule) for r in sample.itertuples() if r.top1_rule != r.pattern_rule]
    with ThreadPoolExecutor(WORKERS) as ex:
        lab = dict(zip(jobs, ex.map(lambda j: judge(*j), jobs)))
    rows = []
    for r in sample.itertuples():
        pl = lab[(r.node_id, r.pattern_rule)]
        el = pl if r.top1_rule == r.pattern_rule else lab[(r.node_id, r.top1_rule)]
        rows.append(dict(node_id=r.node_id, pattern_rule=r.pattern_rule, embedding_rule=r.top1_rule,
                         same_rule=r.top1_rule == r.pattern_rule, pattern_label=pl, embedding_label=el,
                         rationale=r.rationale))
    T = pd.DataFrame(rows)
    T.to_csv(os.path.join(out_dir, "val_compare.csv"), index=False)

    def rate(col):
        c = Counter(T[col].dropna()); k = sum(c.values())
        return dict(same_point=c["SAME_POINT"] / k, same_or_related=(c["SAME_POINT"] + c["RELATED"]) / k, n=k)
    res = dict(judge=JUDGE_MODEL, validation_cases=len(A), matched_by_a_pattern=len(covered),
               coverage=len(covered) / len(A), sample=len(T), same_rule_as_embedding=float(T.same_rule.mean()),
               fact_pattern=rate("pattern_label"), embedding_top1=rate("embedding_label"))
    json.dump(res, open(os.path.join(out_dir, "val_compare_summary.json"), "w"), indent=1)
    print(json.dumps(res, indent=1))


if __name__ == "__main__":
    a = sys.argv[1:]
    main(*a[:3], *(int(x) for x in a[3:4]))
