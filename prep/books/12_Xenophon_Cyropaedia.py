"""Cyropaedia: The Education of Cyrus — Xenophon, tr. H. G. Dakyns, rev. F. M. Stawell
(Project Gutenberg #2085, Everyman text).

What this does (see POLICY.md):
  * Opening: drops the PG header, the title page (title, author, translator, reviser lines),
    the two-word dedication "To Clifton College", the Preparer's Note (with its table of
    Xenophon's works) and the Contents table; puts one clean opening paragraph at the top of
    the Introduction. (The Contents table used to swallow the Introduction's first sentence in
    Maniac's contents filter; with the table gone that sentence is read again.)
  * Keeps J. Hereford's Introduction (readable prose); its all-caps signature is put in normal case.
  * Drops F. M. S.'s "Editor's Note", which only explains Dakyns' marginal notes.
  * Drops the duplicate "CYROPAEDIA / THE EDUCATION OF CYRUS" heading before Book I.
  * Drops the eight end-of-Book "NOTES" blocks (Dakyns' marginal notes, F. M. S.'s additions,
    the formation diagram): from the <pre>NOTES</pre> to the next Book's anchor or the end of file.
  * Deletes the editor's section numbers "(2)", "(C.1)", "(16, 17)" in Books I-VIII.
  * Three typing errors fixed; Book headings and "EPILOGUE" put in title case.
  * Chapter titles: Introduction, Book I ... Book VIII.
"""
import re
from epubtools import XHTML, remove, set_text, sub, text, local

OPENING = ("Cyropaedia: The Education of Cyrus. By Xenophon. "
           "Translated by Henry Graham Dakyns. Revised by F. M. Stawell.")
ROMAN = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII"]
# (page, regex, replacement) — each must match exactly once.
OCR = [
    ("0", r"while whose who have maintained", "while those who have maintained"),
    (None, r"outer balwark", "outer bulwark"),
    (None, r"take what ou require", "take what you require"),
]
MARK = r"\((?:C\.)?\d+(?:,\s*\d+)*\)"


def one(page, q):
    hits = page.xpath(q)
    assert len(hits) == 1, f"{page.name}: {q} matched {len(hits)}"
    return hits[0]


def rep(page, pattern, repl, n=1, flags=0):
    k = sub(page.body(), pattern, repl, flags)
    assert k == n, f"{page.name}: {pattern!r} matched {k} times, expected {n}"


def is_book_anchor(el):
    return local(el) == "div" and any((a.get("id") or "").startswith("id_2H_4_")
                                       for a in el.iter(f"{{{XHTML}}}a"))


