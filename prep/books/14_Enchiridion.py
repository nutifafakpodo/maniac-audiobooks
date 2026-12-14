"""The Enchiridion — Epictetus, tr. Thomas Wentworth Higginson (Project Gutenberg #45109,
Library of Liberal Arts no. 8, second edition 1955, with Albert Salomon's 1948 Introduction).

What this does (see POLICY.md):
  * Opening: drops h-0 (PG header, series title page "The Library of Liberal Arts / Oskar Piest,
    General Editor", the title page with translator and introducer, and the Liberal Arts Press
    copyright/edition/printer imprint), and puts one clean opening paragraph at the top of the
    Introduction.
  * Drops h-1 (CONTENTS table) and h-2 (the publisher's "Note on the Text", signed O.P., which
    only describes spelling corrections and the bracketed "Ed." notes that we remove).
  * Keeps Albert Salomon's Introduction (readable prose about Epictetus, Arrian and the book's
    influence). Its heading and all-caps signature are put in normal case.
  * Drops h-4 (SELECTED BIBLIOGRAPHY: three lists of editions and studies).
  * Drops h-6 (the 11 footnotes — Higginson's "Tr." notes, the publisher's "Ed." notes and source
    citations — and the publisher's "Library of Liberal Arts" catalogue with prices) and h-7
    (Project Gutenberg licence).
  * The Enchiridion: deletes the 11 footnote markers (one sat in the heading "XXIX[2]");
    keeps Higginson's three bracketed supplied words ("[the habit of]", "[for negligence]",
    "[and so do]") but drops the brackets, since the words are part of the sentence;
    heading "THE ENCHIRIDION" in normal case and moved into Chapter I (the TOC anchor of
    section I is moved from its h3 to this h2, which sits directly above it); one typo fixed: "Who’er" -> "Whoe’er"
    (in the Cleanthes verses in LI). The work's own section numbering (I-LI) is kept.
  * Chapter titles: Introduction, Chapter I ... Chapter LI. The "THE ENCHIRIDION" TOC parent
    entry is removed so the book title is not put in front of "Chapter I".
"""
from lxml import etree
from epubtools import XHTML, remove, set_text, sub, text

OPENING = "The Enchiridion. By Epictetus. Translated by Thomas Wentworth Higginson."
PFX = "45109-h-"
ROMAN = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X",
         "XI", "XII", "XIII", "XIV", "XV", "XVI", "XVII", "XVIII", "XIX", "XX",
         "XXI", "XXII", "XXIII", "XXIV", "XXV", "XXVI", "XXVII", "XXVIII", "XXIX", "XXX",
         "XXXI", "XXXII", "XXXIII", "XXXIV", "XXXV", "XXXVI", "XXXVII", "XXXVIII", "XXXIX", "XL",
         "XLI", "XLII", "XLIII", "XLIV", "XLV", "XLVI", "XLVII", "XLVIII", "XLIX", "L", "LI"]


def rep(page, pattern, repl, n=1, flags=0):
    """Regex replacement inside one page's body that must hit exactly n times."""
    k = sub(page.body(), pattern, repl, flags)
    assert k == n, f"{page.name}: {pattern!r} matched {k} times, expected {n}"


def one(page, q):
    hits = page.xpath(q)
    assert len(hits) == 1, f"{page.name}: {q} matched {len(hits)}"
    return hits[0]


def h_texts(page):
    return [text(h) for h in page.xpath("//h:h1|//h:h2|//h:h3")]


def fix(book):
    P = {i: book.page(f"{PFX}{i}.htm") for i in range(8)}

    # ---- pages that are not narration -------------------------------------------------------
    h0 = P[0]
    assert h0.xpath("//*[@id='pg-header']") and "OSKAR PIEST" in text(h0.body()), "h-0 is not the title page"
    assert "COPYRIGHT, 1948" in text(h0.body())
    assert h_texts(P[1]) == ["CONTENTS"], h_texts(P[1])
    assert h_texts(P[2]) == ["NOTE ON THE TEXT"], h_texts(P[2])
    assert len(P[2].xpath("//h:p")) == 3 and text(P[2].xpath("//h:p")[-1]) == "O.P."
    assert h_texts(P[4]) == ["SELECTED BIBLIOGRAPHY", "Epictetus: Life and Work",
                             "Main Works on Stoicism and Related Problems", "Influence of Stoicism"], h_texts(P[4])
    assert h_texts(P[6]) == ["Footnotes", "The Library of Liberal Arts"], h_texts(P[6])
    assert len(P[6].all("p", cls="footnote")) == 11
    assert P[7].xpath("//*[@id='pg-footer']"), "licence page not where expected"
    for i in (0, 1, 2, 4, 6, 7):
        book.drop_page(f"{PFX}{i}.htm")

    # ---- Introduction -----------------------------------------------------------------------
    p3 = P[3]
    h = one(p3, "//h:h2[@id='c2']")
    assert text(h) == "INTRODUCTION"
    set_text(h, "Introduction")
    opening = etree.Element(f"{{{XHTML}}}p")
    opening.text = OPENING
    opening.tail = "\n"
    h.addprevious(opening)
    sig = one(p3, "//h:p[@class='right']")
    assert text(sig) == "ALBERT SALOMON"
    set_text(sig, "Albert Salomon")
    place = sig.getnext()
    assert text(place) == "The New School for Social Research July, 1948", text(place)

    # ---- The Enchiridion --------------------------------------------------------------------
    p5 = P[5]
    h = one(p5, "//h:h2[@id='c4']")
    assert text(h) == "THE ENCHIRIDION"
    set_text(h, "The Enchiridion")
    marks = p5.all("a", id_prefix="fnref")
    assert len(marks) == 11, len(marks)
    for a in marks:
        remove(a)
    heads = p5.xpath("//h:h3")
    assert [text(x) for x in heads] == ROMAN, [text(x) for x in heads]
    # The "I" TOC entry points at h3#pgepubid00009; move that anchor up to the h2 so the
    # spoken heading "The Enchiridion" opens Chapter I instead of closing the Introduction.
    assert heads[0].get("id") == "pgepubid00009" and heads[0].getprevious() is h
    del heads[0].attrib["id"]
    h.set("id", "pgepubid00009")
    rep(p5, r"\[the habit of\]", "the habit of")
    rep(p5, r"\[for negligence\]", "for negligence")
    rep(p5, r"\[and so do\]", "and so do")
    rep(p5, r"Who’er yields properly", "Whoe’er yields properly")
    assert "[" not in text(p5.body()) and "]" not in text(p5.body())

    # ---- table of contents ------------------------------------------------------------------
    titles = {"INTRODUCTION": "Introduction", "THE ENCHIRIDION": None}
    for r in ROMAN:
        titles["XXIX[2]" if r == "XXIX" else r] = f"Chapter {r}"
    seen = set()

    def retitle(t):
        if t in titles:
            seen.add(t)
            return titles[t]
        assert "GUTENBERG" in t.upper(), f"unexpected TOC entry {t!r}"
        return t
    book.retitle(retitle)
    assert seen == set(titles), set(titles) - seen
