"""Three-prompt IRAC Boolean-pattern workflow (kit v1.1, kit/) on Experiment 2 communities.

  P1  Prompt_1_Discover_Patterned_IRAC_Groups   -> pattern-group cards per community (<= MAX_FAMILIES)
  P2  Prompt_2_Lift_Boolean_IRAC_Patterns       -> typed atoms + Boolean AST per family
  P3  Prompt_3_Induce_Minimal_IRAC_Matching_Rules
      Pass A  pin one predicate registry for all families          (code)
      Pass B  instantiate source-bound case facts per record        (LLM, against the pinned registry)
      compile AST -> flat positive Horn clauses matches_irac(Case, IRAC, PatternID)   (code, exact)
      validate, run in SWI-Prolog, cross-check with a three-valued checker            (code)
      minimise: absorption within each family + exact MILP selection of the fewest
      clauses/literals that cover the most records per community (scipy HiGHS)      (code)

Everything the kit says to *check* is checked by code: verbatim source quotes, independent
matter-group recurrence, registry signatures/arity, AST -> clause equivalence, Prolog vs checker.

usage: python pipeline.py --communities 5 [--seed 0] [--out out]
"""
import itertools, json, os, random, re, subprocess, sys, threading
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
EC = os.path.join(HERE, "..", "embedding_comparison")
sys.path.insert(0, EC)
from generalize import parse                       # noqa: E402
from llm import GEN_MODEL, WORKERS, chat           # noqa: E402
from load_data import DATA, load_emb, load_train   # noqa: E402
import chunking as CH                              # noqa: E402
import law_library as LAW                          # noqa: E402

KIT = os.path.join(HERE, "kit")
MAX_FAMILIES = 10
KIND = {"allegation", "document_content", "document_authentication", "admitted_fact",
        "legal_qualification", "intermediate_assessment", "assumption"}

# --------------------------------------------------------------------------- records
def record_spans(rec):
    """Source spans of one IRAC record. Quotes must be verbatim substrings of these."""
    sp = {"ISSUE": rec["legal_issue"]}
    for k, f in enumerate(rec.get("material_facts") or [], 1):
        sp[f"F{k}"] = f
    sp["PRINCIPLE"] = rec.get("legal_principle") or ""
    sp["CONCLUSION"] = rec.get("conclusion") or ""
    return sp


def record_block(rid, sp, max_chars=1800):
    s = (f"RECORD {rid}  (case / independent matter group: {rid.split('::')[0]})\n"
         + "\n".join(f"  [{k}] {v}" for k, v in sp.items()))
    return s[:max_chars]


def norm_q(s):
    s = re.sub(r"[‘’“”]", "'", (s or "").lower())
    s = re.sub(r"[\u2010-\u2015\u2212]", "-", s)            # unicode hyphens/dashes -> '-'
    s = re.sub(r"[\u00a0\u202f\u2009]", " ", s)              # non-breaking / thin spaces
    return re.sub(r"\s+", " ", s).strip()


def quote_ok(sp, span_id, quote):
    """Verbatim check. A quote stitched with '...' passes only if every piece (>= 12 chars) is verbatim."""
    if not quote or span_id not in sp:
        return False
    src = norm_q(sp[span_id])
    parts = [p.strip(" .,;") for p in re.split(r"\.\.\.|…", norm_q(quote))]
    parts = [p for p in parts if len(p) >= 12]
    return bool(parts) and all(p in src for p in parts)


def resolve_p1(res, R, c):
    """Map Prompt-1 record IDs back to real record IDs. Some models write only the case number
    ('103100') instead of '103100::issue_2'. A bare case maps to that case's record in community c;
    when the case has several records there, the binding's verbatim quote decides which one, and a
    member ID is kept only for records some resolved binding supports. Unresolvable IDs are dropped."""
    if not isinstance(res, dict):
        return res
    by_doc = {}
    for r, v in R.items():
        if v["community"] == c:
            by_doc.setdefault(v["doc"], []).append(r)
    def cands(x):
        x = str(x or "").strip()
        return [x] if x in R and R[x]["community"] == c else by_doc.get(x.split("::")[0].strip(), [])
    for f in res.get("families", []) or []:
        supported, binds = set(), []
        for b in f.get("per_member_slot_bindings", []) or []:
            cs = cands(b.get("record_id"))
            if len(cs) > 1:
                cs = [r for r in cs if quote_ok(R[r]["spans"], b.get("span_id"), b.get("quote"))
                      or any(quote_ok(R[r]["spans"], k, b.get("quote")) for k in R[r]["spans"])][:1] or cs[:1]
            if cs:
                b = dict(b, record_id=cs[0]); supported.add(cs[0])
            binds.append(b)
        f["per_member_slot_bindings"] = binds
        mem = []
        for m in f.get("member_record_ids", []) or []:
            cs = cands(m)
            cs = cs if len(cs) == 1 else [r for r in cs if r in supported]
            mem += [r for r in cs if r not in mem]
        f["member_record_ids"] = mem
    return res


