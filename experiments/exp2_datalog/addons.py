"""Add-on stages for the three-prompt workflow (pipeline.py outputs are read, never changed).

  minimize   Certified minimal rules.
             Compiled bodies are conjunctions of POSITIVE predicates (explicit negatives are their own
             neg_<pred> predicates), so each pattern is a monotone Boolean function of its literals.
             A monotone function has a unique irredundant DNF: its prime implicants. Hence the
             absorbed flat clause set is the minimum clause count AND minimum literal count among all
             flat Horn programs for the same function. This is certified per pattern by
               (a) exhaustive truth-table equivalence with the raw (unabsorbed) DNF of the Prompt-2 AST,
               (b) primality: dropping any literal from any clause changes the function,
               (c) essentiality: each clause has a witness valuation where only it fires.
             The kit's helper-factoring alternative (one helper per OR-group of alternatives sharing the
             same role variables) is costed with every helper clause counted; the lexicographically
             smaller (clauses, literals, longest body) program is kept and re-verified in SWI-Prolog.
  consensus  Two-extractor consensus facts. A second model re-runs Pass B against the SAME pinned
             registry; only facts both models state (same record, predicate, value; verbatim quotes)
             stay TRUE/FALSE, disagreements become UNKNOWN. Reports Cohen's kappa and re-runs matching
             with model-A, model-B and consensus facts.

usage: python addons.py <out_dir> minimize
       python addons.py <out_dir> consensus <model_B>
       python addons.py <out_dir> judgment <model>      # Pass B facts grounded on judgment text
       python addons.py <out_dir> targeted <model>      # second pass for near-miss conditions
"""
import hashlib, itertools, json, os, re, subprocess, sys
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import pipeline as P                                              # noqa: E402
from llm import WORKERS, chat                                      # noqa: E402


def load(out):
    j = lambda n: json.load(open(os.path.join(out, n)))
    return j("compiled.json"), j("records.json"), j("facts_valid.json"), j("predicate_registry.json")["predicates"]


# --------------------------------------------------------------------------- Prolog matching
def prolog_match(programs, facts, records, out, tag):
    """programs: {pid: [clause text, ...]} (complete clauses incl. helpers). Returns {(pid, rid)}."""
    rid_of = {(v["case"], v["irac"]): r for r, v in records.items()}
    preds = set()
    for f in facts:
        preds.add(((f["pred"] if f["value"] == "TRUE" else "neg_" + f["pred"]), len(f["args"]) + 2))
    body = [":- style_check(-discontiguous).", ":- dynamic matches_irac/3."]
    text = "\n".join(c for cl in programs.values() for c in cl)
    for name, ar in set(re.findall(r"\b([a-z]\w*)\(Case, IRAC((?:, \w+)*)\)", text)):
        pass
    for m in set(re.findall(r"\b([a-z]\w*)\((Case, IRAC[^)]*)\)", text)):
        preds.add((m[0], m[1].count(",") + 1))
    body += [f":- dynamic {n}/{a}." for n, a in sorted(preds) if n != "matches_irac"]
    body += [c for cl in programs.values() for c in cl]
    for f in facts:
        c, i = records[f["rid"]]["case"], records[f["rid"]]["irac"]
        name = f["pred"] if f["value"] == "TRUE" else "neg_" + f["pred"]
        body.append(f"{name}({c}, {i}{''.join(', ' + a for a in f['args'])}).")
    path = os.path.join(out, f"_run_{tag}.pl")
    open(path, "w").write("\n".join(body) + "\n")
    q = subprocess.run(["swipl", "-q", "-g", "forall(matches_irac(C,I,P),(writeq(m(C,I,P)),nl)),halt.", path],
                       capture_output=True, text=True, timeout=600)
    got = set()
    for line in q.stdout.splitlines():
        m = re.match(r"m\((\w+),(\w+),(\w+)\)", line.strip())
        if m and (m.group(1), m.group(2)) in rid_of:
            got.add((m.group(3), rid_of[(m.group(1), m.group(2))]))
    return got, q.stderr.strip()[:300] or None


def flat_program(pid, clauses):
    return [f"matches_irac(Case, IRAC, {pid}) :-\n    " + ",\n    ".join(P.literal_pl(p, v, n) for p, v, n in r) + "."
            for r in clauses]