def fix(book):
    P = {str(i): book.page(f"2085-h-{i}.htm") for i in range(4)}
    h0 = P["0"]
    body0 = h0.body()

    # ---- title page, dedication, preparer's note, contents ---------------------------------
    intr = one(h0, "//h:div[h:a[@id='id_2H_INTR']]")
    assert intr.getparent() is body0
    front = list(intr.itersiblings(preceding=True))
    ids = {e.get("id") for f in front for e in f.iter() if isinstance(e.tag, str)}
    for want in ["pg-header", "pgepubid00000", "pgepubid00001", "pgepubid00002",
                 "pgepubid00003", "pgepubid00004", "pgepubid00005"]:
        assert want in ids, f"front matter lacks #{want}"
    words = " ".join(text(f) for f in front)
    assert "PREPARER'S NOTE" in words and "To Clifton College" in words and "By Xenophon" in words
    # nothing that looks like body prose may sit in front of the Introduction
    for f in front:
        for p in ([f] if local(f) == "p" else []) + f.xpath(".//h:p", namespaces={"h": XHTML}):
            t = text(p)
            assert (p.get("class") == "toc" or t.startswith(("This was typed from", "Text in brackets"))
                    or p.xpath("ancestor::*[@id='pg-header']", namespaces={"h": XHTML})), t[:80]
    for f in front:
        remove(f)

    # ---- Introduction: opening paragraph, heading, signature --------------------------------
    h = one(h0, "//h:h2[@id='pgepubid00006']")
    assert text(h) == "INTRODUCTION"
    opening = h.makeelement(f"{{{XHTML}}}p", {"id": "pgepubid00006"})
    opening.text = OPENING
    opening.tail = "\n"
    del h.attrib["id"]
    h.addprevious(opening)
    set_text(h, "Introduction")
    first = h.getnext()
    assert local(first) == "p" and text(first).startswith("A very few words may suffice"), text(first)
    sig = [x for x in h0.xpath("//h:pre") if text(x) == "J. HEREFORD."]
    assert len(sig) == 1
    set_text(sig[0], "J. Hereford.")

    # ---- Editor's Note and the duplicate title before Book I ------------------------------
    en = one(h0, "//h:h2[@id='pgepubid00007']")
    assert text(en) == "EDITOR'S NOTE"
    p = en.getnext()
    assert local(p) == "p" and text(p).startswith("In preparing this work for the press"), text(p)[:60]
    s = p.getnext()
    assert local(s) == "pre" and text(s) == "F. M. S.", text(s)
    for el in (en, p, s):
        remove(el)
    for q, t in (("//h:h1[@id='pgepubid00008']", "CYROPAEDIA"), ("//h:h2[@id='pgepubid00009']", "THE EDUCATION OF CYRUS")):
        el = one(h0, q)
        assert text(el) == t, text(el)
        remove(el)

    # ---- end-of-Book NOTES blocks -----------------------------------------------------------
    blocks = 0
    for k in "0123":
        page = P[k]
        for pre in [x for x in page.xpath("//h:pre") if text(x) == "NOTES"]:
            assert pre.getparent() is page.body()
            gone = [pre]
            for sib in pre.itersiblings():
                if is_book_anchor(sib):
                    break
                assert local(sib) in ("p", "pre"), (page.name, local(sib))
                gone.append(sib)
            notes = [text(g) for g in gone[1:]]
            assert notes and re.match(r"\(?C\.?\d", notes[1] if notes[0].startswith("(This work") else notes[0]), notes[0][:60]
            for g in gone:
                remove(g)
            blocks += 1
    assert blocks == 8, blocks

    # ---- Book headings, Epilogue -------------------------------------------------------------
    for i, r in enumerate(ROMAN):
        page = P[str(i // 2)]
        hd = one(page, f"//h:h2[@id='pgepubid000{10 + i}']")
        assert text(hd) == f"BOOK {r}", text(hd)
        set_text(hd, f"Book {r}")
    ep = [x for x in P["3"].xpath("//h:pre") if text(x) == "EPILOGUE"]
    assert len(ep) == 1
    set_text(ep[0], "Epilogue")

    # ---- editorial section numbers ----------------------------------------------------------
    total = 0
    for k in "0123":
        body = P[k].body()
        # "flock. (2) And" -> "flock. And"; "(C.1) We" -> " We" (leading space is harmless)
        total += sub(body, r"\s*" + MARK + r"(?=\s)", "")
        left = re.findall(r"\(\s*(?:C\.)?\d[^)]*\)", text(body))
        assert not left, (P[k].name, left[:5])
    assert total == 1401, total

    # ---- typing errors ----------------------------------------------------------------------
    for k, pat, new in OCR:
        hits = [k] if k else [x for x in P if re.search(pat, text(P[x].body()))]
        assert len(hits) == 1, (pat, hits)
        rep(P[hits[0]], pat, new)

    # ---- table of contents ------------------------------------------------------------------
    titles = {"CYROPAEDIA": None, "THE EDUCATION OF CYRUS": None,
              "Translated By Henry Graham Dakyns": None, "Revised By F. M. Stawell": None,
              "DEDICATION To Clifton College": None, "Contents": None,
              "INTRODUCTION": "Introduction", "EDITOR'S NOTE": None}
    for r in ROMAN:
        titles[f"BOOK {r}"] = f"Book {r}"
    seen = set()

    def retitle(t):
        t = re.sub(r"\s+", " ", t or "").strip()
        if t in titles:
            seen.add(t)
            return titles[t]
        assert "GUTENBERG" in t.upper(), f"unexpected TOC entry {t!r}"
        return t
    book.retitle(retitle)
    assert seen == set(titles), set(titles) - seen
