"""Download the judgment PDFs listed in irac issues/index.csv from the public Drive folder
and extract their text (pypdf). Only the needed files are fetched; resumable.

  python fetch_judgments.py                    # all 6,954 train + test judgments
  python fetch_judgments.py --docs ids.txt     # only these doc_ids (one per line)

Output: out/judgments/<doc_id>.txt (and .pdf with --keep-pdf); out/judgments/_listing.json caches
the Drive folder listings.
"""
import html, json, os, re, sys, time
from concurrent.futures import ThreadPoolExecutor

import pandas as pd
import requests

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT_FOLDER = "1_omgPYIvnrn0WAd9yzkOA-m6iA4EnNX0"     # "Supreme court judgements" (public)
OUT = os.path.join(HERE, "out", "judgments")
INDEX = os.path.join(HERE, "..", "..", "irac issues", "index.csv")


def listing(fid):
    for attempt in range(5):
        try:
            t = requests.get(f"https://drive.google.com/embeddedfolderview?id={fid}", timeout=60).text
            return [(i, html.unescape(n)) for i, n in
                    re.findall(r'<div class="flip-entry" id="entry-([\w-]+)".*?flip-entry-title">([^<]+)<', t, flags=re.S)]
        except Exception:
            time.sleep(2 ** attempt)
    raise RuntimeError(f"cannot list folder {fid}")


def pdf_text(path):
    from pypdf import PdfReader
    return "\n".join((p.extract_text() or "") for p in PdfReader(path).pages)


def main(argv):
    os.makedirs(OUT, exist_ok=True)
    idx = pd.read_csv(INDEX, dtype=str)
    idx["fname"] = idx.drive_path.str.split("/").str[-1]
    idx["ydir"] = idx.drive_path.str.split("/").str[-2]
    if "--docs" in argv:
        want = {l.strip() for l in open(argv[argv.index("--docs") + 1]) if l.strip()}
        idx = idx[idx.doc_id.isin(want)]
    idx = idx[~idx.doc_id.map(lambda d: os.path.exists(os.path.join(OUT, f"{d}.txt")))]
    print(f"{len(idx)} judgments to fetch", flush=True)
    if idx.empty:
        return
    cache = os.path.join(OUT, "_listing.json")
    lst = json.load(open(cache)) if os.path.exists(cache) else {}
    if "_years" not in lst:
        lst["_years"] = {n: i for i, n in listing(ROOT_FOLDER)}
    for y in sorted(set(idx.ydir)):
        if y not in lst:
            lst[y] = {n: i for i, n in listing(lst["_years"][y])}
    json.dump(lst, open(cache, "w"))
    keep_pdf = "--keep-pdf" in argv

    def one(row):
        fid = lst.get(row.ydir, {}).get(row.fname)
        if not fid:
            return row.doc_id, "not in Drive listing"
        pdf = os.path.join(OUT, f"{row.doc_id}.pdf")
        for attempt in range(5):
            try:
                r = requests.get(f"https://drive.usercontent.google.com/download?id={fid}&export=download", timeout=180)
                if r.status_code == 200 and r.content[:5] == b"%PDF-":
                    open(pdf, "wb").write(r.content)
                    txt = pdf_text(pdf)
                    open(os.path.join(OUT, f"{row.doc_id}.txt"), "w").write(txt)
                    if not keep_pdf:
                        os.remove(pdf)
                    return row.doc_id, None
            except Exception as e:
                err = repr(e)[:80]
            time.sleep(2 ** attempt)
        return row.doc_id, "download failed"

    with ThreadPoolExecutor(int(os.environ.get("FETCH_WORKERS", 6))) as ex:
        res = list(ex.map(one, idx.itertuples()))
    bad = [(d, e) for d, e in res if e]
    print(f"done: {len(res) - len(bad)} ok, {len(bad)} failed", bad[:5], flush=True)


if __name__ == "__main__":
    main(sys.argv[1:])