# --------------------------------------------------------------------------- minimize
def certify(pid, x):
    lits = sorted({(p, tuple(v), n) for r in x["clauses"] for p, v, n in r})
    idx = {l: k for k, l in enumerate(lits)}
    min_cl = [frozenset(idx[(p, tuple(v), n)] for p, v, n in r) for r in x["clauses"]]
    # routes dropped at compile time (e.g. a literal with the wrong arity) are excluded and counted
    raw_all = P.dnf(x["ast"])
    raw = [frozenset(idx[(x["atom_pred"].get(a), tuple(v), n)] for a, v, n in r) for r in raw_all
           if all((x["atom_pred"].get(a), tuple(v), n) in idx for a, v, n in r)]
    dropped_routes = len(raw_all) - len(raw)
    f = lambda cl, val: any(all(val[k] for k in c) for c in cl)
    nvar = len(lits)
    if nvar <= 20:
        vals = itertools.product([False, True], repeat=nvar); mode = f"exhaustive 2^{nvar}"
    else:
        rng = np.random.default_rng(0)
        vals = (tuple(rng.random(nvar) < 0.5) for _ in range(200000)); mode = "random 200,000 (n > 20)"
    checked = 0
    for val in vals:
        assert f(min_cl, val) == f(raw, val), f"{pid}: not equivalent"
        checked += 1
    prime = all(not f(min_cl, tuple(k in (c - {d}) for k in range(nvar))) for c in min_cl for d in c)
    essential = all(f(min_cl, tuple(k in c for k in range(nvar))) and
                    not f([o for o in min_cl if o != c], tuple(k in c for k in range(nvar))) for c in min_cl)
    flat_cost = (len(min_cl), sum(map(len, min_cl)), max(map(len, min_cl)))
    # helper factoring: top AND whose children are literals or OR-groups of literals with identical role vars
    fact = None
    ast = x["ast"]
    if ast.get("op", "").upper() == "AND":
        parts, ok = [], True
        for ch in ast["args"]:
            alts = P.dnf(ch)
            if all(len(a) == 1 for a in alts):
                vs = {tuple(a[0][1]) for a in alts}
                if len(alts) > 1 and len(vs) != 1:
                    ok = False; break
                parts.append([a[0] for a in alts])
            else:
                ok = False; break
        if ok and any(len(p) > 1 for p in parts):
            groups = [p for p in parts if len(p) > 1]
            clauses_n = 1 + sum(len(g) for g in groups)
            literals_n = len(parts) + sum(len(g) for g in groups)
            fact = dict(parts=parts, cost=(clauses_n, literals_n, max(len(parts), 1)))
    choice = "helper_factored" if fact and fact["cost"] < flat_cost else "flat"
    return dict(pattern=pid, literals_universe=nvar, equivalence_check=mode, valuations_checked=checked,
                routes_dropped_at_compile=dropped_routes,
                all_clauses_prime=prime, all_clauses_essential=essential,
                original_cost=dict(zip(("clauses", "literals", "longest"),
                                       (len(raw), sum(map(len, raw)), max(map(len, raw))))),
                flat_minimum=dict(zip(("clauses", "literals", "longest"), flat_cost)),
                helper_factored=dict(zip(("clauses", "literals", "longest"), fact["cost"])) if fact else None,
                chosen=choice,
                status=("OPTIMAL (flat Horn, unique irredundant prime-implicant DNF of a monotone function)"
                        if prime and essential else "BEST_FOUND")
                       + ("; helper-factored program chosen (OPTIMAL_WITHIN_BOUNDS: flat or single-level OR-group helpers)"
                          if choice == "helper_factored" else "")), fact


def factored_program(pid, parts, atom_pred_unused=None):
    lines, main = [], []
    for k, alts in enumerate(parts):
        if len(alts) == 1:
            p, v, n = alts[0]; main.append(P.literal_pl(p, v, n))
        else:
            vs = list(alts[0][1]); h = f"{pid}_g{k}"
            for p, v, n in alts:
                lines.append(f"{h}(Case, IRAC{''.join(', ' + P.pl_var(a) for a in vs)}) :- {P.literal_pl(p, v, n)}.")
            main.append(f"{h}(Case, IRAC{''.join(', ' + P.pl_var(a) for a in vs)})")
    lines.append(f"matches_irac(Case, IRAC, {pid}) :-\n    " + ",\n    ".join(main) + ".")
    return lines


