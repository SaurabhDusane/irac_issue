"""Does diffusion on the issue graph split big communities better than the current embedding split?

Prompt 1 sees at most CHUNK_MAX (40) records, so communities above that are split into chunks
(chunking.py: recursive 2-means on the issue embeddings). A good split keeps issues about the same
legal point in the same chunk: Prompt 1 only keeps a family supported by >= 2 independent cases
in one chunk. This script compares ways of making that split. No LLM calls.

Methods. All except Louvain use the same recursive bisection, size limit and lopsided-split rule
as chunking.split; only the geometry used for each 2-way split changes:
  embed      current method: issue embeddings (gemini-embedding-001)
  heat_t     heat diffusion on the similarity graph for time t ("imaginary-time Schroedinger"):
             diffusion-map coordinates e^{-t mu_k} phi_k of the random-walk Laplacian; Euclidean
             distance between them is the diffusion distance at time t
  quantum_T  continuous-time quantum walk, i dpsi/dt = H psi with H = normalised Laplacian (the
             Schroedinger equation on the graph): a node's features are where its walker is found,
             averaged over t in [0, T] (T = inf: the long-time limit)
  louvain    recursive Louvain subcommunities on the same graph (the team's subcommunity step),
             small leftovers merged into their best-connected neighbour
  random     random bisection (lower bound)
The graph inside a community is the team graph's rule (edge if cosine >= 0.90), plus the single
strongest edge needed to attach each disconnected piece, so diffusion is defined everywhere.

Scores. Nothing below is computed from the embeddings:
  dev  (mid-size communities 31-47, used only to pick t and T): Prompt-1 families already found by
       the LLM (Sonnet pilot + gpt-oss scale run). Split each community in two; score = share of
       same-family cross-case pairs kept in one chunk.
  test (the 31 big communities, 4,036 issues, the real use): weak labels from weak_labels.py.
       For each label type, an issue is "supported" if another case in its chunk shares a label;
       retention = supported after the split / supported in the whole community.
  Every score is also given relative to random chunks of exactly the same sizes:
       normalised = (score - random) / (1 - random): 0 = no better than random, 1 = as if unsplit.

usage: python diffusion_split.py [out_dir]       (default results_diffusion)
env:   STATUTE_MAP=<statute_mapping_clean/irac_provisions.csv> adds the team's statute mapping as a
       fourth label "statute_map" (section level: a sub-section counts as its section; whole-Act
       citations left out)
"""
import json, math, os, random, sys, time
from collections import defaultdict

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "embedding_comparison"))
import chunking as CH                    # noqa: E402
import weak_labels as WL                 # noqa: E402
from load_data import load_train         # noqa: E402

TH = 0.90                 # the team graph's edge threshold
MAX = CH.CHUNK_MAX        # 40
MIN_PART = MAX // 3       # chunking.split's lopsided rule
HEAT_T = [0.5, 2, 8, 32, 128]
QUANT_T = [1, 4, 16, 64, math.inf]
N_RAND = 50
SEED = 0


# --------------------------------------------------------------------------- graph + features
def graph(X):
    """Weighted adjacency inside one set of issues: cosine >= TH, then attach every other connected
    piece to the rest by its single strongest edge (so the graph is connected)."""
    S = X @ X.T
    np.fill_diagonal(S, 0)
    W = np.where(S >= TH, S, 0.0)
    n = len(W)
    while True:
        lab = _components(W)
        k = lab.max() + 1
        if k == 1:
            return W
        small = np.argmin(np.bincount(lab))
        inside, outside = np.where(lab == small)[0], np.where(lab != small)[0]
        sub = S[np.ix_(inside, outside)]
        i, j = np.unravel_index(np.argmax(sub), sub.shape)
        a, b = inside[i], outside[j]
        W[a, b] = W[b, a] = max(S[a, b], 1e-3)


def _components(W):
    from scipy.sparse.csgraph import connected_components
    return connected_components(W > 0, directed=False)[1]


def _spectrum(W):
    d = W.sum(1)
    Dm = 1 / np.sqrt(d)
    Ls = np.eye(len(W)) - Dm[:, None] * W * Dm[None, :]
    mu, U = np.linalg.eigh((Ls + Ls.T) / 2)
    return np.clip(mu, 0, 2), U, Dm


def heat_features(X, t):
    mu, U, Dm = _spectrum(graph(X))
    phi = Dm[:, None] * U                      # right eigenvectors of the random-walk matrix
    return (phi * np.exp(-t * mu))[:, 1:]       # drop the constant mode


