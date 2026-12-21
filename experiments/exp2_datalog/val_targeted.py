"""Targeted whole-judgment fact pass on held-out val records (FULL_RECORD view), then rescoring.

Applied identically to every routed val record (label-blind): for each clause of the certified, induced and
induced+negatives libraries that a record misses by 1-2 literals, the missing predicates are looked up in
the record's whole judgment (BM25 passages per predicate) with the targeted Pass B prompt. Facts need
verbatim quotes; the CONCLUSION span is never offered. Existing values are never overwritten.

usage: python val_targeted.py <out_dir> <heldout_dir> [model]
"""
import hashlib, json, os, re, sys
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, "..", "exp3_contrast"))
import addons as A                     # noqa: E402
import pipeline as P                   # noqa: E402
from fix_failures import ask           # noqa: E402
from llm import WORKERS                # noqa: E402
from reground import bm25_top, chunks  # noqa: E402

STRICT = os.environ.get("STRICT", "") == "1"
TAG = "_strict" if STRICT else ""
GUARD = """
CASE-SPECIFIC GUARD: a fact must be about THIS record's own parties, proceedings and issue (the issue in
[ISSUE] and its facts [F*]). Judgments quote other decisions and state general law: a passage describing a
CITED case, a hypothetical, an argument of counsel, or a general proposition of law is NOT evidence that the
condition holds in this record. If the passage is about anything other than this record's own dispute, omit it."""


def canon_facts(facts, syn):
    by = defaultdict(list)
    for f in facts:
        g = dict(f)
        if f["pred"] in syn:
            g["pred"], g["args"] = syn[f["pred"]][0], [f["args"][i] for i in syn[f["pred"]][1]]
        by[(g["rid"], g["pred"])].append(g)
    return [l[0] for l in by.values() if len({g["value"] for g in l}) == 1]


