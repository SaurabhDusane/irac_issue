"""Delhi Rent Control Act s.14 pilot: the three stages of the GoPX guide on the bundle from build_bundle.py.

  python pilot.py stage1 [--view prediction|reconstruction] [--final]
      Prompt 1 (prompts/stage1_vocabulary.txt). INDUCE on the training IRACs in batches of BATCH (18),
      carrying the dictionary forward; freeze it as dictionary_v1; APPLY it unchanged to validation
      (and, with --final only, to the sealed test split). Code keeps a mapping only if its predicate is
      declared, its args match the signature and its quote is verbatim in the phrase.
  python pilot.py stage2 [--view ...]
      Prompt 2 (prompts/stage2_rules.txt) on the training facts and labels; the rules are checked by
      engine.check (declared predicates, arity, allowed outputs, safe negation).
  python pilot.py run [--view ...] [--final]
      Stage 3: execute on train and validation (test with --final), cross-check in SWI-Prolog, write
      traces, rules.dl (Soufflé) and REPORT.md with the page-10 metrics.
Outputs go to runs/<view>/. LLM calls use ../../embedding_comparison/llm.py (GEN_MODEL, LLM_API_BASE).
"""
import json, os, re, sys
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
sys.path.insert(0, os.path.join(HERE, "..", "..", "embedding_comparison"))
import engine as E                                  # noqa: E402

BATCH = int(os.environ.get("BATCH", 18))
B = os.path.join(HERE, "bundle")


def jl(name):
    return [json.loads(l) for l in open(os.path.join(B, name))]


def bundle():
    auth = jl("authority.jsonl")[0]
    cases = {c["irac_id"]: c for c in jl("cases.jsonl")}
    phrases = defaultdict(list)
    for p in jl("phrases.jsonl"):
        phrases[p["irac_id"]].append(p)
    labels = {l["irac_id"]: l for l in jl("labels.jsonl")}
    split = {}
    for s in jl("split.jsonl"):
        for i in s["irac_ids"]:
            split[i] = s["split"]
    man = json.load(open(os.path.join(B, "manifest.json")))
    return auth, cases, phrases, labels, split, man


def ask(system, user, max_tokens=16000):
    import json_repair
    from llm import chat
    err = None
    for _ in range(3):
        try:
            t = chat([{"role": "system", "content": system}, {"role": "user", "content": user}], max_tokens=max_tokens, timeout=1200)
            body = t[t.find("{"): t.rfind("}") + 1]
            try:
                res = json.loads(body)
            except Exception:
                res = json_repair.loads(body)
            if isinstance(res, dict):
                return res
        except SystemExit:
            raise
        except Exception as e:
            err = repr(e)[:200]
    return {"error": err or "no JSON object"}


def norm(s):
    s = re.sub(r"[\u2010-\u2015\u2212]", "-", str(s or ""))
    s = s.replace("\u2019", "'").replace("\u2018", "'").replace("\u201c", '"').replace("\u201d", '"')
    return re.sub(r"\s+", " ", s).strip().lower()


def case_block(c, phs, view):
    lines = [f"IRAC {c['irac_id']} (dispute {c['family_id']})", f"  ISSUE: {c['issue']}"]
    lines += [f"  [{p['phrase_id']}] {p['text']}" for p in phs if view == "reconstruction" or p["view"] == "prediction"]
    return "\n".join(lines)