def run_minimize(out):
    comp, recs, facts, reg = load(out)
    certs, programs_min, programs_flat = [], {}, {}
    for pid, x in comp.items():
        cert, fact = certify(pid, x)
        certs.append(cert)
        programs_flat[pid] = flat_program(pid, x["clauses"])
        if cert["chosen"] == "helper_factored":
            # map atom ids to predicates inside parts
            parts = [[(p, v, n) for p, v, n in g] for g in fact["parts"]]
            parts = [[(x["atom_pred"].get(p, p), v, n) for p, v, n in g] for g in parts]
            programs_min[pid] = factored_program(pid, parts)
        else:
            programs_min[pid] = programs_flat[pid]
    a, ea = prolog_match(programs_flat, facts, recs, out, "flat")
    b, eb = prolog_match(programs_min, facts, recs, out, "min")
    tot = lambda key: dict(clauses=sum(c[key]["clauses"] for c in certs if c[key]),
                           literals=sum(c[key]["literals"] for c in certs if c[key]))
    chosen_cost = dict(clauses=sum((c["helper_factored"] if c["chosen"] == "helper_factored" else c["flat_minimum"])["clauses"] for c in certs),
                       literals=sum((c["helper_factored"] if c["chosen"] == "helper_factored" else c["flat_minimum"])["literals"] for c in certs))
    res = dict(patterns=len(certs), certified_optimal_flat=sum(c["all_clauses_prime"] and c["all_clauses_essential"] for c in certs),
               valuations_checked=sum(c["valuations_checked"] for c in certs),
               original_raw_dnf=tot("original_cost"), flat_minimum=tot("flat_minimum"), chosen_library=chosen_cost,
               helper_factoring_chosen=sum(c["chosen"] == "helper_factored" for c in certs),
               prolog_same_matches_flat_vs_chosen=a == b, matches=len(b), prolog_errors=ea or eb)
    open(os.path.join(out, "rules_minimal.pl"), "w").write(
        "% Certified minimal matcher library (addons.py minimize)\n" + "\n".join(l for v in programs_min.values() for l in v) + "\n")
    json.dump(dict(summary=res, certificates=certs), open(os.path.join(out, "minimality_certificates.json"), "w"), indent=1)
    print(json.dumps(res, indent=1))


