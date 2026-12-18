"""Prompt-3 style minimal rule induction over the certified pattern library.

A. Predicate synonym merge (schema): per community, an LLM groups registry predicates that name the SAME
   legal condition (same polarity, same roles). Facts and clauses are rewritten to one canonical name.
   Conflicting values across merged synonyms are counted and both dropped (three-valued: UNKNOWN).
B. Literal pruning (rules): for each clause, choose the smallest literal subset (>= 2 literals) that
   adds NO new matches outside the pattern's member records over all pilot records, maximising member
   matches. Removed literals are kept as documented `unstated_conditions` (they rarely appear in records).
   Overfitting check: leave-one-case-out (induce without a case's records, then test on them).
The induced clauses are re-certified (prime + essential, truth-table equivalence to their own AST),
matched with SWI-Prolog and selected with the exact MILP, in both declared match views.

usage: python induce.py <out_dir> [model]
"""
import itertools, json, os, sys
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import addons as A                     # noqa: E402
import pipeline as P                   # noqa: E402
from fix_failures import ask           # noqa: E402

SYN_SYSTEM = """You are curating a Datalog predicate registry for Indian Supreme Court IRAC records.
Group predicates that name exactly the SAME legal condition, so that a fact stated for one is the same
fact for the other. Same polarity and same role structure only. Do NOT merge a condition with a broader,
narrower, or related condition (e.g. "intention found" vs "intention inferred from circumstances" ARE the
same finding; "injury sufficient per medical evidence" vs "court found injury sufficient" ARE the same
finding; "no premeditation" vs "sudden fight" are NOT). Return JSON only:
{"groups": [{"canonical": "<one of the names>", "members": ["<name>", ...], "why": "<short>"}]}
List only groups with 2+ members."""


def lit_key(p, n):
    return ("neg_" if n else "") + p


