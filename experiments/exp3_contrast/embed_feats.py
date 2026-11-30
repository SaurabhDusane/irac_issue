"""Embed predicate texts and outcome texts with gemini-embedding-001 (ASU embeddings API)."""
import json, os, sys, time
import numpy as np, pandas as pd
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "embedding_comparison"))
from llm import embed   # noqa: E402

MODEL = "gcp-deepmind/gemini-embedding-001"
P = pd.read_csv("out/predicates.csv", keep_default_na=False)
iss = [json.loads(l) for l in open("out/issues.jsonl")]
jobs = {
    "pred": sorted(set(P.text)),
    "then": sorted(set(x["then"].replace("_", " ") + (": " + x["then_def"] if x["then_def"] else "") for x in iss)),
}
for name, texts in jobs.items():
    path = f"out/emb_{name}.npy"
    if os.path.exists(path):
        continue
    t = time.time()
    E = embed(texts, MODEL, batch=100, workers=8)
    np.save(path, E.astype(np.float16)); json.dump(texts, open(f"out/emb_{name}_texts.json", "w"))
    print(f"{name}: {E.shape} in {(time.time()-t)/60:.1f} min", flush=True)
print("EMBED DONE", flush=True)
