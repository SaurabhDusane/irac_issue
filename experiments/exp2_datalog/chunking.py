"""Prompt 1 on big communities: split, discover per chunk, merge duplicate families.

A community with more than CHUNK_MAX records (default 40) is too large for one Prompt-1 call
(the kit's record-level accounting breaks down past ~40 IRACs). It is split into topical chunks
of at most CHUNK_MAX records by recursive 2-means on the issue embeddings (gemini-embedding-001,
the same vectors that built the graph), Prompt 1 runs once per chunk, and families that two chunks
found independently are merged. The merged result looks like one Prompt-1 answer for the whole
community, so Prompt 2, Pass B, coverage, minimisation, residual mining and evaluation all still
run per community: a rule lifted from one chunk is tested on, and can match, every record of the
community.

Merging is lexical (TF-IDF cosine over label, abstract issue, governing test and slots; threshold
MERGE_TH, default 0.55) and conservative: a wrong merge only costs coverage, because the gate,
Prompt 2 and the deterministic matcher still check every member.
"""
import json, os, re
from functools import lru_cache

import numpy as np

CHUNK_MAX = int(os.environ.get("CHUNK_MAX", 40))
MERGE_TH = float(os.environ.get("MERGE_TH", 0.55))


@lru_cache(None)
def _emb_index():
    from load_data import load_emb, load_train
    df = load_train()
    E = load_emb("gemini-001")
    E = E / np.linalg.norm(E, axis=1, keepdims=True)
    idx = {f"{d}::issue_{int(k) - 1}": i for i, (d, k) in enumerate(zip(df.doc_id, df.issue_no))}
    return E, idx


def split(rids, max_size=CHUNK_MAX, seed=0):
    """Deterministic topical chunks of at most max_size records (sorted lists)."""
    rids = sorted(rids)
    if len(rids) <= max_size:
        return [rids]
    E, idx = _emb_index()
    X = E[[idx[r] for r in rids]]
    from sklearn.cluster import KMeans
    lab = KMeans(2, n_init=4, random_state=seed).fit_predict(X)
    if min(lab.sum(), len(lab) - lab.sum()) < max_size // 3:      # lopsided: split at the median
        d = X @ (X[lab == 1].mean(0) - X[lab == 0].mean(0)) if 0 < lab.sum() < len(lab) else X[:, 0]
        lab = (d > np.median(d)).astype(int)
    a = [r for r, l in zip(rids, lab) if l == 0]
    b = [r for r, l in zip(rids, lab) if l == 1]
    return split(a, max_size, seed) + split(b, max_size, seed)


def _card_text(f):
    parts = [f.get("precise_label"), f.get("abstract_issue"), f.get("governing_rule_or_test"), f.get("legal_scope")]
    parts += [s.get("english") for s in f.get("mandatory_slots", []) or [] if isinstance(s, dict)]
    return " ".join(str(p) for p in parts if p)


def merge_families(fams, th=MERGE_TH):
    """Union-find merge of families (from different chunks) whose cards say the same thing.
    The kept card is the one with the most members; members and bindings are unioned."""
    if len(fams) < 2:
        return fams, []
    from sklearn.feature_extraction.text import TfidfVectorizer
    T = TfidfVectorizer(stop_words="english", ngram_range=(1, 2), sublinear_tf=True).fit_transform(
        [_card_text(f) for f in fams])
    S = (T @ T.T).toarray()
    parent = list(range(len(fams)))
    def find(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]; i = parent[i]
        return i
    for i in range(len(fams)):
        for j in range(i + 1, len(fams)):
            if fams[i]["_chunk"] != fams[j]["_chunk"] and S[i, j] >= th:
                parent[find(i)] = find(j)
    groups = {}
    for i in range(len(fams)):
        groups.setdefault(find(i), []).append(i)
    out, log = [], []
    for g in groups.values():
        g.sort(key=lambda i: -len(fams[i].get("member_record_ids", []) or []))
        f = dict(fams[g[0]])
        if len(g) > 1:
            mem, binds = [], []
            for i in g:
                mem += [m for m in fams[i].get("member_record_ids", []) or [] if m not in mem]
                binds += fams[i].get("per_member_slot_bindings", []) or []
            f.update(member_record_ids=mem, per_member_slot_bindings=binds,
                     merged_from=[fams[i]["family_id"] for i in g])
            log.append(dict(kept=f["family_id"], merged=[fams[i]["family_id"] for i in g[1:]],
                            sims=[round(float(S[g[0], i]), 2) for i in g[1:]]))
        out.append(f)
    return out, log