def to_facts(res, dictionary, phs_by_id):
    """Validated mappings -> engine facts; returns (facts, rejected counts, mapped phrase ids)."""
    sig = {d["id"]: d["signature"] for d in dictionary}
    facts, rej, mapped = [], defaultdict(int), set()
    for m in res.get("mappings", []) or []:
        if not isinstance(m, dict):
            continue
        p, ph = m.get("predicate_id"), phs_by_id.get(m.get("phrase_id"))
        if ph is None:
            rej["unknown_phrase"] += 1; continue
        if p not in sig:
            rej["undeclared_predicate"] += 1; continue
        if len(m.get("args") or []) != len(sig[p]):
            rej["arity"] += 1; continue
        if not m.get("quote") or norm(m["quote"]) not in norm(ph["text"]):
            rej["quote_not_verbatim"] += 1; continue
        adj = (m.get("adjudication") or "").lower()
        st = adj if adj in ("established", "rejected", "unresolved") else (m.get("provenance") or "").lower()
        if st not in E.STATUSES:
            rej["status"] += 1; continue
        if (m.get("polarity") or "positive") != "positive":         # a negative statement of p
            if st in ("established", "rejected"):
                st = "rejected" if st == "established" else "established"
            else:
                rej["negative_unadjudicated"] += 1; continue
        facts.append(dict(irac_id=ph["irac_id"], predicate=p, args=[str(a) for a in m["args"]], status=st,
                          phrase_id=ph["phrase_id"], span=ph["span"], quote=m["quote"]))
        mapped.add(ph["phrase_id"])
    return facts, dict(rej), mapped


def stage1(view, final):
    auth, cases, phrases, labels, split, man = bundle()
    out = os.path.join(os.environ.get("PILOT_RUNS", os.path.join(HERE, "runs")), view); os.makedirs(out, exist_ok=True)
    system = open(os.path.join(HERE, "prompts", "stage1_vocabulary.txt")).read()
    auth_txt = json.dumps({k: auth[k] for k in ("act", "section", "version", "clauses")}, ensure_ascii=False)
    vis = lambda i: [p for p in phrases[i] if view == "reconstruction" or p["view"] == "prediction"]
    train = sorted(i for i in cases if split[i] == "train")
    dictionary, all_facts, audit = [], defaultdict(list), dict(view=view, batches=[], rejected=defaultdict(int))
    def run_batch(tag, ids, mode):
        path = os.path.join(out, f"stage1_{tag}.json")
        if os.path.exists(path):
            res = json.load(open(path))
        else:
            user = (f"MODE: {mode}\n\nAUTHORITY:\n{auth_txt}\n\nDICTIONARY ({'frozen v1' if mode == 'APPLY' else 'current'}):\n"
                    f"{json.dumps(dictionary, ensure_ascii=False)}\n\nMASKED CASES:\n" + "\n\n".join(case_block(cases[i], vis(i), view) for i in ids))
            res = ask(system, user, 32000)
            if "error" not in res:
                json.dump(res, open(path, "w"), indent=1, ensure_ascii=False)
        return res
    for k in range(0, len(train), BATCH):
        ids = train[k:k + BATCH]
        res = run_batch(f"induce_{k // BATCH}", ids, "INDUCE")
        known = {d["id"] for d in dictionary}
        for d in res.get("dictionary", []) or []:
            if isinstance(d, dict) and d.get("id") and d["id"] not in known and isinstance(d.get("signature"), list):
                dictionary.append(d); known.add(d["id"])
        phs = {p["phrase_id"]: p for i in ids for p in vis(i)}
        facts, rej, mapped = to_facts(res, dictionary, phs)
        all_facts["train"] += facts
        audit["batches"].append(dict(batch=k // BATCH, iracs=len(ids), phrases=len(phs), mapped_phrases=len(mapped),
                                     facts=len(facts), rejected=rej, error=res.get("error"),
                                     unknowns=len((res.get("audit") or {}).get("unknowns", []) or [])))
        for x, n in rej.items():
            audit["rejected"][x] += n
    json.dump(dict(version="v1", view=view, frozen=True, predicates=dictionary), open(os.path.join(out, "dictionary_v1.json"), "w"), indent=1, ensure_ascii=False)
    for s in ["val"] + (["test"] if final else []):
        ids = sorted(i for i in cases if split[i] == s)
        for k in range(0, len(ids), BATCH):
            res = run_batch(f"apply_{s}_{k // BATCH}", ids[k:k + BATCH], "APPLY")
            phs = {p["phrase_id"]: p for i in ids[k:k + BATCH] for p in vis(i)}
            facts, rej, mapped = to_facts(res, dictionary, phs)
            all_facts[s] += facts
            audit["batches"].append(dict(batch=f"{s}_{k // BATCH}", iracs=len(ids[k:k + BATCH]), phrases=len(phs),
                                         mapped_phrases=len(mapped), facts=len(facts), rejected=rej, error=res.get("error")))
    for s, fs in all_facts.items():
        json.dump(fs, open(os.path.join(out, f"facts_{s}.json"), "w"), indent=1, ensure_ascii=False)
    audit["predicates"] = len(dictionary)
    audit["types"] = {t: sum(1 for d in dictionary if d.get("type") == t) for t in ("ENTITY", "EVIDENCE", "FACT", "CONDITION_TEST", "EXCEPTION")}
    audit["statutory"] = sum(1 for d in dictionary if d.get("origin") == "statutory")
    json.dump(audit, open(os.path.join(out, "stage1_audit.json"), "w"), indent=1, default=dict)
    print(f"dictionary v1: {len(dictionary)} predicates ({audit['statutory']} statutory) {audit['types']}")
    for b in audit["batches"]:
        print("  batch", b)


