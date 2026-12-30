"""Pilot bundle for one Act and one section: Delhi Rent Control Act 1958, Section 14 (GoPX guide, page 5).

Inputs: the team's statute mapping 1.1 and law text 1.1 (../data_law, made by ../law_library.py build),
the IRAC files (irac issues/train), labels_assistant.csv (outcome labels, see below), and the
gemini issue embeddings (to keep near-duplicate disputes together).

Writes bundle/ (one JSON object per line):
  authority.jsonl  act, section, version, source, clauses[{id, text}]
  cases.jsonl      case_id, family_id, irac_id, issue, rule (legal principle), application (facts), cited
  phrases.jsonl    phrase_id, irac_id, text, source_id, span, speaker, date, view: one per material fact
                   (view prediction) and one per sentence of the legal principle (view reconstruction)
  labels.jsonl     irac_id, issue_id, conclusion_id, exact_conclusion, span, label_source
  split.jsonl      family_id, split, irac_ids
  manifest.json    counts, seed, allowed outputs
Selection: every training IRAC whose statute mapping cites Section 14 of the Act or a sub-part.
Outcome labels: ground_established / ground_not_established for the IRACs whose conclusion decides
whether a ground of eviction under s.14(1) was made out (labels_assistant.csv, read from the
conclusion by the assistant; lawyer review pending). Every other s.14 IRAC is no_ground_decision:
the rules should abstain on it.
Split: by dispute (a judgment, merged with any judgment holding a near-identical issue, cosine >= 0.97),
70/20/10, stratified so the decision cases spread over train / val / test. Seed 14.
"""
import csv, gzip, io, json, os, random, re, sys, zipfile
from collections import defaultdict

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
import chunking as CH                        # noqa: E402  (embeddings)

ACT = "delhi_rent_control_act_1958"
DATA = os.path.join(HERE, "..", "..", "..", "irac issues", "train")
LAW = os.path.join(HERE, "..", "data_law")
OUT = os.path.join(HERE, "bundle")
SEED = 14
OUTPUTS = ["ground_established", "ground_not_established"]


def clauses(text):
    """Split the section into sub-sections (1)..(11) and the grounds (a)..(l) of the proviso to (1)."""
    t = re.sub(r"\s+", " ", text)
    t = t[t.index("(1) Notwithstanding"):]
    subs = list(re.finditer(r"(?:^| )\((\d{1,2})\) (?=No |For the |Where |Notwithstanding)", t))
    out = []
    for i, m in enumerate(subs):
        body = t[m.start():subs[i + 1].start() if i + 1 < len(subs) else len(t)].strip()
        n = m.group(1)
        if n != "1":
            out.append(dict(id=f"s14_{n}", text=body)); continue
        g = list(re.finditer(r" \(([a-k]|hh|1)\) (?=\[? ?that )", body))
        out.append(dict(id="s14_1", text=body[:g[0].start()].strip()))
        for j, x in enumerate(g):
            letter = "l" if x.group(1) == "1" else x.group(1)   # the copy prints clause (l) as "(1)"
            out.append(dict(id=f"s14_1_{letter}", text=body[x.start():g[j + 1].start() if j + 1 < len(g) else len(body)].strip()))
    return out


