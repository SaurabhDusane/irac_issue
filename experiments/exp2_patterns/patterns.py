"""Boolean fact patterns for Experiment 2 rules, following "Beyond the Black Box: Programmable AI
and Explainable Text Analysis" (Trivedi et al., IEEE TCSS 2026), Algorithm 1:

  Step 3 LIFTING   an LLM turns the recurring fact pattern of each rule's member cases into a
                   conjunction of disjunctions over phrase-level predicates
                       {phrase, phrase, ...} x {phrase, ...} x ...   ==   (p1 v p2 ..) ^ (q1 v ..) ^ ..
  Step 4 LOWERING  deterministic matching of the pattern against case text (no LLM): a pattern
                   matches when every group has at least one phrase present (lower-cased,
                   light suffix stemming). Anyone can re-run and verify every match.
  Step 5 EXCEPTION HANDLING  patterns that miss their own members or over-match other cases are
                   revised with those examples (iteration 2).

Evaluation (paper Sec. VI): rule coverage RC = cases matched by >= 1 pattern / all cases, per
iteration; precision against the rule's member cases; held-out validation coverage.

usage: python patterns.py <rules.jsonl> <out_dir> [--limit N]
"""
import json, os, re, random, sys, threading
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "embedding_comparison"))
from generalize import parse                       # noqa: E402
from llm import GEN_MODEL, WORKERS, chat           # noqa: E402
from load_data import DATA, load_train             # noqa: E402
from make_split import val_cases                   # noqa: E402

# ------------------------------------------------------------------ lowering (pure code)
SUFFIXES = ("ations", "ation", "ments", "ment", "ings", "ing", "ions", "ion", "ies", "ied",
            "ers", "er", "es", "ed", "s", "ly")


def stem(tok):
    for s in SUFFIXES:
        if tok.endswith(s) and len(tok) - len(s) >= 3:
            return tok[:-len(s)]
    return tok


def norm(text):
    return " " + " ".join(stem(t) for t in re.findall(r"[a-z0-9]+", (text or "").lower())) + " "


class Matcher:
    """Inverted index over stemmed tokens; a phrase matches a case if its stemmed tokens occur
    contiguously in the case's normalised text."""

    def __init__(self, texts):
        self.texts = [norm(t) for t in texts]
        self.index = defaultdict(set)
        for i, t in enumerate(self.texts):
            for tok in set(t.split()):
                self.index[tok].add(i)
        self.cache = {}

    def phrase(self, p):
        key = norm(p)
        if key in self.cache:
            return self.cache[key]
        toks = key.split()
        if not toks:
            return set()
        cand = set.intersection(*(self.index.get(t, set()) for t in toks))
        hit = {i for i in cand if key in self.texts[i]} if len(toks) > 1 else cand
        self.cache[key] = hit
        return hit

    def pattern(self, groups):
        """Cases matching (any phrase of group 1) AND (any phrase of group 2) AND ..."""
        out = None
        for g in groups:
            s = set().union(*(self.phrase(p) for p in g)) if g else set()
            out = s if out is None else out & s
        return out or set()


def explain(groups, text):
    """Which phrase satisfied each group (the checkable match rationale)."""
    t = norm(text)
    return [next((p for p in g if norm(p).strip() and norm(p) in t), None) for g in groups]


def show(groups):
    return " x ".join("{" + ", ".join(g) + "}" for g in groups)


# ------------------------------------------------------------------ lifting (LLM)
LIFT = """Objective: Translate the recurring fact pattern of a group of Supreme Court of India issues that
share one legal rule into a symbolic Boolean expression: a conjunction of disjunctions over
phrase-level predicates, written {{phrase, phrase, ...}} x {{phrase, ...}} x ...

The legal rule the group shares:
Question: {question}
Rule: IF {cond} THEN {then}

Member issues (issue + material facts):
{members}

Instructions:
1) Anchor the pattern in the legal rule: each group stands for ONE element of the fact pattern
   (e.g. the kind of proceeding or document, the actor, the key event or defect, the statute or remedy).
2) Use 2 to 4 groups. Each group is a set of 3 to 10 alternative short phrases (1 to 3 words) that
   occur literally, or as a simple inflection, in the member texts.
3) Every member should match: for each member, every group must contain at least one phrase that
   appears in that member's text.
4) Be specific: avoid generic legal words on their own (court, appeal, case, order, held, section,
   act, party, petition) so that unrelated cases do not match.
5) Produce a short label and a one-sentence summary of the recurring fact pattern.

Return ONLY JSON: {{"label": "...", "summary": "...", "pattern": [["phrase", ...], ["phrase", ...]]}}"""