# --------------------------------------------------------------------------- consensus
def run_consensus(out, model_b):
    import json_repair
    comp, recs, facts_a, reg = load(out)
    comm_preds = defaultdict(set)
    for x in comp.values():
        for r in x["clauses"]:
            for p, _, _ in r:
                comm_preds[x["community"]].add(p)
    SC = P.CH.scoped_preds(comp, list(recs), {r: v["community"] for r, v in recs.items()})
    todo = [rid for rid in recs if SC.get(rid)]
    os.makedirs(os.path.join(out, "facts_B"), exist_ok=True)

    def one(rid):
        preds = SC[rid]
        key = hashlib.md5(json.dumps(preds).encode()).hexdigest()[:8]
        path = os.path.join(out, "facts_B", f"{P.pl_atom(rid)}_{key}.json")
        if os.path.exists(path):
            return rid, json.load(open(path))
        r = {p: {"roles": reg[p]["roles"], "types": reg[p]["types"], "meaning": reg[p]["meaning"]} for p in preds}
        user = (f"PINNED REGISTRY irac_registry_v1 (arguments after Case, IRAC):\n{json.dumps(r)}\n\n"
                + P.record_block(rid, recs[rid]["spans"], 4000) + "\n\n" + P.PB_FORMAT.format())
        res = {"facts": []}
        for _ in range(3):
            try:
                t = chat([{"role": "system", "content": P.PB_SYSTEM}, {"role": "user", "content": user}],
                         model=model_b, max_tokens=8000, timeout=600)
                body = t[t.find("{"): t.rfind("}") + 1]
                res = json_repair.loads(body) if body else {"facts": []}
                if isinstance(res, dict):
                    break
            except Exception:
                pass
        json.dump(res, open(path, "w"), indent=1)
        return rid, res
    with ThreadPoolExecutor(WORKERS) as ex:
        FB = dict(ex.map(one, todo))
    facts_b, rej = [], Counter()
    for rid, res in FB.items():
        for f in (res or {}).get("facts", []) if isinstance(res, dict) else []:
            p = P.pl_atom(f.get("predicate"))
            if p not in reg: rej["unknown_predicate"] += 1; continue
            if len(f.get("args", [])) != len(reg[p]["roles"]): rej["arity"] += 1; continue
            if f.get("value") not in ("TRUE", "FALSE"): rej["value"] += 1; continue
            if not P.quote_ok(recs[rid]["spans"], f.get("span_id"), f.get("quote")): rej["quote_not_verbatim"] += 1; continue
            if f.get("span_id") == "CONCLUSION": rej["conclusion_as_premise"] += 1; continue
            facts_b.append(dict(rid=rid, pred=p, args=[P.pl_atom(a) for a in f["args"]], value=f["value"],
                                span=f["span_id"], quote=f["quote"], kind=f.get("kind")))
    # three-valued label per (record, predicate) for each extractor
    def labels(fs):
        d = defaultdict(set)
        for f in fs:
            d[(f["rid"], f["pred"])].add(f["value"])
        return {k: ("CONFLICT" if len(v) > 1 else next(iter(v))) for k, v in d.items()}
    LA, LB = labels(facts_a), labels(facts_b)
    keys = [(rid, p) for rid in todo for p in SC[rid]]
    ya = [LA.get(k, "UNKNOWN") for k in keys]; yb = [LB.get(k, "UNKNOWN") for k in keys]
    from sklearn.metrics import cohen_kappa_score
    kappa = float(cohen_kappa_score(ya, yb)) if len(set(ya) | set(yb)) > 1 else None
    agree_keys = {k for k in keys if LA.get(k) in ("TRUE", "FALSE") and LA.get(k) == LB.get(k)}
    consensus = [f for f in facts_a if (f["rid"], f["pred"]) in agree_keys]
    progs = {pid: flat_program(pid, x["clauses"]) for pid, x in comp.items()}
    def evaluate(fs, tag):
        got, err = prolog_match(progs, fs, recs, out, tag)
        mem = {(pid, r) for pid, x in comp.items() for r in x["members"]}
        recall = len(got & mem) / max(1, len(mem))
        unexpected = len(got - mem)
        cov = len({r for _, r in got}) / max(1, len(todo))
        return dict(facts=len(fs), matches=len(got), member_pair_recall=recall, unexpected_matches=unexpected,
                    precision_vs_members=len(got & mem) / max(1, len(got)), record_coverage=cov, prolog_errors=err)
    res = dict(model_A="see summary.json", model_B=model_b, records=len(todo),
               facts_B_valid=len(facts_b), facts_B_rejected=dict(rej),
               kappa_record_predicate_3valued=kappa,
               agreement_raw=float(np.mean([a == b for a, b in zip(ya, yb)])),
               consensus_facts=len(consensus),
               A=evaluate(facts_a, "A"), B=evaluate(facts_b, "B"), consensus=evaluate(consensus, "consensus"))
    json.dump(facts_b, open(os.path.join(out, "facts_B_valid.json"), "w"), indent=1)
    json.dump(consensus, open(os.path.join(out, "facts_consensus.json"), "w"), indent=1)
    json.dump(res, open(os.path.join(out, "consensus_summary.json"), "w"), indent=1)
    print(json.dumps(res, indent=1))


# --------------------------------------------------------------------------- judgment grounding
JDIR = os.path.join(HERE, "..", "exp3_contrast", "out", "judgments")


def judgment_spans(doc, reg_text, passages):
    """Extra quotable source spans from the judgment: J_OPEN = opening (first 30%, <= 12k chars:
    header, history, facts, arguments); with passages=True also J1..J6 = the BM25 passages of the
    whole judgment most relevant to the registry predicates (may include the court's findings)."""
    p = os.path.join(JDIR, f"{doc}.txt")
    if not os.path.exists(p):
        return {}
    t = re.sub(r"[ \t]+", " ", open(p).read())
    sp = {"J_OPEN": t[:min(12000, max(3000, int(0.3 * len(t))))]}
    if passages:
        sys.path.insert(0, os.path.join(HERE, "..", "exp3_contrast"))
        from reground import bm25_top, chunks
        for k, c in enumerate(bm25_top(chunks(t), reg_text, k=6), 1):
            sp[f"J{k}"] = c
    return sp


