"""Baselines for the Exp 3 research question, on the SAME held-out issues as reason.py:

  rag        issue-level RAG: the 5 nearest train_fit issues (issue, principle, conclusion)
  graph_rag  Graph-RAG (local search): 3 nearest train_fit issues as seeds, expanded one
             hop along the 0.90 issue-similarity graph (train_fit only), up to 10
             precedents ranked by similarity, plus the matching generalised rule as the
             community summary

For each, the LLM predicts the court's conclusion from a neutral legal question (the top
retrieved rule's question; the train issue text states the holding and would leak it) + the
issue's material facts + the retrieved context (never the held-out principle or conclusion); a judge
compares with the court's conclusion: MATCH / PARTIAL / MISMATCH.
Executable IRAC numbers come from score_reasoning.py on the same issues.

usage: python graph_rag_eval.py <reasoning.json> <rules.jsonl> <out_dir>
"""
import json, os, random, re, sys
from collections import Counter
from concurrent.futures import ThreadPoolExecutor

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "embedding_comparison"))
from generalize import parse                              # noqa: E402
from llm import GEN_MODEL, JUDGE_MODEL, WORKERS, chat     # noqa: E402
from load_data import DATA, load_emb, load_train          # noqa: E402
from make_split import val_cases                          # noqa: E402

THR = 0.90
PREDICT = """You are predicting how the Supreme Court of India decided a legal issue.

LEGAL QUESTION: {question}

MATERIAL FACTS:
{facts}

CONTEXT RETRIEVED FROM EARLIER DECISIONS:
{context}

Using the context and the facts, predict the court's conclusion on this issue.
Return ONLY JSON: {{"predicted_conclusion": "one or two sentences: the outcome on this issue and the decisive reason"}}"""

GRADE = """Compare a predicted conclusion with the Supreme Court of India's actual conclusion on the same issue.

ISSUE: {issue}
PREDICTED: {pred}
ACTUAL: {gold}

MATCH = same outcome; PARTIAL = right direction but incomplete or partly different; MISMATCH = different outcome.
Answer with exactly one word: MATCH, PARTIAL or MISMATCH."""


def main(reasoning_path, rules_path, out_dir):
    R = json.load(open(reasoning_path))
    rules = {r["subcommunity"]: r for r in map(json.loads, open(rules_path)) if "error" not in r}
    df = load_train(); E = load_emb("gemini-001")
    vc = val_cases()
    is_val = df.doc_id.isin(vc).values
    val_rows = np.nonzero(is_val)[0].tolist()
    pick = random.Random(0).sample(val_rows, len(R))           # same sample as reason.py --val
    assert all(df.legal_issue[i] == a["issue"] for i, a in zip(pick, R)), "issue sample mismatch"
    fit = np.nonzero(~is_val)[0]
    Ef = E[fit]
    raw = {}

    def rec(i):
        d = df.doc_id[i]
        if d not in raw:
            raw[d] = json.load(open(os.path.join(DATA, "train", f"{d}.json")))["issues"]
        return raw[d][df.issue_no[i] - 1]

    def prec_text(i):
        g = rec(i)
        return f"- Issue: {g['legal_issue']}\n  Principle: {g.get('legal_principle')}\n  Conclusion: {g.get('conclusion')}"

    def contexts(q, a):
        s = Ef @ E[q]
        order = fit[np.argsort(-s)]
        rag = order[:5]
        seeds = order[:3]
        # one-hop expansion along the train_fit similarity graph
        cand = {}
        for sd in seeds:
            sims = Ef @ E[sd]
            for j in fit[np.nonzero(sims >= THR)[0]]:
                if df.doc_id[j] != df.doc_id[q]:
                    cand[j] = float(E[j] @ E[q])
        for sd in seeds:
            cand[sd] = float(E[sd] @ E[q])
        graph = sorted(cand, key=lambda j: -cand[j])[:10]
        rule = rules.get(a["analyses"][0]["rule_id"]) if a["analyses"] else None
        summary = ""
        if rule:
            summary = (f"COMMUNITY SUMMARY (generalised rule of the matching cluster):\n{rule['legal_question']}\n"
                       f"IF {rule['rule']['if']} THEN {rule['rule']['then']}\n{rule['definition']}\n"
                       f"Exceptions: {'; '.join(rule.get('exceptions_or_limits') or []) or 'none'}\n\nPRECEDENTS:\n")
        return {"rag": "\n".join(prec_text(i) for i in rag),
                "graph_rag": summary + "\n".join(prec_text(i) for i in graph)}

    def ask_json(p):
        for _ in range(3):
            try:
                return parse(chat([{"role": "user", "content": p}], model=GEN_MODEL, max_tokens=2048, timeout=240))
            except Exception:
                pass

    def ask_label(p):
        for _ in range(4):
            try:
                m = re.search(r"(MISMATCH|MATCH|PARTIAL)", chat([{"role": "user", "content": p}], model=JUDGE_MODEL,
                                                                 max_tokens=1024, timeout=180).upper())
                if m:
                    return m.group(1)
            except Exception:
                pass

    def one(args):
        q, a = args
        g = rec(q)
        facts = "\n".join(f"- {f}" for f in g.get("material_facts") or [])
        # The train legal_issue text is phrased as the court's holding, so it would leak the answer.
        # Give the predictor the same neutral question the executable system works on: the
        # legal question of the top retrieved rule.
        r0 = rules.get(a["analyses"][0]["rule_id"]) if a["analyses"] else None
        question = r0["legal_question"] if r0 else "What did the court decide on this issue?"
        out = {}
        for m, ctx in contexts(q, a).items():
            pred = ask_json(PREDICT.format(question=question, facts=facts, context=ctx))
            p = (pred or {}).get("predicted_conclusion")
            out[m] = dict(pred=p, label=ask_label(GRADE.format(issue=g["legal_issue"], pred=p, gold=g.get("conclusion"))) if p else None)
        return dict(node_id=df.node_id[q], **out)

    with ThreadPoolExecutor(WORKERS) as ex:
        rows = list(ex.map(one, zip(pick, R)))
    json.dump(rows, open(os.path.join(out_dir, "graph_rag_rows.json"), "w"), indent=1)

    scored = {x["issue"]: x["label"] for x in json.load(open(os.path.join(out_dir, "reasoning_scored.json")))}
    decided = [i for i, a in enumerate(R) if a["issue"] in scored]

    def rates(labels):
        c = Counter(v for v in labels if v); n = sum(c.values())
        return dict(n=n, match=c["MATCH"] / n if n else None, match_or_partial=(c["MATCH"] + c["PARTIAL"]) / n if n else None)
    res = dict(generator=GEN_MODEL, judge=JUDGE_MODEL, issues=len(R),
               all_issues={m: rates([r[m]["label"] for r in rows]) for m in ("rag", "graph_rag")},
               on_issues_where_executable_irac_decides={
                   "executable_irac": rates([scored[R[i]["issue"]] for i in decided]),
                   **{m: rates([rows[i][m]["label"] for i in decided]) for m in ("rag", "graph_rag")}})
    json.dump(res, open(os.path.join(out_dir, "graph_rag_score.json"), "w"), indent=1)
    print(json.dumps(res, indent=1))


if __name__ == "__main__":
    main(*sys.argv[1:4])
