"""Held-out validation of the pilot Datalog libraries on train_val (never used to build graph, families or rules).

1. Route: a val issue joins pilot community c if its highest cosine similarity to c's fit issues is
   >= 0.90 (the graph's edge threshold); ties go to the highest similarity.
2. Facts: realistic Pass B (IRAC record + judgment opening) for every predicate used by community c's
   libraries. The extractor never sees a rule, a pattern label, or the record's conclusion as a premise.
3. Matching: SWI-Prolog, certified library (before induction) and induced library (synonyms projected).
4. Labels: blind judge from a different model family reads the full record (incl. conclusion) and the
   community's pattern cards (label + English pattern) and lists the patterns the record actually follows.
   The judge also labels the pilot (train) records, so its agreement with Prompt-1 membership is measured.

usage: python heldout.py <out_dir> [extract_model] [judge_model]
"""
import hashlib, json, os, sys
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
EC = os.path.join(HERE, "..", "embedding_comparison")
sys.path.insert(0, HERE); sys.path.insert(0, EC)
import addons as A                     # noqa: E402
import pipeline as P                   # noqa: E402
from fix_failures import ask           # noqa: E402
from llm import WORKERS                # noqa: E402
from load_data import load_emb, load_train   # noqa: E402

JUDGE_SYSTEM = """You are a legal annotator for Indian Supreme Court IRAC records. You get one IRAC record and a
list of candidate reasoning patterns. Say which patterns the record's reasoning ACTUALLY FOLLOWS: the record
states (or the court finds) the conditions the pattern describes and reasons the way it describes. Topic
overlap is not enough. A record arguing that a pattern does NOT apply does not follow it. Several or none may
apply. Return JSON only: {"follows": ["<pattern_id>", ...], "why": "<one sentence>"}"""


