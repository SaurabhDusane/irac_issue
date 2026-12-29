"""Would plain yes/no conditions match more IRACs than predicates with arguments?

Our rules are Horn clauses over typed predicates, e.g. weapon_type(Case, IRAC, Weapon), and a rule
only fires when the arguments of its literals join. The team's Boolean fact patterns instead treat
every condition as a yes/no question per IRAC. This script re-scores a finished run both ways, on the
facts it already extracted (no LLM calls):
  args    the run as it is (reproduces the run's own reported numbers)
  yes/no  every literal and fact keeps only (Case, IRAC): a condition holds for an IRAC if the
          IRAC has any TRUE fact for it (its negation: any FALSE fact), whatever the arguments
Library: induced rules with near-domain negatives (compiled_induced_neg.json). Scores:
  train vs members   coverage and precision against Prompt-1 membership (as in the run's report),
                     plus precision counting only matches inside the family's own Prompt-1 chunk
  train / val vs judge   precision and recall against the run's blind judge labels (heldout/judge)
Views: realistic (IRAC record + judgment opening) and, for val, targeted + guard (the run's best).

usage: python yesno_match.py <run_dir> [<run_dir> ...]
"""
import glob, json, os, re, sys
from collections import defaultdict

import addons as A
import chunking as CH
from val_targeted import canon_facts


def yesno_lib(lib):
    out = {}
    for pid, x in lib.items():
        cls = []
        for cl in x["clauses"]:
            lits = sorted({(p, n) for p, _, n in cl})
            cls.append([(p, [], n) for p, n in lits])
        out[pid] = dict(x, clauses=[c for i, c in enumerate(cls) if c not in cls[:i]])
    return out


def yesno_facts(fs):
    seen, out = set(), []
    for f in fs:
        k = (f["rid"], f["pred"], f["value"])
        if k not in seen:
            seen.add(k); out.append(dict(f, args=[]))
    both = {(r, p) for r, p, v in seen if v == "TRUE"} & {(r, p) for r, p, v in seen if v == "FALSE"}
    return out, len(both)


def prf(got, lab):
    tp = len(got & lab)
    return dict(matches=len(got), precision=round(tp / max(1, len(got)), 3), recall=round(tp / max(1, len(lab)), 3),
                f1=round(2 * tp / max(1, len(got) + len(lab)), 3), covered=len({r for _, r in got}))


def context(d):
    """Everything needed to score a finished run: records, library, judge labels, val records, chunks."""
    name = os.path.basename(d.rstrip("/"))
    recs = json.load(open(os.path.join(d, "records.json")))
    lib = json.load(open(os.path.join(d, "compiled_induced_neg.json")))
    syn = json.load(open(os.path.join(d, "synonyms.json")))
    hd = os.path.join(d, "heldout")
    J = {}
    for p in glob.glob(os.path.join(hd, "judge", "*.json")):
        rid = os.path.basename(p)[:-5].replace("__", "::")
        J[rid] = set(json.load(open(p)).get("follows", []) or [])
    route = json.load(open(os.path.join(hd, "val_routing.json")))
    V = {r: dict(case=f"c{r.split('::')[0]}", irac=f"i{r.split('_')[-1]}", community=v["community"], doc=r.split("::")[0])
         for r, v in route.items()}
    mem = {(pid, r) for pid, x in lib.items() for r in x["members"]}
    chunk_of = {}                          # Prompt-1 chunk of every record (re-derived, checked against the run)
    for c in sorted({v["community"] for v in recs.values()}, key=int):
        res = json.load(open(os.path.join(d, f"p1_{c}.json")))
        if "chunks" not in res:
            continue
        rs = [r for r, v in recs.items() if v["community"] == c]
        chs = CH.make_chunks(rs, res.get("chunk_method", "embed"))
        assert [len(x) for x in chs] == res["chunks"], f"community {c}: chunks do not match the run"
        for k, ch in enumerate(chs):
            for r in ch:
                chunk_of[r] = k
    return dict(d=d, name=name, recs=recs, lib=lib, syn=syn, hd=hd, J=J, V=V, mem=mem, chunk_of=chunk_of,
                lab_tr={(p, r) for r in recs for p in J.get(r, ())}, lab_v={(p, r) for r in V for p in J.get(r, ())})


def evaluate(ctx, L, facts, split, tag):
    """Match library L on facts for the train records or the routed val records and score them."""
    tmp = "/tmp/claude-yesno"; os.makedirs(tmp, exist_ok=True)
    R = ctx["recs"] if split == "train" else ctx["V"]
    lib = ctx["lib"]
    progs = {pid: A.flat_program(pid, x["clauses"]) for pid, x in L.items()}
    got, _ = A.prolog_match(progs, facts, R, tmp, f"{ctx['name']}_{tag}")
    got = {(p, r) for p, r in got if R[r]["community"] == lib[p]["community"]}
    row = dict(coverage=round(len({r for _, r in got}) / len(R), 3))
    if split == "train":
        mem = ctx["mem"]
        fam_chunk = lambda pid: int(m.group(1)) if (m := re.search(r"_k(\d+)_", pid)) else None
        inchunk = {(p, r) for p, r in got if (p, r) in mem or fam_chunk(p) is None or ctx["chunk_of"].get(r) == fam_chunk(p)}
        row.update(precision_vs_members=round(len(got & mem) / max(1, len(got)), 3),
                   same_chunk_precision=round(len(inchunk & mem) / max(1, len(inchunk)), 3))
    row["vs_judge"] = prf(got, ctx["lab_tr"] if split == "train" else ctx["lab_v"])
    return row


def run(d):
    ctx = context(d)
    hd = ctx["hd"]
    train_views = {"realistic": json.load(open(os.path.join(d, "facts_induced_realistic_neg.json"))),
                   "full_record": json.load(open(os.path.join(d, "facts_induced_full_record_neg.json")))}
    val_views = {"realistic": canon_facts(json.load(open(os.path.join(hd, "val_facts.json"))), ctx["syn"]),
                 "targeted+guard": canon_facts(json.load(open(os.path.join(hd, "val_facts_full_record_strict.json"))), ctx["syn"])}
    rows = []
    for mode in ("args", "yes/no"):
        L = ctx["lib"] if mode == "args" else yesno_lib(ctx["lib"])
        for split, views in (("train", train_views), ("val", val_views)):
            for view, fs in views.items():
                fs2, both = (fs, 0) if mode == "args" else yesno_facts(fs)
                r = evaluate(ctx, L, fs2, split, f"{split}_{view[:4]}_{mode[:3]}")
                rows.append(dict(run=ctx["name"], mode=mode, split=split, view=view, conflicting_yes_no=both, **r))
    return rows


if __name__ == "__main__":
    allrows = []
    for d in sys.argv[1:]:
        for r in run(d):
            allrows.append(r)
            j = r["vs_judge"]
            extra = (f" vs members {r['precision_vs_members']:.0%} (same chunk {r['same_chunk_precision']:.0%})"
                     if r["split"] == "train" else "")
            print(f"{r['run']:10s} {r['mode']:6s} {r['split']:5s} {r['view']:14s} coverage {r['coverage']:.1%}{extra} | "
                  f"judge P {j['precision']:.0%} R {j['recall']:.0%} F1 {j['f1']:.2f} ({j['matches']} matches) | "
                  f"conflicting facts {r['conflicting_yes_no']}", flush=True)
    out = os.environ.get("YESNO_OUT")
    if out:
        json.dump(allrows, open(out, "w"), indent=1)
