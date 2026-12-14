"""Notes from the Underground — Fyodor Dostoevsky, tr. Constance Garnett (Project Gutenberg #600).

Spine: wrap0000 (cover image), h-0 (PG header, title page "Notes from the Underground / by Fyodor
Dostoyevsky", Contents table), h-1 (the "NOTES FROM THE UNDERGROUND[*] / A NOVEL" heading and
Dostoevsky's own footnote to the title, the Author's Note), h-2 (the "PART I / Underground"
heading, then Chapter I), h-3 ... h-12 (Part I, Chapters II-XI), h-13 (the "PART II / À Propos of
the Wet Snow" heading and the Nekrasov epigraph), h-14 ... h-23 (Part II, Chapters I-X; h-23 ends
with Dostoevsky's bracketed closing note and a PG "Transcriber's Notes" box), h-24 (PG licence).

The Gutenberg text is clean: no page numbers, foreign scripts, editorial numbering, OCR damage or
paragraphs split by page breaks (a dictionary pass over every unusual word turned up only Russian
names, the French the narrator affects, British spellings and deliberate drawls such as "go-od",
"sa-a-lary", "sus-pic-ion"). Changes (see POLICY.md):
  * Opening: drops h-0 (PG header, title page, Contents table) and puts one clean opening
    paragraph "Notes from the Underground. By Fyodor Dostoevsky. Translated by Constance
    Garnett." at the top of h-1 (inside div#pgepubid00002, the TOC anchor of the Author's Note).
  * Author's Note (h-1): Dostoevsky's own note to the title ("The author of the diary and the
    diary itself are, of course, imaginary ...") was set as a p.footnote under the heading
    "NOTES FROM THE UNDERGROUND[*] A NOVEL". Maniac never read it: its chapter title (then
    "Notes from the Underground — Contents — NOTES ...") starts with "Notes" and is dropped as a
    back-matter "Notes" section. It is now its own chapter: heading "Author’s Note" (the title
    and "A Novel" subtitle are covered by the opening paragraph), the note as a normal paragraph
    without the leading "* " marker and the trailing "—AUTHOR’S NOTE." label.
  * Part headings: "PART I<br/>Underground" -> "Part I: Underground" and "PART II<br/>À Propos
    of the Wet Snow" -> "Part II: À Propos of the Wet Snow" (one spoken line each, anchors kept).
    Each Part's TOC entry opens that part's Chapter I (the separate Chapter I entries are
    removed), so the Part I heading is no longer folded into the chapter title and the Part II
    epigraph page is no longer an 89-word chapter of its own.
  * Epigraph (Part II): the signature "NEKRASSOV (translated by Juliet Soskice)." ->
    "Nekrassov." — small caps written in normal case; the credit for the English verse
    translation is the edition's, not Dostoevsky's. The poem itself is kept.
  * Chapter headings: the bare numerals "I" ... "XI" / "I" ... "X" (a bare "I" is read as the
    pronoun) become "Chapter I" ... , keeping their <a id="chapNN"> anchors.
  * End (h-23): Dostoevsky's closing note "[The notes of this paradoxalist do not end here ...]"
    (set as a bracketed p.footnote, which Maniac drops as an editor's note) is kept as a normal
    paragraph without the brackets. The PG "Transcriber’s Notes" box (cover-art notice) after
    it is removed, and the licence page h-24 is dropped.
  * Chapter titles: Author’s Note; Part I, Chapter I ... Part I, Chapter XI; Part II, Chapter I
    ... Part II, Chapter X.
"""
import re
from lxml import etree
from epubtools import XHTML, local, remove, set_text, text

PFX = "600-h-"
OPENING = "Notes from the Underground. By Fyodor Dostoevsky. Translated by Constance Garnett."
ROMAN = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI"]
# part -> (page of the Part heading, anchor of the Part div, part name, first chapter page, chapters)
PARTS = {"I": (2, 3, "Underground", 2, 11), "II": (13, 15, "À Propos of the Wet Snow", 14, 10)}


def one(page, q):
    hits = page.xpath(q)
    assert len(hits) == 1, f"{page.name}: {q} matched {len(hits)}"
    return hits[0]


def kid(el, q):
    hits = el.xpath(q, namespaces={"h": XHTML})
    assert len(hits) == 1, f"{q} matched {len(hits)}"
    return hits[0]


def pid(n):
    return f"pgepubid{n:05d}"


def anchored_heading(h, anchor_id, s):
    """Set a heading to plain text s, keeping only its empty <a id=anchor_id>."""
    kids = list(h)
    assert kids and local(kids[0]) == "a" and kids[0].get("id") == anchor_id and not text(kids[0]), text(h)
    assert all(local(c) in ("a", "br") for c in kids), [local(c) for c in kids]
    a = kids[0]
    for c in kids[1:]:
        h.remove(c)
    h.text = None
    a.tail = s


