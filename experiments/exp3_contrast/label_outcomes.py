"""LLM outcome labels for contrast mining: for every train issue, who raised the
issue and did that party win on it? Replaces the placeholder outcome directions.

Output out/outcome_labels.jsonl (resumable cache):
  {"node_id", "raised_by", "claim", "outcome": "FAVOURABLE|UNFAVOURABLE|MIXED|UNCLEAR"}

usage: python label_outcomes.py [--limit N]
Model/endpoint from ../embedding_comparison/llm.py env vars (JUDGE_MODEL).
"""
import json, os, random, sys, threading
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "embedding_comparison"))
from generalize import parse                  # noqa: E402
from llm import JUDGE_MODEL, WORKERS, chat    # noqa: E402

PROMPT = """A legal issue decided by the Supreme Court of India, and the court's conclusion on it.

ISSUE: {issue}
CONCLUSION: {conclusion}

1. Which party raised this issue or relies on the claim, plea, exemption or challenge it concerns
   (e.g. appellant, accused, tenant, landlord, State, assessee, claimant)?
2. In one short phrase, what did that party want on this issue?
3. Did the court decide this issue in that party's favour?
   FAVOURABLE = yes; UNFAVOURABLE = no; MIXED = partly; UNCLEAR = cannot tell from the text.

Return ONLY JSON: {{"raised_by": "...", "claim": "...", "outcome": "FAVOURABLE|UNFAVOURABLE|MIXED|UNCLEAR"}}"""


def main(argv):
    iss = [json.loads(l) for l in open(os.path.join(HERE, "out", "issues.jsonl"))]
    if "--limit" in argv:
        iss = random.Random(0).sample(iss, int(argv[argv.index("--limit") + 1]))
    path = os.path.join(HERE, "out", "outcome_labels.jsonl")
    done = set()
    if os.path.exists(path):
        done = {json.loads(l)["node_id"] for l in open(path)}
    todo = [x for x in iss if x["node_id"] not in done]
    print(f"{len(iss)} issues, {len(done)} cached, {len(todo)} to label with {JUDGE_MODEL}", flush=True)
    lock = threading.Lock()

    def one(x):
        for _ in range(3):
            try:
                out = parse(chat([{"role": "user", "content": PROMPT.format(issue=x["legal_issue"], conclusion=x["conclusion"])}],
                                 model=JUDGE_MODEL, max_tokens=2048, timeout=180))
                lab = str(out.get("outcome", "")).upper()
                if lab in ("FAVOURABLE", "UNFAVOURABLE", "MIXED", "UNCLEAR"):
                    with lock, open(path, "a") as f:
                        f.write(json.dumps(dict(node_id=x["node_id"], raised_by=out.get("raised_by"),
                                                claim=out.get("claim"), outcome=lab)) + "\n")
                    return
            except Exception:
                pass

    with ThreadPoolExecutor(WORKERS) as ex:
        list(ex.map(one, todo))
    print("LABELS DONE", flush=True)


if __name__ == "__main__":
    main(sys.argv[1:])
