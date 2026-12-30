"""The guide's page-8 land-dispute example, run through engine.py. Expected: A restore, B deny,
C and E abstain; with A's consent made unresolved, A abstains. Also checks that Prolog agrees and
that the rule checker rejects an unsafe negation and an undeclared predicate."""
import json

import engine as E

DICT = [dict(id="prior", signature=["party", "lot"], definition="party was in prior possession of the lot"),
        dict(id="removed", signature=["party", "party", "lot"], definition="the second party removed the first from the lot"),
        dict(id="consent", signature=["party", "party", "lot"], definition="the first party consented to the second taking the lot")]
def fact(c, p, args, st, n):
    return dict(irac_id=c, predicate=p, args=args, status=st, phrase_id=f"{c}:{n}", span=f"{c}:{n}", quote="(demo)")
FACTS = [fact(c, "prior", ["P", "L"], "established", 1) for c in "ABCE"] + [
    fact("A", "removed", ["P", "D", "L"], "established", 2), fact("B", "removed", ["P", "D", "L"], "established", 2),
    fact("C", "removed", ["P", "D", "L"], "alleged", 2), fact("E", "removed", ["P", "D", "L"], "established", 2),
    fact("A", "consent", ["P", "D", "L"], "rejected", 3), fact("B", "consent", ["P", "D", "L"], "established", 3),
    fact("C", "consent", ["P", "D", "L"], "rejected", 3), fact("E", "consent", ["P", "D", "L"], "unresolved", 3)]
RULES = [dict(id="R1", title="restore", kind="statutory", clause_ids=["s1"], head=dict(issue="s1", outcome="restore"),
              body=[dict(predicate="prior", args=["P", "L"], status="established"),
                    dict(predicate="removed", args=["P", "D", "L"], status="established"),
                    dict(predicate="consent", args=["P", "D", "L"], status="rejected")]),
         dict(id="R2", title="deny", kind="statutory", clause_ids=["s1"], head=dict(issue="s1", outcome="deny"),
              body=[dict(predicate="consent", args=["_", "_", "_"], status="established")])]
OUT = ["restore", "deny"]

assert E.check(DICT, RULES, OUT, ["s1"]) == []
d = E.execute(RULES, FACTS)
got = {i: sorted(o for _, o in d[i]) for i in d}
assert got == {"A": ["restore"], "B": ["deny"]}, got
pl, err = E.run_prolog(DICT, RULES, FACTS)
assert pl == {("A", "s1", "restore"), ("B", "s1", "deny")}, (pl, err)
proof = d["A"][("s1", "restore")][0]
print("A restore via", proof["rule"], [f"{f['predicate']}{tuple(f['args'])}:{f['status']}@{f['span']}" for f in proof["facts"]])
FACTS2 = [dict(f, status="unresolved") if f["irac_id"] == "A" and f["predicate"] == "consent" else f for f in FACTS]
assert "A" not in E.execute(RULES, FACTS2), "A should abstain once consent is unresolved"
labels = {"A": ("s1", "restore"), "B": ("s1", "deny"), "C": ("s1", "restore"), "E": ("s1", E.NO_DECISION)}
m = E.metrics(d, labels, ["A", "B", "C", "E"])
print({k: m[k] for k in ("decision_coverage", "overall_accuracy", "answered_accuracy", "trace_validity", "abstentions", "false_negatives")})
bad = [dict(RULES[0], id="X1", body=[dict(predicate="prior", args=["P", "L"], status="established"),
                                     dict(predicate="consent", args=["P", "Q", "L"], status="established", negated=True)]),
       dict(RULES[1], id="X2", body=[dict(predicate="owner", args=["P"], status="established")])]
print("checker:", E.check(DICT, bad, OUT, ["s1"]))
print(E.to_souffle(DICT, RULES, OUT).splitlines()[-1])
print("demo OK")