def main():
    os.makedirs(OUT, exist_ok=True)
    zm = zipfile.ZipFile(os.path.join(LAW, "statute_mapping_final_1.1.zip"))
    rows = list(csv.DictReader(io.TextIOWrapper(zm.open("statute_mapping_clean/irac_provisions.csv"), encoding="utf-8")))
    cited = defaultdict(set)
    for r in rows:
        if r["act_id"] == ACT and re.fullmatch(r"Section 14(\(.*)?", r["provision"]) and r["split"] == "train":
            cited[r["irac_id"]].add(r["provision"])
    ids = sorted(cited)
    lib = json.load(gzip.open(os.path.join(LAW, "law_library.json.gz"), "rt"))
    sec = lib["text"][f"{ACT}|Section 14"]
    authority = dict(act="The Delhi Rent Control Act, 1958", act_id=ACT, section="Section 14",
                     title="Protection of tenant against eviction",
                     version="current text on Indian Kanoon, with the 1988 amendments; clause (e) as read down by the "
                             "Supreme Court in Satyawati Sharma v. Union of India (2008), noted in the copy",
                     source="team law text 1.1 (Indian Kanoon)", clauses=clauses(sec["text"]))
    # cases, phrases
    cases, phrases, issue_of = [], [], {}
    for nid in ids:
        doc, k = nid.rsplit("_", 1)
        iss = json.load(open(os.path.join(DATA, f"{doc}.json")))["issues"][int(k) - 1]
        facts = iss.get("material_facts") or []
        cases.append(dict(case_id=doc, irac_id=nid, issue=iss["legal_issue"], rule=iss.get("legal_principle", ""),
                          application=facts, conclusion=iss.get("conclusion", ""), cited=sorted(cited[nid])))
        issue_of[nid] = iss["legal_issue"]
        for j, f in enumerate(facts, 1):
            phrases.append(dict(phrase_id=f"{nid}:F{j}", irac_id=nid, text=f, source_id=nid, span=f"F{j}",
                                speaker="record (IRAC summary of the judgment)", date=None, view="prediction"))
        # the court's statement of law and findings: used only in the reconstruction view
        sents = [x.strip() for x in re.split(r"(?<=[.;])\s+(?=[A-Z])", iss.get("legal_principle", "")) if x.strip()]
        for j, t in enumerate(sents, 1):
            phrases.append(dict(phrase_id=f"{nid}:P{j}", irac_id=nid, text=t, source_id=nid, span=f"P{j}",
                                speaker="court (legal principle)", date=None, view="reconstruction"))
    # labels
    lab = {r["irac_id"]: r for r in csv.DictReader(open(os.path.join(HERE, "labels_assistant.csv")))}
    missing = set(lab) - set(ids)
    assert not missing, f"labelled IRACs not in the s.14 selection: {missing}"
    labels = []
    for c in cases:
        r = lab.get(c["irac_id"])
        labels.append(dict(irac_id=c["irac_id"], issue_id=r["issue_id"] if r else "other",
                           conclusion_id=r["conclusion_id"] if r else "no_ground_decision",
                           exact_conclusion=c["conclusion"], span="CONCLUSION",
                           label_source="assistant reading of the conclusion; lawyer review pending", note=r["note"] if r else ""))
    # families: a judgment, merged with judgments that hold a near-identical issue
    E, idx = CH._emb_index()
    rid = {n: f"{n.rsplit('_', 1)[0]}::issue_{int(n.rsplit('_', 1)[1]) - 1}" for n in ids}
    parent = {c["case_id"]: c["case_id"] for c in cases}
    def find(x):
        while parent[x] != x:
            x = parent[x]
        return x
    X = np.array([E[idx[rid[n]]] for n in ids]); S = X @ X.T
    near = []
    for i in range(len(ids)):
        for j in range(i + 1, len(ids)):
            a, b = ids[i].rsplit("_", 1)[0], ids[j].rsplit("_", 1)[0]
            if a != b and S[i, j] >= 0.97:
                parent[find(a)] = find(b); near.append((ids[i], ids[j], round(float(S[i, j]), 3)))
    fam = {c["irac_id"]: "F" + find(c["case_id"]) for c in cases}
    for c in cases:
        c["family_id"] = fam[c["irac_id"]]
    # split: 70/20/10 by family, stratified on whether the family holds a decision case
    rng = random.Random(SEED)
    by = defaultdict(list)
    for n, f in fam.items():
        by[f].append(n)
    dec = {l["irac_id"] for l in labels if l["conclusion_id"] != "no_ground_decision"}
    split = {}
    for group in (sorted(f for f in by if set(by[f]) & dec), sorted(f for f in by if not set(by[f]) & dec)):
        rng.shuffle(group)
        n = len(group); nt, nv = max(1, round(0.1 * n)), max(1, round(0.2 * n))
        for k, f in enumerate(group):
            split[f] = "test" if k < nt else "val" if k < nt + nv else "train"
    # write
    def dump(name, items):
        with open(os.path.join(OUT, name), "w") as f:
            for x in items:
                f.write(json.dumps(x, ensure_ascii=False) + "\n")
    dump("authority.jsonl", [authority])
    dump("cases.jsonl", [{k: v for k, v in c.items() if k != "conclusion"} for c in cases])
    dump("phrases.jsonl", phrases)
    dump("labels.jsonl", labels)
    dump("split.jsonl", [dict(family_id=f, split=split[f], irac_ids=sorted(by[f])) for f in sorted(by)])
    count = lambda s, pred: sum(1 for c in cases if split[c["family_id"]] == s and pred(c["irac_id"]))
    man = dict(act=authority["act"], section="14", seed=SEED, allowed_outputs=OUTPUTS, clauses=len(authority["clauses"]),
               iracs=len(cases), judgments=len({c["case_id"] for c in cases}), families=len(by), phrases=len(phrases),
               near_duplicate_links=near,
               by_split={s: dict(iracs=count(s, lambda n: True), decision=count(s, lambda n: n in dec),
                                 families=sum(1 for f in by if split[f] == s)) for s in ("train", "val", "test")},
               labels={k: sum(1 for l in labels if l["conclusion_id"] == k) for k in OUTPUTS + ["no_ground_decision"]})
    json.dump(man, open(os.path.join(OUT, "manifest.json"), "w"), indent=1)
    print(json.dumps({k: v for k, v in man.items() if k != "near_duplicate_links"}, indent=1))
    print("near-duplicate links:", near)
    print("clauses:", [c["id"] for c in authority["clauses"]])


if __name__ == "__main__":
    main()