def main(out, hd, model):
    comp, recs, _, _ = A.load(out)
    comp = dict(comp); comp.update(json.load(open(os.path.join(out, "compiled_iter2.json"))))
    libs = {"certified": comp,
            "induced": json.load(open(os.path.join(out, "compiled_induced.json"))),
            "induced_neg": json.load(open(os.path.join(out, "compiled_induced_neg.json")))}
    syn = json.load(open(os.path.join(out, "synonyms.json")))
    reg = json.load(open(os.path.join(out, "predicate_registry_v2.json")))["predicates"]
    routing = json.load(open(os.path.join(hd, "val_routing.json")))
    base = json.load(open(os.path.join(hd, "val_facts.json")))
    raw, V = {}, {}
    for rid, r in routing.items():
        doc, k = rid.split("::issue_"); k = int(k)
        if doc not in raw:
            raw[doc] = json.load(open(os.path.join(P.DATA, "train", f"{doc}.json")))["issues"]
        V[rid] = dict(case=f"c{doc}", irac=f"i{k}", community=r["community"], doc=doc,
                      spans={a: b for a, b in P.record_spans(raw[doc][k]).items() if a != "CONCLUSION"})
    J = {}
    for rid in V:
        p = os.path.join(hd, "judge", f"{P.pl_atom(rid)}.json")
        J[rid] = json.load(open(p))["follows"] if os.path.exists(p) else []

    # ---------------- near-miss targets (union over the three libraries)
    targets = defaultdict(set)
    for name, lib in libs.items():
        fs = base if name == "certified" else canon_facts(base, syn)
        have = defaultdict(set)
        for f in fs:
            have[f["rid"]].add(("neg_" if f["value"] == "FALSE" else "") + f["pred"])
        scope = {r: set(ps) for r, ps in P.CH.scoped_patterns(lib, list(V), {r: v["community"] for r, v in V.items()}).items()}
        for pid, x in lib.items():
            for rid, v in V.items():
                if v["community"] != x["community"] or pid not in scope[rid]:
                    continue
                for cl in x["clauses"]:
                    miss = {("neg_" if n else "") + p for p, _, n in cl} - have[rid]
                    if 1 <= len(miss) <= 2:
                        targets[rid] |= {m.removeprefix("neg_") for m in miss}
    targets = {r: {p for p in ps if p in reg} for r, ps in targets.items()}
    targets = {r: ps for r, ps in targets.items() if ps}
    print(f"targeted records {len(targets)} / {len(V)}; predicate lookups {sum(map(len, targets.values()))}", flush=True)

    def tp(rid):
        preds = sorted(targets[rid])
        key = hashlib.md5(json.dumps(preds).encode()).hexdigest()[:8]
        path = os.path.join(hd, "facts_targeted" + TAG, f"{P.pl_atom(rid)}_{key}.json")
        jp = os.path.join(A.JDIR, f"{V[rid]['doc']}.txt")
        jt = re.sub(r"[ \t]+", " ", open(jp).read()) if os.path.exists(jp) else ""
        spans = dict(V[rid]["spans"]); spans.update(A.judgment_spans(V[rid]["doc"], "", False))
        ch, k = (chunks(jt) if jt else []), 0
        for p in preds:
            for c in (bm25_top(ch, f"{p.replace('_', ' ')} {reg[p]['meaning']}", k=2) if ch else []):
                if c not in spans.values():
                    k += 1; spans[f"J{k}"] = c
        if os.path.exists(path):
            return rid, spans, json.load(open(path))
        r = {p: {"roles": reg[p]["roles"], "types": reg[p]["types"], "meaning": reg[p]["meaning"]} for p in preds}
        block = f"RECORD {rid}\n" + "\n".join(f"  [{a}] {b}" for a, b in spans.items())
        res = ask(model, A.TARGET_SYSTEM + (GUARD if STRICT else ""), f"CONDITIONS TO CHECK (registry irac_registry_v2; arguments after Case, IRAC):\n"
                  f"{json.dumps(r)}\n\n{block[:40000]}\n\n" + P.PB_FORMAT.format(), 6000)
        os.makedirs(os.path.dirname(path), exist_ok=True); json.dump(res, open(path, "w"), indent=1)
        return rid, spans, res
    with ThreadPoolExecutor(WORKERS) as ex:
        outs = list(ex.map(tp, sorted(targets)))
    vals = {(f["rid"], f["pred"]): f["value"] for f in base}
    full, added, conflicts, rejected = list(base), 0, 0, 0
    for rid, spans, res in outs:
        for f in res.get("facts", []) if isinstance(res, dict) else []:
            p = P.pl_atom(f.get("predicate"))
            if p not in targets[rid] or len(f.get("args", [])) != len(reg[p]["roles"]) or f.get("value") not in ("TRUE", "FALSE") \
                    or not P.quote_ok(spans, f.get("span_id"), f.get("quote")):
                rejected += 1; continue
            if (rid, p) in vals:
                conflicts += vals[(rid, p)] != f["value"]; continue
            vals[(rid, p)] = f["value"]
            full.append(dict(rid=rid, pred=p, args=[P.pl_atom(a) for a in f["args"]], value=f["value"],
                             span=f["span_id"], quote=f["quote"], targeted=True)); added += 1
    print(f"targeted facts added {added}, rejected {rejected}, conflicts with existing {conflicts}", flush=True)

    # ---------------- score
    comms = sorted({v["community"] for v in V.values()}, key=int)
    def score(lib, fs, tag):
        progs = {pid: A.flat_program(pid, x["clauses"]) for pid, x in lib.items()}
        got, _ = A.prolog_match(progs, fs, V, hd, tag)
        lab = {(p, r) for r in V for p in J[r]}
        t = len(got & lab)
        rows = [dict(community=c, covered=len({r for p_, r in got if V[r]["community"] == c}),
                     tp=len({x for x in got & lab if V[x[1]]["community"] == c}),
                     fp=len({x for x in got - lab if V[x[1]]["community"] == c}),
                     fn=len({x for x in lab - got if V[x[1]]["community"] == c})) for c in comms]
        return dict(matches=len(got), covered_records=len({r for _, r in got}), precision=round(t / max(1, len(got)), 3),
                    recall=round(t / max(1, len(lab)), 3), f1=round(2 * t / max(1, len(got) + len(lab)), 3), per_community=rows)
    res = dict(model=model, records=len(V), judged_pairs=sum(map(len, J.values())), targeted_records=len(targets),
               facts_added=added, facts_rejected=rejected, conflicts=conflicts)
    for name, lib in libs.items():
        for view, fs in (("REALISTIC", base), ("FULL_RECORD", full)):
            res[f"{name}/{view}"] = score(lib, fs if name == "certified" else canon_facts(fs, syn), f"vt{TAG}_{name}_{view}")
    json.dump(full, open(os.path.join(hd, f"val_facts_full_record{TAG}.json"), "w"), indent=1)
    json.dump(res, open(os.path.join(hd, f"val_targeted_summary{TAG}.json"), "w"), indent=1)
    for k, v in res.items():
        if isinstance(v, dict):
            print(f"{k:28s}", {a: v[a] for a in v if a != "per_community"})
            print(" " * 30, [(r["community"], r["covered"], r["tp"], r["fp"], r["fn"]) for r in v["per_community"]])
        else:
            print(k, v)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else "aws/claude5_5_sonnet")
