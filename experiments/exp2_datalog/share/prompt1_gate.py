"""Prompt-1 record accounting in Python (standalone; no other repo imports).

    from prompt1_gate import record_spans, record_block, resolve_p1, gate, residual
    R = {rid: dict(doc=case_id, community=c, spans=record_spans(irac_dict)), ...}
    res = resolve_p1(model_json, R, c)          # map bare case numbers back to record IDs
    ready, families = gate(res, R, c)           # verify quotes + recurrence
    left = residual(ready, R, c)                 # records no passing family covers -> next round
"""
import re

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


def gate(res, R, c, max_families=10, min_quote_share=0.8):
    """Returns (ready_families, all_families) with verification fields added."""
    fams = []
    for f in (res or {}).get("families", [])[:max_families]:
        mem = [m for m in f.get("member_record_ids", []) if m in R and R[m]["community"] == c]
        ok = [quote_ok(R[b["record_id"]]["spans"], b.get("span_id"), b.get("quote"))
              for b in f.get("per_member_slot_bindings", []) if b.get("record_id") in R]
        f = dict(f, member_record_ids=mem, independent_cases=len({R[m]["doc"] for m in mem}),
                 quote_verified=sum(ok) / len(ok) if ok else 0.0)
        fams.append(f)
    ready = [f for f in fams if f["independent_cases"] >= 2 and f["quote_verified"] >= min_quote_share
             and f.get("readiness") != "NEEDS_RICHER_REPRESENTATION" and len(f["member_record_ids"]) >= 2]
    return ready, fams


def residual(ready, R, c):
    covered = {m for f in ready for m in f["member_record_ids"]}
    return [r for r, v in R.items() if v["community"] == c and r not in covered]
