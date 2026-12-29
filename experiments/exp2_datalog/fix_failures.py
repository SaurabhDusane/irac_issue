"""Fix the two weak spots of the residual iteration.

1. Prompt-2 specs that returned atoms but no AST (output truncated) or nothing: re-ask with a larger
   output budget; if the AST is still missing, ask only for the AST over the atoms already given.
   Repaired patterns are compiled, certified, and get Pass B facts for their new predicates
   (realistic evidence: IRAC + judgment opening), like every other iteration-2 pattern.
2. Declared match views (kit: FULL_RECORD_RECOGNITION must be explicit):
     REALISTIC   IRAC record + judgment opening (what a new case would offer)
     FULL_RECORD + targeted pass over the WHOLE judgment for every near-miss condition (1-2 missing),
                 applied identically to members and non-members. Rules are MATCH_ONLY: they recognise
                 the reasoning a decided record contains, for which the full judgment is the source.

usage: python fix_failures.py <out_dir> [model]
"""
import hashlib, json, os, re, sys
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import addons as A                     # noqa: E402
import pipeline as P                   # noqa: E402
from llm import WORKERS, chat          # noqa: E402

AST_ONLY = """You produced these typed atoms for an IRAC pattern family but the Boolean AST was missing.
Return ONLY the AST over these atom_ids, following the same Boolean language (AND / OR / NOT with
explicit-negative predicates only; preserve correlated routes; vars name shared roles):
{{"ast": {{"op": "AND", "args": [{{"atom": "a1", "vars": ["Role"]}}, ...]}}}}"""


def ask(model, system, user, max_tokens):
    import json_repair
    for _ in range(3):
        try:
            t = chat([{"role": "system", "content": system}, {"role": "user", "content": user}],
                     model=model, max_tokens=max_tokens, timeout=900)
            try:
                o = P.parse(t)
            except Exception:
                o = json_repair.loads(t[t.find("{"): t.rfind("}") + 1])
            if isinstance(o, dict):
                return o
        except Exception:
            pass
    return {}


def compile_spec(spec, reg, pid, conflicts):
    amap = {}
    for a in spec.get("atoms", []):
        nm = P.pl_atom(a.get("predicate")); roles = [r.get("role") for r in a.get("roles", [])]
        if nm in reg and len(reg[nm]["roles"]) != len(roles):
            new = f"{nm}_v{len(roles)}"; conflicts.append(dict(pattern=pid, predicate=nm, renamed=new)); nm = new
        if nm not in reg:
            reg[nm] = dict(roles=roles, types=[r.get("type") for r in a.get("roles", [])],
                           meaning=a.get("meaning"), kind=a.get("kind"), version=2)
        amap[a["atom_id"]] = nm
    cl = []
    for r in P.absorb(P.dnf(spec["ast"])):
        lits = []
        for atom_id, vars_, neg in r:
            p = amap.get(atom_id)
            if p is None or len(vars_) != len(reg[p]["roles"]):
                lits = None; break
            lits.append([p, list(vars_), neg])
        if lits:
            cl.append(lits)
    return amap, cl


