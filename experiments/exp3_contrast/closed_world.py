"""Re-decide stored IRAC reasoning under a closed-world assumption (a condition the facts
do not establish is treated as FALSE, like an unproven fact) and score newly decided
issues against the court with the same judge as score_reasoning.py.

usage: python closed_world.py <reasoning.json> <rules.jsonl> <out_dir>
"""
import json, os, re, sys
from collections import Counter
from concurrent.futures import ThreadPoolExecutor

from rule_engine import Rule
from score_reasoning import PROMPT
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "embedding_comparison"))
from llm import JUDGE_MODEL, WORKERS, chat   # noqa: E402


def main(rp, rules_path, out_dir):
    R = json.load(open(rp))
    rules = {r["subcommunity"]: r for r in map(json.loads, open(rules_path)) if "error" not in r}
    scored = {x["issue"]: x["label"] for x in json.load(open(os.path.join(out_dir, "reasoning_scored.json")))}
    rows = []
    for a in R:
        open_world = next((x for x in a["analyses"] if x["fires"] is True), None)
        cw = None
        for x in a["analyses"]:
            r = Rule.parse(rules[x["rule_id"]]["rule"])
            vals = {v: (g["value"] if g["value"] is not None else False) for v, g in x["grounding"].items()}
            if r.evaluate(vals) is True:
                cw = x; break
        rows.append(dict(a=a, ow=open_world, cw=cw))
    todo = [r for r in rows if r["cw"] is not None and r["ow"] is None]
    def ask(row):
        a, x = row["a"], row["cw"]; r = rules[x["rule_id"]]
        p = PROMPT.format(issue=a["issue"], question=r["legal_question"], cond=r["rule"]["if"], then=r["rule"]["then"],
                          then_def=r["predicates"].get(r["rule"]["then"], r["definition"]), gold=a["gold_conclusion"])
        for _ in range(4):
            try:
                m = re.search(r"(MATCH|PARTIAL|MISMATCH)", chat([{"role": "user", "content": p}], model=JUDGE_MODEL, max_tokens=1024, timeout=180).upper())
                if m:
                    return m.group(1)
            except Exception:
                pass
    with ThreadPoolExecutor(WORKERS) as ex:
        new = list(ex.map(ask, todo))
    labels_ow = Counter(scored[r["a"]["issue"]] for r in rows if r["ow"] is not None and r["a"]["issue"] in scored)
    labels_new = Counter(v for v in new if v)
    labels_cw = labels_ow + labels_new          # closed world decides everything open world did, plus more
    def rates(c):
        n = sum(c.values())
        return dict(n=n, match=c["MATCH"] / n if n else None, match_or_partial=(c["MATCH"] + c["PARTIAL"]) / n if n else None)
    res = dict(judge=JUDGE_MODEL, issues=len(R),
               open_world=dict(decided_share=sum(r["ow"] is not None for r in rows) / len(R), **rates(labels_ow)),
               closed_world=dict(decided_share=sum(r["cw"] is not None for r in rows) / len(R), **rates(labels_cw)),
               only_decided_by_closed_world=rates(labels_new))
    json.dump(res, open(os.path.join(out_dir, "closed_world_score.json"), "w"), indent=1)
    print(json.dumps(res, indent=1))


if __name__ == "__main__":
    main(*sys.argv[1:4])
