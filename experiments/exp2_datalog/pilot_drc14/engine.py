"""Stage 3 engine: check, execute and score a legal Datalog program (GoPX guide, pages 8-10).

Data model
  dictionary  [{id, name, type, signature: [arg types], definition, scope, clause, quote}]
  facts       [{irac_id, predicate, args: [...], status, phrase_id, span, quote}]
              status is the assertion status: established | rejected | unresolved | alleged | recorded.
              In the program every predicate p with signature [t1..tn] is the relation
              p(Irac, a1, .., an, Status): the IRAC first, the status last.
  rules       [{id, title, kind, head: {issue, outcome}, body: [{predicate, args, status, negated}],
                clause_ids, ...}]
              A body arg or status starting with an upper-case letter or "_" is a variable;
              anything else is a constant. The head is decision(Irac, issue, outcome).
Checks: predicates declared, arity = signature, head outcome allowed, every variable of a negated
literal bound by a positive literal (no unsafe negation), issue is a clause of the authority.
Execution: naive bottom-up evaluation (rules derive only decision/3, so one pass), keeping every
proof (rule + bound facts). The same program runs in SWI-Prolog as a cross-check, and is written
out as Soufflé source (rules.dl) for submission.
Metrics (page 10), on the IRACs given:
  decision coverage  = IRACs with exactly one answer / IRACs
  overall accuracy   = correct unique answers / IRACs that have an outcome label
  answered accuracy  = correct unique answers / unique answers on labelled IRACs
  contradictions     = IRACs with incompatible answers
  abstentions, false positives (an answer where the label is no_ground_decision or another
  outcome), false negatives, and trace validity = proofs whose every fact carries a source span /
  proofs checked
"""
import itertools, json, os, re, subprocess, tempfile
from collections import defaultdict

STATUSES = {"established", "rejected", "unresolved", "alleged", "recorded"}
NO_DECISION = "no_ground_decision"


def is_var(x):
    return isinstance(x, str) and bool(re.match(r"^[A-Z_]", x))


def check(dictionary, rules, allowed_outputs, clause_ids):
    """Return a list of problems (empty = the program is well-formed)."""
    sig = {d["id"]: d["signature"] for d in dictionary}
    probs = []
    for r in rules:
        rid = r.get("id")
        h = r.get("head", {})
        if h.get("outcome") not in allowed_outputs:
            probs.append(f"{rid}: outcome {h.get('outcome')!r} not allowed")
        if clause_ids and h.get("issue") not in clause_ids:
            probs.append(f"{rid}: issue {h.get('issue')!r} is not a clause of the authority")
        pos_vars = set()
        for l in r.get("body", []):
            p = l.get("predicate")
            if p not in sig:
                probs.append(f"{rid}: undeclared predicate {p!r}"); continue
            if len(l.get("args", [])) != len(sig[p]):
                probs.append(f"{rid}: {p} has {len(l.get('args', []))} args, signature has {len(sig[p])}")
            st = l.get("status", "_")
            if not is_var(st) and st not in STATUSES:
                probs.append(f"{rid}: {p} status {st!r} not a status")
            if not l.get("negated"):
                pos_vars |= {a for a in l.get("args", []) + [st] if is_var(a) and a != "_"}
        if not any(not l.get("negated") for l in r.get("body", [])):
            probs.append(f"{rid}: no positive body literal")
        for l in r.get("body", []):
            if l.get("negated"):
                free = {a for a in l.get("args", []) + [l.get("status", "_")] if is_var(a) and a != "_"} - pos_vars
                if free:
                    probs.append(f"{rid}: negated {l.get('predicate')} has unbound variables {sorted(free)}")
    return probs


def execute(rules, facts):
    """{irac: {(issue, outcome): [proof, ...]}} where proof = {rule, facts: [fact, ...]}."""
    by_pred = defaultdict(list)
    for f in facts:
        by_pred[f["predicate"]].append(f)
    out = defaultdict(lambda: defaultdict(list))
    iracs = sorted({f["irac_id"] for f in facts})
    for r in rules:
        pos = [l for l in r["body"] if not l.get("negated")]
        neg = [l for l in r["body"] if l.get("negated")]
        for irac in iracs:
            cands = [[f for f in by_pred[l["predicate"]] if f["irac_id"] == irac] for l in pos]
            for combo in itertools.product(*cands):
                env, ok = {}, True
                for l, f in zip(pos, combo):
                    for a, v in zip(l["args"] + [l.get("status", "_")], f["args"] + [f["status"]]):
                        if a == "_":
                            continue
                        if is_var(a):
                            if env.setdefault(a, v) != v:
                                ok = False; break
                        elif a != v:
                            ok = False; break
                    if not ok:
                        break
                if not ok:
                    continue
                blocked = False
                for l in neg:
                    want = [env.get(a, a) if is_var(a) else a for a in l["args"] + [l.get("status", "_")]]
                    for f in by_pred[l["predicate"]]:
                        if f["irac_id"] == irac and all(w == "_" or w == v for w, v in zip(want, f["args"] + [f["status"]])):
                            blocked = True; break
                    if blocked:
                        break
                if not blocked:
                    out[irac][(r["head"]["issue"], r["head"]["outcome"])].append(dict(rule=r["id"], facts=list(combo)))
    return out


