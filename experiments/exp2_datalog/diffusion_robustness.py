"""Robustness of diffusion_split.py's test result: is any gap bigger than run-to-run noise?

1. Seeds: k-means / Louvain / random seeds 0-4 for the main methods.
2. Weighting: pooled ("weighted") normalised retention, so communities with only a few labelled
   issues count less: (sum supported - sum random) / (sum whole-community - sum random).
3. Graph threshold: heat diffusion and Louvain on graphs at cosine 0.85 / 0.88 / 0.90 / 0.92.
usage: python diffusion_robustness.py [out_dir]
"""
import json, os, random, sys
from collections import defaultdict

import numpy as np

import diffusion_split as D

METHODS = ["embed", "heat_t32", "heat_t128", "quantum_T16", "quantum_Tinf", "louvain", "random"]
SEEDS = [0, 1, 2, 3, 4]
THS = [0.85, 0.88, 0.90, 0.92]


def run(out):
    comms, labels, doc = D.load()
    E, idx = D.CH._emb_index()
    emb = lambda rs: E[[idx[r] for r in rs]]
    feats = {"embed": emb, "heat_t32": lambda q: D.heat_features(emb(q), 32), "heat_t128": lambda q: D.heat_features(emb(q), 128),
             "quantum_T16": lambda q: D.quantum_features(emb(q), 16), "quantum_Tinf": lambda q: D.quantum_features(emb(q), float("inf"))}
    def chunk(name, rs):
        if name == "louvain":
            return D.louvain(rs, emb)
        if name == "random":
            return D.random_split(rs)
        return D.recursive(rs, feats[name])
    big = sorted([c for c, rs in comms.items() if len(rs) > D.MAX], key=int)
    fns = {lab: (lambda chs, L=L: D.label_support(chs, L, doc)) for lab, L in labels.items()}
    full = {lab: {c: fns[lab]([comms[c]]) for c in big} for lab in labels}

    def evaluate(chunks, seed):
        """Per label: weighted normalised retention and per-community (sup, rand, full)."""
        res = {}
        for lab, fn in fns.items():
            rng = random.Random(seed)
            per = {}
            for c in big:
                if full[lab][c] == 0:
                    continue
                sup = fn(chunks[c])
                rnd = float(np.mean([fn(D.same_size_random(chunks[c], rng)) for _ in range(D.N_RAND)]))
                per[c] = (sup, rnd, full[lab][c])
            S, R, F = (sum(v[i] for v in per.values()) for i in range(3))
            res[lab] = dict(weighted=(S - R) / (F - R), retained=S / F, per=per)
        return res

    out_seeds = defaultdict(dict)
    for seed in SEEDS:
        D.SEED = seed
        for name in METHODS:
            ch = {c: chunk(name, comms[c]) for c in big}
            r = evaluate(ch, seed)
            out_seeds[name][seed] = {lab: dict(weighted=v["weighted"], retained=v["retained"], chunks=sum(len(x) for x in ch.values()),
                                               per={c: list(p) for c, p in v["per"].items()}) for lab, v in r.items()}
            print(f"seed {seed} {name:13s} " + "  ".join(f"{lab} {v['weighted']:+.3f} ({v['retained']:.1%})" for lab, v in r.items()), flush=True)
    D.SEED = 0
    out_th = defaultdict(dict)
    for th in THS:
        D.TH = th
        for name in ["heat_t32", "louvain"]:
            ch = {c: chunk(name, comms[c]) for c in big}
            r = evaluate(ch, 0)
            out_th[name][th] = {lab: v["weighted"] for lab, v in r.items()}
            print(f"threshold {th} {name:9s} " + "  ".join(f"{lab} {v['weighted']:+.3f}" for lab, v in r.items()), flush=True)
    D.TH = 0.90

    # paired bootstrap over communities of the weighted gap vs embed, pooling the 5 seeds
    rng = np.random.default_rng(0)
    gaps = {}
    for name in METHODS:
        if name == "embed":
            continue
        gaps[name] = {}
        for lab in labels:
            cs = sorted(out_seeds["embed"][0][lab]["per"], key=int)
            def wn(name_, seed, sel):
                P = out_seeds[name_][seed][lab]["per"]
                S = sum(P[c][0] for c in sel); R = sum(P[c][1] for c in sel); F = sum(P[c][2] for c in sel)
                return (S - R) / (F - R)
            point = np.mean([wn(name, s, cs) - wn("embed", s, cs) for s in SEEDS])
            seed_range = [min(wn(name, s, cs) - wn("embed", s, cs) for s in SEEDS), max(wn(name, s, cs) - wn("embed", s, cs) for s in SEEDS)]
            bs = []
            for _ in range(2000):
                sel = list(rng.choice(cs, len(cs)))
                bs.append(np.mean([wn(name, s, sel) - wn("embed", s, sel) for s in SEEDS]))
            gaps[name][lab] = dict(gap=float(point), ci=[float(np.quantile(bs, .025)), float(np.quantile(bs, .975))],
                                   seed_range=[float(x) for x in seed_range])
            print(f"gap {name:13s} {lab:15s} {point:+.3f} CI [{gaps[name][lab]['ci'][0]:+.3f}, {gaps[name][lab]['ci'][1]:+.3f}] "
                  f"seed range [{seed_range[0]:+.3f}, {seed_range[1]:+.3f}]", flush=True)
    # seed-to-seed spread of the current method itself
    spread = {lab: [out_seeds["embed"][s][lab]["weighted"] for s in SEEDS] for lab in labels}
    json.dump(dict(seeds={k: {str(s): {l: {kk: vv for kk, vv in x.items() if kk != "per"} for l, x in v2.items()} for s, v2 in v.items()} for k, v in out_seeds.items()},
                   thresholds={k: {str(t): v2 for t, v2 in v.items()} for k, v in out_th.items()}, gaps=gaps, embed_seed_spread=spread),
              open(os.path.join(out, "robustness.json"), "w"), indent=1)

    L = ["# Robustness checks", "", "Generated by `diffusion_robustness.py`. Weighted normalised retention: "
         "(sum supported - sum random) / (sum whole-community - sum random) over the 31 big communities; "
         "0 = random chunks of the same sizes, 1 = nothing lost.", "",
         "## Gap to the current method (embed), averaged over k-means/Louvain seeds 0-4", "",
         "95% CI: paired bootstrap over communities. Seed range: smallest and largest single-seed gap.", "",
         "| method | " + " | ".join(labels) + " |", "|---|" + "---|" * len(labels)]
    for name, g in gaps.items():
        L.append(f"| {name} | " + " | ".join(f"{g[l]['gap']:+.3f} [{g[l]['ci'][0]:+.3f}, {g[l]['ci'][1]:+.3f}], seeds {g[l]['seed_range'][0]:+.3f}..{g[l]['seed_range'][1]:+.3f}" for l in labels) + " |")
    L += ["", "## The current method across seeds (weighted normalised retention)", "", "| label | seeds 0-4 |", "|---|---|"]
    for lab, v in spread.items():
        L.append(f"| {lab} | " + ", ".join(f"{x:+.3f}" for x in v) + " |")
    L += ["", "## Graph threshold (seed 0, weighted normalised retention)", "", "| method | threshold | " + " | ".join(labels) + " |",
          "|---|---|" + "---|" * len(labels)]
    for name, v in out_th.items():
        for th, r in v.items():
            L.append(f"| {name} | {th} | " + " | ".join(f"{r[l]:+.3f}" for l in labels) + " |")
    open(os.path.join(out, "ROBUSTNESS.md"), "w").write("\n".join(L) + "\n")


if __name__ == "__main__":
    run(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "results_diffusion"))