def quantum_features(X, T):
    """Rows of the time-averaged transition probabilities |<i|exp(-iHt)|j>|^2, t uniform in [0, T]."""
    lam, U, _ = _spectrum(graph(X))
    n = len(lam)
    if math.isinf(T):                         # long-time limit: sum over eigenspaces of (P_g o P_g)
        P, k = np.zeros((n, n)), 0
        while k < n:
            g = k
            while g + 1 < n and lam[g + 1] - lam[k] < 1e-8:
                g += 1
            Pg = U[:, k:g + 1] @ U[:, k:g + 1].T
            P += Pg * Pg
            k = g + 1
        return P
    x = (lam[:, None] - lam[None, :]) * T
    S = np.sinc(x / np.pi)                    # average of cos((l_a - l_b) t) over [0, T]
    P = np.zeros((n, n))
    for a0 in range(0, n, 32):                # P = sum_ab S_ab (u_a o u_b)(u_a o u_b)^T, blocked
        a = slice(a0, min(n, a0 + 32))
        K = (U[:, a, None] * U[:, None, :]).reshape(n, -1)
        P += (K * S[a, :].reshape(1, -1)) @ K.T
    return P


# --------------------------------------------------------------------------- splitting
def bisect(F, seed=None, min_part=MIN_PART):
    """chunking.split's rule: 2-means; if one side is too small, cut at the median instead."""
    seed = SEED if seed is None else seed
    from sklearn.cluster import KMeans
    lab = KMeans(2, n_init=4, random_state=seed).fit_predict(F)
    if min(lab.sum(), len(lab) - lab.sum()) < min_part:
        d = F @ (F[lab == 1].mean(0) - F[lab == 0].mean(0)) if 0 < lab.sum() < len(lab) else F[:, 0]
        lab = (d > np.median(d)).astype(int)
        if lab.sum() in (0, len(lab)):        # ties: split by order
            lab = (np.arange(len(lab)) >= len(lab) // 2).astype(int)
    return lab


def recursive(rids, feat, max_size=MAX, min_part=MIN_PART):
    rids = sorted(rids)
    if len(rids) <= max_size:
        return [rids]
    lab = bisect(feat(rids), min_part=min_part)
    a = [r for r, l in zip(rids, lab) if l == 0]
    b = [r for r, l in zip(rids, lab) if l == 1]
    return recursive(a, feat, max_size, min_part) + recursive(b, feat, max_size, min_part)


def louvain(rids, emb, max_size=MAX, min_size=MIN_PART, seed=None):
    seed = SEED if seed is None else seed
    import networkx as nx
    from networkx.algorithms.community import louvain_communities
    def rec(rs):
        rs = sorted(rs)
        if len(rs) <= max_size:
            return [rs]
        W = graph(emb(rs))
        G = nx.from_numpy_array(W)
        parts = [sorted(rs[i] for i in c) for c in louvain_communities(G, weight="weight", seed=seed)]
        if len(parts) < 2:                    # Louvain will not split: fall back to the embedding split
            lab = bisect(emb(rs))
            parts = [[r for r, l in zip(rs, lab) if l == k] for k in (0, 1)]
        return [c for p in parts for c in rec(p)]
    chunks = rec(rids)
    # merge chunks below min_size into the chunk they are most connected to (if it stays <= max_size)
    X = {r: v for r, v in zip(sorted(rids), emb(sorted(rids)))}
    while True:
        chunks.sort(key=len)
        small = [c for c in chunks if len(c) < min_size]
        merged = False
        for c in small:
            best, bw = None, -1
            for o in chunks:
                if o is c or len(o) + len(c) > max_size:
                    continue
                w = float(np.mean(np.array([X[r] for r in c]) @ np.array([X[r] for r in o]).T >= TH)) + \
                    1e-3 * float(np.mean(np.array([X[r] for r in c]) @ np.array([X[r] for r in o]).T))
                if w > bw:
                    best, bw = o, w
            if best is not None:
                chunks.remove(c); chunks.remove(best); chunks.append(sorted(c + best)); merged = True
                break
        if not merged:
            return chunks


def random_split(rids, max_size=MAX, seed=None):
    rng = random.Random(SEED if seed is None else seed)
    def rec(rs):
        if len(rs) <= max_size:
            return [sorted(rs)]
        rs = list(rs); rng.shuffle(rs)
        return rec(rs[: len(rs) // 2]) + rec(rs[len(rs) // 2:])
    return rec(sorted(rids))


# --------------------------------------------------------------------------- scoring
def same_size_random(chunks, rng):
    rs = [r for c in chunks for r in c]
    rng.shuffle(rs)
    out, k = [], 0
    for c in chunks:
        out.append(rs[k:k + len(c)]); k += len(c)
    return out


def label_support(chunks, labels, doc):
    """Issues sharing >= 1 label with an issue of another case in the same chunk."""
    sup = 0
    for c in chunks:
        cases = defaultdict(set)
        for r in c:
            for l in labels[r]:
                cases[l].add(doc[r])
        sup += sum(any(len(cases[l] - {doc[r]}) > 0 for l in labels[r]) for r in c)
    return sup


def pair_kept(chunks, pairs):
    where = {r: i for i, c in enumerate(chunks) for r in c}
    return sum(where[a] == where[b] for a, b in pairs)


def score(chunks, full, fn, rng):
    """(raw retention, random-with-same-sizes retention, normalised) for one community."""
    den = fn([full])
    if den == 0:
        return None
    raw = fn(chunks) / den
    rnd = float(np.mean([fn(same_size_random(chunks, rng)) for _ in range(N_RAND)])) / den
    return raw, rnd, (raw - rnd) / (1 - rnd) if rnd < 1 else 0.0


def boot_ci(x, n=10000, seed=0):
    x = np.asarray(x, float)
    rng = np.random.default_rng(seed)
    m = rng.choice(x, (n, len(x))).mean(1)
    return float(x.mean()), float(np.quantile(m, .025)), float(np.quantile(m, .975))


# --------------------------------------------------------------------------- data
def load():
    df = load_train()
    a = pd.read_csv(os.path.join(HERE, "..", "embedding_comparison", "out", "graph_gemini-001_0.9_fit",
                                 "assignments.csv"), dtype=str)
    a = a[(a.split == "fit") & (a.community != "-1")].set_index("node_id")
    df = df[df.node_id.isin(a.index)].copy()
    df["community"] = a.loc[df.node_id, "community"].values
    df["rid"] = [f"{d}::issue_{int(k) - 1}" for d, k in zip(df.doc_id, df.issue_no)]
    labels = {
        "provision": dict(zip(df.rid, df.legal_principle.map(WL.provisions))),
        "precedent": dict(zip(df.rid, df.legal_principle.map(WL.precedents))),
        "gold_predicate": dict(zip(df.rid, df.predicates.map(WL.gold_predicates))),
    }
    if os.environ.get("STATUTE_MAP"):      # the team's statute mapping (irac_provisions.csv), section level
        m = pd.read_csv(os.environ["STATUTE_MAP"], dtype=str)
        m = m[m.kind != "whole Act"]
        sec = defaultdict(set)
        for nid, act, prov, par in zip(m.irac_id, m.act_id, m.provision, m.parent.fillna("")):
            sec[nid].add(f"{act}|{par or prov}")
        labels["statute_map"] = {r: sec.get(n, set()) for r, n in zip(df.rid, df.node_id)}
    comms = {c: sorted(g.rid) for c, g in df.groupby("community")}
    doc = dict(zip(df.rid, df.doc_id))
    return comms, labels, doc


def llm_family_pairs(comms, doc):
    """Cross-case pairs of records that an LLM put in the same Prompt-1 family (dev signal)."""
    pairs = defaultdict(set)
    comm_of = {r: c for c, rs in comms.items() for r in rs}
    def add(c, mem):
        mem = sorted({m for m in mem if comm_of.get(m) == c})
        for i in range(len(mem)):
            for j in range(i + 1, len(mem)):
                if doc[mem[i]] != doc[mem[j]]:
                    pairs[c].add((mem[i], mem[j]))
    pil = os.path.join(HERE, "results_pilot")
    for fn in sorted(os.listdir(pil)):
        if fn.startswith(("p1_", "r1_p1_")) and fn.endswith(".json"):
            c = fn.split("_")[-1].removesuffix(".json")
            for f in json.load(open(os.path.join(pil, fn))).get("families", []) or []:
                add(c, f.get("member_record_ids", []) or [])
    for fn in ["compiled.json", "compiled_iter2.json"]:
        for x in json.load(open(os.path.join(HERE, "results_scale_oss", fn))).values():
            add(x["community"], x.get("members", []))
    return pairs


# --------------------------------------------------------------------------- main
def main(out):
    os.makedirs(out, exist_ok=True)
    t0 = time.time()
    comms, labels, doc = load()
    E, idx = CH._emb_index()
    emb = lambda rs: E[[idx[r] for r in rs]]
    feats = {"embed": emb}
    for t in HEAT_T:
        feats[f"heat_t{t:g}"] = lambda q, t=t: heat_features(emb(q), t)
    for T in QUANT_T:
        feats[f"quantum_T{T:g}"] = lambda q, T=T: quantum_features(emb(q), T)
    methods = {k: (lambda rs, f=f: recursive(rs, f)) for k, f in feats.items()}
    methods["louvain"] = lambda rs: louvain(rs, emb)
    methods["random"] = lambda rs: random_split(rs)

    def split_once(name, rs):
        """Dev: exactly one 2-way split (Louvain: its own partition, capped at half the community)."""
        n = len(rs)
        if name == "louvain":
            return louvain(rs, emb, math.ceil(n / 2) + 1, n // 4)
        if name == "random":
            r = list(rs); random.Random(SEED).shuffle(r)
            return [sorted(r[: n // 2]), sorted(r[n // 2:])]
        lab = bisect(feats[name](rs), min_part=n // 4)
        return [[r for r, l in zip(rs, lab) if l == k] for k in (0, 1)]

    # ---- dev: one forced split of each mid-size community, scored on LLM families
    fam = llm_family_pairs(comms, doc)
    dev_comms = sorted([c for c in fam if 15 <= len(comms[c]) <= 40 and fam[c]], key=int)
    print(f"dev: {len(dev_comms)} communities, {sum(len(fam[c]) for c in dev_comms)} LLM family pairs", flush=True)
    dev = defaultdict(dict)
    for name in methods:
        rng = random.Random(SEED)
        for c in dev_comms:
            rs = comms[c]
            ch = split_once(name, rs)
            s = score(ch, rs, lambda chs: pair_kept(chs, fam[c]), rng)
            dev[name][c] = dict(raw=s[0], rand=s[1], norm=s[2], chunks=[len(x) for x in ch], pairs=len(fam[c]))
    dev_tab = []
    for name in methods:
        v = dev[name]
        kept = sum(x["raw"] * x["pairs"] for x in v.values()) / sum(x["pairs"] for x in v.values())
        m, lo, hi = boot_ci([x["norm"] for x in v.values()])
        dev_tab.append(dict(method=name, pairs_kept=kept, norm=m, norm_lo=lo, norm_hi=hi))
        print(f"  dev {name:14s} family pairs kept {kept:.1%}  normalised {m:+.2f} [{lo:+.2f}, {hi:+.2f}]", flush=True)
    best_heat = max((r for r in dev_tab if r["method"].startswith("heat")), key=lambda r: r["norm"])["method"]
    best_q = max((r for r in dev_tab if r["method"].startswith("quantum")), key=lambda r: r["norm"])["method"]
    print(f"dev picks: {best_heat}, {best_q}", flush=True)

    # ---- test: the real chunking of the big communities, scored on weak labels
    big = sorted([c for c, rs in comms.items() if len(rs) > MAX], key=int)
    print(f"test: {len(big)} big communities, {sum(len(comms[c]) for c in big)} issues", flush=True)
    test, chunks_of, secs = defaultdict(lambda: defaultdict(dict)), defaultdict(dict), {}
    for name, f in methods.items():
        t1 = time.time()
        for c in big:
            chunks_of[name][c] = f(comms[c])
        secs[name] = time.time() - t1
        for lab, L in labels.items():
            rng = random.Random(SEED)
            for c in big:
                s = score(chunks_of[name][c], comms[c], lambda chs: label_support(chs, L, doc), rng)
                if s:
                    test[name][lab][c] = dict(raw=s[0], rand=s[1], norm=s[2])
        sizes = [len(x) for c in big for x in chunks_of[name][c]]
        print(f"  test {name:14s} {len(sizes)} chunks (sizes {min(sizes)}-{max(sizes)}, median {int(np.median(sizes))}) "
              + "  ".join(f"{lab} {np.mean([x['norm'] for x in test[name][lab].values()]):+.2f}" for lab in labels)
              + f"  [{secs[name]:.0f}s]", flush=True)

    from scipy.stats import wilcoxon
    rows = []
    for name in methods:
        sizes = [len(x) for c in big for x in chunks_of[name][c]]
        row = dict(method=name, chunks=len(sizes), size_min=min(sizes), size_median=float(np.median(sizes)),
                   size_max=max(sizes), seconds=round(secs[name], 1))
        for lab in labels:
            v = test[name][lab]; base = test["embed"][lab]
            cs = sorted(set(v) & set(base), key=int)
            sup_raw = np.mean([v[c]["raw"] for c in cs])
            m = float(np.mean([v[c]["norm"] for c in cs]))
            diff = [v[c]["norm"] - base[c]["norm"] for c in cs]
            d, lo, hi = boot_ci(diff)
            p = float(wilcoxon(diff).pvalue) if name != "embed" and any(diff) else None
            wins = sum(x > 0 for x in diff)
            row.update({f"{lab}_retained": float(sup_raw), f"{lab}_norm": m, f"{lab}_vs_embed": d,
                        f"{lab}_vs_embed_ci": [lo, hi], f"{lab}_p": p, f"{lab}_wins": f"{wins}/{len(cs)}"})
        rows.append(row)
    json.dump(dict(dev=dev_tab, dev_detail=dev, dev_picks=[best_heat, best_q], test=rows,
                   test_detail={k: {l: dict(v2) for l, v2 in v.items()} for k, v in test.items()},
                   chunks={k: dict(v) for k, v in chunks_of.items()},
                   settings=dict(threshold=TH, max=MAX, min_part=MIN_PART, heat_t=HEAT_T, quantum_T=[str(x) for x in QUANT_T],
                                 n_random=N_RAND, seed=SEED)),
              open(os.path.join(out, "diffusion_split.json"), "w"), indent=1)
    report(out, dev_tab, rows, best_heat, best_q, len(dev_comms), sum(len(fam[c]) for c in dev_comms),
           len(big), sum(len(comms[c]) for c in big), labels, big, comms, doc)
    print(f"done in {time.time() - t0:.0f}s -> {out}", flush=True)


def report(out, dev_tab, rows, best_heat, best_q, n_dev, n_pairs, n_big, n_issues, labels, big, comms, doc):
    L = ["# Splitting big communities: embeddings vs diffusion vs quantum walk", "",
         "Generated by `diffusion_split.py` (no LLM calls). See its docstring for the methods.", "",
         f"## Dev: one forced split of {n_dev} mid-size communities, scored on {n_pairs} LLM family pairs", "",
         "Share of cross-case pairs that Prompt 1 put in one family and the split keeps in one chunk. "
         "Normalised: 0 = random split of the same sizes, 1 = no pair lost. Used only to pick t and T.", "",
         "| method | pairs kept | normalised [95% CI] |", "|---|---|---|"]
    for r in dev_tab:
        L.append(f"| {r['method']} | {r['pairs_kept']:.1%} | {r['norm']:+.2f} [{r['norm_lo']:+.2f}, {r['norm_hi']:+.2f}] |")
    L += ["", f"Dev picks **{best_heat}** and **{best_q}**.", "",
          f"## Test: chunking the {n_big} big communities ({n_issues} issues), scored on weak labels", "",
          "Retained = share of issues whose provision / precedent / gold predicate is shared by another case in the "
          "whole community that still find one in their chunk (mean over communities). Normalised as above. "
          "'vs embed' = mean per-community difference in normalised retention against the current method, "
          "95% bootstrap CI over communities, Wilcoxon p, and communities where the method is better.", ""]
    for lab in labels:
        L += [f"### {lab}", "", "| method | chunks | retained | normalised | vs embed [95% CI] | p | better in |",
              "|---|---|---|---|---|---|---|"]
        for r in rows:
            lo, hi = r[f"{lab}_vs_embed_ci"]
            p = f"{r[f'{lab}_p']:.3f}" if r[f"{lab}_p"] is not None else "-"
            mark = " **(dev pick)**" if r["method"] in (best_heat, best_q) else ""
            L.append(f"| {r['method']}{mark} | {r['chunks']} | {r[f'{lab}_retained']:.1%} | {r[f'{lab}_norm']:+.2f} | "
                     f"{r[f'{lab}_vs_embed']:+.3f} [{lo:+.3f}, {hi:+.3f}] | {p} | {r[f'{lab}_wins']} |")
        L.append("")
    L += ["### Chunk sizes and run time", "", "| method | chunks | min | median | max | seconds |", "|---|---|---|---|---|---|"]
    for r in rows:
        L.append(f"| {r['method']} | {r['chunks']} | {r['size_min']} | {r['size_median']:.0f} | {r['size_max']} | {r['seconds']} |")
    open(os.path.join(out, "REPORT.md"), "w").write("\n".join(L) + "\n")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "results_diffusion"))
