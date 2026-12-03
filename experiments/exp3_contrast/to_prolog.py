"""Lower generalised rules + grounded conditions into Prolog, run them in SWI-Prolog, and
check that Prolog derives exactly what our Python rule engine derives.

Each rule becomes a clause over a case argument, in the style of the teaching example:
    % Q: <legal question>      THEN: <meaning of the conclusion>
    fires('12.3/0', Case) :- c_deed_authenticated(Case), ( c_a(Case) ; c_b(Case) ), \\+ c_fraud_proved(Case).
Each grounded condition that the evidence establishes as TRUE becomes a fact
    c_deed_authenticated(k17_2).          % evidence: "..."
FALSE and UNKNOWN conditions get no fact (Prolog's closed world / negation as failure), so
the reference is our engine's closed-world evaluation (UNKNOWN -> FALSE). Every condition
predicate is declared dynamic so an absent fact is simply false.

usage: python to_prolog.py <reasoning.json> <rules.jsonl> <out_dir>
       python to_prolog.py --kb <rules.jsonl> <out.pl>      # whole rule base, no facts
Writes <out_dir>/rules_and_facts.pl, prolog_check.json and prolog_examples.md.
"""
import json, os, re, subprocess, sys

from rule_engine import Const, Not, Op, Rule, Var


def atom(s):
    return "'" + s.replace("\\", "\\\\").replace("'", "\\'") + "'"


def pname(v):
    return "c_" + re.sub(r"[^a-z0-9_]", "_", v.lower())


def to_body(n, case="Case"):
    if isinstance(n, Var):
        return f"{pname(n.name)}({case})"
    if isinstance(n, Not):
        return f"\\+ ( {to_body(n.x, case)} )"
    if isinstance(n, Const):
        return "true" if n.v else "fail"
    sep = ", " if n.op == "and" else " ; "
    return "( " + sep.join(to_body(x, case) for x in n.xs) + " )"


def export_kb(rules_path, out_path):
    """The whole rule base as Prolog (no facts): one clause per rule with its IRAC comment."""
    rules = [r for r in map(json.loads, open(rules_path)) if "error" not in r]
    preds, out, bad = set(), [], 0
    for rj in rules:
        try:
            r = Rule.parse(rj["rule"])
        except Exception:
            bad += 1; continue
        preds |= {pname(v) for v in r.variables()}
        defs = "\n".join(f"%   {pname(v)}: {rj['predicates'].get(v, '')}".replace("\n%", "\n%") for v in r.variables())
        out.append(f"% Q: {rj['legal_question']}\n% THEN {rj['rule']['then']}: "
                   f"{rj['predicates'].get(rj['rule']['then'], rj['definition'])}\n"
                   f"% coherence: {rj.get('coherence')}, issues: {rj.get('size')}\n{defs}\n"
                   f"fires({atom(rj['subcommunity'])}, Case) :- {to_body(r.cond)}.\n"
                   f"conclusion({atom(rj['subcommunity'])}, {atom(rj['rule']['then'])}).")
    with open(out_path, "w") as f:
        f.write("% Experiment 2 rule base lowered to Prolog (to_prolog.py --kb)\n"
                "% Query: assert c_<condition>(my_case) facts, then ?- fires(Rule, my_case), conclusion(Rule, C).\n"
                ":- style_check(-discontiguous).\n")
        f.write("".join(f":- dynamic {p}/1.\n" for p in sorted(preds)) + "\n" + "\n\n".join(out) + "\n")
    res = dict(rules=len(rules), exported=len(out), unparsable=bad, condition_predicates=len(preds))
    if has_swipl():
        chk = subprocess.run(["swipl", "-q", "-g", "halt", out_path], capture_output=True, text=True, timeout=600)
        res["swipl_load_errors"] = chk.stderr.strip()[:500] or None
    print(json.dumps(res, indent=1))
    return res


def has_swipl():
    from shutil import which
    return which("swipl") is not None