def stage2(view):
    auth, cases, phrases, labels, split, man = bundle()
    out = os.path.join(os.environ.get("PILOT_RUNS", os.path.join(HERE, "runs")), view)
    dictionary = json.load(open(os.path.join(out, "dictionary_v1.json")))["predicates"]
    facts = json.load(open(os.path.join(out, "facts_train.json")))
    by = defaultdict(list)
    for f in facts:
        by[f["irac_id"]].append(f"{f['predicate']}({', '.join(f['args'])}):{f['status']}")
    train = sorted(i for i in cases if split[i] == "train")
    lab = {i: dict(issue=labels[i]["issue_id"], outcome=labels[i]["conclusion_id"]) for i in train}
    path = os.path.join(out, "stage2_rules_v1.json")
    if os.path.exists(path):
        res = json.load(open(path))
    else:
        system = open(os.path.join(HERE, "prompts", "stage2_rules.txt")).read()
        user = (f"AUTHORITY:\n{json.dumps({k: auth[k] for k in ('act', 'section', 'version', 'clauses')}, ensure_ascii=False)}\n\n"
                f"FROZEN DICTIONARY v1:\n{json.dumps(dictionary, ensure_ascii=False)}\n\n"
                f"MAPPED TRAINING CASES (IRAC: atoms):\n" + "\n".join(f"{i}: {'; '.join(by.get(i, [])) or '(no atoms)'}" for i in train)
                + f"\n\nTRAINING LABELS:\n{json.dumps(lab)}\n\nALLOWED OUTPUTS: {json.dumps(man['allowed_outputs'])}")
        res = ask(system, user, 32000)
        if "error" not in res:
            json.dump(res, open(path, "w"), indent=1, ensure_ascii=False)
    rules = [r for r in res.get("rules", []) or [] if isinstance(r, dict)]
    probs = E.check(dictionary, rules, man["allowed_outputs"], {c["id"] for c in auth["clauses"]})
    print(f"rules v1: {len(rules)}; problems: {len(probs)}")
    for p in probs:
        print("  ", p)
    print("vocabulary requests:", len(res.get("vocabulary_requests", []) or []), "| unresolved:", len(res.get("unresolved", []) or []))


