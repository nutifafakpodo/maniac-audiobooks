"""The Dawn of Day — Friedrich Nietzsche, tr. J. M. Kennedy (Macmillan, 1911; Project Gutenberg #39955).

What this does (see POLICY.md):
  * Front and back matter: drops the PG header page (h-0), the title-page-and-Contents page (h-1:
    "Friedrich Nietzsche", "The Dawn of Day", "Translated by", "John McFarland Kennedy", "Author of
    ...", "New York", "The MacMillan Company", "1911", and the Contents list), the Footnotes page
    (h-6) and the PG licence page (h-7). One clean opening paragraph is put at the top of the
    Introduction, followed by the book's motto from the title page, "There are many dawns which
    have yet to shed their light.—Rig-Veda." (Nietzsche's own epigraph to Morgenröte).
  * Kennedy's Introduction (about 1,750 words of readable prose about the book) is kept, and so is
    Nietzsche's own Preface of 1886.
  * Footnotes: the 18 translator's footnotes (all signed "—Tr.") are on the dropped h-6 page; their
    18 superscript reference links in the text are deleted.
  * Page numbers: the 397 "[pg vi]", "[pg 012]" ... spans (tei-pb) are deleted.
  * Preface dateline: "Ruta, near Genoa," / "Autumn, 1886." become one paragraph
    "Ruta, near Genoa, Autumn 1886."
  * Typing errors, each listed in TYPOS: "qualitias occulta" -> "qualitas occulta",
    "creda quia absurdus sum" -> "credo quia absurdus sum", "the Philoctetus of the tragic stage"
    -> "Philoctetes" (as elsewhere in the book), "but a a virtue" -> "but a virtue",
    "Louis xiv.," (small capitals set in lower case) -> "Louis the Fourteenth,".
  * Spoken forms, listed in SPEECH: "St." -> "Saint" (6; St. Paul, St. Peter); the citations
    "Ps. xcvi. 10" -> "Psalm 96, verse 10" (Nietzsche's, aphorism 84), "1 Cor. iii. 19" ->
    "First Corinthians 3, verse 19" and "Genealogy of Morals, p. 226" -> "page 226" (Introduction),
    "(Critique of Pure Reason, ii. 257)" -> "(Critique of Pure Reason, volume II, page 257)"
    (Preface). Ligatures "æ"/"Æ" written "ae"/"Ae" (13: encyclopaedia, Aeschylus, Danae, Caesar,
    Judaeus, formulae, vitae, propylaea, praetor, mediaevalism, aesthetic); "œ" is done by prep.py.
  * Chapter titles: the TOC had one entry per aphorism (575 numbered sections, plus Preface
    sections 2-5), so the player showed some 520 chapters named "2.", "3." ... The aphorism
    entries are removed and the chapters are: Introduction, Author's Preface, Book I ... Book V.
    The body headings lose their trailing full stops to match ("Introduction", "Author's
    Preface", "Book I").
Kept on purpose: Nietzsche's own aphorism numbers (1.-575.) and titles, his Latin and French
phrases, his own citations, the "——" break he left in aphorism 538 (footnote 16 says the
omission is in the original), the verse quotations, and Kennedy's signature and dateline
("J. M. Kennedy. London, September 1911.").
"""
import re
from lxml import etree
from epubtools import XHTML, remove, set_text, sub, text

PFX = "8676767472321451021_39955-h-"
OPENING = "The Dawn of Day. By Friedrich Nietzsche. Translated by J. M. Kennedy."
MOTTO = "There are many dawns which have yet to shed their light.—Rig-Veda."
ROMAN = ["I", "II", "III", "IV", "V"]

TITLE_PAGE = ["Friedrich Nietzsche", "The Dawn of Day", "Translated by", "John McFarland Kennedy",
              "Author of “The Quintessence of Nietzsche”, “Religions and Philosophers of the East”",
              MOTTO, "New York", "The MacMillan Company", "1911"]

# (pattern, replacement, expected count over h-2..h-5). A space matches any whitespace.
TYPOS = [
    (r"qualitias occulta", "qualitas occulta", 1),
    (r"creda quia absurdus sum", "credo quia absurdus sum", 1),
    (r"the Philoctetus of", "the Philoctetes of", 1),
    (r"happiness—but a a virtue", "happiness—but a virtue", 1),
]
SPEECH = [
    (r"\bSt\. (?=Paul|Peter)", "Saint ", 6),
    (r"Ps\. xcvi\. 10\)", "Psalm 96, verse 10)", 1),
    (r"1 Cor\. iii\. 19\)", "First Corinthians 3, verse 19)", 1),
    (r"^, p\. 226\):", ", page 226):", 1),
    (r"^, ii\. 257\)\.", ", volume II, page 257).", 1),
]