def main(reasoning_path, rules_path, out_dir):
    R = json.load(open(reasoning_path))
    rules = {r["subcommunity"]: r for r in map(json.loads, open(rules_path)) if "error" not in r}
    clauses, facts, preds, expected, examples = {}, [], set(), {}, []
    for i, a in enumerate(R):
        for j, x in enumerate(a["analyses"]):
            rid = x["rule_id"]; rj = rules[rid]; r = Rule.parse(rj["rule"])
            if rid not in clauses:
                q = rj["legal_question"].replace("\n", " ")
                then_def = rj["predicates"].get(rj["rule"]["then"], rj["definition"]).replace("\n", " ")
                clauses[rid] = (f"% Q: {q}\n% THEN {rj['rule']['then']}: {then_def}\n"
                                f"fires({atom(rid)}, Case) :- {to_body(r.cond)}.")
            preds |= {pname(v) for v in r.variables()}
            case = f"k{i}_{j}"
            vals = {v: g["value"] for v, g in x["grounding"].items()}
            for v, g in x["grounding"].items():
                if g["value"] is True:
                    ev = (g.get("evidence") or "").replace("\n", " ")[:140]
                    facts.append(f"{pname(v)}({case}).   % {ev}")
            # reference: our engine, closed world (UNKNOWN -> FALSE) = Prolog negation as failure
            expected[(rid, case)] = r.evaluate({v: (vals.get(v) is True) for v in r.variables()})
            if len(examples) < 3 and x["fires"] is True:
                examples.append((a, x, rj, case))
    os.makedirs(out_dir, exist_ok=True)
    pl = os.path.join(out_dir, "rules_and_facts.pl")
    with open(pl, "w") as f:
        f.write("% Generalised rules lowered to Prolog (generated by to_prolog.py)\n:- style_check(-discontiguous).\n")
        for p in sorted(preds):
            f.write(f":- dynamic {p}/1.\n")
        f.write("\n" + "\n\n".join(clauses.values()) + "\n\n% Grounded conditions (TRUE only; closed world)\n")
        f.write("\n".join(facts) + "\n")
    if not has_swipl():
        res = dict(rule_applications=len(expected), distinct_rules=len(clauses), facts=len(facts),
                   python_closed_world_fires=sum(1 for v in expected.values() if v),
                   note="swipl not installed here: Prolog file written, check not run (run to_prolog.py again where swipl exists)")
        json.dump(res, open(os.path.join(out_dir, "prolog_check.json"), "w"), indent=1)
        print(json.dumps(res, indent=1)); return
    cases = sorted({c for _, c in expected})
    goal = ("forall(member(C, [" + ",".join(cases) + "]), forall(fires(R, C), (writeq(R-C), nl))), halt.")
    out = subprocess.run(["swipl", "-q", "-g", goal, pl], capture_output=True, text=True, timeout=600)
    derived = set()
    for line in out.stdout.splitlines():
        m = re.match(r"^(.*)-(k\d+_\d+)$", line.strip())
        if m:
            derived.add((m.group(1).strip("'"), m.group(2)))
    exp_true = {k for k, v in expected.items() if v}
    agree = sum((k in derived) == bool(expected[k]) for k in expected)
    res = dict(rule_applications=len(expected), distinct_rules=len(clauses), facts=len(facts),
               prolog_errors=out.stderr.strip()[:500] or None,
               python_closed_world_fires=len(exp_true), prolog_derives=len(derived & set(expected)),
               agreement=agree / len(expected), disagreements=[list(k) for k in expected if (k in derived) != bool(expected[k])][:20])
    json.dump(res, open(os.path.join(out_dir, "prolog_check.json"), "w"), indent=1)
    with open(os.path.join(out_dir, "prolog_examples.md"), "w") as f:
        f.write("# Rules lowered to Prolog — worked examples (from held-out issues)\n\n")
        for a, x, rj, case in examples:
            r = Rule.parse(rj["rule"])
            f.write(f"## {a['issue']}\n\n```prolog\n{clauses[x['rule_id']]}\n\n")
            for v, g in x["grounding"].items():
                tag = "" if g["value"] is True else f"   % {('FALSE' if g['value'] is False else 'UNKNOWN')} - no fact"
                f.write(("" if g["value"] is True else "% ") + f"{pname(v)}({case}).{tag}\n")
            f.write(f"\n?- fires({atom(x['rule_id'])}, {case}).   % true\n```\n\n"
                    f"**Derived:** {rj['rule']['then']}  \n**Court's conclusion:** {a.get('gold_conclusion')}\n\n")
    print(json.dumps(res, indent=1))


if __name__ == "__main__":
    if sys.argv[1] == "--kb":
        export_kb(sys.argv[2], sys.argv[3])
    else:
        main(*sys.argv[1:4])
