"""Flatten the gold train IRAC rules into issue and predicate tables.

out/issues.jsonl     one line per issue: node_id, doc_id, legal_issue, if, then, literals {pred: +1/-1/0}, statutes
out/predicates.csv   one row per (issue, predicate): node_id, name, definition, polarity, text (for embedding)
"""
import json, os, sys
import pandas as pd
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "embedding_comparison"))
from load_data import load_train, DATA          # noqa: E402
from analyze import acts_of                      # noqa: E402
from rule_engine import Rule, RuleError          # noqa: E402

os.makedirs("out", exist_ok=True)
df = load_train()
raw = {}
rows, prows, failed = [], [], 0
for _, r in df.iterrows():
    if r.doc_id not in raw:
        raw[r.doc_id] = json.load(open(os.path.join(DATA, "train", f"{r.doc_id}.json")))["issues"]
    iss = raw[r.doc_id][r.issue_no - 1]
    try:
        rule = Rule.parse(iss["rule"]); lit = rule.literals(); cond = rule.src
    except RuleError:
        failed += 1; lit = {}; cond = None
    P = iss.get("predicates") or {}
    rows.append(dict(node_id=r.node_id, doc_id=r.doc_id, legal_issue=r.legal_issue, cond=cond,
                     then=iss["rule"]["then"], then_def=P.get(iss["rule"]["then"], ""), literals=lit,
                     conclusion=iss.get("conclusion", ""), statutes=sorted(acts_of(r.legal_principle))))
    for name, pol in lit.items():
        d = P.get(name, "")
        prows.append(dict(node_id=r.node_id, name=name, definition=d, polarity=pol,
                          text=name.replace("_", " ") + (": " + d if d else "")))
with open("out/issues.jsonl", "w") as f:
    for x in rows:
        f.write(json.dumps(x) + "\n")
pd.DataFrame(prows).to_csv("out/predicates.csv", index=False)
print(f"issues {len(rows)} (unparsable {failed}); condition predicates {len(prows)}; "
      f"negated {sum(p['polarity'] < 0 for p in prows)}")