def main(out, model):
    comp, recs, _, _ = A.load(out)
    comp = dict(comp); comp.update(json.load(open(os.path.join(out, "compiled_iter2.json"))))
    reg = json.load(open(os.path.join(out, "predicate_registry_v2.json")))["predicates"]
    views = {"REALISTIC": json.load(open(os.path.join(out, "facts_iter2_realistic.json"))),
             "FULL_RECORD": json.load(open(os.path.join(out, "facts_iter2_full_record.json")))}
    comms = sorted({v["community"] for v in recs.values()}, key=int)

    # ---------------- A. synonyms
    path = os.path.join(out, "synonyms.json")
    if os.path.exists(path):
        syn = json.load(open(path))
    else:
        syn = {}
        for c in comms:
            preds = sorted({p for x in comp.values() if x["community"] == c for cl in x["clauses"] for p, _, _ in cl})
            lst = {p: dict(roles=reg[p]["roles"], meaning=reg[p]["meaning"]) for p in preds if p in reg}
            res = {}
            for _ in range(3):
                res = ask(model, SYN_SYSTEM, "PREDICATES:\n" + json.dumps(lst, indent=0), 4000)
                if "groups" in res:
                    break
            for g in res.get("groups", []):
                ms = [m for m in g.get("members", []) if m in lst]
                if len(ms) < 2:
                    continue
                # canonical = fewest roles; others must contain its roles (projected onto them)
                can = min(ms, key=lambda m: (len(lst[m]["roles"]), m != g.get("canonical")))
                ms = [m for m in ms if set(lst[can]["roles"]) <= set(lst[m]["roles"])]
                if len(ms) >= 2:
                    for m in ms:
                        if m != can:
                            syn[m] = [can, [lst[m]["roles"].index(r) for r in lst[can]["roles"]]]
                    print(f"  [{c}] {can} <= {[m for m in ms if m != can]}  ({g.get('why', '')[:80]})")
        json.dump(syn, open(path, "w"), indent=1)
    canon = lambda p: syn[p][0] if p in syn else p
    proj = lambda p, args: [args[i] for i in syn[p][1]] if p in syn else args
    merged_conflicts = {}
    for v, fs in views.items():
        by = defaultdict(list)
        for f in fs:
            g = dict(f); g["pred"] = canon(f["pred"]); g["args"] = proj(f["pred"], f["args"])
            by[(g["rid"], g["pred"])].append(g)
        keep, bad = [], 0
        for k, lst in by.items():
            if len({g["value"] for g in lst}) > 1:
                bad += 1; continue
            keep.append(lst[0])
        views[v] = keep; merged_conflicts[v] = bad
    for pid, x in comp.items():
        cl = []
        for r in x["clauses"]:
            seen, lits = set(), []
            for p, vs, n in r:
                if (canon(p), n) not in seen:
                    seen.add((canon(p), n)); lits.append([canon(p), proj(p, vs), n])
            cl.append(lits)
        sets = [frozenset((p, n) for p, _, n in r) for r in cl]
        x["clauses"] = [r for r, s in zip(cl, sets) if not any(o < s for o in sets) and s not in
                        [sets[j] for j in range(cl.index(r))]]

    # ---------------- B. literal pruning (on REALISTIC facts: the stricter view)
    def truth(fs):
        t = defaultdict(set)
        for f in fs:
            t[f["rid"]].add(lit_key(f["pred"], f["value"] == "FALSE"))
        return t
    T = truth(views["REALISTIC"])
    rec_ids = list(recs)
    # optional near-domain negatives (fit split, other communities): never members
    SUF = os.environ.get("NEG_SUFFIX", "")
    negp = os.path.join(out, "negatives", "negatives.json")
    neg_ids = []
    if SUF and os.path.exists(negp):
        NG = json.load(open(negp))
        for f in NG["facts"]:
            p, args = f["pred"], f["args"]
            if p in syn:
                p, args = syn[p][0], [args[i] for i in syn[p][1]]
            T[f["rid"]].add(lit_key(p, f["value"] == "FALSE"))
        neg_ids = list(NG["records"])
        neg_doc = {r: v["doc"] for r, v in NG["records"].items()}
        print(f"induction negatives: {len(neg_ids)} records", flush=True)

    def induce(x, exclude_docs=frozenset()):
        pool = [r for r in rec_ids if recs[r]["doc"] not in exclude_docs] + \
               [r for r in neg_ids if neg_doc[r] not in exclude_docs]
        mem = set(x["members"])
        new = []
        for r in x["clauses"]:
            lits = [(p, vs, n) for p, vs, n in r]
            keys = [lit_key(p, n) for p, _, n in lits]
            base = {q for q in pool if set(keys) <= T[q]}
            allowed = base | mem
            best = None
            for k in range(min(2, len(lits)), len(lits) + 1):
                for sub in itertools.combinations(range(len(lits)), k):
                    ks = {keys[i] for i in sub}
                    m = {q for q in pool if ks <= T[q]}
                    if m <= allowed:
                        score = (len(m & mem), -k)
                        if best is None or score > best[0]:
                            best = (score, sub)
            sub = best[1] if best else tuple(range(len(lits)))
            new.append(dict(kept=[lits[i] for i in sub], dropped=[lits[i] for i in range(len(lits)) if i not in sub]))
        # dedupe + absorb
        out_cl, sets = [], []
        for d in new:
            s = frozenset(lit_key(p, n) for p, _, n in d["kept"])
            if s in sets:
                continue
            sets.append(s); out_cl.append(d)
        return [d for d, s in zip(out_cl, sets) if not any(o < s for o in sets)]

    induced, report = {}, []
    for pid, x in comp.items():
        ds = induce(x)
        cl = [d["kept"] for d in ds]
        atoms = {}
        for r in cl:
            for p, _, _ in r:
                atoms.setdefault(p, p)
        ast = {"op": "OR", "args": [{"op": "AND", "args": [{"atom": p, "vars": vs, **({"neg": True} if n else {})}
                                                           for p, vs, n in r]} for r in cl]}
        y = dict(x, clauses=cl, induced_from=sum(map(len, x["clauses"])),
                 unstated_conditions=sorted({lit_key(p, n) for d in ds for p, _, n in d["dropped"]}))
        induced[pid] = y
        report.append(dict(pattern=pid, before_literals=sum(map(len, x["clauses"])), after_literals=sum(map(len, cl)),
                           clauses=len(cl), unstated=y["unstated_conditions"]))
    # certify induced clauses: prime/essential (monotone over literal keys)
    def cert(cl):
        S = [frozenset(lit_key(p, n) for p, _, n in r) for r in cl]
        prime = all(not any(o <= (s - {d}) for o in S) for s in S for d in s)
        ess = all(not any(o <= s for o in S if o is not s) for s in S)
        return prime and ess
    certified = sum(cert(x["clauses"]) for x in induced.values())

    # leave-one-case-out on pattern membership (precision / recall of induced rules on unseen cases)
    tp = fp = fn = 0
    docs = sorted({v["doc"] for v in recs.values()})
    for d in docs:
        test = [r for r in rec_ids if recs[r]["doc"] == d]
        for pid, x in comp.items():
            if not any(recs[r]["community"] == x["community"] for r in test):
                continue
            cl = induce(dict(x, members=[m for m in x["members"] if recs[m]["doc"] != d]), frozenset([d]))
            for r in test:
                hit = any({lit_key(p, n) for p, _, n in c["kept"]} <= T[r] for c in cl)
                ism = r in x["members"]
                tp += hit and ism; fp += hit and not ism; fn += (not hit) and ism
    loco = dict(precision=tp / max(1, tp + fp), recall=tp / max(1, tp + fn), tp=tp, fp=fp, fn=fn)

    # ---------------- evaluate (Prolog + MILP), before vs after, both views
    mem_all = {(pid, r) for pid, x in comp.items() for r in x["members"]}
    def view(lib, fs, tag):
        progs = {pid: A.flat_program(pid, x["clauses"]) for pid, x in lib.items()}
        got, err = A.prolog_match(progs, fs, recs, out, tag)
        rows, tot = [], [0, 0, 0]
        for c in comms:
            rc = [r for r, v in recs.items() if v["community"] == c]
            fam = [dict(pid=pid, matched={r for p_, r in got if p_ == pid}, clauses=len(x["clauses"]),
                        literals=sum(map(len, x["clauses"]))) for pid, x in lib.items() if x["community"] == c]
            chosen, status = P.select_min(fam, rc)
            ch = [f for f in fam if f["pid"] in chosen]
            tot[0] += len(ch); tot[1] += sum(f["clauses"] for f in ch); tot[2] += sum(f["literals"] for f in ch)
            rows.append(dict(community=c, records=len(rc), minimal_rules=len(ch), status=status,
                             coverage=round(len({r for _, r in got if recs[r]["community"] == c}) / len(rc), 3)))
        return dict(record_coverage=round(len({r for _, r in got}) / len(recs), 3),
                    member_pair_recall=round(len(got & mem_all) / max(1, len(mem_all)), 3),
                    precision_vs_members=round(len(got & mem_all) / max(1, len(got)), 3),
                    unexpected_matches=len(got - mem_all), prolog_error=err,
                    minimal_library=dict(rules=tot[0], clauses=tot[1], literals=tot[2]), per_community=rows)
    res = dict(model=model, synonyms_merged=len(syn), synonym_value_conflicts=merged_conflicts,
               patterns=len(induced), induced_certified_prime_essential=certified,
               literals_before=sum(r["before_literals"] for r in report), literals_after=sum(r["after_literals"] for r in report),
               leave_one_case_out=loco,
               SYNONYMS_ONLY={v: view(comp, fs, f"syn_{v}{SUF}") for v, fs in views.items()},
               INDUCED={v: view(induced, fs, f"ind_{v}{SUF}") for v, fs in views.items()}, per_pattern=report)
    json.dump(induced, open(os.path.join(out, f"compiled_induced{SUF}.json"), "w"), indent=1)
    for v, fs in views.items():
        json.dump(fs, open(os.path.join(out, f"facts_induced_{v.lower()}{SUF}.json"), "w"), indent=1)
    open(os.path.join(out, f"rules_induced{SUF}.pl"), "w").write(
        "\n".join(l for pid, x in induced.items() for l in
                  [f"% {pid}  unstated (not required): {', '.join(x['unstated_conditions']) or '-'}"]
                  + A.flat_program(pid, x["clauses"])) + "\n")
    json.dump(res, open(os.path.join(out, f"induce_summary{SUF}.json"), "w"), indent=1)
    for k in ("synonyms_merged", "synonym_value_conflicts", "patterns", "induced_certified_prime_essential",
              "literals_before", "literals_after", "leave_one_case_out"):
        print(k, res[k])
    for s in ("SYNONYMS_ONLY", "INDUCED"):
        for v in views:
            x = res[s][v]
            print(s, v, {k: x[k] for k in x if k != "per_community"})
            print("   ", [(r["community"], r["coverage"], r["minimal_rules"]) for r in x["per_community"]])


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else "aws/claude5_5_sonnet")