def main(out, model, judge):
    comp, recs, _, _ = A.load(out)
    comp = dict(comp); comp.update(json.load(open(os.path.join(out, "compiled_iter2.json"))))
    SUF = os.environ.get("NEG_SUFFIX", "")
    induced = json.load(open(os.path.join(out, f"compiled_induced{SUF}.json")))
    syn = json.load(open(os.path.join(out, "synonyms.json")))
    reg = json.load(open(os.path.join(out, "predicate_registry_v2.json")))["predicates"]
    comms = sorted({v["community"] for v in recs.values()}, key=int)
    TH = float(os.environ.get("ROUTE_TH", "0.90"))
    hd = os.path.join(out, "heldout" if TH == 0.90 else f"heldout_{TH:.2f}"); os.makedirs(hd, exist_ok=True)

    # ---------------- 1. route val issues
    df = load_train().reset_index(drop=True)
    E = load_emb("gemini-001").astype(np.float32); E /= np.linalg.norm(E, axis=1, keepdims=True)
    asg = pd.read_csv(os.path.join(EC, "out", "graph_gemini-001_0.9_fit", "assignments.csv"), dtype=str).set_index("node_id")
    split = asg.loc[df.node_id, "split"].values
    comm = asg.loc[df.node_id, "community"].values
    val_idx = np.where(split == "val")[0]
    best = np.full(len(val_idx), -1.0); best_c = np.array([None] * len(val_idx))
    for c in comms:
        S = E[val_idx] @ E[np.where((split == "fit") & (comm == c))[0]].T
        m = S.max(1); upd = m > best; best[upd] = m[upd]; best_c[upd] = c
    keep = best >= TH
    raw, V = {}, {}
    for i, c, s in zip(val_idx[keep], best_c[keep], best[keep]):
        doc, k = df.doc_id[i], int(df.issue_no[i])
        if doc not in raw:
            raw[doc] = json.load(open(os.path.join(P.DATA, "train", f"{doc}.json")))["issues"]
        V[f"{doc}::issue_{k - 1}"] = dict(case=f"c{doc}", irac=f"i{k - 1}", community=c, doc=doc, sim=float(s),
                                         spans=P.record_spans(raw[doc][k - 1]))
    assert not {v["doc"] for v in V.values()} & {v["doc"] for v in recs.values()}, "val/fit case overlap"
    print(f"routed {len(V)} val issues from {len({v['doc'] for v in V.values()})} cases:",
          dict(pd.Series([v['community'] for v in V.values()]).value_counts()), flush=True)
    open(os.path.join(hd, "val_docs.txt"), "w").write("\n".join(sorted({v["doc"] for v in V.values()})) + "\n")
    os.system(f"{sys.executable} {os.path.join(HERE, '..', 'exp3_contrast', 'fetch_judgments.py')} --docs {hd}/val_docs.txt > {hd}/fetch.log 2>&1")

    # ---------------- 2. realistic facts (predicates of both libraries, original names)
    cpreds = defaultdict(set)
    for x in comp.values():
        for r in x["clauses"]:
            for p, _, _ in r:
                cpreds[x["community"]].add(p)
    SC = P.CH.scoped_preds(comp, list(V), {r: v["community"] for r, v in V.items()})
    def pb(rid):
        preds = SC[rid]
        key = hashlib.md5(json.dumps(preds).encode()).hexdigest()[:8]
        path = os.path.join(hd, "facts", f"{P.pl_atom(rid)}_{key}.json")
        spans = {k: v for k, v in V[rid]["spans"].items() if k != "CONCLUSION"}
        spans.update(A.judgment_spans(V[rid]["doc"], "", False))
        if os.path.exists(path):
            return rid, spans, json.load(open(path))
        r = {p: {"roles": reg[p]["roles"], "types": reg[p]["types"], "meaning": reg[p]["meaning"]} for p in preds}
        block = f"RECORD {rid}\n" + "\n".join(f"  [{k}] {v}" for k, v in spans.items())
        res = ask(model, P.PB_SYSTEM, f"PINNED REGISTRY irac_registry_v2 (arguments after Case, IRAC):\n{json.dumps(r)}\n\n"
                  f"{block[:30000]}\n\n" + P.PB_FORMAT.format(), 6000)
        os.makedirs(os.path.dirname(path), exist_ok=True); json.dump(res, open(path, "w"), indent=1)
        return rid, spans, res
    with ThreadPoolExecutor(WORKERS) as ex:
        outs = list(ex.map(pb, sorted(V)))
    facts, rej = [], 0
    for rid, spans, res in outs:
        for f in res.get("facts", []) if isinstance(res, dict) else []:
            p = P.pl_atom(f.get("predicate"))
            if p in reg and len(f.get("args", [])) == len(reg[p]["roles"]) and f.get("value") in ("TRUE", "FALSE") \
                    and P.quote_ok(spans, f.get("span_id"), f.get("quote")):
                facts.append(dict(rid=rid, pred=p, args=[P.pl_atom(a) for a in f["args"]], value=f["value"],
                                  span=f["span_id"], quote=f["quote"]))
            else:
                rej += 1
    syn_facts = {}
    for f in facts:
        g = dict(f)
        if f["pred"] in syn:
            g["pred"], g["args"] = syn[f["pred"]][0], [f["args"][i] for i in syn[f["pred"]][1]]
        syn_facts.setdefault((g["rid"], g["pred"]), []).append(g)
    facts_syn = [l[0] for l in syn_facts.values() if len({g["value"] for g in l}) == 1]
    print(f"facts: {len(facts)} valid, {rej} rejected; records with >=1 fact: {len({f['rid'] for f in facts})}", flush=True)

    # ---------------- 3. blind judge (val + pilot train records)
    cards = {}
    for pid, x in comp.items():
        f = os.path.join(out, f"p2_{pid}.json")
        f = f if os.path.exists(f) else os.path.join(out, f"r1_p2_{pid}.json")
        eng = json.load(open(f)).get("english_pattern", "") if os.path.exists(f) else ""
        cards[pid] = dict(community=x["community"], label=x.get("label"), pattern=eng)
    def jd(item):
        rid, rec = item
        path = os.path.join(hd, "judge", f"{P.pl_atom(rid)}.json")
        if os.path.exists(path):
            return rid, json.load(open(path))
        cand = {pid: {"label": c["label"], "pattern": c["pattern"]} for pid, c in cards.items() if c["community"] == rec["community"]}
        block = "\n".join(f"[{k}] {v}" for k, v in rec["spans"].items())
        res = {}
        for _ in range(3):
            res = ask(judge, JUDGE_SYSTEM, f"RECORD:\n{block[:12000]}\n\nCANDIDATE PATTERNS:\n{json.dumps(cand, indent=0)}", 3000)
            if isinstance(res.get("follows"), list):
                break
        res["follows"] = [p for p in res.get("follows", []) if p in cand]
        os.makedirs(os.path.dirname(path), exist_ok=True); json.dump(res, open(path, "w"), indent=1)
        return rid, res
    with ThreadPoolExecutor(WORKERS) as ex:
        J = dict(ex.map(jd, list(V.items()) + list(recs.items())))

    # judge vs Prompt-1 membership on train records
    mem = {(pid, r) for pid, x in comp.items() for r in x["members"]}
    jtr = {(p, r) for r in recs for p in J[r]["follows"]}
    pairs_tr = {(pid, r) for r in recs for pid, c in cards.items() if c["community"] == recs[r]["community"]}
    agree = sum(((p in mem) == (p in jtr)) for p in pairs_tr) / len(pairs_tr)
    jcal = dict(pair_agreement=round(agree, 3), judge_recall_of_members=round(len(mem & jtr) / max(1, len(mem)), 3),
                judge_precision_vs_members=round(len(mem & jtr) / max(1, len(jtr)), 3))

    # ---------------- 4. match and score
    def score(lib, fs, R, labels, tag):
        progs = {pid: A.flat_program(pid, x["clauses"]) for pid, x in lib.items()}
        got, _ = A.prolog_match(progs, fs, R, hd, tag)
        lab = {(p, r) for r in R for p in labels[r]}
        tp = len(got & lab)
        rows = []
        for c in comms:
            rc = [r for r in R if R[r]["community"] == c]
            g = {x for x in got if R[x[1]]["community"] == c}; l = {x for x in lab if R[x[1]]["community"] == c}
            rows.append(dict(community=c, records=len(rc), judged_positive=len({r for _, r in l}),
                             covered=len({r for _, r in g}), tp=len(g & l), fp=len(g - l), fn=len(l - g)))
        return dict(records=len(R), labelled_records=len({r for _, r in lab}), covered_records=len({r for _, r in got}),
                    matches=len(got), precision=round(tp / max(1, len(got)), 3), recall=round(tp / max(1, len(lab)), 3),
                    f1=round(2 * tp / max(1, len(got) + len(lab)), 3), per_community=rows)
    labels_v = {r: J[r]["follows"] for r in V}
    labels_t = {r: J[r]["follows"] for r in recs}
    tr_real = json.load(open(os.path.join(out, "facts_iter2_realistic.json")))
    tr_ind = json.load(open(os.path.join(out, f"facts_induced_realistic{SUF}.json")))
    res = dict(extract_model=model, judge_model=judge, route_threshold=TH, routed_val_issues=len(V),
               val_cases=len({v["doc"] for v in V.values()}), val_facts=len(facts), judge_calibration_on_train=jcal,
               VAL=dict(certified=score(comp, facts, V, labels_v, "val_cert"),
                        induced=score(induced, facts_syn, V, labels_v, f"val_ind{SUF}")),
               TRAIN_vs_judge=dict(certified=score(comp, tr_real, recs, labels_t, "tr_cert"),
                                   induced=score(induced, tr_ind, recs, labels_t, f"tr_ind{SUF}")))
    json.dump(res, open(os.path.join(hd, f"heldout_summary{SUF}.json"), "w"), indent=1)
    json.dump(facts, open(os.path.join(hd, "val_facts.json"), "w"), indent=1)
    json.dump({r: dict(community=v["community"], sim=v["sim"]) for r, v in V.items()},
              open(os.path.join(hd, "val_routing.json"), "w"), indent=1)
    print(json.dumps({k: v for k, v in res.items() if k not in ("VAL", "TRAIN_vs_judge")}, indent=1))
    for s in ("VAL", "TRAIN_vs_judge"):
        for lib in ("certified", "induced"):
            x = res[s][lib]
            print(s, lib, {k: x[k] for k in x if k != "per_community"})
            print("   ", [(r["community"], r["records"], r["judged_positive"], r["covered"], r["tp"], r["fp"], r["fn"])
                         for r in x["per_community"]])


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else "aws/claude5_5_sonnet",
         sys.argv[3] if len(sys.argv) > 3 else "gcp-deepmind/geminipro3_1")