def fix(book):
    pg = lambda n: book.page(f"{PFX}{n}.htm")

    # ---- opening: drop h-0 (PG header, title page, Contents) ------------------------------------
    h0 = pg(0)
    t0 = text(h0.body())
    assert h0.xpath("//*[@id='pg-header']") and "Contents" in t0 and "by Fyodor Dostoyevsky" in t0
    assert not h0.xpath("//*[@class='chapter']") and not [p for p in h0.xpath("//h:p") if len(text(p)) > 200]
    book.drop_page(f"{PFX}0.htm")

    # ---- Author's Note (h-1) -------------------------------------------------------------------
    h1 = pg(1)
    div = one(h1, f"//h:div[@id='{pid(2)}']")
    h = one(h1, "//h:h2")
    assert h.getparent() is div and text(h) == "NOTES FROM THE UNDERGROUND[*] A NOVEL", text(h)
    anchored_heading(h, "chap00", "Author’s Note")
    el = etree.Element(f"{{{XHTML}}}p")
    el.text = OPENING
    el.tail = "\n\n"
    h.addprevious(el)
    note = one(h1, "//h:p[@class='footnote']")
    t = text(note)
    assert t.startswith("* The author of the diary and the diary itself are, of course, imaginary.")
    assert t.endswith(" in his life.—AUTHOR’S NOTE."), t[-60:]
    assert len(div.xpath("./h:p", namespaces={"h": XHTML})) == 2  # opening + note, nothing else
    set_text(note, t[2:-len("—AUTHOR’S NOTE.")])
    del note.attrib["class"]

    # ---- Part headings, epigraph and chapter headings ------------------------------------------
    for part, (hp, aid, name, first, count) in PARTS.items():
        p = pg(hp)
        pdiv = one(p, f"//h:div[@id='{pid(aid)}']")
        ph = kid(pdiv, "./h:h2")
        assert text(ph) == f"PART {part} {name}", text(ph)
        anchored_heading(ph, f"part{int(part == 'II') + 1:02d}", f"Part {part}: {name}")
    # Part II epigraph signature
    h13 = pg(13)
    poem = one(h13, "//h:p[@class='poem']")
    assert text(poem).startswith("When from dark error’s subjugation")
    assert text(poem).endswith("At memories of foul disgrace. NEKRASSOV (translated by Juliet Soskice).")
    sm, it = poem[-2], poem[-1]
    assert local(sm) == "small" and sm.text == "EKRASSOV" and local(it) == "i"
    last_br = sm.getprevious()
    assert local(last_br) == "br" and last_br.tail.strip() == "N" and it.tail.strip() == ")."
    poem.remove(sm)
    poem.remove(it)
    last_br.tail = "\nNekrassov.\n"
    assert text(poem).endswith("At memories of foul disgrace. Nekrassov.")
    # Chapter headings "I" -> "Chapter I"
    chap = 1
    for part, (hp, aid, name, first, count) in PARTS.items():
        for i in range(count):
            p = pg(first + i)
            cdiv = one(p, f"//h:div[@id='{pid(aid + 1 + i)}']")
            ch = kid(cdiv, "./h:h2")
            assert text(ch) == ROMAN[i], (p.name, text(ch))
            anchored_heading(ch, f"chap{chap:02d}", f"Chapter {ROMAN[i]}")
            chap += 1

    # ---- end: closing note, transcriber's box, licence ------------------------------------------
    h23 = pg(23)
    close = one(h23, "//h:p[@class='footnote']")
    assert text(close) == ("[The notes of this paradoxalist do not end here, however. He could not "
                           "refrain from going on with them, but it seems to us that we may stop here.]")
    set_text(close, text(close)[1:-1])
    del close.attrib["class"]
    box = [d for d in h23.body() if local(d) == "div" and d.get("class") != "chapter" and len(d)]
    assert len(box) == 1 and text(box[0]).startswith("Transcriber’s Notes New original cover art"), \
        [text(d) for d in box]
    remove(box[0])
    lic = pg(24)
    assert lic.xpath("//*[@id='pg-footer']") and not lic.xpath("//*[@class='chapter']")
    book.drop_page(f"{PFX}24.htm")
    for p in book.pages():
        for hh in p.xpath("//h:h2"):
            assert re.fullmatch(r"Author’s Note|Part I+: .+|Chapter [IVX]+", text(hh)), (p.name, text(hh))
    for p in book.pages():
        assert not p.all("p", cls="footnote") and not p.xpath("//h:small"), p.name
        assert "[" not in text(p.body()) and "*" not in text(p.body()), p.name

    # ---- table of contents ---------------------------------------------------------------------
    titles = {pid(2): "Author’s Note"}
    for part, (hp, aid, name, first, count) in PARTS.items():
        titles[pid(aid)] = f"Part {part}, Chapter I"
        titles[pid(aid + 1)] = None
        for i in range(1, count):
            titles[pid(aid + 1 + i)] = f"Part {part}, Chapter {ROMAN[i]}"
    before = {s.split("#")[1]: t for s, t in book.toc_titles()}
    assert set(before) == set(titles), set(before) ^ set(titles)
    for part, (hp, aid, name, first, count) in PARTS.items():
        assert before[pid(aid)] == f"PART {part} {name}"
        for i in range(count):
            assert before[pid(aid + 1 + i)] == ROMAN[i]
    seen = set()

    def fn(src, t):
        aid = src.split("#")[1]
        seen.add(aid)
        return titles[aid]
    book._edit_toc(fn)  # book.retitle() matches by title only; "I" ... "X" occur in both parts
    assert seen == set(titles)
    want = ["Author’s Note"] + [f"Part I, Chapter {r}" for r in ROMAN] + \
           [f"Part II, Chapter {r}" for r in ROMAN[:10]]
    assert [t for s, t in book.toc_titles()] == want, book.toc_titles()
    for src, t in book.toc_titles():
        f, _, aid = src.partition("#")
        assert book.page(f).xpath(f"//*[@id='{aid}']"), (src, t)