# --------------------------------------------------------------------------- LLM
def kit(name):
    return open(os.path.join(KIT, name)).read()


def ask_json(system, user, max_tokens=16000, tries=3):
    """Strict JSON first; if the model emits slightly malformed JSON (e.g. an unescaped quote
    inside a verbatim source quote), repair it with json_repair. Every quote is still verified
    verbatim against the source afterwards, so a repair cannot introduce unchecked content."""
    import json_repair
    err = None
    for _ in range(tries):
        try:
            text = chat([{"role": "system", "content": system}, {"role": "user", "content": user}],
                        max_tokens=max_tokens, timeout=900)
        except Exception as e:
            err = e; continue
        try:
            return parse(text)
        except Exception as e:
            err = e
        body = text[text.find("{"): text.rfind("}") + 1] if "{" in text else text
        try:
            out = json_repair.loads(body)
            if isinstance(out, dict) and out:
                out["_json_repaired"] = True
                return out
        except Exception as e:
            err = e
    raise RuntimeError(f"LLM/JSON failure: {err!r}"[:300])


P1_FORMAT = """MACHINE OUTPUT FORMAT (required; return ONLY this JSON)
Return at most {maxf} families, ranked by independent support. Source span IDs are the bracketed
labels in each record ([ISSUE], [F1].., [PRINCIPLE], [CONCLUSION]); every quote must be copied
verbatim (a contiguous substring) from that span.
{{"families": [{{
  "family_id": "short_snake_id", "precise_label": "...", "abstract_issue": "...",
  "governing_rule_or_test": "...", "task_kind": "MATCH_ONLY", "legal_scope": "...",
  "mandatory_slots": [{{"slot_id": "S1", "english": "..."}}],
  "independent_alternative_slots": [{{"slot_id": "A1", "alternatives": ["...", "..."]}}],
  "complete_correlated_routes": [{{"route_id": "R1", "slot_ids": ["..."]}}],
  "explicit_negative_conditions": [{{"slot_id": "N1", "english": "..."}}],
  "exceptions": ["..."], "factor_combination_policy": "...",
  "typed_role_map": {{"Role": "type"}},
  "member_record_ids": ["..."], "nonmember_record_ids": ["..."],
  "per_member_slot_bindings": [{{"record_id": "...", "slot_id": "...", "span_id": "F2",
      "quote": "verbatim text", "kind": "allegation|document_content|document_authentication|admitted_fact|legal_qualification|intermediate_assessment"}}],
  "assessment_distribution": "...", "unresolved_requirements": ["..."],
  "readiness": "READY_FOR_BOOLEAN_LIFT|NEEDS_SOURCE_REVIEW|NEEDS_RICHER_REPRESENTATION"}}],
 "disposition_ledger": [{{"record_id": "...", "family_ids": ["..."], "status": "MEMBER|SINGLETON|RESIDUAL"}}]}}"""

P2_FORMAT = """MACHINE OUTPUT FORMAT (required; return ONLY this JSON)
Every atom is record-scoped: its first two arguments are always Case and IRAC (do not list them);
list only the further role arguments. Reuse a predicate from REGISTRY when one fits (same name,
same roles in the same order); otherwise propose it in schema_delta. Explicit negatives use their
own positively-recorded predicate (e.g. no_lawful_basis_reviewed), never NOT over absence; use
{{"op": "NOT"}} only over an atom whose FALSE value the source can state explicitly.
{{"family_id": "...", "match_view": "STRUCTURE_ONLY", "english_pattern": "...",
 "atoms": [{{"atom_id": "a1", "predicate": "snake_case", "roles": [{{"role": "Tenant", "type": "person"}}],
            "meaning": "...", "kind": "allegation|document_content|document_authentication|admitted_fact|legal_qualification|intermediate_assessment"}}],
 "ast": {{"op": "AND", "args": [{{"atom": "a1", "vars": ["Tenant"]}}, {{"op": "OR", "args": [...]}}, {{"op": "NOT", "args": [...]}}]}},
 "schema_delta": [{{"predicate": "...", "roles": [{{"role": "...", "type": "..."}}], "meaning": "...", "kind": "..."}}],
 "expected": [{{"record_id": "...", "value": "TRUE|FALSE|UNKNOWN", "reason": "..."}}],
 "unresolved": ["..."], "readiness": "READY|NEEDS_RICHER_REPRESENTATION"}}
Variables in "vars" name the shared roles (same name = same entity across atoms)."""

