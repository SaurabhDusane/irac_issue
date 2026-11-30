"""LLM review of mined contrast rules: is the pattern a DECIDING legal condition,
only a TOPICAL marker of a sub-question, or WRONG? Rewrites deciding patterns as
an executable if/then rule.

Input:  out/contrast_rules_k<K>_<outcome>.csv  (+ co-cluster outcome examples)
Output: out/rule_review_k<K>_<outcome>.jsonl and a markdown summary

usage: python review_rules.py [k=200] [outcome=kmeans]
"""
import json, os, sys, threading
from concurrent.futures import ThreadPoolExecutor

import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "embedding_comparison"))
from generalize import parse                  # noqa: E402
from llm import JUDGE_MODEL, WORKERS, chat    # noqa: E402

PROMPT = """A pattern mined from Supreme Court of India decisions on related legal issues.

PATTERN: {rule}
(support {support} decisions, confidence {confidence:.2f})

Outcomes in the "{pred}" group of this cluster look like:
{pos}
Outcomes in the other group look like:
{neg}

Classify the pattern:
DECIDING = the condition(s) are a legally meaningful reason why courts reach the {pred} outcome
TOPICAL = the condition only identifies a kind of case / sub-question, not a reason for the outcome
WRONG = the association contradicts the law or is an artefact

If DECIDING, restate it as an executable rule over snake_case predicates, with each predicate defined.
Return ONLY JSON: {{"verdict": "DECIDING|TOPICAL|WRONG", "reason": "one sentence",
 "rule": {{"if": "...", "then": "..."}} or null, "predicates": {{"name": "definition"}} or null}}"""


def main(k=200, outcome="kmeans"):
    R = pd.read_csv(os.path.join(HERE, "out", f"contrast_rules_k{k}_{outcome}.csv"))
    ex = json.load(open(os.path.join(HERE, "out", f"outcome_groups_k{k}_{outcome}.json")))
    path = os.path.join(HERE, "out", f"rule_review_k{k}_{outcome}.jsonl")
    done = set()
    if os.path.exists(path):
        done = {json.loads(l)["pattern"] for l in open(path)}
    lock = threading.Lock()

    def one(r):
        if r.rule in done:            # r.rule = the mined pattern text
            return
        g = ex[str(r.cocluster)]
        pred = "POSITIVE" if r.pred > 0 else "NEGATIVE"
        same, other = (g["POSITIVE"], g["NEGATIVE"]) if r.pred > 0 else (g["NEGATIVE"], g["POSITIVE"])
        p = PROMPT.format(rule=r.rule, support=r.support, confidence=r.confidence, pred=pred,
                          pos="\n".join(f"- {x}" for x in same), neg="\n".join(f"- {x}" for x in other))
        for _ in range(3):
            try:
                out = parse(chat([{"role": "user", "content": p}], model=JUDGE_MODEL, max_tokens=4096, timeout=300))
                if out.get("verdict") in ("DECIDING", "TOPICAL", "WRONG"):
                    with lock, open(path, "a") as f:
                        f.write(json.dumps(dict(pattern=r.rule, cocluster=int(r.cocluster), support=int(r.support),
                                                confidence=float(r.confidence), verdict=out["verdict"],
                                                reason=out.get("reason"), executable_rule=out.get("rule"),
                                                predicates=out.get("predicates"))) + "\n")
                    return
            except Exception:
                pass

    with ThreadPoolExecutor(WORKERS) as pool:
        list(pool.map(one, list(R.itertuples())))
    if not os.path.exists(path) or os.path.getsize(path) == 0:
        print("no reviews written"); return
    rev = pd.read_json(path, lines=True)
    print(rev.verdict.value_counts().to_string())
    with open(os.path.join(HERE, "out", f"rule_review_k{k}_{outcome}.md"), "w") as f:
        f.write(f"# Contrast-rule review ({JUDGE_MODEL})\n\n" + "\n".join(f"- {k}: {v}" for k, v in rev.verdict.value_counts().items()) + "\n\n")
        for v in ("DECIDING", "TOPICAL", "WRONG"):
            f.write(f"## {v}\n\n")
            for r in rev[rev.verdict == v].itertuples():
                f.write(f"- {r.pattern} (n={r.support}, conf {r.confidence:.2f}) — {r.reason}\n")
                if v == "DECIDING" and isinstance(r.executable_rule, dict):
                    f.write(f"  - executable: IF `{r.executable_rule.get('if')}` THEN `{r.executable_rule.get('then')}`\n")
            f.write("\n")


if __name__ == "__main__":
    a = sys.argv[1:]
    main(*(int(x) for x in a[:1]), *a[1:2])