def main(out, model):
    comp, recs, _, reg0 = A.load(out)
    new_comp = json.load(open(os.path.join(out, "compiled_iter2.json")))
    reg = json.load(open(os.path.join(out, "predicate_registry_v2.json")))["predicates"]
    facts = json.load(open(os.path.join(out, "facts_iter2.json")))
    p2_sys = P.kit("Prompt_2_Lift_Boolean_IRAC_Patterns.txt")

    # ---------------- 1. repair failed Prompt-2 specs
    cards = {}
    for c in sorted({v["community"] for v in recs.values()}):
        path = os.path.join(out, f"r1_p1_{c}.json")
        for f in (P.resolve_p1(json.load(open(path)), recs, c).get("families", []) if os.path.exists(path) else []):
            cards[f"p{c}_r2_{P.pl_atom(f['family_id'])}"] = (c, f)
    repaired, conflicts = {}, []
    for pid, (c, f) in cards.items():
        if pid in new_comp:
            continue
        path = os.path.join(out, f"r1_p2_{pid}.json")
        spec = json.load(open(path)) if os.path.exists(path) else {}
        mem = [m for m in f.get("member_record_ids", []) if m in recs and recs[m]["community"] == c]
        if len({recs[m]["doc"] for m in mem}) < 2:
            continue
        if not isinstance(spec, dict) or not spec.get("atoms"):
            reg_txt = json.dumps({k: {"roles": v["roles"], "meaning": v["meaning"]} for k, v in reg.items()})[:20000]
            user = ("APPROVED PROMPT 1 GROUP CARD (residual iteration 2):\n"
                    + json.dumps({k: v for k, v in f.items() if k != "per_member_slot_bindings"})[:9000]
                    + "\n\nMEMBER RECORDS:\n" + "\n\n".join(P.record_block(m, recs[m]["spans"], 1200) for m in mem[:8])
                    + ("\n\n" + P.LAW.law_block(mem)[0] if P.LAW.ON and P.LAW.law_block(mem)[0] else "")
                    + "\n\nREGISTRY (pinned; reuse when a predicate fits):\n" + reg_txt + "\n\n" + P.P2_FORMAT
                    + "\nKeep atom meanings to one short sentence so the full JSON fits.")
            spec = ask(model, p2_sys, user, 16000)
        how = "full re-ask"
        if spec.get("atoms") and "ast" not in spec:
            extra = ask(model, p2_sys, "ATOMS:\n" + json.dumps(spec["atoms"]) + "\n\nGROUP CARD:\n"
                        + json.dumps({k: f.get(k) for k in ("precise_label", "governing_rule_or_test", "mandatory_slots",
                                                             "independent_alternative_slots", "complete_correlated_routes",
                                                             "explicit_negative_conditions")})[:6000] + "\n\n" + AST_ONLY.format(), 4000)
            if extra.get("ast"):
                spec["ast"] = extra["ast"]; how = "AST-only completion"
        json.dump(spec, open(path, "w"), indent=1)
        try:
            amap, cl = compile_spec(spec, reg, pid, conflicts)
        except Exception as e:
            print(f"  still failing {pid}: {e!r}"[:160]); continue
        if cl:
            repaired[pid] = dict(community=c, label=f.get("precise_label"), readiness=f.get("readiness"),
                                 members=mem, clauses=cl, ast=spec["ast"], atom_pred=amap, iteration=2, repair=how)
    print(f"repaired {len(repaired)} pattern(s): {list(repaired)}", flush=True)

    # Pass B (realistic) for predicates new in the repaired patterns
    known = {f["pred"] for f in facts} | set(reg0)
    comm_new = defaultdict(set)
    for x in repaired.values():
        for r in x["clauses"]:
            for p, _, _ in r:
                comm_new[x["community"]].add(p)
    SC = P.CH.scoped_preds(repaired, list(recs), {r: v["community"] for r, v in recs.items()})
    def pb(rid):
        preds = SC[rid]
        key = hashlib.md5(json.dumps(preds).encode()).hexdigest()[:8]
        path = os.path.join(out, "facts_R2", f"{P.pl_atom(rid)}_{key}.json")
        spans = dict(recs[rid]["spans"]); spans.update(A.judgment_spans(recs[rid]["doc"], "", False))
        if os.path.exists(path):
            return rid, spans, json.load(open(path))
        r = {p: {"roles": reg[p]["roles"], "types": reg[p]["types"], "meaning": reg[p]["meaning"]} for p in preds}
        block = f"RECORD {rid}\n" + "\n".join(f"  [{k}] {v}" for k, v in spans.items())
        res = ask(model, P.PB_SYSTEM, f"PINNED REGISTRY irac_registry_v2 (arguments after Case, IRAC):\n{json.dumps(r)}\n\n"
                  f"{block[:30000]}\n\n" + P.PB_FORMAT.format(), 6000)
        os.makedirs(os.path.dirname(path), exist_ok=True); json.dump(res, open(path, "w"), indent=1)
        return rid, spans, res
    todo = [rid for rid in recs if SC.get(rid)]
    with ThreadPoolExecutor(WORKERS) as ex:
        outs = list(ex.map(pb, todo))
    have = {(f["rid"], f["pred"], f["value"]) for f in facts}
    for rid, spans, res in outs:
        for f in res.get("facts", []) if isinstance(res, dict) else []:
            p = P.pl_atom(f.get("predicate"))
            if p in reg and len(f.get("args", [])) == len(reg[p]["roles"]) and f.get("value") in ("TRUE", "FALSE") \
                    and P.quote_ok(spans, f.get("span_id"), f.get("quote")) and f.get("span_id") != "CONCLUSION" \
                    and (rid, p, f["value"]) not in have:
                facts.append(dict(rid=rid, pred=p, args=[P.pl_atom(a) for a in f["args"]], value=f["value"],
                                  span=f["span_id"], quote=f["quote"], kind=f.get("kind")))
    new_comp.update(repaired)
    allc = dict(comp); allc.update(new_comp)
    certs = [A.certify(pid, x)[0] for pid, x in repaired.items()]

    # ---------------- 1b. REALISTIC targeted pass (IRAC + judgment opening only) for EVERY pattern incl. iteration 2
    #      (the addons targeted pass ran before residual mining, so iteration-2 patterns never had one)
    have_r = defaultdict(set)
    for f in facts:
        have_r[f["rid"]].add(("neg_" if f["value"] == "FALSE" else "") + f["pred"])
    targets_r = defaultdict(set)
    scope = {r: set(ps) for r, ps in P.CH.scoped_patterns(allc, list(recs), {r: v["community"] for r, v in recs.items()}).items()}
    for pid, x in allc.items():
        for rid, v in recs.items():
            if v["community"] != x["community"] or pid not in scope[rid]:
                continue
            for cl in x["clauses"]:
                miss = {("neg_" if n else "") + p for p, _, n in cl} - have_r[rid]
                if 1 <= len(miss) <= 2:
                    targets_r[rid] |= {m.removeprefix("neg_") for m in miss if m.removeprefix("neg_") in reg}
    def tpr(rid):
        preds = sorted(targets_r[rid])
        key = hashlib.md5(json.dumps(preds).encode()).hexdigest()[:8]
        path = os.path.join(out, "facts_T2R", f"{P.pl_atom(rid)}_{key}.json")
        spans = {k: v for k, v in recs[rid]["spans"].items() if k != "CONCLUSION"}
        spans.update(A.judgment_spans(recs[rid]["doc"], "", False))
        if os.path.exists(path):
            return rid, spans, json.load(open(path))
        r = {p: {"roles": reg[p]["roles"], "types": reg[p]["types"], "meaning": reg[p]["meaning"]} for p in preds}
        block = f"RECORD {rid}\n" + "\n".join(f"  [{kk}] {vv}" for kk, vv in spans.items())
        res = ask(model, A.TARGET_SYSTEM, f"CONDITIONS TO CHECK (registry irac_registry_v2; arguments after Case, IRAC):\n"
                  f"{json.dumps(r)}\n\n{block[:30000]}\n\n" + P.PB_FORMAT.format(), 6000)
        os.makedirs(os.path.dirname(path), exist_ok=True); json.dump(res, open(path, "w"), indent=1)
        return rid, spans, res
    with ThreadPoolExecutor(WORKERS) as ex:
        routs = list(ex.map(tpr, sorted(r for r in targets_r if targets_r[r])))
    vals_r = {(f["rid"], f["pred"]): f["value"] for f in facts}
    added_r = 0
    for rid, spans, res in routs:
        for f in res.get("facts", []) if isinstance(res, dict) else []:
            p = P.pl_atom(f.get("predicate"))
            if p not in targets_r[rid] or len(f.get("args", [])) != len(reg[p]["roles"]) or f.get("value") not in ("TRUE", "FALSE") \
                    or not P.quote_ok(spans, f.get("span_id"), f.get("quote")) or (rid, p) in vals_r:
                continue
            vals_r[(rid, p)] = f["value"]
            facts.append(dict(rid=rid, pred=p, args=[P.pl_atom(a) for a in f["args"]], value=f["value"],
                              span=f["span_id"], quote=f["quote"], kind=f.get("kind"), targeted_realistic=True)); added_r += 1
    print(f"realistic targeted pass: {len(routs)} records, {added_r} facts added", flush=True)

    # ---------------- 2. FULL_RECORD view: targeted whole-judgment pass for every near-miss condition
    sys.path.insert(0, os.path.join(HERE, "..", "exp3_contrast"))
    from reground import bm25_top, chunks
    full_base = facts + [f for f in json.load(open(os.path.join(out, "facts_targeted_full_judgment.json")))
                         if (f["rid"], f["pred"], f["value"]) not in {(g["rid"], g["pred"], g["value"]) for g in facts}]
    have_f = defaultdict(set)
    for f in full_base:
        have_f[f["rid"]].add(("neg_" if f["value"] == "FALSE" else "") + f["pred"])
    targets = defaultdict(set)
    for pid, x in allc.items():
        for rid, v in recs.items():
            if v["community"] != x["community"] or pid not in scope[rid]:
                continue
            for cl in x["clauses"]:
                miss = {("neg_" if n else "") + p for p, _, n in cl} - have_f[rid]
                if 1 <= len(miss) <= 2:
                    targets[rid] |= {m.removeprefix("neg_") for m in miss}
    def tp(rid):
        preds = sorted(targets[rid])
        key = hashlib.md5(json.dumps(preds).encode()).hexdigest()[:8]
        path = os.path.join(out, "facts_T2", f"{P.pl_atom(rid)}_{key}.json")
        jp = os.path.join(A.JDIR, f"{recs[rid]['doc']}.txt")
        jt = re.sub(r"[ \t]+", " ", open(jp).read()) if os.path.exists(jp) else ""
        spans = dict(recs[rid]["spans"]); k = 0
        ch = chunks(jt) if jt else []
        for p in preds:
            for c in (bm25_top(ch, f"{p} {reg[p]['meaning']}", k=2) if ch else []):
                if c not in spans.values():
                    k += 1; spans[f"J{k}"] = c
        if os.path.exists(path):
            return rid, spans, json.load(open(path))
        r = {p: {"roles": reg[p]["roles"], "types": reg[p]["types"], "meaning": reg[p]["meaning"]} for p in preds}
        block = f"RECORD {rid}\n" + "\n".join(f"  [{kk}] {vv}" for kk, vv in spans.items())
        res = ask(model, A.TARGET_SYSTEM, f"CONDITIONS TO CHECK (registry irac_registry_v2; arguments after Case, IRAC):\n"
                  f"{json.dumps(r)}\n\n{block[:30000]}\n\n" + P.PB_FORMAT.format(), 6000)
        os.makedirs(os.path.dirname(path), exist_ok=True); json.dump(res, open(path, "w"), indent=1)
        return rid, spans, res
    with ThreadPoolExecutor(WORKERS) as ex:
        touts = list(ex.map(tp, sorted(targets)))
    vals = {(f["rid"], f["pred"]): f["value"] for f in full_base}
    full = list(full_base); added, conflicts_t = 0, 0
    for rid, spans, res in touts:
        for f in res.get("facts", []) if isinstance(res, dict) else []:
            p = P.pl_atom(f.get("predicate"))
            if p not in targets[rid] or len(f.get("args", [])) != len(reg[p]["roles"]) or f.get("value") not in ("TRUE", "FALSE") \
                    or not P.quote_ok(spans, f.get("span_id"), f.get("quote")) or f.get("span_id") == "CONCLUSION":
                continue
            if (rid, p) in vals and vals[(rid, p)] != f["value"]:
                conflicts_t += 1; continue
            full.append(dict(rid=rid, pred=p, args=[P.pl_atom(a) for a in f["args"]], value=f["value"],
                             span=f["span_id"], quote=f["quote"], kind=f.get("kind"), targeted=True)); added += 1

    # argument canonicalisation (same party named differently within one record)
    from canon_args import canonicalise
    facts, m1 = canonicalise(facts, reg); full, m2 = canonicalise(full, reg)
    print(f"argument canonicalisation: {m1} realistic / {m2} full-record constant merges", flush=True)

    # ---------------- evaluate both views
    progs = {pid: A.flat_program(pid, x["clauses"]) for pid, x in allc.items()}
    mem_all = {(pid, r) for pid, x in allc.items() for r in x["members"]}
    comms = sorted({v["community"] for v in recs.values()}, key=int)
    def view(fs, tag):
        got, err = A.prolog_match(progs, fs, recs, out, tag)
        rows, lib = [], [0, 0, 0]
        for c in comms:
            rc = [r for r, v in recs.items() if v["community"] == c]
            fam = [dict(pid=pid, matched={r for p_, r in got if p_ == pid}, clauses=len(x["clauses"]),
                        literals=sum(map(len, x["clauses"]))) for pid, x in allc.items() if x["community"] == c]
            chosen, status = P.select_min(fam, rc)
            ch = [f for f in fam if f["pid"] in chosen]
            lib[0] += len(ch); lib[1] += sum(f["clauses"] for f in ch); lib[2] += sum(f["literals"] for f in ch)
            rows.append(dict(community=c, records=len(rc), coverage=len({r for _, r in got if recs[r]["community"] == c}) / len(rc),
                             minimal_rules=len(ch), status=status))
        return dict(facts=len(fs), record_coverage=len({r for _, r in got}) / len(recs),
                    member_pair_recall=len(got & mem_all) / max(1, len(mem_all)),
                    precision_vs_members=len(got & mem_all) / max(1, len(got)), unexpected_matches=len(got - mem_all),
                    minimal_library=dict(rules=lib[0], clauses=lib[1], literals=lib[2]), per_community=rows)
    res = dict(model=model, patterns=len(allc), realistic_targeted_facts_added=added_r, repaired_patterns=list(repaired), repaired_certified_optimal=
               sum(c["all_clauses_prime"] and c["all_clauses_essential"] for c in certs), schema_conflicts=conflicts,
               targeted_records_full=len(targets), targeted_facts_added=added, targeted_conflicts=conflicts_t,
               REALISTIC=view(facts, "v_real"), FULL_RECORD=view(full, "v_full"))
    json.dump(new_comp, open(os.path.join(out, "compiled_iter2.json"), "w"), indent=1)
    json.dump(dict(version="irac_registry_v2", predicates=reg), open(os.path.join(out, "predicate_registry_v2.json"), "w"), indent=1)
    json.dump(facts, open(os.path.join(out, "facts_iter2_realistic.json"), "w"), indent=1)
    json.dump(full, open(os.path.join(out, "facts_iter2_full_record.json"), "w"), indent=1)
    open(os.path.join(out, "rules_iter2.pl"), "w").write("\n".join(l for v in progs.values() for l in v) + "\n")
    json.dump(res, open(os.path.join(out, "fix_summary.json"), "w"), indent=1)
    print(json.dumps({k: v for k, v in res.items()}, indent=1))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else "aws/claude5_5_sonnet")
