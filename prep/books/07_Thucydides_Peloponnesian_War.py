"""Thucydides, The History of the Peloponnesian War, tr. Richard Crawley (Project Gutenberg #7142).

The source is very clean: no footnotes, page numbers or Greek. Fixes:
  - title page (h-0) replaced by one opening sentence plus Crawley's one-sentence dedication;
    Gutenberg licence page (h-27) dropped;
  - chapter headings "BOOK I" / "CHAPTER I" written in title case; TOC merged to "Book I, Chapter I";
  - chapter summaries (p.letter): missing "Sixth" (XI), "Obstinancy" typo (XXII), stray space after em dash;
  - the all-caps Argive oath (Book V) in sentence case;
  - the bracketed closing sentence (doubtful text) kept, brackets dropped;
  - "æ" ligature written "ae" (Potidaea, Mycenae), matching "Lacedaemon" etc. elsewhere.
"""
import re
from lxml import etree
from epubtools import XHTML, text, set_text, sub, has_class, titlecase

OPENING = "The History of the Peloponnesian War. By Thucydides. Translated by Richard Crawley."
DEDICATION_SRC = ("With Permission to CONNOP THIRLWALL Historian of Greece This Translation of the Work of His "
                  "Great Predecessor is Respectfully Inscribed by —The Translator—")
DEDICATION = ("With permission, to Connop Thirlwall, historian of Greece, this translation of the work of "
              "his great predecessor is respectfully inscribed by the translator.")
OATH_SRC = ("“I STAND BY THE ALLIANCE AND ITS ARTICLES, JUSTLY, INNOCENTLY, AND SINCERELY, AND I WILL NOT "
            "TRANSGRESS THE SAME IN ANY WAY OR MEANS WHATSOEVER.”")
OATH = ("“I stand by the alliance and its articles, justly, innocently, and sincerely, and I will not "
        "transgress the same in any way or means whatsoever.”")
LAST_SRC = "[When the winter after this summer is over the twenty-first year of this war will be completed. ]"
LAST = "When the winter after this summer is over the twenty-first year of this war will be completed."


def P(s):
    el = etree.Element(f"{{{XHTML}}}p")
    el.text = s
    return el


def fix(book):
    pages = {int(m.group(1)): p for p in book.pages() if (m := re.search(r"_7142-h-(\d+)\.htm", p.name))}
    assert sorted(pages) == list(range(28)), sorted(pages)
    body = [pages[i] for i in range(1, 27)]

    # --- Opening: drop the title page, put one opening sentence + dedication before Book I.
    h0 = pages[0]
    assert [text(e) for e in h0.xpath("//h:h1[@id='pgepubid00000']")] == ["THE HISTORY OF THE PELOPONNESIAN WAR"]
    assert [text(e) for e in h0.xpath("//h:h3[@id='pgepubid00001']")] == ["Translated by Richard Crawley"]
    ded = h0.all("p", cls="center")
    assert len(ded) == 1 and text(ded[0]) == DEDICATION_SRC, [text(d) for d in ded]
    book.drop_page("7142-h-0.htm")
    lic = pages[27]
    assert lic.xpath("//*[@id='pg-footer']"), "licence page not where expected"
    book.drop_page("7142-h-27.htm")

    book1 = pages[1].xpath("//h:div[@id='pgepubid00003']")
    assert len(book1) == 1 and text(book1[0]) == "BOOK I", "Book I division missing"
    book1[0].insert(0, P(DEDICATION))
    book1[0].insert(0, P(OPENING))

    # --- Headings: "BOOK I" -> "Book I", "CHAPTER I" -> "Chapter I".
    n = 0
    for pg in body:
        for h in pg.all("h2"):
            t = text(h)
            assert re.fullmatch(r"(BOOK|CHAPTER) [IVXL]+", t), (pg.name, t)
            set_text(h, titlecase(t))
            n += 1
    assert n == 34, n

    # --- TOC: one entry per chapter, "Book II, Chapter VII".
    toc = [t for _, t in book.toc_titles()]
    new, cur, prev = {}, None, None
    for t in toc:
        m = re.fullmatch(r"(BOOK|CHAPTER) ([IVXL]+)", t or "")
        if not m:
            continue
        if m.group(1) == "BOOK":
            cur = m.group(2)
        else:
            assert cur, "chapter before any book"
            title = f"Book {cur}, Chapter {m.group(2)}"
            if prev and prev.startswith("BOOK"):
                new[prev] = title        # the book entry opens the file; it carries the chapter
                new[t] = None
            else:
                new[t] = title
        prev = t
    assert len(new) == 34, len(new)
    assert set(t for t in toc if t not in new) == set(), [t for t in toc if t not in new]
    book.retitle(lambda t: new.get(t, t))

    # --- Chapter summaries (Crawley's arguments).
    letters = [(i, p) for i, pg in zip(range(1, 27), body) for p in pg.all("p", cls="letter")]
    assert len(letters) == 26 and [i for i, _ in letters] == list(range(1, 27))
    k = sum(sub(p, r"—\s+", "—") for _, p in letters)
    assert k == 3, k
    xi = letters[10][1]
    assert text(xi).startswith("Year of the War—Campaigns of Demosthenes"), text(xi)
    set_text(xi, "Sixth " + text(xi))
    assert sub(letters[21][1], r"\bObstinancy\b", "Obstinacy") == 1

    # --- Argive oath in sentence case.
    hits = [p for p in pages[16].all("p") if text(p) == OATH_SRC]
    assert len(hits) == 1, "oath paragraph not found"
    set_text(hits[0], OATH)

    # --- Closing sentence: keep the words, drop the doubtful-text brackets.
    hits = [p for p in pages[26].all("p") if text(p) == LAST_SRC]
    assert len(hits) == 1, "bracketed closing sentence not found"
    set_text(hits[0], LAST)
    end = [p for p in pages[26].all("p") if text(p) == "THE END"]
    assert len(end) == 1
    set_text(end[0], "The End")

    # --- Ligature.
    k = sum(sub(pg.body(), "æ", "ae") + sub(pg.body(), "Æ", "Ae") for pg in body)
    assert k == 66, k

    book.set_meta(title="The History of the Peloponnesian War", author="Thucydides")
