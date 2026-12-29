"""Prompt 1 on big communities: split, discover per chunk, merge duplicate families.

A community with more than CHUNK_MAX records (default 40) is too large for one Prompt-1 call
(the kit's record-level accounting breaks down past ~40 IRACs). It is split into topical chunks
of at most CHUNK_MAX records by recursive 2-means on the issue embeddings (gemini-embedding-001,
the same vectors that built the graph), Prompt 1 runs once per chunk, and families that two chunks
found independently are merged. The merged result looks like one Prompt-1 answer for the whole
community, so Prompt 2, Pass B, coverage, minimisation, residual mining and evaluation all still
run per community: a rule lifted from one chunk is tested on, and can match, every record of the
community.

Two families from different chunks are merged when their cards are lexically close (TF-IDF cosine
over label, abstract issue, governing test and slots >= MERGE_TH, default 0.22) AND their member
issues are close (cosine of the members' mean issue embedding >= MERGE_CEN, default 0.95). The
card test alone cannot tell a duplicate from the same test with the opposite outcome ("may not
reverse an acquittal" vs "reversal upheld"); the member test can. On 60 hand-labelled cross-chunk
pairs from batches A and B (gpt-oss), this rule made 18 merges, 17 correct; cards alone at the
old 0.55 made none, and at 0.22 merged 27 wrong pairs. A wrong merge only costs coverage, because
the gate, Prompt 2 and the deterministic matcher still check every member.

CHUNK_METHOD chooses the split:
  embed    (default) recursive 2-means on the embeddings, as above
  louvain  recursive Louvain subcommunities on the community's similarity graph (edge if cosine
           >= 0.90, the team graph's rule), chunks under CHUNK_MAX // 3 merged into their
           best-connected neighbour. In results_diffusion/ it kept more same-provision and
           same-precedent issues together than embed (+0.09 / +0.08 normalised retention, all 5
           seeds), for ~8% more chunks.
Louvain chunk answers are cached under names that encode the chunk's records, and a merged
community answer is reused only if it was made with the same CHUNK_METHOD.
"""
import hashlib, json, os, re
from functools import lru_cache

import numpy as np

CHUNK_MAX = int(os.environ.get("CHUNK_MAX", 40))
MERGE_TH = float(os.environ.get("MERGE_TH", 0.22))
MERGE_CEN = float(os.environ.get("MERGE_CEN", 0.95))
CHUNK_METHOD = os.environ.get("CHUNK_METHOD", "embed").strip().lower()
GRAPH_TH = 0.90           # the team graph's edge threshold
if CHUNK_METHOD not in ("embed", "louvain"):
    raise SystemExit(f"CHUNK_METHOD must be 'embed' or 'louvain', not {CHUNK_METHOD!r}")


@lru_cache(None)
def _emb_index():
    import sys
    ec = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "embedding_comparison")
    if ec not in sys.path:
        sys.path.insert(0, ec)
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


