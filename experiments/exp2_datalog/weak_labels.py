"""Weak labels for judging how well a split keeps issues about the same legal point together.

None of these come from the issue embeddings, so they can score splits made from embeddings or
from the graph without favouring either:
  provisions(text)  - cited provisions, e.g. "s302|penal code", "art14|constitution", "o22|civil
                      procedure code", taken from legal_principle
  precedents(text)  - cited earlier cases, e.g. "pritish|state maharashtra", from legal_principle
  gold predicates   - predicate names of the dataset's own IRAC rule (the `predicates` field)
"""
import os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "embedding_comparison"))
from analyze import ACT_RE, norm_act            # noqa: E402

ABBR = [(re.compile(r"\bI\.?\s?P\.?\s?C\b|Indian Penal Code|\bPenal Code\b"), "penal code"),
        (re.compile(r"\bCr\.?\s?P\.?\s?C\b|Code of Criminal Procedure|Criminal Procedure Code"), "criminal procedure code"),
        (re.compile(r"\bC\.?\s?P\.?\s?C\b|Code of Civil Procedure|Civil Procedure Code"), "civil procedure code"),
        (re.compile(r"\bConstitution\b"), "constitution")]
NUM = r"\d+[A-Z]{0,3}(?:-[A-Z])?(?:\s?\(\w{1,5}\))*"
PROV_RE = re.compile(r"\b((?i:sections?|orders?|articles?|rules?|regulations?)|[Ss]s?\.)\s+(" + NUM +
                     r"(?:\s*(?:,|and|or|to|read with|r/w|&)\s*(?:(?i:sections?|articles?|rules?)\s+)?" + NUM + r")*)")
KIND = {"s": "s", "o": "o", "a": "art", "r": "r"}


def _acts_in(sentence):
    """(start, end, normalised act) for every act named in a sentence."""
    out = []
    for pat, lab in ABBR:
        out += [(m.start(), m.end(), lab) for m in pat.finditer(sentence)]
    for m in ACT_RE.finditer(sentence):
        a = norm_act(m.group(1))
        if a and not any(s <= m.start() < e or m.start() <= s < m.end() for s, e, _ in out):
            out.append((m.start(), m.end(), re.sub(r"\b(?:\d{4}|act|code)\b", "", a).strip() or a))
    return sorted(out)


def provisions(text):
    labs = set()
    for sent in re.split(r"(?<=[.;])\s+(?=[A-Z(])", text or ""):
        acts = _acts_in(sent)
        for m in PROV_RE.finditer(sent):
            kind = KIND.get(m.group(1)[0].lower(), "s")
            nums = re.findall(r"\d+[A-Z]{0,3}", re.sub(r"\(\w{1,5}\)", "", m.group(2)))   # 4(2) -> 4, not 4 and 2
            after = [a for a in acts if a[0] >= m.end() and a[0] - m.end() < 60]
            act = after[0][2] if after else ("constitution" if kind == "art" else
                                             (acts[0][2] if len(acts) == 1 else None))
            if act is None:
                continue
            labs |= {f"{kind}{n.lower()}|{act}" for n in nums}
    return labs


PARTY = r"[A-Z][\w.'&/-]*(?:\s+(?:[A-Z][\w.'&/-]*|of|for|de|the))*"
CASE_RE = re.compile(r"(" + PARTY + r")\s+(?:v|vs|versus)\.?\s+(" + PARTY + r")")
STOP = {"the", "of", "and", "&", "for", "m/s", "m/s.", "ors", "ors.", "anr", "anr.", "others", "another", "ltd",
        "ltd.", "pvt", "pvt.", "co", "co.", "court", "relied", "on", "in", "de"}
LEAD = {"the", "court", "in", "relying", "relied", "following", "citing", "see", "and", "also", "both", "it", "this",
        "under", "per", "as", "by", "with", "from", "after", "since", "when", "where"}


def _party(s):
    w = [x.strip(".,'").lower() for x in s.split()]
    while w and w[0] in LEAD:
        w = w[1:]
    w = [x for x in w if x and x not in STOP]
    return " ".join(w[:2])


def precedents(text):
    labs = set()
    for m in CASE_RE.finditer(text or ""):
        a, b = _party(m.group(1)), _party(m.group(2))
        if a and b and not a.startswith(("section", "article")):
            labs.add(f"{a}|{b}")
    return labs


def gold_predicates(pred_field):
    return set((pred_field or "").split())


if __name__ == "__main__":
    for t in ["Section 63(c) of the Indian Succession Act requires attestation.",
              "Under sections 28 and 34 of the Land Acquisition Act, 1894, interest applied.",
              "Order 22 of the Code of Civil Procedure is a flexible tool.",
              "Section 302 read with Section 34 IPC applies. Article 14 permits classification.",
              "The Court relied on Pritish v. State of Maharashtra and K.K. Verma v. Union of India.",
              "Section 4(2) of the Benami Transactions (Prohibition) Act, 1988 bars the defence."]:
        print(t[:60], "->", sorted(provisions(t)), sorted(precedents(t)))
