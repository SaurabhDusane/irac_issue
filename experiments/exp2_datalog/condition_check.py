"""Direct condition checking: ask about every condition of the nearby rules, for every IRAC.

The pipeline's Pass B asks a model to extract facts for a registry, and most conditions come back
missing (UNKNOWN): on held-out issues the realistic view matches only 6-10%. The team's Boolean
fact patterns instead ask about every condition of every pattern for every IRAC. This stage does
that for a finished run, then scores the rules as yes/no conditions (yesno_match.py):

  1. For each IRAC (train records and routed val records), take the rules it is tested against
     (all rules of its community; in communities over 40 issues the 12 nearest, chunking.py) and
     list their conditions: each predicate with its registry meaning.
  2. One call per IRAC: mark each condition TRUE / FALSE / UNKNOWN with a verbatim quote. The model
     sees the realistic view only: issue, facts and principle (never the conclusion) and the
     judgment opening when the judgment is on disk.
  3. Code keeps TRUE/FALSE only with a quote that is a substring of the named span; everything
     else stays UNKNOWN. Answers are cached per IRAC and condition list (reruns resume).
  4. Score: Prolog matching in yes/no mode on (a) the checked conditions alone and (b) together
     with the run's own realistic facts, against Prompt-1 membership and the run's blind judge.
     The run's realistic and targeted+guard views are scored alongside for comparison.

usage: python condition_check.py <run_dir> [model]
env:   CC_LIMIT=N  check only the first N train and N val IRACs (a pilot; scores cover only them)
       WORKERS, LLM_API_BASE, GEN_MODEL as in llm.py
Writes <run_dir>/condcheck/: one cache file per IRAC, cc_facts_{train,val}.json, cc_summary.json.
"""
import hashlib, json, os, sys
from collections import Counter
from concurrent.futures import ThreadPoolExecutor

import addons as A
import chunking as CH
import pipeline as P
import yesno_match as Y
from llm import GEN_MODEL, WORKERS, chat
from load_data import DATA
from val_targeted import canon_facts

SYSTEM = """You check legal conditions against one IRAC record from an Indian Supreme Court judgment.
For each CONDITION decide whether the record shows that it holds for THIS issue:
  TRUE     the record states it or clearly establishes it for this issue
  FALSE    the record states or clearly establishes the opposite for this issue
  UNKNOWN  the record does not say; or says it only about another issue, a cited earlier case, a
           hypothetical, or as a party's argument the court did not accept
Judge every condition on its own: do not reason backwards from how the case was decided.
Every TRUE or FALSE needs a quote copied verbatim (a contiguous substring) from ONE bracketed span
of the record, with that span's label. Return ONLY JSON."""

FORMAT = """MACHINE OUTPUT FORMAT (required; return ONLY this JSON, one entry per condition id)
{"conditions": [{"id": "<condition id>", "value": "TRUE|FALSE|UNKNOWN", "span_id": "F2", "quote": "verbatim text"}]}"""

LIMIT = int(os.environ.get("CC_LIMIT", 0))


def val_spans(rid):
    doc, k = rid.split("::")[0], int(rid.split("_")[-1])
    return P.record_spans(json.load(open(os.path.join(DATA, "train", f"{doc}.json")))["issues"][k])


def realistic(spans, doc):
    sp = {k: v for k, v in spans.items() if k != "CONCLUSION"}
    sp.update(A.judgment_spans(doc, "", False))
    return sp


def ask(model, user, tries=3):
    import json_repair
    for _ in range(tries):
        try:
            t = chat([{"role": "system", "content": SYSTEM}, {"role": "user", "content": user}],
                     model=model, max_tokens=8000, timeout=900)
            try:
                res = P.parse(t)
            except Exception:
                res = json_repair.loads(t[t.find("{"): t.rfind("}") + 1])
            if isinstance(res, dict) and isinstance(res.get("conditions"), list):
                return res
        except SystemExit:
            raise
        except Exception as e:
            err = repr(e)[:200]
    return {"conditions": [], "error": locals().get("err", "no valid JSON")}