def chunked_p1(c, rids, call, resolve, maxf):
    """Run Prompt 1 per chunk and merge. call(tag, chunk_rids) -> raw P1 dict (cached by the caller
    under tag); resolve(res) maps record IDs. Family IDs get a k<chunk>_ prefix so they stay unique."""
    chunks = split(rids)
    fams = []
    for k, ch in enumerate(chunks):
        res = resolve(call(f"{c}_k{k}", ch)) or {}
        for f in (res.get("families", []) or [])[:maxf]:
            if not isinstance(f, dict):
                continue
            f = dict(f, family_id=f"k{k}_{re.sub(r'[^a-z0-9_]', '_', str(f.get('family_id', 'f')).lower())}", _chunk=k)
            keep = set(ch)
            f["member_record_ids"] = [m for m in f.get("member_record_ids", []) or [] if m in keep]
            fams.append(f)
    merged, log = merge_families(fams)
    for f in merged:
        f.pop("_chunk", None)
    return {"families": merged, "chunks": [len(ch) for ch in chunks], "merge_log": log,
            "families_before_merge": len(fams)}


PB_TOPK = int(os.environ.get("PB_TOPK", 12))


@lru_cache(None)
def _comm_size():
    """Fit-partition size of every graph community (the size that decides whether it is chunked)."""
    import pandas as pd
    a = pd.read_csv(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "embedding_comparison", "out",
                                 "graph_gemini-001_0.9_fit", "assignments.csv"), dtype=str)
    return a[a.split == "fit"].groupby("community").size().to_dict()


def scoped_patterns(pats, rids, recs_comm):
    """Patterns each record is tested against. pats: {pid: dict(community, clauses, members)}.
    In a community of at most CHUNK_MAX records: every pattern of the record's community (unchanged
    behaviour). In a bigger community: the PB_TOPK patterns whose member centroid is closest to the
    record's issue embedding, so Pass B prompts stay small while a rule lifted in one chunk can still
    match records of the other chunks. recs_comm: {rid: community}. Returns {rid: [pid, ...]}."""
    from collections import defaultdict
    by_c, size = defaultdict(list), _comm_size()
    for pid, x in pats.items():
        by_c[x["community"]].append(pid)
    E = idx = None
    cent, out = {}, {}
    for rid in rids:
        c = recs_comm[rid]
        ps = by_c.get(c, [])
        if size.get(c, 0) > CHUNK_MAX and len(ps) > PB_TOPK:
            if E is None:
                E, idx = _emb_index()
            for pid in ps:
                if pid not in cent:
                    m = [idx[r] for r in pats[pid].get("members", []) if r in idx]
                    v = E[m].mean(0) if m else np.zeros(E.shape[1])
                    cent[pid] = v / (np.linalg.norm(v) or 1)
            if rid in idx:
                e = E[idx[rid]]
                ps = sorted(ps, key=lambda pid: -float(cent[pid] @ e))[:PB_TOPK]
        out[rid] = ps
    return out


def scoped_preds(pats, rids, recs_comm):
    """{rid: sorted predicates} of the record's scoped patterns (see scoped_patterns)."""
    sp = scoped_patterns(pats, rids, recs_comm)
    pp = {pid: {p for r in x["clauses"] for p, _, _ in r} for pid, x in pats.items()}
    return {rid: sorted(set().union(*[pp[pid] for pid in ps])) for rid, ps in sp.items()}
