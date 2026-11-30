"""Executable IRAC rules: parse, evaluate, explain, counterfactuals.

A rule is {"if": "<boolean expression over snake_case predicates using and/or/not/()>",
           "then": "<outcome predicate>"}. Parsing uses Python's ast on a whitelist of
node types only (no eval), so any rule text is safe to run.

    r = Rule.parse({"if": "a and (not b or c)", "then": "x"})
    r.evaluate({"a": True, "b": True, "c": False})        -> False
    r.explain({...})                                       -> human-readable trace
    r.counterfactuals({...})                               -> minimal predicate flips that change the outcome
    r.literals()                                           -> {"a": +1, "b": -1, "c": +1}  (polarity in the condition)
"""
import ast, itertools, re

IDENT = re.compile(r"\b[a-zA-Z_][a-zA-Z0-9_]*\b")
KEYWORDS = {"and", "or", "not", "True", "False"}


class RuleError(ValueError):
    pass


def _normalise(expr):
    """Tolerate common LLM spellings: AND/OR/NOT, &&, ||, !, unicode operators."""
    e = expr.strip()
    e = re.sub(r"\bAND\b", "and", e); e = re.sub(r"\bOR\b", "or", e); e = re.sub(r"\bNOT\b", "not", e)
    e = e.replace("&&", " and ").replace("||", " or ").replace("∧", " and ").replace("∨", " or ").replace("¬", " not ")
    e = re.sub(r"!(?!=)", " not ", e)
    return e


class Node:
    pass


class Var(Node):
    def __init__(self, name): self.name = name
    def eval(self, a): return bool(a[self.name])
    def __repr__(self): return self.name


class Not(Node):
    def __init__(self, x): self.x = x
    def eval(self, a): return not self.x.eval(a)
    def __repr__(self): return f"not {self.x!r}" if isinstance(self.x, Var) else f"not ({self.x!r})"


class Op(Node):
    def __init__(self, op, xs): self.op, self.xs = op, xs
    def eval(self, a):
        vals = (x.eval(a) for x in self.xs)
        return all(vals) if self.op == "and" else any(vals)
    def __repr__(self):
        return f" {self.op} ".join(repr(x) if not isinstance(x, Op) else f"({x!r})" for x in self.xs)


class Const(Node):
    def __init__(self, v): self.v = v
    def eval(self, a): return self.v
    def __repr__(self): return str(self.v)


def _build(n):
    if isinstance(n, ast.Expression):
        return _build(n.body)
    if isinstance(n, ast.BoolOp):
        return Op("and" if isinstance(n.op, ast.And) else "or", [_build(v) for v in n.values])
    if isinstance(n, ast.UnaryOp) and isinstance(n.op, ast.Not):
        return Not(_build(n.operand))
    if isinstance(n, ast.Name):
        return Var(n.id)
    if isinstance(n, ast.Constant) and isinstance(n.value, bool):
        return Const(n.value)
    raise RuleError(f"unsupported syntax: {ast.dump(n)[:80]}")


class Rule:
    def __init__(self, cond, then, src):
        self.cond, self.then, self.src = cond, then, src

    @classmethod
    def parse(cls, rule):
        expr = _normalise(rule["if"])
        try:
            tree = ast.parse(expr, mode="eval")
        except SyntaxError as e:
            # repair: "constitutional_challenge to_estate_acquisition" -> join adjacent identifiers
            fixed = re.sub(r"\b(?!(?:and|or|not)\b)([A-Za-z_][\w]*)\s+(?!(?:and|or|not)\b)(?=[A-Za-z_])", r"\1_", expr)
            try:
                tree = ast.parse(fixed, mode="eval"); expr = fixed
            except SyntaxError:
                raise RuleError(f"cannot parse: {expr[:120]}") from e
        return cls(_build(tree), rule["then"].strip(), expr)

    def variables(self):
        out, stack = [], [self.cond]
        while stack:
            n = stack.pop()
            if isinstance(n, Var) and n.name not in out:
                out.append(n.name)
            elif isinstance(n, Not):
                stack.append(n.x)
            elif isinstance(n, Op):
                stack.extend(reversed(n.xs))
        return out

    def literals(self):
        """Polarity of each predicate in the condition: +1 needed true, -1 needed false, 0 both."""
        pol = {}

        def walk(n, sign):
            if isinstance(n, Var):
                pol[n.name] = sign if pol.get(n.name, sign) == sign else 0
            elif isinstance(n, Not):
                walk(n.x, -sign)
            elif isinstance(n, Op):
                for x in n.xs:
                    walk(x, sign)
        walk(self.cond, 1)
        return pol

    def evaluate(self, assignment, unknown=None):
        """True/False; with unknown predicates, returns None if the result depends on them."""
        vs = self.variables()
        missing = [v for v in vs if assignment.get(v) is None]
        if not missing:
            return self.cond.eval(assignment)
        if len(missing) > 12:
            return None
        results = {self.cond.eval({**assignment, **dict(zip(missing, combo))})
                   for combo in itertools.product([False, True], repeat=len(missing))}
        return results.pop() if len(results) == 1 else None

    def explain(self, assignment):
        res = self.evaluate(assignment)
        lines = [f"IF {self.cond!r}"]
        for v in self.variables():
            val = assignment.get(v)
            lines.append(f"  {v} = {'unknown' if val is None else val}")
        lines.append(f"=> condition {'unresolved' if res is None else res}; "
                     + (f"THEN {self.then}" if res else "rule does not fire" if res is False else "conclusion conditional on unknown facts"))
        return "\n".join(lines)

    def counterfactuals(self, assignment, max_flips=3):
        """Smallest sets of predicate flips (among known values) that change the condition's value."""
        base = self.evaluate(assignment)
        if base is None:
            return []
        known = [v for v in self.variables() if assignment.get(v) is not None]
        for k in range(1, max_flips + 1):
            hits = []
            for combo in itertools.combinations(known, k):
                a = dict(assignment)
                for v in combo:
                    a[v] = not a[v]
                if self.evaluate(a) not in (None, base):
                    hits.append(list(combo))
            if hits:
                return hits
        return []

    def satisfying_example(self):
        """One assignment that makes the rule fire (used for gold rules: the decided case)."""
        vs = self.variables()
        if len(vs) > 16:
            return None
        lit = self.literals()
        guess = {v: lit.get(v, 1) >= 0 for v in vs}           # follow polarity first
        if self.cond.eval(guess):
            return guess
        for combo in itertools.product([True, False], repeat=len(vs)):
            a = dict(zip(vs, combo))
            if self.cond.eval(a):
                return a
        return None


if __name__ == "__main__":
    r = Rule.parse({"if": "gift_tax_exemption_claim and donor_carries_on_profession and (not evidence_gift_in_course_of_profession or not evidence_gift_for_professional_purpose)",
                    "then": "gift_tax_exemption_denied"})
    a = r.satisfying_example()
    print(r.literals()); print(r.explain(a)); print("flip to change outcome:", r.counterfactuals(a))