def run_judgment(out, model):
    import json_repair
    comp, recs, facts_irac, reg = load(out)
    comm_preds = defaultdict(set)
    for x in comp.values():
        for r in x["clauses"]:
            for p, _, _ in r:
                comm_preds[x["community"]].add(p)
    SC = P.CH.scoped_preds(comp, list(recs), {r: v["community"] for r, v in recs.items()})
    todo = [rid for rid in recs if SC.get(rid)]
    os.makedirs(os.path.join(out, "facts_J"), exist_ok=True)

    def one(args):
        rid, passages = args
        preds = SC[rid]
        tag = "jp" if passages else "jo"
        key = hashlib.md5(json.dumps(preds).encode()).hexdigest()[:8]
        path = os.path.join(out, "facts_J", f"{P.pl_atom(rid)}_{tag}_{key}.json")
        r = {p: {"roles": reg[p]["roles"], "types": reg[p]["types"], "meaning": reg[p]["meaning"]} for p in preds}
        spans = dict(recs[rid]["spans"])
        spans.update(judgment_spans(recs[rid]["doc"], " ".join(f"{p} {v['meaning']}" for p, v in r.items()), passages))
        if os.path.exists(path):
            return rid, tag, spans, json.load(open(path))
        block = f"RECORD {rid}\n" + "\n".join(f"  [{k}] {v}" for k, v in spans.items())
        user = (f"PINNED REGISTRY irac_registry_v1 (arguments after Case, IRAC):\n{json.dumps(r)}\n\n"
                f"{block[:30000]}\n\nThe [J_*] spans are text of this record's judgment; facts may cite them.\n\n"
                + P.PB_FORMAT.format())
        res = {"facts": []}
        for _ in range(3):
            try:
                t = chat([{"role": "system", "content": P.PB_SYSTEM}, {"role": "user", "content": user}],
                         model=model, max_tokens=8000, timeout=900)
                body = t[t.find("{"): t.rfind("}") + 1]
                res = json_repair.loads(body) if body else {"facts": []}
                if isinstance(res, dict):
                    break
            except Exception:
                pass
        json.dump(res, open(path, "w"), indent=1)
        return rid, tag, spans, res
    jobs = [(rid, pas) for rid in todo for pas in (False, True)]
    with ThreadPoolExecutor(WORKERS) as ex:
        outs = list(ex.map(one, jobs))
    variants, rej = {"opening": [], "opening_passages": []}, Counter()
    for rid, tag, spans, res in outs:
        name = "opening" if tag == "jo" else "opening_passages"
        for f in (res or {}).get("facts", []) if isinstance(res, dict) else []:
            p = P.pl_atom(f.get("predicate"))
            if p not in reg: rej["unknown_predicate"] += 1; continue
            if len(f.get("args", [])) != len(reg[p]["roles"]): rej["arity"] += 1; continue
            if f.get("value") not in ("TRUE", "FALSE"): rej["value"] += 1; continue
            if not P.quote_ok(spans, f.get("span_id"), f.get("quote")): rej["quote_not_verbatim"] += 1; continue
            if f.get("span_id") == "CONCLUSION": rej["conclusion_as_premise"] += 1; continue
            variants[name].append(dict(rid=rid, pred=p, args=[P.pl_atom(a) for a in f["args"]], value=f["value"],
                                       span=f["span_id"], quote=f["quote"], kind=f.get("kind")))
    progs = {pid: flat_program(pid, x["clauses"]) for pid, x in comp.items()}
    mem = {(pid, r) for pid, x in comp.items() for r in x["members"]}
    def evaluate(fs, tag):
        got, err = prolog_match(progs, fs, recs, out, tag)
        fams = []
        for pid, x in comp.items():
            m = {r for p_, r in got if p_ == pid}
            fams.append(dict(pid=pid, community=x["community"], matched=m, clauses=len(x["clauses"]),
                             literals=sum(map(len, x["clauses"]))))
        sel_cov, sel_cost = 0, [0, 0]
        for c in sorted({x["community"] for x in comp.values()}):
            fs_c = [f for f in fams if f["community"] == c]
            chosen, _ = P.select_min(fs_c, None)
            ch = [f for f in fs_c if f["pid"] in chosen]
            sel_cov += len(set().union(*[f["matched"] for f in ch])) if ch else 0
            sel_cost[0] += sum(f["clauses"] for f in ch); sel_cost[1] += sum(f["literals"] for f in ch)
        j_span = sum(1 for f in fs if f["span"].startswith("J"))
        return dict(facts=len(fs), facts_citing_judgment=j_span, matches=len(got),
                    member_pair_recall=len(got & mem) / max(1, len(mem)), unexpected_matches=len(got - mem),
                    precision_vs_members=len(got & mem) / max(1, len(got)),
                    record_coverage=len({r for _, r in got}) / max(1, len(todo)),
                    minimal_selection=dict(records_covered=sel_cov, clauses=sel_cost[0], literals=sel_cost[1]),
                    prolog_errors=None if not err or "Singleton" in err else err)
    res = dict(model=model, records=len(todo), rejected=dict(rej),
               irac_only=evaluate(facts_irac, "irac"),
               irac_plus_judgment_opening=evaluate(variants["opening"], "jo"),
               irac_plus_opening_and_passages=evaluate(variants["opening_passages"], "jp"))
    for k, v in variants.items():
        json.dump(v, open(os.path.join(out, f"facts_judgment_{k}.json"), "w"), indent=1)
    json.dump(res, open(os.path.join(out, "judgment_summary.json"), "w"), indent=1)
    print(json.dumps(res, indent=1))


