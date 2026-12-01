"""Does grounding rule conditions on the judgment text fix the coverage problem?

Re-grounds the SAME retrieved rules (from reason.py output) for the same held-out issues
with three kinds of evidence, then evaluates with rule_engine and scores decided
conclusions against the court (same judge prompt as score_reasoning.py):

  facts    IRAC material facts only (model-matched rerun of the Sol setting)
  opening  facts + the opening of the judgment (header, history, facts, arguments; the
           first 30% of the text, at most 12k characters) — closest to what a new case offers
  oracle   facts + the 6 judgment passages most relevant to the rule's conditions (BM25 over
           1,500-char chunks of the WHOLE judgment, incl. the court's findings) — upper bound

usage: python reground.py <reasoning.json> <rules.jsonl> <out_dir> [--limit N]
"""
import json, math, os, random, re, sys
from collections import Counter
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "embedding_comparison"))
from generalize import parse                       # noqa: E402
from llm import GEN_MODEL, JUDGE_MODEL, WORKERS, chat   # noqa: E402
from load_data import DATA, load_train             # noqa: E402
from make_split import val_cases                   # noqa: E402
from rule_engine import Rule                       # noqa: E402
from score_reasoning import PROMPT as JUDGE_PROMPT  # noqa: E402

GROUND = """Decide which conditions are established for a case.

MATERIAL FACTS:
{facts}
{extra}
CONDITIONS:
{conds}

For each condition answer TRUE (the material establishes it), FALSE (it establishes the opposite)
or UNKNOWN (it does not say). Quote or paraphrase what you rely on.
Return ONLY JSON: {{"<condition name>": {{"value": "TRUE|FALSE|UNKNOWN", "evidence": "..."}} , ...}}"""

TOK = re.compile(r"[a-z]{3,}")
STOP = set("the and for that with this from was were are has have had not but which shall into upon been any such its".split())


def chunks(text, size=1500, step=1200):
    return [text[i:i + size] for i in range(0, max(1, len(text) - 300), step)]


def bm25_top(chunks_, query, k=6, k1=1.5, b=0.75):
    docs = [[w for w in TOK.findall(c.lower()) if w not in STOP] for c in chunks_]
    q = [w for w in TOK.findall(query.lower()) if w not in STOP]
    N = len(docs); avg = sum(map(len, docs)) / max(N, 1)
    df = Counter(w for d in docs for w in set(d))
    scores = []
    for d in docs:
        tf = Counter(d); s = 0.0
        for w in q:
            if w in tf:
                idf = math.log(1 + (N - df[w] + 0.5) / (df[w] + 0.5))
                s += idf * tf[w] * (k1 + 1) / (tf[w] + k1 * (1 - b + b * len(d) / avg))
        scores.append(s)
    top = sorted(range(N), key=lambda i: -scores[i])[:k]
    return [chunks_[i] for i in sorted(top)]


def main(argv):
    rp, rules_path, out_dir = argv[:3]
    R = json.load(open(rp))
    rules = {r["subcommunity"]: r for r in map(json.loads, open(rules_path)) if "error" not in r}
    df = load_train(); vc = val_cases()
    val_rows = [i for i, d in enumerate(df.doc_id) if d in vc]
    pick = random.Random(0).sample(val_rows, len(R))
    assert all(df.legal_issue[i] == a["issue"] for i, a in zip(pick, R))
    if "--limit" in argv:
        n = int(argv[argv.index("--limit") + 1]); R, pick = R[:n], pick[:n]
    jdir = os.path.join(HERE, "out", "judgments")

    def ground(conds_text, facts, extra):
        p = GROUND.format(facts=facts, extra=extra, conds=conds_text)
        for _ in range(3):
            try:
                return parse(chat([{"role": "user", "content": p}], model=GEN_MODEL, max_tokens=4096, timeout=300))
            except Exception:
                pass
        return {}

    def one(args):
        a, i = args
        g = json.load(open(os.path.join(DATA, "train", f"{df.doc_id[i]}.json")))["issues"][df.issue_no[i] - 1]
        facts = "\n".join(f"- {f}" for f in g.get("material_facts") or [])
        tpath = os.path.join(jdir, f"{df.doc_id[i]}.txt")
        text = open(tpath).read() if os.path.exists(tpath) else ""
        opening = text[:min(12000, max(3000, int(0.3 * len(text))))]
        ch = chunks(text) if text else []
        out = {}
        for variant in ("facts", "opening", "oracle"):
            decided = None
            for x in a["analyses"]:
                rj = rules[x["rule_id"]]; r = Rule.parse(rj["rule"])
                conds = "\n".join(f"- {v}: {rj['predicates'].get(v, v.replace('_', ' '))}" for v in r.variables())
                extra = ""
                if variant == "opening" and opening:
                    extra = f"\nOPENING OF THE JUDGMENT:\n{opening}\n"
                elif variant == "oracle" and ch:
                    extra = "\nRELEVANT PASSAGES FROM THE JUDGMENT:\n" + "\n---\n".join(bm25_top(ch, conds)) + "\n"
                o = ground(conds, facts, extra)
                vals = {}
                for v in r.variables():
                    val = str((o.get(v) or {}).get("value", "UNKNOWN")).upper()
                    vals[v] = True if val == "TRUE" else False if val == "FALSE" else None
                res = r.evaluate(vals)
                out.setdefault(variant, dict(unknown=0, conds=0))
                out[variant]["unknown"] += sum(v is None for v in vals.values()); out[variant]["conds"] += len(vals)
                if res is True:
                    decided = rj; break
            label = None
            if decided:
                p = JUDGE_PROMPT.format(issue=a["issue"], question=decided["legal_question"], cond=decided["rule"]["if"],
                                        then=decided["rule"]["then"],
                                        then_def=decided["predicates"].get(decided["rule"]["then"], decided["definition"]),
                                        gold=a["gold_conclusion"])
                for _ in range(4):
                    try:
                        m = re.search(r"(MISMATCH|MATCH|PARTIAL)", chat([{"role": "user", "content": p}], model=JUDGE_MODEL,
                                                                         max_tokens=1024, timeout=180).upper())
                        if m:
                            label = m.group(1); break
                    except Exception:
                        pass
            out[variant].update(decided=bool(decided), label=label)
        return out

    with ThreadPoolExecutor(WORKERS) as ex:
        rows = list(ex.map(one, zip(R, pick)))
    res = dict(generator=GEN_MODEL, judge=JUDGE_MODEL, issues=len(rows))
    for v in ("facts", "opening", "oracle"):
        d = [r[v] for r in rows]
        c = Counter(x["label"] for x in d if x["label"]); n = sum(c.values())
        res[v] = dict(decided_share=sum(x["decided"] for x in d) / len(d),
                      unknown_condition_share=sum(x["unknown"] for x in d) / max(1, sum(x["conds"] for x in d)),
                      scored=n, match=c["MATCH"] / n if n else None,
                      match_or_partial=(c["MATCH"] + c["PARTIAL"]) / n if n else None)
    json.dump(dict(summary=res, rows=rows), open(os.path.join(out_dir, "reground_score.json"), "w"), indent=1)
    print(json.dumps(res, indent=1))


if __name__ == "__main__":
    main(sys.argv[1:])
