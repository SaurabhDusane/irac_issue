"""Two-sided reading of one-sided rules: when the top-1 rule does NOT fire under the
closed-world assumption, predict the OPPOSITE of its conclusion (the conditions for
outcome X are not shown, so X does not follow) and score it against the court.

usage: python negation_as_failure.py <reasoning.json> <rules.jsonl> <out_dir>
"""
import json, os, re, sys
from collections import Counter
from concurrent.futures import ThreadPoolExecutor

from rule_engine import Rule
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "embedding_comparison"))
from llm import JUDGE_MODEL, WORKERS, chat   # noqa: E402

PROMPT = """A system applied a generalised legal rule to a held-out Supreme Court of India issue and found that
the rule's conditions are NOT established on the facts, so it predicts that the rule's conclusion does NOT follow.

ISSUE: {issue}

RULE: {question}
IF {cond} THEN {then}
Meaning of the rule's conclusion: {then_def}
Conditions not established: {missing}

SYSTEM'S PREDICTION: NOT ({then})

COURT'S ACTUAL CONCLUSION: {gold}

Does the court's conclusion agree with the system's prediction that the rule's conclusion does not follow?
MATCH = the court reached the opposite of the rule's conclusion; PARTIAL = partly; MISMATCH = the court reached the rule's conclusion anyway;
NOT_COMPARABLE = the rule is about a different question than the court decided.
Answer with exactly one word: MATCH, PARTIAL, MISMATCH or NOT_COMPARABLE."""


def main(rp, rules_path, out_dir):
    R = json.load(open(rp))
    rules = {r["subcommunity"]: r for r in map(json.loads, open(rules_path)) if "error" not in r}
    jobs = []
    for a in R:
        fired = False
        for x in a["analyses"]:
            r = Rule.parse(rules[x["rule_id"]]["rule"])
            vals = {v: (g["value"] if g["value"] is not None else False) for v, g in x["grounding"].items()}
            if r.evaluate(vals) is True:
                fired = True; break
        if fired or not a["analyses"]:
            continue
        x = a["analyses"][0]; rj = rules[x["rule_id"]]; r = Rule.parse(rj["rule"]); lit = r.literals()
        missing = [rj["predicates"].get(v, v) for v, g in x["grounding"].items()
                   if (g["value"] is None and lit.get(v, 1) > 0) or (g["value"] is not None and g["value"] != (lit.get(v, 1) >= 0))]
        jobs.append(PROMPT.format(issue=a["issue"], question=rj["legal_question"], cond=rj["rule"]["if"], then=rj["rule"]["then"],
                                  then_def=rj["predicates"].get(rj["rule"]["then"], rj["definition"]),
                                  missing="; ".join(missing[:6]) or "(see rule)", gold=a["gold_conclusion"]))

    def ask(p):
        for _ in range(4):
            try:
                m = re.search(r"(NOT_COMPARABLE|MISMATCH|MATCH|PARTIAL)", chat([{"role": "user", "content": p}], model=JUDGE_MODEL, max_tokens=1024, timeout=180).upper())
                if m:
                    return m.group(1)
            except Exception:
                pass
    with ThreadPoolExecutor(WORKERS) as ex:
        labels = Counter(v for v in ex.map(ask, jobs) if v)
    n = sum(labels.values()); comp = n - labels["NOT_COMPARABLE"]
    res = dict(judge=JUDGE_MODEL, issues_not_fired=len(jobs), labels=dict(labels),
               not_comparable_share=labels["NOT_COMPARABLE"] / n if n else None,
               match_of_comparable=labels["MATCH"] / comp if comp else None,
               match_or_partial_of_comparable=(labels["MATCH"] + labels["PARTIAL"]) / comp if comp else None)
    json.dump(res, open(os.path.join(out_dir, "negation_as_failure_score.json"), "w"), indent=1)
    print(json.dumps(res, indent=1))


if __name__ == "__main__":
    main(*sys.argv[1:4])
