"""Score issue-level IRAC reasoning (reason.py output) against the court's conclusion.

For each held-out issue: the system DECIDES if one of its top-k rules fires (the
first firing rule gives the conclusion); otherwise it ABSTAINS (conditional on
unknown facts, or no rule applies). A judge compares decided conclusions with the
court's actual conclusion: MATCH / PARTIAL / MISMATCH.

usage: python score_reasoning.py <reasoning.json> <rules.jsonl> [out_dir]
"""
import json, os, re, sys
from collections import Counter
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "embedding_comparison"))
from llm import JUDGE_MODEL, WORKERS, chat   # noqa: E402

PROMPT = """A system applied a generalised legal rule to a held-out Supreme Court of India issue.

ISSUE: {issue}

RULE APPLIED: {question}
IF {cond} THEN {then}
Meaning of the conclusion: {then_def}

COURT'S ACTUAL CONCLUSION: {gold}

Does the rule's conclusion agree with the court's conclusion on this issue?
MATCH = same outcome; PARTIAL = right direction but incomplete or partly different; MISMATCH = different outcome.
Answer with exactly one word: MATCH, PARTIAL or MISMATCH."""


def main(reasoning_path, rules_path, out_dir=None):
    out_dir = out_dir or os.path.dirname(reasoning_path)
    R = json.load(open(reasoning_path))
    rules = {r["subcommunity"]: r for r in map(json.loads, open(rules_path)) if "error" not in r}
    jobs = []
    for k, a in enumerate(R):
        fired = [x for x in a["analyses"] if x["fires"] is True]
        if fired:
            x = fired[0]; r = rules[x["rule_id"]]
            jobs.append((k, PROMPT.format(issue=a["issue"], question=r["legal_question"], cond=r["rule"]["if"],
                                          then=r["rule"]["then"], then_def=r["predicates"].get(r["rule"]["then"], r["definition"]),
                                          gold=a["gold_conclusion"])))

    def ask(p):
        for _ in range(4):
            try:
                m = re.search(r"(MATCH|PARTIAL|MISMATCH)", chat([{"role": "user", "content": p}], model=JUDGE_MODEL,
                                                                 max_tokens=1024, timeout=180).upper())
                if m:
                    return m.group(1)
            except Exception:
                pass
        return None

    with ThreadPoolExecutor(WORKERS) as ex:
        labels = list(ex.map(ask, [p for _, p in jobs]))
    by = dict(zip([k for k, _ in jobs], labels))
    status = Counter()
    for k, a in enumerate(R):
        f = [x["fires"] for x in a["analyses"]]
        status["decided" if k in by else "conditional" if any(v is None for v in f) else "no_rule_applies"] += 1
    g = Counter(v for v in labels if v)
    n = sum(g.values())
    summary = dict(judge=JUDGE_MODEL, issues=len(R), **{f"{s}_share": status[s] / len(R) for s in status},
                   decided_scored=n, match=g["MATCH"] / n if n else None,
                   match_or_partial=(g["MATCH"] + g["PARTIAL"]) / n if n else None, mismatch=g["MISMATCH"] / n if n else None,
                   unknown_condition_share=sum(1 for a in R for x in a["analyses"] for v in x["grounding"].values() if v["value"] is None)
                   / max(1, sum(len(x["grounding"]) for a in R for x in a["analyses"])))
    stem = os.path.splitext(os.path.basename(reasoning_path))[0]          # reasoning / reasoning_judgment
    json.dump(summary, open(os.path.join(out_dir, f"{stem}_score.json"), "w"), indent=1)
    json.dump([dict(issue=R[k]["issue"], gold=R[k]["gold_conclusion"], label=by[k]) for k in by],
              open(os.path.join(out_dir, f"{stem}_scored.json"), "w"), indent=1)
    print(json.dumps(summary, indent=1))


if __name__ == "__main__":
    main(*sys.argv[1:4])