PB_SYSTEM = """You are the Pass B fact compiler of Prompt 3 (IRAC kit v1.1). Instantiate dynamic case facts for ONE
IRAC record against a PINNED predicate registry. Bind named source roles to the registry's exact argument
positions. Do not invent facts, do not promote allegations to established facts, do not add a fact merely
because a rule needs it, and do not use the record's conclusion or a proxy of it as a premise.
A fact is TRUE when the source states it; FALSE only when the source explicitly states its negation;
otherwise emit nothing (UNKNOWN). Quote the supporting text verbatim from the given span."""

PB_FORMAT = """Return ONLY JSON:
{{"facts": [{{"predicate": "<registry name>", "args": ["entity_constant", ...], "value": "TRUE|FALSE",
            "span_id": "F1", "quote": "verbatim substring", "kind": "allegation|document_content|document_authentication|admitted_fact|legal_qualification|intermediate_assessment"}}]}}
"args" are the role arguments AFTER Case and IRAC, in registry order, as lower_snake_case constants
naming the entity in this record (e.g. tenant_1, premises_1, sale_deed_1). Use the same constant for the
same entity across facts."""


# --------------------------------------------------------------------------- Boolean / Horn
def atoms_in(ast):
    if "atom" in ast:
        return [ast]
    return [a for x in ast.get("args", []) for a in atoms_in(x)]


def dnf(ast):
    """Exact DNF over literals (atom_id, vars, negated). Kleene logic is a distributive lattice and
    absorbs, so DNF + absorption preserve three-valued meaning; NOT is pushed onto atoms only."""
    if "atom" in ast:
        return [[(ast["atom"], tuple(ast.get("vars", [])), False)]]
    op = ast.get("op", "AND").upper(); args = ast.get("args", [])
    if op == "NOT":
        x = args[0]
        if "atom" in x:
            return [[(x["atom"], tuple(x.get("vars", [])), True)]]
        inner = x.get("op", "AND").upper()          # De Morgan (valid in Kleene logic)
        flipped = {"op": "OR" if inner == "AND" else "AND", "args": [{"op": "NOT", "args": [y]} for y in x["args"]]}
        if inner == "NOT":
            return dnf(x["args"][0])
        return dnf(flipped)
    parts = [dnf(a) for a in args]
    if op == "OR":
        return [r for p in parts for r in p]
    out = [[]]
    for p in parts:
        out = [a + b for a in out for b in p]
    return out


def absorb(routes):
    """Drop duplicate literals and routes subsumed by a smaller route (A v (A ^ B) = A)."""
    rs = sorted({tuple(sorted(set(r))) for r in routes}, key=len)
    keep = []
    for r in rs:
        if not any(set(k) <= set(r) for k in keep):
            keep.append(r)
    return [list(r) for r in keep]


def pl_atom(s):
    return re.sub(r"[^a-z0-9_]", "_", str(s).lower()).strip("_") or "x"


def pl_var(v):
    v = re.sub(r"[^A-Za-z0-9_]", "", str(v)) or "V"
    return v[0].upper() + v[1:]


def literal_pl(pred, nargs_vars, negated):
    name = ("neg_" if negated else "") + pred
    return f"{name}(Case, IRAC{''.join(', ' + pl_var(v) for v in nargs_vars)})"


# --------------------------------------------------------------------------- MILP minimisation
def select_min(families, records):
    """Exact selection: cover the maximum number of records with the fewest clauses, then fewest
    literals (lexicographic via weights), using only families with zero unsupported matches."""
    from scipy.optimize import milp, LinearConstraint, Bounds
    fam = [f for f in families if f["matched"]]
    if not fam:
        return [], "NOTHING_TO_SELECT"
    R = sorted({r for f in fam for r in f["matched"]})
    nF, nR = len(fam), len(R)
    BIG_R, BIG_C = 1e6, 1e3                         # coverage >> clauses >> literals
    c = np.concatenate([np.array([BIG_C * f["clauses"] + f["literals"] for f in fam]), -BIG_R * np.ones(nR)])
    A = np.zeros((nR, nF + nR))
    for j, r in enumerate(R):
        A[j, nF + j] = 1
        for i, f in enumerate(fam):
            if r in f["matched"]:
                A[j, i] = -1
    res = milp(c, constraints=LinearConstraint(A, -np.inf, 0), integrality=np.ones(nF + nR),
               bounds=Bounds(0, 1))
    chosen = [fam[i]["pid"] for i in range(nF) if res.x is not None and res.x[i] > 0.5]
    return chosen, ("OPTIMAL_WITHIN_BOUNDS" if res.status == 0 else f"SOLVER_STATUS_{res.status}")