def run(view, final):
    auth, cases, phrases, labels, split, man = bundle()
    out = os.path.join(os.environ.get("PILOT_RUNS", os.path.join(HERE, "runs")), view)
    dictionary = json.load(open(os.path.join(out, "dictionary_v1.json")))["predicates"]
    res = json.load(open(os.path.join(out, "stage2_rules_v1.json")))
    rules_all = [r for r in res.get("rules", []) if isinstance(r, dict)]
    probs = E.check(dictionary, rules_all, man["allowed_outputs"], {c["id"] for c in auth["clauses"]})
    bad = {p.split(":")[0] for p in probs}
    rules = [r for r in rules_all if r.get("id") not in bad]
    open(os.path.join(out, "rules.dl"), "w").write(E.to_souffle(dictionary, rules, man["allowed_outputs"]))
    audit = json.load(open(os.path.join(out, "stage1_audit.json")))
    lens = [len(r["body"]) for r in rules] or [0]
    rows, traces = [], []
    for s in ["train", "val"] + (["test"] if final else []):
        p = os.path.join(out, f"facts_{s}.json")
        if not os.path.exists(p):
            continue
        facts = json.load(open(p))
        ids = sorted(i for i in cases if split[i] == s)
        d = E.execute(rules, facts)
        pl, err = E.run_prolog(dictionary, rules, facts)
        py = {(i, k[0], k[1]) for i, v in d.items() for k in v}
        lab = {i: (labels[i]["issue_id"], labels[i]["conclusion_id"]) for i in ids}
        m = E.metrics(d, lab, ids)
        phr = [p for i in ids for p in phrases[i] if view == "reconstruction" or p["view"] == "prediction"]
        mapped = {f["phrase_id"] for f in facts}
        m.update(split=s, phrase_coverage=f"{len(mapped)}/{len(phr)} = {len(mapped) / max(1, len(phr)):.0%}",
                 prolog_agrees=pl == py, prolog_error=err)
        rows.append(m)
        for i, v in d.items():
            for (issue, outcome), proofs in v.items():
                traces.append(dict(split=s, irac_id=i, issue=issue, outcome=outcome, label=lab.get(i),
                                   proofs=[dict(rule=p["rule"], facts=[{k: f[k] for k in ("predicate", "args", "status", "phrase_id", "quote")} for f in p["facts"]]) for p in proofs]))
    json.dump(rows, open(os.path.join(out, "metrics_v1.json"), "w"), indent=1)
    with open(os.path.join(out, "traces_v1.jsonl"), "w") as f:
        for t in traces:
            f.write(json.dumps(t, ensure_ascii=False) + "\n")
    L = [f"# DRC s.14 pilot, view {view}: dictionary v1, rules v1", "",
         f"Predicates {audit['predicates']} ({audit.get('statutory', 0)} statutory) | rules {len(rules)} "
         f"(rejected by the checker: {len(rules_all) - len(rules)}) | body length mean {sum(lens) / len(lens):.1f}, max {max(lens)}", "",
         "| split | IRACs | phrase coverage | decision coverage | overall accuracy | answered accuracy | contradictions | trace validity | Prolog agrees |",
         "|---|---|---|---|---|---|---|---|---|"]
    for m in rows:
        L.append(f"| {m['split']} | {m['iracs']} | {m['phrase_coverage']} | {m['decision_coverage']} | {m['overall_accuracy']} | "
                 f"{m['answered_accuracy']} | {len(m['contradictions'])} | {m['trace_validity']} | {m['prolog_agrees']} |")
    L.append("")
    for m in rows:
        L.append(f"**{m['split']}** false positives {m['false_positives']}; false negatives {m['false_negatives']}; "
                 f"contradictions {m['contradictions']}; abstentions {len(m['abstentions'])}")
    if probs:
        L += ["", "Checker problems:"] + [f"* {p}" for p in probs]
    open(os.path.join(out, "REPORT.md"), "w").write("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    a = sys.argv[1:]
    view = a[a.index("--view") + 1] if "--view" in a else "prediction"
    {"stage1": lambda: stage1(view, "--final" in a), "stage2": lambda: stage2(view),
     "run": lambda: run(view, "--final" in a)}[a[0]]()