def main(d, model):
    ctx = Y.context(d)
    lib, recs, V = ctx["lib"], ctx["recs"], ctx["V"]
    reg = json.load(open(os.path.join(d, "predicate_registry_v2.json")))["predicates"]
    L = Y.yesno_lib(lib)
    cd = os.path.join(d, "condcheck"); os.makedirs(cd, exist_ok=True)
    train_ids, val_ids = sorted(recs), sorted(V)
    if LIMIT:
        train_ids, val_ids = train_ids[:LIMIT], val_ids[:LIMIT]
    items = [(r, "train") for r in train_ids] + [(r, "val") for r in val_ids]
    comm = {r: (recs[r] if s == "train" else V[r])["community"] for r, s in items}
    scope = CH.scoped_preds(L, [r for r, _ in items], comm)
    print(f"{ctx['name']}: {len(train_ids)} train + {len(val_ids)} val IRACs; conditions per IRAC: "
          f"median {sorted(len(v) for v in scope.values())[len(scope) // 2]}, max {max(map(len, scope.values()))}; "
          f"model {model}", flush=True)

    def one(item):
        rid, split = item
        preds = [p for p in scope[rid] if p in reg]
        if not preds:
            return rid, split, {}, {"conditions": []}
        doc = rid.split("::")[0]
        spans = realistic(recs[rid]["spans"] if split == "train" else val_spans(rid), doc)
        key = hashlib.md5(json.dumps([preds, model]).encode()).hexdigest()[:8]
        path = os.path.join(cd, f"{P.pl_atom(rid)}_{key}.json")
        if os.path.exists(path):
            return rid, split, spans, json.load(open(path))
        conds = "\n".join(f"- id: {p}\n  condition: {reg[p]['meaning']}\n  about: {', '.join(reg[p]['roles'])}" for p in preds)
        block = f"RECORD {rid}\n" + "\n".join(f"  [{k}] {v}" for k, v in spans.items())
        res = ask(model, f"CONDITIONS ({len(preds)}):\n{conds}\n\n{block[:24000]}\n\n{FORMAT}")
        if "error" not in res:                       # failures are not cached, so a rerun retries them
            json.dump(res, open(path, "w"), indent=1)
        return rid, split, spans, res

    with ThreadPoolExecutor(WORKERS) as ex:
        answers = list(ex.map(one, items))
    facts = {"train": [], "val": []}
    stats = Counter()
    for rid, split, spans, res in answers:
        asked = set(scope[rid])
        stats["errors"] += "error" in res
        for c in res.get("conditions", []) or []:
            if not isinstance(c, dict):
                continue
            p, v = P.pl_atom(c.get("id")), c.get("value")
            if p not in asked:
                stats["unknown_id"] += 1; continue
            if v not in ("TRUE", "FALSE"):
                stats["UNKNOWN"] += 1; continue
            if c.get("span_id") == "CONCLUSION" or not P.quote_ok(spans, c.get("span_id"), c.get("quote")):
                stats["quote_not_verbatim"] += 1; continue
            stats[v] += 1
            facts[split].append(dict(rid=rid, pred=p, args=[], value=v, span=c.get("span_id"), quote=c.get("quote")))
    stats["asked"] = sum(len(scope[r]) for r, _ in items)
    for s in facts:
        json.dump(facts[s], open(os.path.join(cd, f"cc_facts_{s}.json"), "w"), indent=1)

    # ---- score (restricted to the checked IRACs when CC_LIMIT is set)
    sub = dict(ctx, recs={r: recs[r] for r in train_ids}, V={r: V[r] for r in val_ids},
               lab_tr={x for x in ctx["lab_tr"] if x[1] in set(train_ids)}, lab_v={x for x in ctx["lab_v"] if x[1] in set(val_ids)})
    keep = lambda fs, ids: [f for f in fs if f["rid"] in ids]
    own_tr, _ = Y.yesno_facts(keep(json.load(open(os.path.join(d, "facts_induced_realistic_neg.json"))), set(train_ids)))
    own_val, _ = Y.yesno_facts(keep(canon_facts(json.load(open(os.path.join(ctx["hd"], "val_facts.json"))), ctx["syn"]), set(val_ids)))
    tg_val, _ = Y.yesno_facts(keep(canon_facts(json.load(open(os.path.join(ctx["hd"], "val_facts_full_record_strict.json"))), ctx["syn"]), set(val_ids)))
    cc_tr, _ = Y.yesno_facts(facts["train"]); cc_val, _ = Y.yesno_facts(facts["val"])
    def conflicts(a, b):
        va = {(f["rid"], f["pred"]): f["value"] for f in a}
        return sum(1 for f in b if va.get((f["rid"], f["pred"]), f["value"]) != f["value"])
    rows = []
    for split, name, fs in [("train", "run's realistic facts", own_tr), ("train", "condition check", cc_tr),
                            ("train", "condition check + run's facts", Y.yesno_facts(own_tr + cc_tr)[0]),
                            ("val", "run's realistic facts", own_val), ("val", "run's targeted + guard", tg_val),
                            ("val", "condition check", cc_val), ("val", "condition check + run's facts", Y.yesno_facts(own_val + cc_val)[0])]:
        r = Y.evaluate(sub, L, fs, split, f"cc_{split}_{len(rows)}")
        rows.append(dict(split=split, facts=name, **r))
    summ = dict(run=ctx["name"], model=model, limit=LIMIT or None, train_irac=len(train_ids), val_irac=len(val_ids),
                answers=dict(stats), conflicts_with_run_facts=dict(train=conflicts(own_tr, cc_tr), val=conflicts(own_val, cc_val)),
                results=rows)
    json.dump(summ, open(os.path.join(cd, "cc_summary.json"), "w"), indent=1)
    print("answers:", dict(stats), "| conflicts with the run's facts:", summ["conflicts_with_run_facts"])
    for r in rows:
        j = r["vs_judge"]
        extra = f" | vs members {r['precision_vs_members']:.0%} (same chunk {r['same_chunk_precision']:.0%})" if r["split"] == "train" else ""
        print(f"  {r['split']:5s} {r['facts']:32s} coverage {r['coverage']:.1%} | judge P {j['precision']:.0%} R {j['recall']:.0%} "
              f"F1 {j['f1']:.2f}{extra}", flush=True)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else GEN_MODEL)