def _atom(x):
    return "'" + str(x).replace("\\", "\\\\").replace("'", "\\'") + "'"


def to_prolog(dictionary, rules, facts):
    lines = [":- style_check(-singleton).", ":- style_check(-discontiguous)."]
    lines += [f":- dynamic {d['id']}/{len(d['signature']) + 2}." for d in dictionary]
    def lit(l):
        args = ["I"] + [a if is_var(a) else _atom(a) for a in l["args"]] + [l.get("status", "_") if is_var(l.get("status", "_")) else _atom(l["status"])]
        s = f"{l['predicate']}({', '.join(args)})"
        return f"\\+ {s}" if l.get("negated") else s
    for r in rules:
        body = sorted(r["body"], key=lambda l: bool(l.get("negated")))
        lines.append(f"decision(I, {_atom(r['head']['issue'])}, {_atom(r['head']['outcome'])}) :- " + ", ".join(lit(l) for l in body) + ".")
    for f in facts:
        lines.append(f"{f['predicate']}({', '.join(_atom(x) for x in [f['irac_id']] + f['args'] + [f['status']])}).")
    return "\n".join(lines) + "\n"


def run_prolog(dictionary, rules, facts):
    with tempfile.NamedTemporaryFile("w", suffix=".pl", delete=False) as fh:
        fh.write(to_prolog(dictionary, rules, facts)); path = fh.name
    q = subprocess.run(["swipl", "-q", "-g", "forall(decision(I,S,O),(writeq(d(I,S,O)),nl)),halt.", path],
                       capture_output=True, text=True, timeout=600)
    os.unlink(path)
    got = set()
    for line in q.stdout.splitlines():
        m = re.match(r"d\('?([^',]+)'?,'?([^',]+)'?,'?([^',)]+)'?\)", line.strip())
        if m:
            got.add(m.groups())
    return got, q.stderr.strip()[:300] or None


def to_souffle(dictionary, rules, allowed_outputs):
    L = ["// Soufflé source generated from the rule JSON. Relations: p(irac, args..., status).",
         f"// Allowed outputs: {', '.join(allowed_outputs)}"]
    for d in dictionary:
        args = ", ".join(["irac:symbol"] + [f"a{i}:symbol" for i in range(len(d["signature"]))] + ["status:symbol"])
        L.append(f".decl {d['id']}({args})  // {d.get('definition', '')[:80]}")
        L.append(f".input {d['id']}")
    L += [".decl decision(irac:symbol, issue:symbol, outcome:symbol)", ".output decision"]
    def term(a):
        return a if is_var(a) else '"' + str(a).replace('"', '\\"') + '"'
    for r in rules:
        body = []
        for l in sorted(r["body"], key=lambda l: bool(l.get("negated"))):
            s = f"{l['predicate']}({', '.join(['I'] + [term(a) for a in l['args']] + [term(l.get('status', '_'))])})"
            body.append(("!" if l.get("negated") else "") + s)
        L.append(f"// {r['id']}: {r.get('title', '')}  [{r.get('kind', '')}; {', '.join(r.get('clause_ids', []))}]")
        L.append(f'decision(I, "{r["head"]["issue"]}", "{r["head"]["outcome"]}") :- ' + ", ".join(body) + ".")
    return "\n".join(L) + "\n"


def metrics(derived, labels, iracs):
    """labels: {irac: (issue, outcome)}; outcome NO_DECISION means the rules should abstain."""
    m = dict(iracs=len(iracs), labelled=0, unique_answers=0, correct=0, contradictions=[], abstentions=[],
             false_positives=[], false_negatives=[], proofs=0, valid_proofs=0)
    for i in iracs:
        ans = set(derived.get(i, {}))
        outcomes = {o for _, o in ans}
        issue, want = labels.get(i, (None, NO_DECISION))
        if want != NO_DECISION:
            m["labelled"] += 1
        if len(outcomes) > 1:
            m["contradictions"].append(i)
        for k, proofs in derived.get(i, {}).items():
            for p in proofs:
                m["proofs"] += 1
                m["valid_proofs"] += all(f.get("span") and f.get("phrase_id") for f in p["facts"])
        if len(outcomes) == 1:
            got = next(iter(outcomes))
            if want != NO_DECISION:
                m["unique_answers"] += 1
            if want != NO_DECISION and got == want and any(s == issue for s, _ in ans):
                m["correct"] += 1
            else:
                m["false_positives"].append(i)
        if not ans:
            m["abstentions"].append(i)
            if want != NO_DECISION:
                m["false_negatives"].append(i)
    n = m["labelled"]
    frac = lambda a, b: f"{a}/{b} = {a / b:.0%}" if b else "N/A"
    m["decision_coverage"] = frac(sum(1 for i in iracs if len({o for _, o in derived.get(i, {})}) == 1), len(iracs))
    m["overall_accuracy"] = frac(m["correct"], n)
    m["answered_accuracy"] = frac(m["correct"], m["unique_answers"])
    m["trace_validity"] = frac(m["valid_proofs"], m["proofs"])
    return m


if __name__ == "__main__":
    print(__doc__)
