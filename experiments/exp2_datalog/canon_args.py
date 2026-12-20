"""Argument canonicalisation (consolidation of entity constants within one IRAC record).

Rules join literals through shared role variables (Accused, Deceased, Incident...). An extractor may name
the same party differently in two facts of one record ('ram' / 'ram_singh', 'appellant' / 'appellant_1'),
which breaks the join although both conditions hold. Within one record, constants bound to the SAME
role name are merged when one is a token-prefix/subset of the other or their string similarity >= 0.85.
Distinct parties with unrelated names (two different accused) are never merged.

usage: python canon_args.py <facts_in.json> <registry.json> <facts_out.json>   (prints merge stats)
"""
import difflib, json, sys
from collections import defaultdict


def related(a, b):
    ta, tb = set(a.split("_")), set(b.split("_"))
    return ta <= tb or tb <= ta or difflib.SequenceMatcher(None, a, b).ratio() >= 0.85


def canonicalise(facts, reg):
    by = defaultdict(lambda: defaultdict(set))           # rid -> role -> constants
    for f in facts:
        roles = reg.get(f["pred"], {}).get("roles", [])
        for role, a in zip(roles, f["args"]):
            by[f["rid"]][role.lower()].add(a)
    remap, merges = {}, 0
    for rid, roles in by.items():
        for role, consts in roles.items():
            cs = sorted(consts, key=lambda c: (len(c), c))     # shortest name is the canonical one
            parent = {c: c for c in cs}
            for i, a in enumerate(cs):
                for b in cs[:i]:
                    if parent[b] == b and related(a, b):
                        parent[a] = b; merges += 1; break
            for c, p in parent.items():
                if c != p:
                    remap[(rid, c)] = p
    out = []
    for f in facts:
        g = dict(f); g["args"] = [remap.get((f["rid"], a), a) for a in f["args"]]
        if g["args"] != f["args"]:
            g["args_canonicalised_from"] = f["args"]
        out.append(g)
    return out, merges


if __name__ == "__main__":
    facts = json.load(open(sys.argv[1])); reg = json.load(open(sys.argv[2]))["predicates"]
    out, merges = canonicalise(facts, reg)
    json.dump(out, open(sys.argv[3], "w"), indent=1)
    print(f"constants merged {merges}; facts changed {sum('args_canonicalised_from' in f for f in out)} / {len(out)}")
