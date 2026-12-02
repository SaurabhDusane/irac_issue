"""Issue-level IRAC reasoning for a new case with executable rules.

For one legal issue + its material facts:
  1. RULE: retrieve the k most relevant generalised rules (cosine to each rule's
     cluster centroid, same embedding model as the clusters).
  2. APPLICATION: an LLM grounds every predicate of each rule on the facts
     (TRUE / FALSE / UNKNOWN + the fact it relies on). The rule is then
     evaluated by code (rule_engine), not by the LLM, so the step is checkable.
  3. CONCLUSION: fires / does not fire / conditional on unknown facts, with the
     counterfactual flips that would change it and the UNKNOWN predicates that
     decide it (= unresolved factual questions).
  4. ARGUMENTS: for the side the rule favours, the satisfied conditions; for the
     other side, the conditions it can contest (flips) and the rule's exceptions.

usage (graph dir with rules.jsonl + assignments.csv, e.g. from the Sol run):
  python reason.py <graph_dir> --val N [--judgment] [--tag T]
        N held-out train_val issues (gold facts + gold conclusion for comparison); --judgment also
        grounds conditions on the opening of the judgment (needs fetch_judgments.py); output
        out/reasoning[_T].json / .md (T defaults to "judgment" with --judgment)
  python reason.py <graph_dir> --issue "<issue text>" --facts "<fact 1>|<fact 2>"
"""
import json, os, random, re, sys

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "embedding_comparison"))
from generalize import parse                 # noqa: E402
from llm import GEN_MODEL, WORKERS, chat, embed   # noqa: E402
from load_data import DATA, load_emb, load_train  # noqa: E402
from rule_engine import Rule, RuleError      # noqa: E402

GROUND = """Decide which conditions are established by the facts of a case.

FACTS:
{facts}
{extra}
CONDITIONS:
{conds}

For each condition answer TRUE (the facts establish it), FALSE (the facts establish the opposite)
or UNKNOWN (the facts do not say). Quote or paraphrase the fact you rely on.
Return ONLY JSON: {{"<condition name>": {{"value": "TRUE|FALSE|UNKNOWN", "evidence": "..."}} , ...}}"""


def opening_of(doc_id):
    """Opening of the judgment (header, history, facts, arguments): first 30% of the text,
    at most 12k characters; empty if fetch_judgments.py has not downloaded it."""
    p = os.path.join(HERE, "out", "judgments", f"{doc_id}.txt")
    if not os.path.exists(p):
        return ""
    t = open(p).read()
    return t[:min(12000, max(3000, int(0.3 * len(t))))]


def ground(rule_obj, rule_json, facts, opening=""):
    conds = "\n".join(f"- {v}: {rule_json['predicates'].get(v, v.replace('_', ' '))}" for v in rule_obj.variables())
    for _ in range(3):
        try:
            extra = f"\nOPENING OF THE JUDGMENT:\n{opening}\n" if opening else ""
            out = parse(chat([{"role": "user", "content": GROUND.format(facts="\n".join(f"- {f}" for f in facts), extra=extra, conds=conds)}],
                             max_tokens=4096))
            vals, ev = {}, {}
            for v in rule_obj.variables():
                x = out.get(v, {}); val = str(x.get("value", "UNKNOWN")).upper()
                vals[v] = True if val == "TRUE" else False if val == "FALSE" else None
                ev[v] = x.get("evidence")
            return vals, ev
        except Exception:
            pass
    return {v: None for v in rule_obj.variables()}, {}


def analyse(issue, facts, rules, C, issue_vec, k=3, opening=""):
    sims = C @ issue_vec
    out = []
    for ri in np.argsort(-sims)[:k]:
        rj = rules[ri]
        try:
            r = Rule.parse(rj["rule"])
        except RuleError:
            continue
        vals, ev = ground(r, rj, facts, opening)
        res = r.evaluate(vals)
        unknown = [v for v in r.variables() if vals.get(v) is None]
        deciding = [v for v in unknown if r.evaluate({**vals, v: True}) != r.evaluate({**vals, v: False})] if res is None else []
        satisfied = [v for v in r.variables() if vals.get(v) is not None and vals[v] == (r.literals().get(v, 1) >= 0)]
        contestable = r.counterfactuals(vals) if res is not None else []
        out.append(dict(
            rule_id=rj["subcommunity"], similarity=float(sims[ri]), question=rj["legal_question"],
            rule=f"IF {rj['rule']['if']} THEN {rj['rule']['then']}", grounding={v: dict(value=vals[v], evidence=ev.get(v)) for v in r.variables()},
            fires=res, conclusion=(rj["rule"]["then"] if res else "rule does not apply" if res is False else "conditional"),
            unresolved_questions=[rj["predicates"].get(v, v) for v in deciding],
            counterfactual_flips=contestable,
            argument_for=[rj["predicates"].get(v, v) for v in satisfied],
            argument_against=[f"contest: {rj['predicates'].get(v, v)}" for flip in contestable for v in flip]
                             + [f"exception: {x}" for x in rj.get("exceptions_or_limits") or []],
            trace=r.explain(vals)))
    return dict(issue=issue, facts=facts, analyses=out)