def para(s, id=None):
    el = etree.Element(f"{{{XHTML}}}p")
    el.text = s
    el.tail = "\n"
    if id:
        el.set("id", id)
    return el


def one(page, q):
    hits = page.xpath(q)
    assert len(hits) == 1, f"{page.name}: {q} matched {len(hits)}"
    return hits[0]


def fix(book):
    P = {n: book.page(f"{PFX}{n}.html") for n in range(8)}
    body = [P[n] for n in (2, 3, 4, 5)]

    # ---- drop PG header, title page + contents, footnotes, licence --------------------------
    assert P[0].xpath("//h:header[@id='pg-header']"), "h-0 is not the PG header"
    assert P[7].xpath("//*[@id='pg-footer']"), "h-7 is not the PG licence"
    got = [text(p) for p in P[1].xpath("//h:p")]
    assert got == TITLE_PAGE, got
    assert text(one(P[1], "//h:h1")) == "Contents"
    notes = P[6].xpath("//h:dd")
    assert text(one(P[6], "//h:h1")) == "Footnotes" and len(notes) == 18, len(notes)
    assert all(re.search(r"\bTr\.$", text(d)) for d in notes), [text(d)[-20:] for d in notes]
    for n in (7, 6, 1, 0):
        book.drop_page(f"{PFX}{n}.html")

    # ---- opening paragraph + motto at the top of the Introduction ---------------------------
    h = one(P[2], "//h:h1[@id='pgepubid00001']")
    assert text(h) == "Introduction."
    del h.attrib["id"]
    h.addprevious(para(OPENING, "pgepubid00001"))     # the TOC entry now starts here
    h.addprevious(para(MOTTO))
    set_text(h, "Introduction")

    # ---- headings ---------------------------------------------------------------------------
    h = one(P[2], "//h:h1[@id='pgepubid00002']")
    assert text(h) == "Author's Preface."
    set_text(h, "Author's Preface")
    books = [h1 for pg in body for h1 in pg.xpath("//h:h1") if text(h1).startswith("Book ")]
    assert [text(x) for x in books] == [f"Book {r}." for r in ROMAN], [text(x) for x in books]
    for x, r in zip(books, ROMAN):
        set_text(x, f"Book {r}")

    # ---- page numbers and footnote markers --------------------------------------------------
    pbs = [s for pg in body for s in pg.all("span", cls="tei-pb")]
    assert len(pbs) == 397 and all(re.fullmatch(r"\[pg [0-9ivx]+\]", text(s)) for s in pbs)
    for s in pbs:
        remove(s)
    refs = [a for pg in body for a in pg.xpath("//h:a[contains(@href, '#note_')]")]
    assert len(refs) == 18 and all(re.fullmatch(r"\d+", text(a)) for a in refs), [text(a) for a in refs]
    for a in refs:
        remove(a)

    # ---- Preface dateline -------------------------------------------------------------------
    ps = P[2].xpath("//h:p")
    i = [k for k, p in enumerate(ps) if text(p) == "Ruta, near Genoa,"]
    assert len(i) == 1 and text(ps[i[0] + 1]) == "Autumn, 1886.", i
    set_text(ps[i[0]], "Ruta, near Genoa, Autumn 1886.")
    remove(ps[i[0] + 1])

    # ---- "Louis xiv.," (small capitals set in lower case) -> "Louis the Fourteenth," --------
    sc = [s for pg in body for s in pg.xpath("//h:span[contains(@style, 'small-caps')]") if text(s) == "xiv."]
    assert len(sc) == 1
    assert re.match(r",—or\s+like", sc[0].getparent().tail or ""), sc[0].getparent().tail
    set_text(sc[0], "the Fourteenth")

    # ---- typing errors, spoken forms, ligatures ---------------------------------------------
    bad = []
    for pat, new, want in TYPOS + SPEECH:
        rx = pat.replace(" ", r"\s+")
        k = sum(sub(pg.body(), rx, new, re.M) for pg in body)
        if k != want:
            bad.append((pat, k, want))
    assert not bad, bad
    k = sum(sub(pg.body(), "æ", "ae") + sub(pg.body(), "Æ", "Ae") for pg in body)
    assert k == 13, k
    for pg in body:
        t = text(pg.body())
        assert not re.search(r"\[pg|[æÆͰ-Ͽἀ-῿]", t), pg.name

    # ---- table of contents ------------------------------------------------------------------
    new = {"Introduction.": "Introduction", "Author's Preface.": "Author's Preface"}
    new.update({f"Book {r}.": f"Book {r}" for r in ROMAN})
    seen = set()

    def retitle(t):
        if t in new:
            seen.add(t)
            return new[t]
        assert re.fullmatch(r"\d+\.", t), f"unexpected TOC entry {t!r}"
        return None
    book.retitle(retitle)
    assert seen == set(new), set(new) - seen

    book.set_meta(title="The Dawn of Day", author="Friedrich Nietzsche")