def _bisect(X, seed=0, min_part=CHUNK_MAX // 3):
    """split()'s rule as labels: 2-means; if one side is too small, cut at the median instead."""
    from sklearn.cluster import KMeans
    lab = KMeans(2, n_init=4, random_state=seed).fit_predict(X)
    if min(lab.sum(), len(lab) - lab.sum()) < min_part:
        d = X @ (X[lab == 1].mean(0) - X[lab == 0].mean(0)) if 0 < lab.sum() < len(lab) else X[:, 0]
        lab = (d > np.median(d)).astype(int)
        if lab.sum() in (0, len(lab)):        # ties: split by order
            lab = (np.arange(len(lab)) >= len(lab) // 2).astype(int)
    return lab


def _graph(X, th=GRAPH_TH):
    """Weighted adjacency inside one set of issues: cosine >= th, then attach every other connected
    piece to the rest by its single strongest edge (so the graph is connected)."""
    from scipy.sparse.csgraph import connected_components
    S = X @ X.T
    np.fill_diagonal(S, 0)
    W = np.where(S >= th, S, 0.0)
    while True:
        lab = connected_components(W > 0, directed=False)[1]
        if lab.max() == 0:
            return W
        small = np.argmin(np.bincount(lab))
        inside, outside = np.where(lab == small)[0], np.where(lab != small)[0]
        sub = S[np.ix_(inside, outside)]
        i, j = np.unravel_index(np.argmax(sub), sub.shape)
        a, b = inside[i], outside[j]
        W[a, b] = W[b, a] = max(S[a, b], 1e-3)


def split_louvain(rids, max_size=CHUNK_MAX, min_size=CHUNK_MAX // 3, seed=0):
    """Recursive Louvain subcommunities of at most max_size records; chunks below min_size are
    merged into the chunk they are most connected to while that stays <= max_size."""
    import networkx as nx
    from networkx.algorithms.community import louvain_communities
    E, idx = _emb_index()
    emb = lambda rs: E[[idx[r] for r in rs]]
    def rec(rs):
        rs = sorted(rs)
        if len(rs) <= max_size:
            return [rs]
        G = nx.from_numpy_array(_graph(emb(rs)))
        parts = [sorted(rs[i] for i in c) for c in louvain_communities(G, weight="weight", seed=seed)]
        if len(parts) < 2:                    # Louvain will not split: fall back to the embedding split
            lab = _bisect(emb(rs), seed)
            parts = [[r for r, l in zip(rs, lab) if l == k] for k in (0, 1)]
        return [c for p in parts for c in rec(p)]
    chunks = rec(rids)
    X = {r: v for r, v in zip(sorted(rids), emb(sorted(rids)))}
    while True:
        chunks.sort(key=len)
        merged = False
        for c in [c for c in chunks if len(c) < min_size]:
            best, bw = None, -1
            Xc = np.array([X[r] for r in c])
            for o in chunks:
                if o is c or len(o) + len(c) > max_size:
                    continue
                S = Xc @ np.array([X[r] for r in o]).T
                w = float(np.mean(S >= GRAPH_TH)) + 1e-3 * float(np.mean(S))
                if w > bw:
                    best, bw = o, w
            if best is not None:
                chunks.remove(c); chunks.remove(best); chunks.append(sorted(c + best)); merged = True
                break
        if not merged:
            return chunks


def make_chunks(rids, method=None):
    method = method or CHUNK_METHOD
    return split_louvain(rids) if method == "louvain" else split(rids)


def chunk_tag(c, k, ch, method=None):
    """Cache name of chunk k's Prompt-1 answer. embed keeps its original names (runs already on
    disk resume unchanged); louvain names carry a hash of the chunk's records."""
    if (method or CHUNK_METHOD) == "embed":
        return f"{c}_k{k}"
    return f"{c}_L{k}_{hashlib.md5(chr(10).join(ch).encode()).hexdigest()[:8]}"


def cached_ok(res):
    """Reuse a cached Prompt-1 answer unless it is a chunked one made with another CHUNK_METHOD."""
    return not (isinstance(res, dict) and "chunks" in res and res.get("chunk_method", "embed") != CHUNK_METHOD)


def _card_text(f):
    parts = [f.get("precise_label"), f.get("abstract_issue"), f.get("governing_rule_or_test"), f.get("legal_scope")]
    parts += [s.get("english") for s in f.get("mandatory_slots", []) or [] if isinstance(s, dict)]
    return " ".join(str(p) for p in parts if p)


def _member_centroids(fams):
    E, idx = _emb_index()
    out = []
    for f in fams:
        m = [idx[r] for r in f.get("member_record_ids", []) or [] if r in idx]
        v = E[m].mean(0) if m else np.zeros(E.shape[1])
        out.append(v / (np.linalg.norm(v) or 1))
    return np.array(out)


def merge_families(fams, th=MERGE_TH, cen=MERGE_CEN):
    """Merge families (from different chunks) whose cards say the same thing and
    whose members are about the same issue. The kept card is the one with the most members;
    members and bindings are unioned."""
    if len(fams) < 2:
        return fams, []
    from sklearn.feature_extraction.text import TfidfVectorizer
    T = TfidfVectorizer(stop_words="english", ngram_range=(1, 2), sublinear_tf=True).fit_transform(
        [_card_text(f) for f in fams])
    S = (T @ T.T).toarray()
    M = _member_centroids(fams)
    C = M @ M.T
    # complete linkage: two groups join only if EVERY pair across them passes both tests and no
    # group would hold two families from the same chunk (so merges never chain through a third card)
    ok = lambda i, j: fams[i]["_chunk"] != fams[j]["_chunk"] and S[i, j] >= th and C[i, j] >= cen
    group = {i: [i] for i in range(len(fams))}
    cands = sorted(((S[i, j], i, j) for i in range(len(fams)) for j in range(i + 1, len(fams)) if ok(i, j)), reverse=True)
    for _, i, j in cands:
        gi, gj = group[i], group[j]
        if gi is gj or not all(ok(a, b) for a in gi for b in gj):
            continue
        gi.extend(gj)
        for x in gj:
            group[x] = gi
    groups = {id(g): g for g in group.values()}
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
                            sims=[round(float(S[g[0], i]), 2) for i in g[1:]],
                            member_sims=[round(float(C[g[0], i]), 3) for i in g[1:]]))
        out.append(f)
    return out, log


def chunked_p1(c, rids, call, resolve, maxf):
    """Run Prompt 1 per chunk and merge. call(tag, chunk_rids) -> raw P1 dict (cached by the caller
    under tag); resolve(res) maps record IDs. Family IDs get a k<chunk>_ prefix so they stay unique."""
    chunks = make_chunks(rids)
    fams = []
    for k, ch in enumerate(chunks):
        res = resolve(call(chunk_tag(c, k, ch), ch)) or {}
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
            "families_before_merge": len(fams), "chunk_method": CHUNK_METHOD}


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