def to_markdown(a, gold=None):
    lines = [f"### Issue\n{a['issue']}\n"]
    for x in a["analyses"]:
        lines += [f"**Rule** ({x['rule_id']}, sim {x['similarity']:.3f}): {x['question']}", f"`{x['rule']}`", "",
                  "**Application**", "```", x["trace"], "```",
                  f"**Conclusion:** {x['conclusion']}"]
        if x["unresolved_questions"]:
            lines.append("Unresolved: " + "; ".join(x["unresolved_questions"]))
        if x["counterfactual_flips"]:
            lines.append("Would change if: " + "; ".join(" + ".join(f) for f in x["counterfactual_flips"]))
        lines.append("")
    if gold:
        lines.append(f"**Court's actual conclusion:** {gold}\n")
    return "\n".join(lines)


def load_rules(graph_dir, key="gemini-001"):
    rules = [r for r in map(json.loads, open(f"{graph_dir}/rules.jsonl")) if "error" not in r]
    asg = pd.read_csv(f"{graph_dir}/assignments.csv", dtype={"subcommunity": str})
    E = load_emb(key)
    fit = (asg.split != "val").values if "split" in asg else np.ones(len(asg), bool)
    C, kept = [], []
    for r in rules:
        m = (asg.subcommunity.values == r["subcommunity"]) & fit
        if not m.any():                      # every member is held out: no train_fit evidence for this rule
            continue
        v = E[m].mean(0); C.append(v / np.linalg.norm(v)); kept.append(r)
    return kept, np.array(C), E


def main(argv):
    graph_dir = argv[0]
    rules, C, E = load_rules(graph_dir)
    results, md = [], []
    use_judgment = "--judgment" in argv
    tag = argv[argv.index("--tag") + 1] if "--tag" in argv else ("judgment" if use_judgment else "")
    if "--val" in argv:
        n = int(argv[argv.index("--val") + 1])
        df = load_train()
        asg = pd.read_csv(f"{graph_dir}/assignments.csv", dtype={"subcommunity": str})
        val_rows = np.nonzero((asg.split == "val").values)[0]
        picks = random.Random(0).sample(val_rows.tolist(), min(n, len(val_rows)))

        def one(i):
            g = json.load(open(os.path.join(DATA, "train", f"{df.doc_id[i]}.json")))["issues"][df.issue_no[i] - 1]
            a = analyse(g["legal_issue"], g.get("material_facts") or [], rules, C, E[i],
                        opening=opening_of(df.doc_id[i]) if use_judgment else "")
            a["node_id"] = df.node_id[i]; a["gold_conclusion"] = g.get("conclusion")
            return a
        from concurrent.futures import ThreadPoolExecutor
        with ThreadPoolExecutor(WORKERS) as ex:
            results = list(ex.map(one, picks))
        md = [to_markdown(a, a["gold_conclusion"]) for a in results]
    else:
        issue = argv[argv.index("--issue") + 1]
        facts = argv[argv.index("--facts") + 1].split("|") if "--facts" in argv else []
        vec = embed([issue], "gcp-deepmind/gemini-embedding-001")[0]
        a = analyse(issue, facts, rules, C, vec); results.append(a); md.append(to_markdown(a))
    os.makedirs(os.path.join(HERE, "out"), exist_ok=True)
    suffix = f"_{tag}" if tag else ""
    json.dump(results, open(os.path.join(HERE, "out", f"reasoning{suffix}.json"), "w"), indent=1)
    open(os.path.join(HERE, "out", f"reasoning{suffix}.md"), "w").write(f"# Issue-level IRAC reasoning (generator: {GEN_MODEL})\n\n" + "\n---\n".join(md))
    print("\n---\n".join(md[:2]))


if __name__ == "__main__":
    main(sys.argv[1:])
