"""Residual-mining iteration (kit Prompt 1 step 7 / Prompt 3 step 7; paper Algorithm 1 Step 5).

Iteration 1 = existing certified rules + realistic facts (IRAC + judgment opening + targeted pass).
Residual = records of each community matched by no rule. Prompt 1 is re-run on the residual only
(with existing families and covered records as context), new families are lifted by Prompt 2 against
the pinned registry (extended to v2 only where needed), Pass B adds facts for new predicates only
(same realistic evidence), new rules are compiled and certified, and old + new rules are matched
together in SWI-Prolog and re-selected exactly. Original records are never deleted.

usage: python residual.py <out_dir> [model]
"""
import hashlib, json, os, sys
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import addons as A                     # noqa: E402
import pipeline as P                   # noqa: E402
from llm import WORKERS, chat          # noqa: E402


def main(out, model):
    import json_repair
    comp, recs, _, reg_doc = A.load(out)
    reg = dict(reg_doc)
    facts = json.load(open(os.path.join(out, "facts_targeted_realistic.json")))
    progs = {pid: A.flat_program(pid, x["clauses"]) for pid, x in comp.items()}
    got1, _ = A.prolog_match(progs, facts, recs, out, "iter1")
    comms = sorted({v["community"] for v in recs.values()}, key=int)
    covered1 = {r for _, r in got1}
    residual = {c: [r for r, v in recs.items() if v["community"] == c and r not in covered1] for c in comms}
    print("residual records per community:", {c: len(v) for c, v in residual.items()}, flush=True)

    def ask(system, user, max_tokens=16000):
        """Return a JSON object (dict); malformed JSON is repaired, non-objects are retried."""
        for _ in range(3):
            try:
                t = chat([{"role": "system", "content": system}, {"role": "user", "content": user}],
                         model=model, max_tokens=max_tokens, timeout=900)
                try:
                    out = P.parse(t)
                except Exception:
                    out = json_repair.loads(t[t.find("{"): t.rfind("}") + 1])
                if isinstance(out, dict):
                    return out
            except Exception:
                pass
        return {}

    # ---- Prompt 1 on the residual
    p1_sys = P.kit("Prompt_1_Discover_Patterned_IRAC_Groups.txt")
    import chunking as CH
    def run_p1(c):
        path = os.path.join(out, f"r1_p1_{c}.json")
        if os.path.exists(path):
            res = json.load(open(path))
            if CH.cached_ok(res):
                return c, res
        if len(residual[c]) < 2:
            return c, {"families": []}
        if len(residual[c]) > CH.CHUNK_MAX:        # big residual: per chunk, then merge
            res = CH.chunked_p1(c, residual[c], lambda tag, ch: ask_p1(c, ch, tag)[1],
                                lambda r: P.resolve_p1(r, recs, c), P.MAX_FAMILIES)
            if all(res["chunks"]):
                json.dump(res, open(path, "w"), indent=1)
            return c, res
        return ask_p1(c, residual[c], c)
    def ask_p1(c, rids, tag):
        path = os.path.join(out, f"r1_p1_{tag}.json")
        if os.path.exists(path):
            return c, json.load(open(path))
        existing = [dict(family_id=pid, label=x["label"]) for pid, x in comp.items() if x["community"] == c]
        user = (f"CLUSTER {c} (development partition). RESIDUAL-MINING ITERATION 2.\n"
                f"Existing reviewed pattern families (already compiled): {json.dumps(existing)}\n"
                f"Already-covered record IDs: {json.dumps(sorted(r for r in covered1 if recs[r]['community'] == c))}\n"
                "Find NEW recurring families among the residual records below (do not restate existing families\n"
                "unless a residual record realizes a genuinely different complete route of one).\n"
                "Independent matter groups: one per case (the number before '::').\n\n"
                + "\n\n".join(P.record_block(r, recs[r]["spans"]) for r in rids) + "\n\n"
                + P.P1_FORMAT.format(maxf=P.MAX_FAMILIES))
        res = ask(p1_sys, user)
        json.dump(res, open(path, "w"), indent=1)
        return c, res
    with ThreadPoolExecutor(min(WORKERS, len(comms))) as ex:
        R1 = dict(ex.map(run_p1, comms))
    fams = []
    for c, res in R1.items():
        res = P.resolve_p1(res, recs, c)
        for f in (res or {}).get("families", [])[:P.MAX_FAMILIES * len((res or {}).get("chunks", [0]))]:
            mem = [m for m in f.get("member_record_ids", []) if m in residual[c]]
            binds = [b for b in f.get("per_member_slot_bindings", []) if b.get("record_id") in recs]
            ok = [P.quote_ok(recs[b["record_id"]]["spans"], b.get("span_id"), b.get("quote")) for b in binds]
            f.update(community=c, member_record_ids=mem, quote_verified=float(np.mean(ok)) if ok else 0.0,
                     matter_groups=len({recs[m]["doc"] for m in mem}))
            fams.append(f)
    ready = [f for f in fams if f["matter_groups"] >= 2 and f["quote_verified"] >= 0.8
             and f.get("readiness") != "NEEDS_RICHER_REPRESENTATION" and len(f["member_record_ids"]) >= 2]
    print(f"residual P1: {len(fams)} families, {len(ready)} pass the gate", flush=True)

    # ---- Prompt 2 with the pinned registry (extended only where needed)
    p2_sys = P.kit("Prompt_2_Lift_Boolean_IRAC_Patterns.txt")
    new_comp, conflicts = {}, []
    for f in ready:
        pid = f"p{f['community']}_r2_{P.pl_atom(f['family_id'])}"
        path = os.path.join(out, f"r1_p2_{pid}.json")
        spec = json.load(open(path)) if os.path.exists(path) else None
        law, law_keys = P.LAW.law_block(f["member_record_ids"])
        if not isinstance(spec, dict) or "ast" not in spec or (P.LAW.ON and "law_sections" not in spec):
            reg_txt = json.dumps({k: {"roles": v["roles"], "meaning": v["meaning"]} for k, v in reg.items()})[:20000]
            mem = f["member_record_ids"][:8]
            user = ("APPROVED PROMPT 1 GROUP CARD (residual iteration 2):\n"
                    + json.dumps({k: v for k, v in f.items() if k != "per_member_slot_bindings"})[:9000]
                    + "\n\nMEMBER RECORDS:\n" + "\n\n".join(P.record_block(m, recs[m]["spans"], 1200) for m in mem)
                    + ("\n\n" + law if law else "")
                    + "\n\nREGISTRY (pinned irac_registry_v1; reuse when a predicate fits):\n" + reg_txt + "\n\n" + P.P2_FORMAT)
            spec = ask(p2_sys, user, 8000)
            if P.LAW.ON and isinstance(spec, dict):
                spec["law_sections"] = law_keys
            json.dump(spec, open(path, "w"), indent=1)
        amap = {}
        for a in spec.get("atoms", []):
            nm = P.pl_atom(a.get("predicate")); roles = [r.get("role") for r in a.get("roles", [])]
            if nm in reg and len(reg[nm]["roles"]) != len(roles):
                new = f"{nm}_v{len(roles)}"; conflicts.append(dict(pattern=pid, predicate=nm, renamed=new)); nm = new
            if nm not in reg:
                reg[nm] = dict(roles=roles, types=[r.get("type") for r in a.get("roles", [])],
                               meaning=a.get("meaning"), kind=a.get("kind"), version=2)
            amap[a["atom_id"]] = nm
        try:
            routes = P.absorb(P.dnf(spec["ast"]))
        except Exception:
            print(f"  skip {pid}: no compilable AST", flush=True)
            continue
        cl = []
        for r in routes:
            lits = []
            for atom_id, vars_, neg in r:
                p = amap.get(atom_id)
                if p is None or len(vars_) != len(reg[p]["roles"]):
                    lits = None; break
                lits.append([p, list(vars_), neg])
            if lits:
                cl.append(lits)
        if cl:
            new_comp[pid] = dict(community=f["community"], label=f.get("precise_label"), readiness=f.get("readiness"),
                                 members=f["member_record_ids"], clauses=cl, ast=spec["ast"], atom_pred=amap, iteration=2)
    new_preds = {p for x in new_comp.values() for r in x["clauses"] for p, _, _ in r} - set(reg_doc)
    print(f"residual P2: {len(new_comp)} new patterns compiled; registry +{len(new_preds)} predicates (v2)", flush=True)

    # ---- Pass B for new predicates (IRAC + judgment opening), communities with new patterns
    comm_new = defaultdict(set)
    for x in new_comp.values():
        for r in x["clauses"]:
            for p, _, _ in r:
                if p in new_preds:
                    comm_new[x["community"]].add(p)
    todo = [rid for rid, v in recs.items() if comm_new.get(v["community"])]
    def pb(rid):
        preds = sorted(comm_new[recs[rid]["community"]])
        key = hashlib.md5(json.dumps(preds).encode()).hexdigest()[:8]
        path = os.path.join(out, "facts_R2", f"{P.pl_atom(rid)}_{key}.json")
        spans = dict(recs[rid]["spans"]); spans.update(A.judgment_spans(recs[rid]["doc"], "", False))
        if os.path.exists(path):
            return rid, spans, json.load(open(path))
        r = {p: {"roles": reg[p]["roles"], "types": reg[p]["types"], "meaning": reg[p]["meaning"]} for p in preds}
        block = f"RECORD {rid}\n" + "\n".join(f"  [{k}] {v}" for k, v in spans.items())
        res = ask(P.PB_SYSTEM, f"PINNED REGISTRY irac_registry_v2 (new predicates; arguments after Case, IRAC):\n{json.dumps(r)}\n\n"
                  f"{block[:30000]}\n\n" + P.PB_FORMAT.format(), 6000) or {"facts": []}
        os.makedirs(os.path.dirname(path), exist_ok=True)
        json.dump(res, open(path, "w"), indent=1)
        return rid, spans, res
    with ThreadPoolExecutor(WORKERS) as ex:
        outs = list(ex.map(pb, todo))
    added, rej = [], Counter()
    for rid, spans, res in outs:
        for f in (res or {}).get("facts", []) if isinstance(res, dict) else []:
            p = P.pl_atom(f.get("predicate"))
            if p not in new_preds: rej["not_new_predicate"] += 1; continue
            if len(f.get("args", [])) != len(reg[p]["roles"]): rej["arity"] += 1; continue
            if f.get("value") not in ("TRUE", "FALSE"): rej["value"] += 1; continue
            if not P.quote_ok(spans, f.get("span_id"), f.get("quote")): rej["quote_not_verbatim"] += 1; continue
            if f.get("span_id") == "CONCLUSION": rej["conclusion_as_premise"] += 1; continue
            added.append(dict(rid=rid, pred=p, args=[P.pl_atom(a) for a in f["args"]], value=f["value"],
                              span=f["span_id"], quote=f["quote"], kind=f.get("kind")))
    facts2 = facts + added

    # ---- certify new patterns, match old + new together, exact selection, iteration coverage
    certs = [A.certify(pid, x)[0] for pid, x in new_comp.items()]
    allc = dict(comp); allc.update(new_comp)
    progs2 = {pid: A.flat_program(pid, x["clauses"]) for pid, x in allc.items()}
    got2, err = A.prolog_match(progs2, facts2, recs, out, "iter2")
    mem_all = {(pid, r) for pid, x in allc.items() for r in x["members"]}
    rows = []
    for c in comms:
        rc = [r for r, v in recs.items() if v["community"] == c]
        fs = []
        for pid, x in allc.items():
            if x["community"] == c:
                fs.append(dict(pid=pid, matched={r for p_, r in got2 if p_ == pid}, clauses=len(x["clauses"]),
                               literals=sum(map(len, x["clauses"]))))
        chosen, status = P.select_min(fs, rc)
        ch = [f for f in fs if f["pid"] in chosen]
        cov1 = len({r for _, r in got1 if recs[r]["community"] == c}) / len(rc)
        cov2 = len({r for _, r in got2 if recs[r]["community"] == c}) / len(rc)
        rows.append(dict(community=c, records=len(rc), coverage_iteration1=cov1, coverage_iteration2=cov2,
                         new_patterns=sum(1 for x in new_comp.values() if x["community"] == c),
                         minimal_rules=len(ch), minimal_clauses=sum(f["clauses"] for f in ch),
                         minimal_literals=sum(f["literals"] for f in ch), selection_status=status))
    n = len(recs)
    res = dict(model=model, records=n,
               iteration1=dict(patterns=len(comp), record_coverage=len(covered1) / n),
               residual_p1_families=len(fams), residual_ready=len(ready), new_patterns=len(new_comp),
               registry_new_predicates=len(new_preds), schema_conflicts=conflicts, facts_added=len(added),
               facts_rejected=dict(rej), new_patterns_certified_optimal=sum(c["all_clauses_prime"] and c["all_clauses_essential"] for c in certs),
               iteration2=dict(patterns=len(allc), record_coverage=len({r for _, r in got2}) / n,
                               member_pair_recall=len(got2 & mem_all) / max(1, len(mem_all)),
                               precision_vs_members=len(got2 & mem_all) / max(1, len(got2)),
                               unexpected_matches=len(got2 - mem_all)),
               minimal_library=dict(rules=sum(r["minimal_rules"] for r in rows), clauses=sum(r["minimal_clauses"] for r in rows),
                                    literals=sum(r["minimal_literals"] for r in rows)),
               per_community=rows, prolog_errors=None if not err or "Singleton" in err else err)
    json.dump(new_comp, open(os.path.join(out, "compiled_iter2.json"), "w"), indent=1)
    json.dump(dict(version="irac_registry_v2", predicates=reg), open(os.path.join(out, "predicate_registry_v2.json"), "w"), indent=1)
    json.dump(facts2, open(os.path.join(out, "facts_iter2.json"), "w"), indent=1)
    open(os.path.join(out, "rules_iter2.pl"), "w").write("\n".join(l for v in progs2.values() for l in v) + "\n")
    json.dump(dict(summary=res, certificates=certs), open(os.path.join(out, "residual_summary.json"), "w"), indent=1)
    print(json.dumps(res, indent=1))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else "aws/claude5_5_sonnet")
