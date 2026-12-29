"""Statute text for Prompt 2: which sections a family's member IRACs cite, with the law's own words.

Source: the team's statute mapping 1.1 (which IRAC cites which provision) and law text 1.1 (one
text per provision, copied from Indian Kanoon / India Code; missing text is left empty, never
written by a model). Both are zips in the team's shared Drive folder.

  python law_library.py build      download both zips (if missing) and write data_law/law_library.json.gz
                                   (run once; on Sol, on the login node: compute nodes have no internet)

law_block(member_rids) returns the text block that pipeline.py / residual.py / fix_failures.py add to
Prompt 2 when P2_LAW=1: up to LAW_MAX (3) sections, ranked by how many of the family's member cases
cite them (sub-sections count as their section), only sections with text, each cut to LAW_CHARS
(1,500) characters. With P2_LAW unset nothing changes.
"""
import gzip, json, os, re, sys, zipfile
from collections import defaultdict
from functools import lru_cache

HERE = os.path.dirname(os.path.abspath(__file__))
LAW_DIR = os.environ.get("LAW_DIR", os.path.join(HERE, "data_law"))
LIB = os.path.join(LAW_DIR, "law_library.json.gz")
FILES = {"statute_mapping_final_1.1.zip": "1suZUqsHBlSdPlw1qSn4AZDcrFWN_YVNp",
         "law_text_final_1.1.zip": "1NTF6R2Gl-tjkSJL9XvOgkQImcgITgY4E"}
ON = os.environ.get("P2_LAW", "") == "1"
LAW_MAX = int(os.environ.get("LAW_MAX", 3))
LAW_CHARS = int(os.environ.get("LAW_CHARS", 1500))

HEADER = ("STATUTE TEXT cited by this family's member records (the law's current text from Indian Kanoon or\n"
          "India Code; it may be later than some judgments). Where the family applies one of these provisions,\n"
          "name its conditions the way the provision states them. Do not add conditions that the member\n"
          "records do not support: a condition no record can satisfy only loses matches.")


def build():
    import csv, io, requests
    os.makedirs(LAW_DIR, exist_ok=True)
    for name, fid in FILES.items():
        p = os.path.join(LAW_DIR, name)
        if not os.path.exists(p):
            print("downloading", name, flush=True)
            r = requests.get("https://drive.usercontent.google.com/download",
                             params=dict(id=fid, export="download", confirm="t"), timeout=600)
            r.raise_for_status()
            open(p, "wb").write(r.content)
    zm = zipfile.ZipFile(os.path.join(LAW_DIR, "statute_mapping_final_1.1.zip"))
    zt = zipfile.ZipFile(os.path.join(LAW_DIR, "law_text_final_1.1.zip"))
    rows = csv.DictReader(io.TextIOWrapper(zm.open("statute_mapping_clean/irac_provisions.csv"), encoding="utf-8"))
    cites = defaultdict(list)                       # node_id -> [(section key, provision key)]
    for r in rows:
        if r["kind"] == "whole Act":
            continue
        sec = f"{r['act_id']}|{r['parent'] or r['provision']}"
        cites[r["irac_id"]].append([sec, r["provision_key"]])
    text = {}
    with zt.open("law_text/law_text.jsonl") as f:
        for line in f:
            x = json.loads(line)
            if x.get("has_text") == "yes" and x.get("text"):
                text[x["provision_key"]] = dict(act=x["act_name"], provision=x["provision"], text=x["text"],
                                                amended=bool(x.get("amendment_flag")))
    used = {pk for v in cites.values() for _, pk in v}
    lib = dict(source="statute mapping 1.1 + law text 1.1 (team Drive)", cites=cites,
               text={k: v for k, v in text.items() if k in used})
    with gzip.open(LIB, "wt", encoding="utf-8") as f:
        json.dump(lib, f)
    print(f"{LIB}: {len(cites)} IRACs with citations, {len(lib['text'])} provisions with text "
          f"({os.path.getsize(LIB) / 1e6:.1f} MB)")


@lru_cache(None)
def _lib():
    if not os.path.exists(LIB):
        raise SystemExit(f"P2_LAW=1 but {LIB} is missing: run  python law_library.py build")
    with gzip.open(LIB, "rt", encoding="utf-8") as f:
        return json.load(f)


def _node(rid):
    doc, k = rid.split("::")[0], int(rid.split("_")[-1])
    return f"{doc}_{k + 1}"


def sections(member_rids):
    """[(section key, provision key with text, n member cases)] ranked by member cases citing the section."""
    lib = _lib()
    cases, best = defaultdict(set), {}
    for rid in member_rids:
        for sec, pk in lib["cites"].get(_node(rid), []):
            cases[sec].add(rid.split("::")[0])
            if pk in lib["text"] and (sec not in best or len(pk) < len(best[sec])):
                best[sec] = pk                       # prefer the section's own text over a sub-part's
    ranked = sorted((s for s in cases if s in best), key=lambda s: (-len(cases[s]), s))
    return [(s, best[s], len(cases[s])) for s in ranked[:LAW_MAX]]


def law_block(member_rids):
    """(text block for Prompt 2, provision keys used). Empty when P2_LAW is off or nothing has text."""
    if not ON:
        return "", []
    secs = sections(member_rids)
    if not secs:
        return "", []
    lib = _lib()
    parts = []
    for s, pk, n in secs:
        t = lib["text"][pk]
        body = re.sub(r"\s+", " ", t["text"]).strip()
        body = body[:LAW_CHARS] + (" [...]" if len(body) > LAW_CHARS else "")
        parts.append(f"[{t['provision']}, {t['act']}; cited by {n} member case(s)"
                     + ("; later amendment noted in the copy" if t["amended"] else "") + f"]\n{body}")
    return HEADER + "\n\n" + "\n\n".join(parts), [pk for _, pk, _ in secs]


if __name__ == "__main__":
    if sys.argv[1:] == ["build"]:
        build()
    else:
        print(__doc__)
