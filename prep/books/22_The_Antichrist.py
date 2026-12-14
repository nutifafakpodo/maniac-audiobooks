"""The Antichrist — Friedrich Nietzsche, tr. H. L. Mencken (Project Gutenberg #19322,
Knopf "Borzoi Pocket Books" edition, 1923/1924, of the 1918 translation, with Mencken's Introduction).

The whole book sits on two spine pages: h-0 (PG header, series page, title page, imprint, CONTENTS,
Introduction, Preface and sections 1-38) and h-1 (sections 39-62, "THE END", transcriber's notes).
h-2 is the PG licence.

What this does (see POLICY.md):
  * Opening: deletes everything in h-0 before the INTRODUCTION heading: the PG header, the
    "THE ANTICHRIST" half-title, the "BORZOI POCKET BOOKS" series notice, the title page
    ("by F. W. NIETZSCHE / Translated from the German with an introduction by H. L. MENCKEN /
    New York ALFRED A. KNOPF" with the publisher's logo), the imprint (copyright, printing dates,
    printer and paper maker, "MANUFACTURED IN THE UNITED STATES OF AMERICA.") and the CONTENTS
    list with page numbers. One clean opening paragraph is put before the Introduction heading
    (the Introduction's TOC anchor moves from the heading to this paragraph, so it opens the
    Introduction chapter).
  * Keeps H. L. Mencken's Introduction whole (about 6,000 words of readable prose about
    Nietzsche, the book and its reception, ending with his note on the translation). Its heading
    is put in normal case; in the table of Nietzsche's planned volumes "Vol." is written
    "Volume" so it is not read as "vol".
  * Keeps Nietzsche's Preface; heading in normal case.
  * Footnotes: deletes the 30 footnote markers ([1]-[30], one sat in "burn"?[29] and broke the
    paragraph in two in Maniac's dump) and the 30 footnote bodies (Mencken's notes: glosses such
    as "The lowest of the Hindu castes.", Bible verse references such as "John iv, 22.", notes on
    the German text such as "So in the text..." and "The word training is in English in the
    text."). Nietzsche's own parenthetical Bible citations in section 45, e.g. "(Mark ix, 42)",
    are part of his text and are kept.
  * The heading "THE ANTICHRIST" over section 1 is put in normal case and opens Section 1 (the
    TOC anchor of section 1 moves from its h3 to this h2, directly above it); its TOC parent entry
    is removed so the book title is not put in front of "Section 1". The sections' own numbering
    (1.-62.) is Nietzsche's and stays as the spoken heading of each section.
  * Typos fixed: "noisesome" -> "noisome" (17), "vizualizes" -> "visualizes" (25),
    "dilletantism" -> "dilettantism" (58).
  * End: "THE END" in normal case; the PG "Transcriber's Notes" box (about the cover art) and
    the licence page h-2 are dropped.
  * Chapter titles: Introduction, Preface, Section 1 ... Section 62. The TOC entries of the title
    page and CONTENTS are removed.
"""
import re
from lxml import etree
from epubtools import XHTML, local, remove, set_text, sub, text

OPENING = "The Antichrist. By Friedrich Nietzsche. Translated by H. L. Mencken."
PFX = "19322-h-"


def rep(page, pattern, repl, n=1, flags=0):
    """Regex replacement inside one page's body that must hit exactly n times."""
    k = sub(page.body(), pattern, repl, flags)
    assert k == n, f"{page.name}: {pattern!r} matched {k} times, expected {n}"


def one(page, q):
    hits = page.xpath(q)
    assert len(hits) == 1, f"{page.name}: {q} matched {len(hits)}"
    return hits[0]


def heading_text(el, s):
    """Set a heading's text but keep its empty page-number span and anchors (page-list targets)."""
    assert all(not text(c) for c in el), text(el)
    el.text = None
    for c in el:
        c.tail = None
    if len(el):
        el[-1].tail = s
    else:
        el.text = s


