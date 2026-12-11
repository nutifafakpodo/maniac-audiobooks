"""Plutarch's Lives (Project Gutenberg #674, the Dryden translation revised by A. H. Clough).

The markup is plain (p, p.poem, p.noindent, h2, one pre) with no footnotes, page
numbers or Greek script. The work here is:
  - replace the PG title page with one opening paragraph, drop the CONTENTS page;
  - title-case the 68 chapter titles (TOC and the h2 that is read aloud);
  - fix the listed OCR / typing slips (each one literal and counted);
  - turn the Lycurgus genealogy chart (<pre>) into a sentence;
  - sentence-case the two all-caps inscriptions in Flamininus.
"""
import re
from epubtools import NS, set_text, sub, text, titlecase, remove

OPENING = ("Plutarch’s Lives. The translation called Dryden’s, corrected from the Greek "
           "and revised by Arthur Hugh Clough.")

# (page fragment, pattern, replacement, expected count). Patterns allow the
# source's line breaks between words (\s+); each is anchored on its context.
TYPOS = [
    # ']' OCR'd for 'l'
    ("h-7.", r"like\]y", "likely", 1),
    ("h-46.", r"\ba\]l\b", "all", 1),
    ("h-48.", r"\bon\]y\b", "only", 2),
    ("h-63.", r"\bal\](?=\s)", "all", 1),
    # misspellings
    ("h-12.", r"\bseige\b", "siege", 1),
    ("h-17.", r"\bseige\b", "siege", 1),
    ("h-15.", r"\bcousels\b", "counsels", 1),
    ("h-14.", r"\bcomformable\b", "conformable", 1),
    ("h-49.", r"\bencouragments\b", "encouragements", 1),
    ("h-28.", r"\bformitable\b", "formidable", 1),
    ("h-39.", r"\bfullfilment\b", "fulfilment", 1),
    ("h-9.", r"\bkindom\b", "kingdom", 1),
    ("h-54.", r"\bmorever\b", "moreover", 1),
    ("h-48.", r"\bramsom\b", "ransom", 1),
    ("h-63.", r"\bstatemanlike\b", "statesmanlike", 1),
    ("h-12.", r"\bthroughtout\b", "throughout", 1),
    ("h-48.", r"\bnoble(\s+)arid(\s+)royal\b", r"noble\1and\2royal", 1),
    ("h-18.", r"\bspent(\s+)it(\s+)in\s+in(\s+)luxury\b", r"spent\1it\2in\3luxury", 1),
    ("h-63.", r"\btrouble\s+some\b", "troublesome", 1),
    ("h-64.", r"\bbetween(\s+)them\s+selves\b", r"between\1themselves", 1),
    ("h-31.", r"\btime(\s+)off(\s+)the(\s+)Lamiac\b", r"time\1of\2the\3Lamiac", 1),
    ("h-2.", r"circumstantial,writes", "circumstantial, writes", 1),
    # Flamininus: missing space, and two inscriptions in capitals
    ("h-29.", r"this(\s+)day:THE(\s+)PEOPLE(\s+)DEDICATE(\s+)THIS(\s+)GYMNASIUM(\s+)TO(\s+)TITUS(\s+)AND(\s+)TO(\s+)HERCULES;",
     r"this\1day: The\2people\3dedicate\4this\5gymnasium\6to\7Titus\8and\9to\10Hercules;", 1),
    ("h-29.", r"again:(\s+)THE(\s+)PEOPLE(\s+)CONSECRATE(\s+)THE(\s+)DELPHINIUM(\s+)TO(\s+)TITUS(\s+)AND(\s+)TO(\s+)HERCULES;",
     r"again:\1The\2people\3consecrate\4the\5Delphinium\6to\7Titus\8and\9to\10Hercules;", 1),
]

GENEALOGY = ("Aristodemus was the father of Patrocles; Patrocles of Sous; Sous of Eurypon; "
             "Eurypon of Eunomus; and Eunomus was the father of Polydectes, by his first wife, "
             "and of Lycurgus, by Dionassa, his second.")


def clean_title(t):
    t = re.sub(r"\s+", " ", t).strip()
    t = re.sub(r"^COMPARISION\b", "COMPARISON", t)
    t = t.rstrip(" .,")
    return titlecase(t)


def fix(book):
    # --- Opening: PG title page -> one paragraph; no TOC entry (Maniac makes it the "Opening").
    p0 = book.page("674-h-0.")
    header = p0.xpath("//h:header[@id='pg-header']")
    h1 = p0.xpath("//h:h1")
    assert len(header) == 1 and len(h1) == 1 and "PLUTARCH" in text(h1[0]), "title page changed"
    body = p0.body()
    for c in list(body):
        body.remove(c)
    body.text = "\n"
    para = body.makeelement(f"{{{NS['h']}}}p", {})
    para.text = OPENING
    para.tail = "\n"
    body.append(para)
    p0.dirty = True

    toc = book.toc_titles()
    assert toc[0][1] == "PLUTARCH’S LIVES" and toc[1][1] == "CONTENTS", toc[:2]
    book.retitle(lambda t: None if t == "PLUTARCH’S LIVES" else t)
    book.drop_page("674-h-1.")          # CONTENTS table

    # --- Chapter titles: the h2 read aloud in each chapter, and the TOC.
    n = 0
    for page in book.pages():
        if not re.search(r"674-h-([2-9]|[1-6]\d)\.htm", page.name):
            continue
        h2 = page.xpath("//h:div[@class='chapter']/h:h2")
        assert len(h2) == 1, (page.name, len(h2))
        h = h2[0]
        anchors = h.xpath("./h:a", namespaces=NS)
        new = clean_title(text(h))
        set_text(h, "")
        h.text = None
        if anchors:
            anchors[0].tail = new
            h.append(anchors[0])
        else:
            h.text = new
        n += 1
    assert n == 68, n
    book.retitle(clean_title)

    # --- Literal typo fixes, each counted.
    for frag, pat, rep, want in TYPOS:
        got = sub(book.page("674-h-" + frag.split("h-")[1]).body(), pat, rep)
        assert got == want, (frag, pat, got, want)

    # Fabius: paragraph missing its final full stop.
    fab = book.page("674-h-14.")
    hits = [p for p in fab.xpath("//h:p") if re.search(r"to complete his conquests\s*$", p.text or "") and len(p) == 0]
    assert len(hits) == 1, len(hits)
    hits[0].text = hits[0].text.rstrip() + ".\n"

    # --- Lycurgus: genealogy chart in <pre> -> one sentence.
    lyc = book.page("674-h-5.")
    pres = lyc.xpath("//h:pre")
    assert len(pres) == 1 and "Dionassa" in text(pres[0]) and "Aristodemus" in text(pres[0]), "genealogy pre"
    pre = pres[0]
    newp = pre.makeelement(f"{{{NS['h']}}}p", {"class": "noindent"})
    newp.text = GENEALOGY
    newp.tail = pre.tail
    pre.getparent().replace(pre, newp)

    # Nothing left that the fixes were meant to catch.
    for page in book.pages():
        s = "".join(page.body().itertext())
        assert "]" not in s or "674-h-70" in page.name, page.name