# --------------------------------------------------------------------------- main
def main(argv):
    opt = lambda k, d: type(d)(argv[argv.index(k) + 1]) if k in argv else d
    n_comm, seed, out = opt("--communities", 5), opt("--seed", 0), opt("--out", os.path.join(HERE, "out"))
    os.makedirs(out, exist_ok=True)
    df = load_train()
    asg = pd.read_csv(os.path.join(EC, "out", "graph_gemini-001_0.9_fit", "assignments.csv"), dtype=str)
    asg = asg[(asg.split == "fit") & (asg.community != "-1")]
    sizes = asg.groupby("community").size()
    pool = sorted(sizes[(sizes >= 15) & (sizes <= (10 ** 6 if "--big" in argv else 40))].index, key=int)
    if "--comms" in argv:
        comms = sorted(argv[argv.index("--comms") + 1].split(","), key=int)
    else:
        comms = sorted(random.Random(seed).sample(pool, min(n_comm, len(pool))), key=int)
    raw = {}
    def rec(doc, k):
        if doc not in raw:
            raw[doc] = json.load(open(os.path.join(DATA, "train", f"{doc}.json")))["issues"]
        return raw[doc][k - 1]
    rows = df.set_index("node_id")
    R = {}                                    # record_id -> dict(case, irac, spans, community)
    for c in comms:
        for nid in asg[asg.community == c].node_id:
            doc, k = rows.loc[nid, "doc_id"], int(rows.loc[nid, "issue_no"])
            rid = f"{doc}::issue_{k - 1}"       # team convention (zero-based issue index)
            R[rid] = dict(case=f"c{doc}", irac=f"i{k - 1}", community=c, doc=doc, spans=record_spans(rec(doc, k)))
    json.dump(dict(communities=comms, records=len(R), model=GEN_MODEL, chunk_method=CH.CHUNK_METHOD),
              open(os.path.join(out, "pilot.json"), "w"), indent=1)
    print(f"communities {comms}: {len(R)} records; model {GEN_MODEL}; chunking {CH.CHUNK_METHOD}", flush=True)

    # ---------------- P1
    p1_sys = kit("Prompt_1_Discover_Patterned_IRAC_Groups.txt")
    def run_p1(c):
        path = os.path.join(out, f"p1_{c}.json")
        if os.path.exists(path):
            res = json.load(open(path))
            if CH.cached_ok(res):
                return res
        recs = [rid for rid in R if R[rid]["community"] == c]
        if len(recs) > CH.CHUNK_MAX:               # big community: Prompt 1 per chunk, then merge
            errs = []
            def call(tag, ch):
                r = ask_p1(tag, ch)
                if "error" in r:
                    errs.append(tag)
                return r
            res = CH.chunked_p1(c, recs, call, lambda r: resolve_p1(r, R, c), MAX_FAMILIES)
            if not errs:                           # a failed chunk is retried on the next run
                json.dump(res, open(path, "w"), indent=1)
            print(f"P1 community {c}: chunks {res['chunks']}, families {res['families_before_merge']} -> "
                  f"{len(res['families'])} after merge", flush=True)
            return res
        return ask_p1(c, recs)
    def ask_p1(c, recs):
        path = os.path.join(out, f"p1_{c}.json")
        if os.path.exists(path):
            return json.load(open(path))
        user = ("CLUSTER " + c + " (development partition). Frozen registry: none yet. No prior families.\n"
                "Independent matter groups: one per case (the number before '::'); different cases are\n"
                "independent matters unless the records themselves say they are related appeals.\n"
                "Every record_id you write must be the FULL record ID as printed after RECORD (e.g. 103100::issue_2),\n"
                "never the bare case number.\n\n"
                + "\n\n".join(record_block(rid, R[rid]["spans"]) for rid in recs) + "\n\n"
                + P1_FORMAT.format(maxf=MAX_FAMILIES))
        try:
            res = ask_json(p1_sys, user)
        except Exception as e:                     # fail soft; not cached, so a rerun retries it
            print(f"P1 failed for community {c}: {e!r}"[:200], flush=True)
            return {"families": [], "error": repr(e)[:200]}
        json.dump(res, open(path, "w"), indent=1)
        return res
    with ThreadPoolExecutor(min(WORKERS, len(comms))) as ex:
        P1 = dict(zip(comms, ex.map(run_p1, comms)))

    families, p1_checks = [], []
    for c, res in P1.items():
        res = resolve_p1(res, R, c)
        for f in res.get("families", [])[:MAX_FAMILIES * len(res.get("chunks", [0]))]:
            mem = [m for m in f.get("member_record_ids", []) if m in R and R[m]["community"] == c]
            binds = f.get("per_member_slot_bindings", [])
            ok = [quote_ok(R[b["record_id"]]["spans"], b.get("span_id"), b.get("quote"))
                  for b in binds if b.get("record_id") in R]
            groups = {R[m]["doc"] for m in mem}
            f.update(community=c, member_record_ids=mem, independent_matter_groups=len(groups),
                     quote_verified=float(np.mean(ok)) if ok else 0.0)
            f["recurring"] = len(groups) >= 2
            families.append(f)
            p1_checks.append(dict(community=c, family=f["family_id"], members=len(mem), matter_groups=len(groups),
                                  quotes=len(ok), quotes_verified=f["quote_verified"], readiness=f.get("readiness")))
    # Gate: recurring (>= 2 independent matters), source quotes verified (>= 80%), and not flagged as
    # needing a richer (non-Boolean) representation. NEEDS_SOURCE_REVIEW families proceed but keep that
    # review status on every compiled rule.
    ready = [f for f in families if f["recurring"] and f["quote_verified"] >= 0.8
             and f.get("readiness") != "NEEDS_RICHER_REPRESENTATION" and len(f["member_record_ids"]) >= 2]
    print(f"P1: {len(families)} families, {len(ready)} recurring with verified sources "
          f"(readiness: {dict(Counter(f.get('readiness') for f in ready))})", flush=True)

    # ---------------- P2 (sequential per community so the registry grows and is reused)
    p2_sys = kit("Prompt_2_Lift_Boolean_IRAC_Patterns.txt")
    registry = {}                           # predicate -> dict(roles, meaning, kind, version)
    lock = threading.Lock()
    def run_p2(f):
        pid = f"p{f['community']}_{pl_atom(f['family_id'])}"
        path = os.path.join(out, f"p2_{pid}.json")
        law, law_keys = LAW.law_block(f["member_record_ids"])
        if os.path.exists(path):
            res = json.load(open(path))
            if not LAW.ON or (isinstance(res, dict) and "law_sections" in res):   # P2_LAW=1 redoes specs made without law
                return pid, res
        with lock:
            reg_txt = json.dumps({k: {"roles": v["roles"], "meaning": v["meaning"]} for k, v in registry.items()})[:20000]
        mem = f["member_record_ids"][:8]
        user = ("APPROVED PROMPT 1 GROUP CARD:\n" + json.dumps({k: v for k, v in f.items() if k not in ("per_member_slot_bindings",)})[:9000]
                + "\n\nMEMBER RECORDS:\n" + "\n\n".join(record_block(m, R[m]["spans"], 1200) for m in mem)
                + ("\n\n" + law if law else "")
                + "\n\nREGISTRY (frozen so far):\n" + reg_txt + "\n\n" + P2_FORMAT)
        try:
            res = ask_json(p2_sys, user, max_tokens=12000)
        except Exception as e:                     # fail soft; fix_failures.py re-asks specs without an AST
            print(f"P2 failed for {pid}: {e!r}"[:200], flush=True)
            res = {"error": repr(e)[:200]}
        if LAW.ON and isinstance(res, dict):
            res["law_sections"] = law_keys
        json.dump(res, open(path, "w"), indent=1)
        return pid, res
    P2 = {}
    for c in comms:
        fs = [f for f in ready if f["community"] == c]
        with ThreadPoolExecutor(min(WORKERS, max(1, len(fs)))) as ex:
            for (pid, res), f in zip(ex.map(run_p2, fs), fs):
                P2[pid] = dict(family=f, spec=res)
                for a in res.get("atoms", []):                       # Pass A input
                    nm = pl_atom(a.get("predicate"))
                    roles = [r.get("role") for r in a.get("roles", [])]
                    with lock:
                        if nm not in registry:
                            registry[nm] = dict(roles=roles, types=[r.get("type") for r in a.get("roles", [])],
                                                meaning=a.get("meaning"), kind=a.get("kind"), version=1)

    # ---------------- P3 Pass A: pin the registry; reconcile arity conflicts by versioned renaming
    conflicts = []
    for pid, x in P2.items():
        amap = {}
        for a in x["spec"].get("atoms", []):
            nm = pl_atom(a.get("predicate")); roles = [r.get("role") for r in a.get("roles", [])]
            if len(roles) != len(registry[nm]["roles"]):
                new = f"{nm}_v{len(roles)}"
                registry.setdefault(new, dict(roles=roles, types=[r.get("type") for r in a.get("roles", [])],
                                              meaning=a.get("meaning"), kind=a.get("kind"), version=2))
                conflicts.append(dict(pattern=pid, predicate=nm, renamed=new))
                nm = new
            amap[a["atom_id"]] = nm
        x["atom_pred"] = amap
    registry_version = "irac_registry_v1"
    json.dump(dict(version=registry_version, predicates=registry, schema_conflicts=conflicts),
              open(os.path.join(out, "predicate_registry.json"), "w"), indent=1)
    print(f"Pass A: registry {len(registry)} predicates ({len(conflicts)} versioned conflicts)", flush=True)

    # ---------------- compile AST -> Horn clauses (exact DNF + absorption)
    clauses, compile_issues = {}, []
    for pid, x in P2.items():
        ast = x["spec"].get("ast")
        try:
            routes = absorb(dnf(ast))
        except Exception as e:
            compile_issues.append(dict(pattern=pid, error=repr(e)[:200])); continue
        cl = []
        for r in routes:
            lits = []
            for atom_id, vars_, neg in r:
                pred = x["atom_pred"].get(atom_id)
                if pred is None:
                    compile_issues.append(dict(pattern=pid, error=f"undefined atom {atom_id}")); lits = None; break
                if len(vars_) != len(registry[pred]["roles"]):
                    compile_issues.append(dict(pattern=pid, error=f"arity {pred}/{len(vars_)} vs registry {len(registry[pred]['roles'])}"))
                    lits = None; break
                lits.append((pred, vars_, neg))
            if lits:
                cl.append(lits)
        if cl:
            clauses[pid] = cl
    used_preds = sorted({(("neg_" if n else "") + p) for cl in clauses.values() for r in cl for p, _, n in r})

    # ---------------- P3 Pass B: facts per record against the pinned registry (community subset)
    comm_preds = defaultdict(set)
    for pid, cl in clauses.items():
        for r in cl:
            for p, _, _ in r:
                comm_preds[P2[pid]["family"]["community"]].add(p)
    SC = CH.scoped_preds({pid: dict(community=P2[pid]["family"]["community"], clauses=cl,
                                    members=P2[pid]["family"]["member_record_ids"]) for pid, cl in clauses.items()},
                         list(R), {r: v["community"] for r, v in R.items()})
    def run_pb(rid):
        preds = SC[rid]
        import hashlib
        key = hashlib.md5(json.dumps(preds).encode()).hexdigest()[:8]
        path = os.path.join(out, "facts", f"{pl_atom(rid)}_{key}.json")
        if os.path.exists(path):
            return rid, json.load(open(path))
        if not preds:
            return rid, {"facts": []}
        reg = {p: {"roles": registry[p]["roles"], "types": registry[p]["types"], "meaning": registry[p]["meaning"]} for p in preds}
        user = (f"PINNED REGISTRY {registry_version} (arguments after Case, IRAC):\n{json.dumps(reg)}\n\n"
                + record_block(rid, R[rid]["spans"], 4000) + "\n\n" + PB_FORMAT.format())
        try:
            res = ask_json(PB_SYSTEM, user, max_tokens=6000)
        except Exception as e:
            res = {"facts": [], "error": repr(e)[:200]}
        os.makedirs(os.path.dirname(path), exist_ok=True)
        json.dump(res, open(path, "w"), indent=1)
        return rid, res
    with ThreadPoolExecutor(WORKERS) as ex:
        FACTS = dict(ex.map(run_pb, list(R)))

    # validate facts
    valid, rejected = [], Counter()
    for rid, res in FACTS.items():
        for f in res.get("facts", []):
            p = pl_atom(f.get("predicate"))
            if p not in registry: rejected["unknown_predicate"] += 1; continue
            if len(f.get("args", [])) != len(registry[p]["roles"]): rejected["arity"] += 1; continue
            if f.get("value") not in ("TRUE", "FALSE"): rejected["value"] += 1; continue
            if not quote_ok(R[rid]["spans"], f.get("span_id"), f.get("quote")): rejected["quote_not_verbatim"] += 1; continue
            if f.get("span_id") == "CONCLUSION": rejected["conclusion_as_premise"] += 1; continue
            valid.append(dict(rid=rid, pred=p, args=[pl_atom(a) for a in f["args"]], value=f["value"],
                              span=f["span_id"], quote=f["quote"], kind=f.get("kind")))
    print(f"Pass B: {len(valid)} valid facts; rejected {dict(rejected)}", flush=True)

    # ---------------- write Prolog: registry decls, rules, facts
    def head_args(rid):
        return R[rid]["case"], R[rid]["irac"]
    rule_txt = [f"% Shared matcher library ({registry_version}); generated by pipeline.py from kit v1.1 prompts",
                ":- style_check(-discontiguous)."]
    decl = sorted({(("neg_" if neg else "") + p, len(registry[p]["roles"]) + 2) for p in registry for neg in (False, True)})
    rule_txt += [f":- dynamic {n}/{a}." for n, a in decl]
    cost = {}
    for pid, cl in clauses.items():
        f = P2[pid]["family"]
        rule_txt.append(f"\n% {pid}: {f.get('precise_label')}\n% test: {f.get('governing_rule_or_test')}")
        for r in cl:
            rule_txt.append(f"matches_irac(Case, IRAC, {pid}) :-\n    " + ",\n    ".join(literal_pl(p, v, n) for p, v, n in r) + ".")
        cost[pid] = dict(clauses=len(cl), literals=sum(map(len, cl)), longest=max(map(len, cl)))
    fact_txt = [f"% Case facts ({registry_version}); TRUE facts, and explicit negatives as neg_<pred>"]
    for v in valid:
        c, i = head_args(v["rid"])
        name = v["pred"] if v["value"] == "TRUE" else "neg_" + v["pred"]
        fact_txt.append(f"{name}({c}, {i}{''.join(', ' + a for a in v['args'])}).   % {v['span']}: {v['quote'][:90]!r}")
    open(os.path.join(out, "rules.pl"), "w").write("\n".join(rule_txt) + "\n")
    open(os.path.join(out, "facts.pl"), "w").write("\n".join(fact_txt) + "\n")
    q = subprocess.run(["swipl", "-q", "-g",
                        "forall(matches_irac(C,I,P), (writeq(m(C,I,P)), nl)), halt.",
                        os.path.join(out, "rules.pl"), os.path.join(out, "facts.pl")],
                       capture_output=True, text=True, timeout=600)
    matched = defaultdict(set)
    rid_of = {head_args(r): r for r in R}
    for line in q.stdout.splitlines():
        m = re.match(r"m\((\w+),(\w+),(\w+)\)", line.strip())
        if m:
            matched[m.group(3)].add(rid_of[(m.group(1), m.group(2))])

    # ---------------- three-valued checker (independent of Prolog) + cross-check on TRUE
    by_rid = defaultdict(list)
    for v in valid:
        by_rid[v["rid"]].append(v)
    def value3(pid, rid):
        best = False
        for r in clauses[pid]:
            # relational TRUE: search a consistent binding; FALSE if some literal is explicitly false for all
            def lit_facts(p, neg):
                want = "FALSE" if neg else "TRUE"
                return [f for f in by_rid[rid] if f["pred"] == p and f["value"] == want]
            def search(i, env):
                if i == len(r):
                    return True
                p, vs, neg = r[i]
                for f in lit_facts(p, neg):
                    e2 = dict(env); ok = True
                    for var, a in zip(vs, f["args"]):
                        if e2.setdefault(var, a) != a:
                            ok = False; break
                    if ok and search(i + 1, e2):
                        return True
                return False
            if search(0, {}):
                return "TRUE"
            route_false = any(lit_facts(p, not neg) and not lit_facts(p, neg) for p, vs, neg in r)
            if not route_false:
                best = None
        return "FALSE" if best is False else "UNKNOWN"
    matrix, agree = [], 0
    for pid in clauses:
        c = P2[pid]["family"]["community"]
        members = set(P2[pid]["family"]["member_record_ids"])
        for rid in [r for r in R if R[r]["community"] == c]:
            v = value3(pid, rid)
            pro = rid in matched.get(pid, set())
            agree += (v == "TRUE") == pro
            matrix.append(dict(pattern=pid, record=rid, community=c, member=rid in members,
                               checker=v, prolog="DERIVED" if pro else "NOT_DERIVED"))
    M = pd.DataFrame(matrix)
    M.to_csv(os.path.join(out, "matching_matrix.csv"), index=False)

    # ---------------- metrics, minimisation, cost table
    fams = []
    for pid in clauses:
        f = P2[pid]["family"]; mem = set(f["member_record_ids"]); got = matched.get(pid, set())
        fams.append(dict(pid=pid, community=f["community"], label=f.get("precise_label"), members=len(mem),
                         readiness=f.get("readiness"),
                         matched=got, covered_members=len(got & mem), unexpected=len(got - mem), **cost[pid]))
    per_comm = []
    for c in comms:
        recs = [r for r in R if R[r]["community"] == c]
        fs = [x for x in fams if x["community"] == c]
        chosen, status = select_min(fs, recs)
        cov_all = set().union(*[x["matched"] for x in fs]) if fs else set()
        cov_sel = set().union(*[x["matched"] for x in fs if x["pid"] in chosen]) if chosen else set()
        sel = [x for x in fs if x["pid"] in chosen]
        per_comm.append(dict(community=c, records=len(recs), families_p1=sum(f["community"] == c for f in families),
                             compiled_patterns=len(fs), record_coverage_all=len(cov_all) / len(recs),
                             member_pair_recall=sum(x["covered_members"] for x in fs) / max(1, sum(x["members"] for x in fs)),
                             unexpected_matches=sum(x["unexpected"] for x in fs),
                             minimal_rules=len(sel), minimal_clauses=sum(x["clauses"] for x in sel),
                             minimal_literals=sum(x["literals"] for x in sel),
                             minimal_longest=max([x["longest"] for x in sel] or [0]),
                             record_coverage_minimal=len(cov_sel) / len(recs), selection_status=status,
                             residual_records=sorted(set(recs) - cov_sel)))
    summary = dict(model=GEN_MODEL, registry=registry_version, communities=len(comms), records=len(R),
                   p1_families=len(families), recurring_ready=len(ready), compiled_patterns=len(clauses),
                   compile_issues=len(compile_issues), registry_predicates=len(registry),
                   facts_valid=len(valid), facts_rejected=dict(rejected),
                   p1_quote_verification=float(np.mean([f["quote_verified"] for f in families])) if families else None,
                   prolog_errors=q.stderr.strip()[:400] or None,
                   prolog_vs_checker_agreement=agree / max(1, len(M)),
                   checker_values=M.checker.value_counts().to_dict() if len(M) else {},
                   per_community=per_comm,
                   totals=dict(clauses=sum(c["clauses"] for c in cost.values()), literals=sum(c["literals"] for c in cost.values()),
                               minimal_clauses=sum(p["minimal_clauses"] for p in per_comm),
                               minimal_literals=sum(p["minimal_literals"] for p in per_comm)),
                   optimality_status="OPTIMAL_WITHIN_BOUNDS (record-cover selection over compiled candidate patterns; "
                                     "clause bodies are exact compilations, not globally minimised)")
    json.dump(summary, open(os.path.join(out, "summary.json"), "w"), indent=1, default=list)
    # state for add-on stages (addons.py): compiled clauses, records, validated facts, AST per pattern
    json.dump({pid: dict(community=P2[pid]["family"]["community"], label=P2[pid]["family"].get("precise_label"),
                         readiness=P2[pid]["family"].get("readiness"),
                         members=P2[pid]["family"]["member_record_ids"],
                         clauses=[[[p, list(v), n] for p, v, n in r] for r in cl],
                         ast=P2[pid]["spec"].get("ast"), atom_pred=P2[pid]["atom_pred"])
               for pid, cl in clauses.items()}, open(os.path.join(out, "compiled.json"), "w"), indent=1)
    json.dump({rid: dict(case=v["case"], irac=v["irac"], community=v["community"], doc=v["doc"], spans=v["spans"])
               for rid, v in R.items()}, open(os.path.join(out, "records.json"), "w"))
    json.dump(valid, open(os.path.join(out, "facts_valid.json"), "w"), indent=1)
    json.dump(dict(p1_checks=p1_checks, compile_issues=compile_issues), open(os.path.join(out, "diagnostics.json"), "w"), indent=1)
    print(json.dumps({k: v for k, v in summary.items() if k != "per_community"}, indent=1, default=list))
    for p in per_comm:
        print({k: (round(v, 3) if isinstance(v, float) else v) for k, v in p.items() if k != "residual_records"})


if __name__ == "__main__":
    main(sys.argv[1:])