# --------------------------------------------------------------------------- targeted second pass
TARGET_SYSTEM = P.PB_SYSTEM + """
TARGETED CHECK: you are asked only about the listed conditions for this record. For each, state it
as TRUE or FALSE only if the given text states it (FALSE only for an explicit negative), with a
verbatim quote; otherwise omit it (UNKNOWN). Being asked about a condition is not evidence for it."""


def near_misses(comp, facts, recs, max_missing=2):
    """{rid: set(predicates)} for every record where some clause of a pattern of its community
    misses 1..max_missing conditions. Applied identically to members and non-members."""
    have = defaultdict(set)
    for f in facts:
        have[f["rid"]].add(("neg_" if f["value"] == "FALSE" else "") + f["pred"])
    out = defaultdict(set)
    scope = {r: set(ps) for r, ps in P.CH.scoped_patterns(comp, list(recs), {r: v["community"] for r, v in recs.items()}).items()}
    for pid, x in comp.items():
        for rid, v in recs.items():
            if v["community"] != x["community"] or pid not in scope[rid]:
                continue
            for cl in x["clauses"]:
                need = {("neg_" if n else "") + p for p, _, n in cl}
                miss = need - have[rid]
                if 1 <= len(miss) <= max_missing:
                    out[rid] |= {m.removeprefix("neg_") for m in miss}
    return out


