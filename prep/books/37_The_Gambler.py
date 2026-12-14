"""The Gambler — Fyodor Dostoevsky, tr. C. J. Hogarth (Project Gutenberg #2197).

Spine: wrap0000 (cover image), h-0 (PG header, title page "The Gambler / by Fyodor Dostoyevsky /
Translated by C. J. Hogarth", Contents table), h-1 ... h-17 (Chapters I-XVII, each a
div.chapter whose h2 is the bare numeral), h-18 (PG licence).

The Gutenberg text is clean: no page numbers, foreign scripts or editorial numbering; a dictionary
pass over every unusual word found only Russian names, the French and German the characters
speak, British spellings and Hogarth's own forms (utchitel, laidak, Ja wo-o-ohl). Changes (see
POLICY.md):
  * Opening: drops h-0 (PG header, title page, Contents) and puts one clean opening paragraph
    "The Gambler. By Fyodor Dostoevsky. Translated by C. J. Hogarth." at the top of Chapter I
    (inside div#pgepubid00002, the chapter's TOC anchor).
  * Chapter headings: the bare numerals "I" ... "XVII" (a bare "I" is read as the pronoun)
    become "Chapter I" ... "Chapter XVII", keeping their <a id="chapNN"> anchors.
  * Footnotes: deletes Hogarth's four p.footnote glosses and their [n] marker links:
    "Dear little Grandmother." (for 'La Baboulenka', Ch. I), "The Russian form of “Mind your own
    business.”" (Ch. XII), "Translated literally—The Great Poulterer." (Ch. XII) and "Rascal"
    (for "laidak", Ch. XIII). The full stop stranded after the first marker
    ("Baboulenka’?[1].") is dropped.
  * All-caps: Polina's small-caps signature "POLINA." (Ch. VII) -> "Polina."; the capitalised
    emphasis words ARE (Ch. IV), GO, MY (Ch. VII), ALL, NOW (Ch. VIII), TWO (Ch. X), YOUR (Ch. XII), MUST
    (Ch. XIV) written in normal case ("Ah! NOW I can" -> "Ah! Now I can").
  * Typos: "in, view of the circumstance" -> "in view of the circumstance" (Ch. XIII);
    "hand over to, his son" -> "hand over to his son" and
    "he bursts, into tears" -> "he bursts into tears" (both Ch. IV).
  * End: drops the PG licence page h-18.
  * Chapter titles: Chapter I ... Chapter XVII.
"""
import re
from lxml import etree
from epubtools import XHTML, remove, set_text, sub, text

PFX = "2197-h-"
OPENING = "The Gambler. By Fyodor Dostoevsky. Translated by C. J. Hogarth."
ROMAN = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII", "XIII",
         "XIV", "XV", "XVI", "XVII"]


def rep(page, pattern, repl, n=1, flags=0):
    """Regex replacement inside one page's body that must hit exactly n times."""
    k = sub(page.body(), pattern, repl, flags)
    assert k == n, f"{page.name}: {pattern!r} matched {k} times, expected {n}"


def one(page, q):
    hits = page.xpath(q)
    assert len(hits) == 1, f"{page.name}: {q} matched {len(hits)}"
    return hits[0]


def fix(book):
    pg = lambda n: book.page(f"{PFX}{n}.htm")

    # ---- opening: drop h-0 (PG header, title page, Contents) ------------------------------------
    h0 = pg(0)
    t0 = text(h0.body())
    assert h0.xpath("//*[@id='pg-header']") and "Contents" in t0 and "Translated by C. J. Hogarth" in t0
    assert not [p for p in h0.xpath("//h:p | //h:div[not(*)]") if len(text(p)) > 400]
    assert not h0.xpath("//*[@class='chapter']")
    book.drop_page(f"{PFX}0.htm")

    # ---- chapter headings ------------------------------------------------------------------------
    for i, r in enumerate(ROMAN, 1):
        p = pg(i)
        div = one(p, "//h:div[@class='chapter']")
        h = one(p, "//h:h2")
        assert h.getparent() is div and text(h) == r, (p.name, text(h))
        a = one(p, f"//h:h2/h:a[@id='chap{i:02d}']")
        assert not text(a) and a.tail.strip() == r
        a.tail = f"Chapter {r}"
        if i == 1:
            assert div.get("id") == "pgepubid00002"
            el = etree.Element(f"{{{XHTML}}}p")
            el.text = OPENING
            el.tail = "\n\n"
            h.addprevious(el)

    # ---- footnotes -------------------------------------------------------------------------------
    notes = {1: [("1", "Dear little Grandmother.")],
             12: [("2", "The Russian form of “Mind your own business.”"),
                  ("3", "Translated literally—The Great Poulterer.")],
             13: [("4", "Rascal")]}
    for n, items in notes.items():
        p = pg(n)
        fns = p.all("p", cls="footnote")
        assert len(fns) == len(items), (p.name, [text(x) for x in fns])
        for (k, body), fn in zip(items, fns):
            assert text(fn) == f"[{k}] {body}", (p.name, text(fn))
            remove(fn)
            mark = one(p, f"//h:a[@id='fnref-{k}']")
            assert text(mark) == f"[{k}]"
            remove(mark)
    rep(pg(1), r"Baboulenka’\?\.", "Baboulenka’?")
    for p in book.pages():
        assert not p.all("p", cls="footnote") and not p.xpath("//h:sup"), p.name
        assert not re.search(r"\[\d+\]", text(p.body())), p.name

    # ---- all-caps --------------------------------------------------------------------------------
    sig = one(pg(7), "//h:p[@class='right']")
    assert text(sig) == "POLINA."
    set_text(sig, "Polina.")
    rep(pg(4), r"things\s+ARE\s+done", "things are done")
    rep(pg(7), r"should not\s+GO\s+out", "should not go out")
    rep(pg(7), r"on\s+MY\s+behalf", "on my behalf")
    rep(pg(8), r"that\s+ALL\s+travelling", "that all travelling")
    rep(pg(8), r"Ah!\s+NOW\s+I\s+can", "Ah! Now I can")
    rep(pg(10), r"stake\s+TWO\s+golden", "stake two golden")
    rep(pg(12), r"it\s+was\s+YOUR\s+fault", "it was your fault")
    rep(pg(14), r"you\s+MUST\s+do\s+so", "you must do so")

    # ---- typos -----------------------------------------------------------------------------------
    rep(pg(13), r"In\s+fact,\s+in,\s+view\s+of", "In fact, in view of")
    rep(pg(4), r"hand\s+over\s+to,\s+his\s+son", "hand over to his son")
    rep(pg(4), r"he\s+bursts,\s+into\s+tears", "he bursts into tears")

    # ---- end: licence ----------------------------------------------------------------------------
    lic = pg(18)
    assert lic.xpath("//*[@id='pg-footer']") and not lic.xpath("//*[@class='chapter']")
    book.drop_page(f"{PFX}18.htm")

    # ---- table of contents -----------------------------------------------------------------------
    assert [t for s, t in book.toc_titles()] == ROMAN, book.toc_titles()
    book.retitle({r: f"Chapter {r}" for r in ROMAN})
    assert [t for s, t in book.toc_titles()] == [f"Chapter {r}" for r in ROMAN]
    for src, t in book.toc_titles():
        f, _, aid = src.partition("#")
        assert book.page(f).xpath(f"//*[@id='{aid}']"), (src, t)