def fix(book):
    h0, h1 = book.page(f"{PFX}0.htm"), book.page(f"{PFX}1.htm")

    # ---- front matter (start of h-0) -------------------------------------------------------
    intro = one(h0, "//h:h2[@id='pgepubid00002']")
    assert text(intro) == "INTRODUCTION", text(intro)
    body = h0.body()
    assert intro.getparent() is body
    front = []
    for el in body:
        if el is intro:
            break
        front.append(el)
    assert [local(e) for e in front] == [
        "header", "div", "div", "hr", "div", "p", "hr", "h1", "p", "p", "p", "p", "hr",
        "p", "p", "p", "p", "hr", "h2", "ul"], [local(e) for e in front]
    ft = " | ".join(text(e) for e in front)
    for s in ("BORZOI POCKET BOOKS", "F. W. NIETZSCHE", "ALFRED A. KNOPF",
              "COPYRIGHT, 1918", "MANUFACTURED IN THE UNITED STATES OF AMERICA.", "CONTENTS"):
        assert s in ft, s
    assert front[0].get("id") == "pg-header"
    for e in front:
        remove(e)

    # ---- Introduction -----------------------------------------------------------------------
    heading_text(intro, "Introduction")
    opening = etree.Element(f"{{{XHTML}}}p")
    opening.text = OPENING
    opening.tail = "\n"
    intro.addprevious(opening)
    # The "INTRODUCTION" TOC entry points at h2#pgepubid00002; move that id to the opening
    # paragraph so it starts the Introduction chapter instead of making an "Opening" chapter.
    del intro.attrib["id"]
    opening.set("id", "pgepubid00002")
    vols = [td for td in h0.xpath("//h:table//h:td") if text(td) == "Vol."]
    assert len(vols) == 4, len(vols)
    for td in vols:
        set_text(td, "Volume")

    # ---- Preface ----------------------------------------------------------------------------
    pref = one(h0, "//h:h2[@id='pgepubid00033']")
    assert text(pref) == "PREFACE", text(pref)
    heading_text(pref, "Preface")

    # ---- "THE ANTICHRIST" heading over section 1 ----------------------------------------------
    h = one(h0, "//h:h2[@id='pgepubid00037']")
    assert text(h) == "THE ANTICHRIST"
    heading_text(h, "The Antichrist")
    s1 = one(h0, "//h:h3[@id='pgepubid00039']")
    assert text(s1) == "1." and s1.getprevious() is h
    del s1.attrib["id"]
    h.set("id", "pgepubid00039")

    # ---- footnotes ------------------------------------------------------------------------
    marks = h0.all("a", cls="fnanchor") + h1.all("a", cls="fnanchor")
    assert len(marks) == 30, len(marks)
    targets = h0.all("a", id_prefix="FNanchor_") + h1.all("a", id_prefix="FNanchor_")
    assert len(targets) == 30, len(targets)
    notes = h0.all("div", cls="footnote") + h1.all("div", cls="footnote")
    assert len(notes) == 30, len(notes)
    for el in marks + targets + notes:
        remove(el)
    for p in (h0, h1):
        t = text(p.body())
        assert "[" not in t and "]" not in t, p.name

    # ---- typos ------------------------------------------------------------------------------
    rep(h0, r"\bnoisesome\b", "noisome")
    rep(h0, r"\bvizualizes\b", "visualizes")
    rep(h1, r"\bdilletantism\b", "dilettantism")

    # ---- end of book ----------------------------------------------------------------------
    end = [p for p in h1.all("p") if text(p) == "THE END"]
    assert len(end) == 1
    set_text(end[0], "The End")
    tn = [d for d in h1.all("div") if text(d).startswith("Transcriber’s Notes") and "cover art" in text(d)]
    assert len(tn) == 1, [text(d)[:40] for d in tn]
    remove(tn[0])
    lic = book.page(f"{PFX}2.htm")
    assert lic.xpath("//*[@id='pg-footer']"), "licence page not where expected"
    book.drop_page(f"{PFX}2.htm")

    # ---- table of contents ------------------------------------------------------------------
    titles = {"THE ANTICHRIST": None, "CONTENTS": None,
              "INTRODUCTION": "Introduction", "PREFACE": "Preface"}
    for n in range(1, 63):
        titles[f"{n}."] = f"Section {n}"
    seen = set()

    def retitle(t):
        if t in titles:
            seen.add(t)
            return titles[t]
        assert re.fullmatch(r"Page \d+", t) or "GUTENBERG" in t.upper(), f"unexpected TOC entry {t!r}"
        return t
    book.retitle(retitle)
    assert seen == set(titles), set(titles) - seen