def run_targeted(out, model):
    import json_repair
    comp, recs, _, reg = load(out)
    sys.path.insert(0, os.path.join(HERE, "..", "exp3_contrast"))
    from reground import bm25_top, chunks
    variants = {"realistic": "facts_judgment_opening.json", "full_judgment": "facts_judgment_opening_passages.json"}
    os.makedirs(os.path.join(out, "facts_T"), exist_ok=True)
    progs = {pid: flat_program(pid, x["clauses"]) for pid, x in comp.items()}
    mem = {(pid, r) for pid, x in comp.items() for r in x["members"]}
    nrec = len({r for r, v in recs.items() if any(x["community"] == v["community"] for x in comp.values())})
    results = {}
    for vname, base_file in variants.items():
        base = json.load(open(os.path.join(out, base_file)))
        targets = near_misses(comp, base, recs)

        def one(rid):
            preds = sorted(targets[rid])
            key = hashlib.md5(json.dumps(preds).encode()).hexdigest()[:8]
            path = os.path.join(out, "facts_T", f"{P.pl_atom(rid)}_{vname}_{key}.json")
            spans = dict(recs[rid]["spans"])
            jp = os.path.join(JDIR, f"{recs[rid]['doc']}.txt")
            jt = re.sub(r"[ \t]+", " ", open(jp).read()) if os.path.exists(jp) else ""
            if vname == "realistic":
                spans["J_OPEN"] = jt[:min(12000, max(3000, int(0.3 * len(jt))))] if jt else ""
            else:
                ch = chunks(jt) if jt else []
                k = 0
                for p in preds:                              # 2 most relevant passages per condition
                    for c in (bm25_top(ch, f"{p} {reg[p]['meaning']}", k=2) if ch else []):
                        if c not in spans.values():
                            k += 1; spans[f"J{k}"] = c
            if os.path.exists(path):
                return rid, spans, json.load(open(path))
            r = {p: {"roles": reg[p]["roles"], "types": reg[p]["types"], "meaning": reg[p]["meaning"]} for p in preds}
            block = f"RECORD {rid}\n" + "\n".join(f"  [{k}] {v}" for k, v in spans.items() if v)
            user = (f"CONDITIONS TO CHECK (registry irac_registry_v1; arguments after Case, IRAC):\n{json.dumps(r)}\n\n"
                    f"{block[:30000]}\n\n" + P.PB_FORMAT.format())
            res = {"facts": []}
            for _ in range(3):
                try:
                    t = chat([{"role": "system", "content": TARGET_SYSTEM}, {"role": "user", "content": user}],
                             model=model, max_tokens=6000, timeout=900)
                    body = t[t.find("{"): t.rfind("}") + 1]
                    res = json_repair.loads(body) if body else {"facts": []}
                    if isinstance(res, dict):
                        break
                except Exception:
                    pass
            json.dump(res, open(path, "w"), indent=1)
            return rid, spans, res
        with ThreadPoolExecutor(WORKERS) as ex:
            outs = list(ex.map(one, sorted(targets)))
        have_val = {(f["rid"], f["pred"]): f["value"] for f in base}
        added, conflicts, rej = [], 0, Counter()
        for rid, spans, res in outs:
            for f in (res or {}).get("facts", []) if isinstance(res, dict) else []:
                p = P.pl_atom(f.get("predicate"))
                if p not in reg or p not in targets[rid]: rej["not_a_target"] += 1; continue
                if len(f.get("args", [])) != len(reg[p]["roles"]): rej["arity"] += 1; continue
                if f.get("value") not in ("TRUE", "FALSE"): rej["value"] += 1; continue
                if not P.quote_ok(spans, f.get("span_id"), f.get("quote")): rej["quote_not_verbatim"] += 1; continue
                if f.get("span_id") == "CONCLUSION": rej["conclusion_as_premise"] += 1; continue
                if (rid, p) in have_val and have_val[(rid, p)] != f["value"]:
                    conflicts += 1; continue                     # keep the base fact; count the conflict
                added.append(dict(rid=rid, pred=p, args=[P.pl_atom(a) for a in f["args"]], value=f["value"],
                                  span=f["span_id"], quote=f["quote"], kind=f.get("kind"), targeted=True))
        merged = base + added
        def ev(fs, tag):
            got, err = prolog_match(progs, fs, recs, out, tag)
            return dict(facts=len(fs), matches=len(got), member_pair_recall=len(got & mem) / max(1, len(mem)),
                        unexpected_matches=len(got - mem), precision_vs_members=len(got & mem) / max(1, len(got)),
                        record_coverage=len({r for _, r in got}) / max(1, nrec))
        results[vname] = dict(base=ev(base, f"T0_{vname}"), targeted_records=len(targets),
                              targeted_members=sum(1 for rid in targets for pid, x in comp.items() if rid in x["members"]),
                              facts_added=len(added), conflicts_with_base=conflicts, rejected=dict(rej),
                              after_targeted_pass=ev(merged, f"T1_{vname}"))
        json.dump(merged, open(os.path.join(out, f"facts_targeted_{vname}.json"), "w"), indent=1)
    json.dump(dict(model=model, **results), open(os.path.join(out, "targeted_summary.json"), "w"), indent=1)
    print(json.dumps(results, indent=1))


if __name__ == "__main__":
    out, stage = sys.argv[1], sys.argv[2]
    if stage == "targeted":
        run_targeted(out, sys.argv[3]); sys.exit(0)
    if stage == "minimize":
        run_minimize(out)
    elif stage == "consensus":
        run_consensus(out, sys.argv[3])
    else:
        run_judgment(out, sys.argv[3])