REFINE = """You wrote this Boolean fact pattern (conjunction of disjunctions over phrases) for a group of
Supreme Court of India issues sharing the rule: {question}

PATTERN: {pattern}

Exception handling:
{missed}
{fps}
Revise the pattern: add phrases (literal, from the texts) so the missed members match, and make the
groups more specific (or add one group) so the unrelated cases no longer match. Keep 2 to 4 groups
of 3 to 10 short phrases.
Return ONLY JSON: {{"label": "...", "summary": "...", "pattern": [["phrase", ...], ...]}}"""


def ask(prompt):
    for _ in range(3):
        try:
            out = parse(chat([{"role": "user", "content": prompt}], max_tokens=4096, timeout=240))
            pat = [[str(p).strip() for p in g if str(p).strip()] for g in out.get("pattern", []) if g]
            pat = [g for g in pat if g]
            if 1 <= len(pat) <= 5:
                return dict(label=out.get("label"), summary=out.get("summary"), pattern=pat)
        except Exception:
            pass
    return None


def case_text(rec):
    facts = " ".join(rec.get("material_facts") or [])
    return f"{rec['legal_issue']} {facts}"


def main(argv):
    rules_path, out_dir = argv[0], argv[1]
    limit = int(argv[argv.index("--limit") + 1]) if "--limit" in argv else 0
    os.makedirs(out_dir, exist_ok=True)
    df = load_train()
    vc = val_cases()
    is_val = df.doc_id.isin(vc).values
    raw = {}
    def rec(i):
        d = df.doc_id[i]
        if d not in raw:
            raw[d] = json.load(open(os.path.join(DATA, "train", f"{d}.json")))["issues"]
        return raw[d][df.issue_no[i] - 1]
    texts = [case_text(rec(i)) for i in range(len(df))]
    M = Matcher(texts)
    row_of = {n: i for i, n in enumerate(df.node_id)}
    fit = set(np.nonzero(~is_val)[0].tolist()); val = set(np.nonzero(is_val)[0].tolist())

    rules = [r for r in map(json.loads, open(rules_path)) if "error" not in r]
    if limit:
        rules = random.Random(0).sample(rules, limit)
    members = {r["subcommunity"]: [row_of[n] for n in r.get("covered_members", []) if n in row_of and row_of[n] in fit]
               for r in rules}
    rules = [r for r in rules if members[r["subcommunity"]]]
    cache_path = os.path.join(out_dir, "patterns.jsonl")
    done = {}
    if os.path.exists(cache_path):
        for l in open(cache_path):
            x = json.loads(l); done[x["rule"]] = x
    lock = threading.Lock()

    def stats(pat, rid):
        m = M.pattern(pat) & fit
        mem = set(members[rid])
        return dict(fit_matches=len(m), member_recall=len(m & mem) / len(mem),
                    precision=len(m & mem) / len(m) if m else 0.0)

    def lift(r):
        rid = r["subcommunity"]
        if rid in done:
            return
        mem = members[rid]
        sample = mem if len(mem) <= 12 else random.Random(0).sample(mem, 12)
        p = LIFT.format(question=r["legal_question"], cond=r["rule"]["if"], then=r["rule"]["then"],
                        members="\n".join(f"- {texts[i][:700]}" for i in sample))
        out = ask(p)
        if not out:
            return
        it1 = dict(**out, **stats(out["pattern"], rid))
        best, it2 = it1, None
        # Step 5: exception handling when members are missed or unrelated cases match
        if it1["member_recall"] < 1.0 or it1["precision"] < 0.5:
            m = M.pattern(out["pattern"]) & fit
            missed = [i for i in mem if i not in m][:5]
            fps = [i for i in m if i not in set(mem)][:5]
            q = REFINE.format(question=r["legal_question"], pattern=show(out["pattern"]),
                              missed=("Members NOT matched:\n" + "\n".join(f"- {texts[i][:600]}" for i in missed)) if missed else "",
                              fps=("Unrelated cases that DID match:\n" + "\n".join(f"- {texts[i][:400]}" for i in fps)) if fps else "")
            out2 = ask(q)
            if out2:
                it2 = dict(**out2, **stats(out2["pattern"], rid))
                # keep the revision if it improves F1 over members
                f = lambda s: 2 * s["precision"] * s["member_recall"] / (s["precision"] + s["member_recall"] or 1)
                if f(it2) >= f(it1):
                    best = it2
        x = dict(rule=rid, members=len(mem), legal_question=r["legal_question"], it1=it1, it2=it2, final=best)
        with lock, open(cache_path, "a") as fh:
            fh.write(json.dumps(x) + "\n"); done[rid] = x

    with ThreadPoolExecutor(WORKERS) as ex:
        list(ex.map(lift, rules))

    P = [done[r["subcommunity"]] for r in rules if r["subcommunity"] in done]
    def coverage(key, pool):
        hit = set()
        for x in P:
            pat = (x[key] or x["it1"])["pattern"] if key != "final" else x["final"]["pattern"]
            hit |= M.pattern(pat) & pool
        return len(hit) / len(pool), hit
    rc1_fit, _ = coverage("it1", fit); rcF_fit, _ = coverage("final", fit)
    rc1_val, _ = coverage("it1", val); rcF_val, hit_val = coverage("final", val)
    F = pd.DataFrame([x["final"] for x in P]); I1 = pd.DataFrame([x["it1"] for x in P])
    summary = dict(generator=GEN_MODEL, rules=len(rules), patterns=len(P),
                   refined=sum(x["it2"] is not None for x in P),
                   groups_per_pattern=float(F.pattern.map(len).mean()),
                   phrases_per_pattern=float(F.pattern.map(lambda g: sum(map(len, g))).mean()),
                   iteration1=dict(member_recall=float(I1.member_recall.mean()), precision=float(I1.precision.mean()),
                                   coverage_train_fit=rc1_fit, coverage_validation=rc1_val),
                   final=dict(member_recall=float(F.member_recall.mean()), precision=float(F.precision.mean()),
                              coverage_train_fit=rcF_fit, coverage_validation=rcF_val))
    json.dump(summary, open(os.path.join(out_dir, "patterns_summary.json"), "w"), indent=1)

    # held-out assignment: for each validation case, the matching pattern with the best train_fit precision
    prec = {x["rule"]: x["final"]["precision"] for x in P}
    hits = defaultdict(list)
    for x in P:
        for i in M.pattern(x["final"]["pattern"]) & val:
            hits[i].append(x["rule"])
    rows = []
    for i in sorted(val):
        cand = sorted(hits.get(i, []), key=lambda rid: -prec[rid])
        best = cand[0] if cand else None
        rows.append(dict(node_id=df.node_id[i], pattern_rule=best, n_matching=len(cand),
                         rationale=json.dumps(explain(done[best]["final"]["pattern"], texts[i])) if best else None))
    pd.DataFrame(rows).to_csv(os.path.join(out_dir, "val_pattern_assignment.csv"), index=False)
    with open(os.path.join(out_dir, "patterns.md"), "w") as f:
        f.write("# Boolean fact patterns for Experiment 2 rules\n\n")
        for x in sorted(P, key=lambda x: -x["members"])[:60]:
            fz = x["final"]
            f.write(f"## {fz.get('label')} (rule {x['rule']}, {x['members']} members)\n\n{x['legal_question']}\n\n"
                    f"`{show(fz['pattern'])}`\n\n{fz.get('summary')}\n\n"
                    f"member recall {fz['member_recall']:.2f} · precision {fz['precision']:.2f} · train_fit matches {fz['fit_matches']}"
                    + (" · refined in iteration 2" if x["it2"] is not None and fz is x["it2"] else "") + "\n\n")
    print(json.dumps(summary, indent=1))


if __name__ == "__main__":
    main(sys.argv[1:])
