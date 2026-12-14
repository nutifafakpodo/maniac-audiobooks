"""White Nights and Other Stories — Fyodor Dostoevsky, tr. Constance Garnett (Project Gutenberg
#36034; Macmillan 1918, "The Novels of Fyodor Dostoevsky", vol. X).

Spine: wrap0000 (cover image), h-0 (PG header, title page, imprint, Contents table, then White
Nights and Notes from Underground Part I, ending with the bare "PART II" heading), h-1 (the Part
II epigraph and Chapters I-X, A Faint Heart), h-2 (end of A Faint Heart, A Christmas Tree and a
Wedding, Polzunkov, A Little Hero), h-3 (end of A Little Hero, Mr. Prohartchin, printer's
colophon, publisher's lists, transcriber's note), h-4 (PG licence). Ebookmaker split the book
into these pages between paragraphs, so nothing is cut mid-sentence. The TOC has only two
entries (the title page and the licence), so Maniac read the whole collection as one
118,000-word chapter. All headings are p.center lines (story titles in capitals, a small-caps
subtitle, then "FIRST NIGHT" / "PART I" / bare roman numerals).

The text itself is clean: no page numbers, foreign scripts or editorial numbering; the PG
transcribers' corrections are already applied (<ins> elements). A dictionary pass over every
unusual word found only Russian names, French phrases spoken by the characters, British and
archaic spellings ("stupified", "irreconcileable", "pretentions") and deliberate drawls
("sus...pic...ion", "go-od"). Changes (see POLICY.md):
  * Opening: deletes the PG header and the title-page block before White Nights ("WHITE NIGHTS
    AND OTHER STORIES", "THE NOVELS OF FYODOR DOSTOEVSKY", "Volume X", "WHITE NIGHTS", "AND
    OTHER STORIES BY FYODOR DOSTOEVSKY", "FROM THE RUSSIAN BY CONSTANCE GARNETT", "NEW YORK THE
    MACMILLAN COMPANY 1918", "Printed in Great Britain", "CONTENTS" and the Contents table with
    page numbers) and puts one opening paragraph "White Nights and Other Stories. By Fyodor
    Dostoevsky. Translated by Constance Garnett." before the White Nights title.
  * Headings in normal case, one short line each: story titles "WHITE NIGHTS" -> "White
    Nights", "NOTES FROM UNDERGROUND" (minus its [1] footnote marker) -> "Notes from
    Underground", "A FAINT HEART", "A CHRISTMAS TREE AND A WEDDING", "POLZUNKOV", "A LITTLE
    HERO", "MR. PROHARTCHIN" likewise; their small-caps subtitles "a sentimental story from the
    diary of a dreamer", "a novel", "a story" (x5) capitalised; "FIRST NIGHT" ... "FOURTH NIGHT",
    "MORNING" -> "First Night" ... "Morning"; "PART I" + "underground" -> one line "Part I:
    Underground"; "PART II" + the small-caps "à propos of the wet snow" that opened the epigraph
    -> "Part II: À Propos of the Wet Snow" (moved from the end of h-0 to the top of h-1, so
    that Part II, Chapter I starts with its heading and epigraph); the bare chapter numerals
    "I" ... "XI" / "I" ... "X" of Notes from Underground (a bare "I" is read as the pronoun) ->
    "Chapter I" ... The sub-heading "Nastenka's History" (Second Night) is kept as it is.
  * Author's note (Notes from Underground): Dostoevsky's own note to the title ("The author of
    the diary and the diary itself are, of course, imaginary ...") was set as a p.footnote after
    the first paragraph of Part I, Chapter I, with its "[1]" back-link and the trailing label
    "—Author's Note." It is moved to just after the "Notes from Underground / A novel" title,
    under a short heading "Author's Note" (the label moved in front), as a normal paragraph.
  * Epigraph (Part II): the Nekrassov poem was a div.poem of inline spans that Maniac read as one
    run-on paragraph together with the part subtitle; it becomes a p.poem with one line per
    <br/>, and its signature "Nekrassov (translated by Juliet Soskice)." -> "Nekrassov." (the
    credit for the English verse is the edition's, as in Notes from the Underground, book 34).
  * White Nights, Morning: the narrator's bracketed aside inside Nastenka's letter ["Oh, if only
    he were you," echoed in my mind. I remembered your words, Nastenka!] is the author's text;
    Maniac dropped it as a bracketed editor's note. The brackets are removed.
  * Closing note of Notes from Underground: "[The notes of this paradoxalist do not end here
    ...]" is Dostoevsky's own; Maniac dropped it as a bracketed editor's note. The brackets are
    removed (italics kept).
  * Typo: Polzunkov "(yes,'Penates,' I remember" -> "(yes, 'Penates,' I remember".
  * End: deletes the back matter of h-3 after Mr. Prohartchin (printer's colophon "Printed in
    Great Britain by Richard Clay & Sons ...", the lists "Novels by Fyodor Dostoevsky / Novels by
    Ivan Turgenev translated by Constance Garnett", "New York, The Macmillan Company", the
    transcriber's note and the cover-art notice) and drops the licence page h-4.
  * The "* * * * *" scene-break lines are left in place (Maniac does not voice them).
  * Table of contents (nav and NCX) rewritten with 31 entries, one per night / chapter / story:
    First Night (White Nights) ... Morning (White Nights); Part I, Chapter I (Notes from
    Underground) ... Part I, Chapter XI (Notes from Underground); Part II, Chapter I (Notes from
    Underground) ... Part II, Chapter X (Notes from Underground); A Faint Heart; A Christmas
    Tree and a Wedding; Polzunkov; A Little Hero; Mr. Prohartchin. The story name goes last
    because Maniac drops every chapter whose title starts with "Notes" as a back-matter notes
    section (it would have deleted the whole of Notes from Underground). The first entry
    starts at the opening paragraph, each Part's Chapter I at the Part heading (Part I's also
    takes the story title and the author's note).
"""
import re
from lxml import etree
from epubtools import NS, XHTML, local, remove, set_text, sub, text

PFX = "2751186608828435120_36034-h-"
OPENING = "White Nights and Other Stories. By Fyodor Dostoevsky. Translated by Constance Garnett."
ROMAN = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI"]
NIGHTS = [("FIRST NIGHT", "First Night"), ("SECOND NIGHT", "Second Night"),
          ("THIRD NIGHT", "Third Night"), ("FOURTH NIGHT", "Fourth Night"), ("MORNING", "Morning")]
# (page, title in source, spoken title, id) for the five one-chapter stories
STORIES = [(1, "A FAINT HEART", "A Faint Heart", "faint-heart"),
           (2, "A CHRISTMAS TREE AND A WEDDING", "A Christmas Tree and a Wedding", "christmas-tree"),
           (2, "POLZUNKOV", "Polzunkov", "polzunkov"),
           (2, "A LITTLE HERO", "A Little Hero", "little-hero"),
           (3, "MR. PROHARTCHIN", "Mr. Prohartchin", "prohartchin")]
NU = "Notes from Underground"


def rep(page, pattern, repl, n=1, flags=0):
    """Regex replacement inside one page's body that must hit exactly n times."""
    k = sub(page.body(), pattern, repl, flags)
    assert k == n, f"{page.name}: {pattern!r} matched {k} times, expected {n}"


def one(hits, what):
    assert len(hits) == 1, f"{what}: {len(hits)} matches"
    return hits[0]


def new(tag, s, **attrs):
    el = etree.Element(f"{{{XHTML}}}{tag}", **attrs)
    el.text = s
    el.tail = "\n\n"
    return el


def centred(page, t):
    """The one p.center-style heading line of page whose text is exactly t."""
    return one([p for p in page.xpath("//h:p") if "center" in (p.get("class") or "").split()
                and text(p) == t], f"{page.name} heading {t!r}")


def heading(p, s, pid=None):
    set_text(p, s)
    if pid:
        p.set("id", pid)


def rewrite_toc(book, entries):
    """Replace the whole TOC (nav and NCX) with entries [(href, title)]."""
    for path in book.nav:
        t = etree.parse(path)
        nav = one(t.getroot().xpath("//h:nav[@*[local-name()='type']='toc']", namespaces=NS), "nav")
        ol = one(nav.xpath("./h:ol", namespaces=NS), "nav ol")
        for c in list(ol):
            ol.remove(c)
        for k, (href, title) in enumerate(entries, 1):
            li = etree.SubElement(ol, f"{{{XHTML}}}li")
            a = etree.SubElement(li, f"{{{XHTML}}}a", href=href, id=f"np-{k}")
            a.text = title
        t.write(path, xml_declaration=True, encoding="utf-8")
    for path in book.ncx:
        t = etree.parse(path)
        N = NS["ncx"]
        navmap = one(t.getroot().xpath("//ncx:navMap", namespaces=NS), "navMap")
        for c in list(navmap):
            navmap.remove(c)
        for k, (href, title) in enumerate(entries, 1):
            np_ = etree.SubElement(navmap, f"{{{N}}}navPoint", id=f"np-{k}", playOrder=str(k))
            lab = etree.SubElement(np_, f"{{{N}}}navLabel")
            etree.SubElement(lab, f"{{{N}}}text").text = title
            etree.SubElement(np_, f"{{{N}}}content", src=href)
        t.write(path, xml_declaration=True, encoding="utf-8")


def fix(book):
    pg = lambda n: book.page(f"{PFX}{n}.htm")
    href = lambda n, pid: f"{PFX}{n}.htm.xhtml#{pid}"
    toc = []

    # ---- opening: PG header, title page, imprint, Contents ------------------------------------
    h0 = pg(0)
    body = h0.body()
    first = centred(h0, "WHITE NIGHTS")
    kids = list(body)
    front = kids[:kids.index(first)]
    ft = [text(e) for e in front]
    assert local(front[0]) == "header" and front[0].get("id") == "pg-header", front[0].tag
    assert ft[1:] == ["", "WHITE NIGHTS AND OTHER STORIES", "THE NOVELS OF FYODOR DOSTOEVSKY",
                      "Volume X", "WHITE NIGHTS", "AND OTHER STORIES BY FYODOR DOSTOEVSKY",
                      "FROM THE RUSSIAN BY CONSTANCE GARNETT", "NEW YORK THE MACMILLAN COMPANY 1918",
                      "Printed in Great Britain", "CONTENTS"] + ft[11:], ft
    assert len(front) == 12 and ft[11].startswith("page White Nights1 Notes from Underground—") \
        and ft[11].endswith("Mr. Prohartchin258"), ft[11:]
    for e in front:
        remove(e)
    first.addprevious(new("p", OPENING, id="wn-opening"))

    # ---- White Nights --------------------------------------------------------------------------
    heading(first, "White Nights")
    sub_ = first.getnext()
    assert text(sub_) == "a sentimental story from the diary of a dreamer", text(sub_)
    heading(sub_, "A sentimental story from the diary of a dreamer")
    for k, (old, new_t) in enumerate(NIGHTS):
        p = centred(h0, old)
        pid = f"wn-night-{k + 1}"
        heading(p, new_t, pid)
        toc.append((href(0, "wn-opening") if k == 0 else href(0, pid), f"{new_t} (White Nights)"))
    assert text(centred(h0, "Nastenka's History")) == "Nastenka's History"
    echo = one([p for p in h0.xpath("//h:p") if text(p).startswith('["Oh, if only he were you,"')],
               "bracketed aside in Nastenka's letter")
    assert len(echo) == 0 and text(echo) == \
        '["Oh, if only he were you," echoed in my mind. I remembered your words, Nastenka!]'
    echo.text = echo.text.strip()[1:-1]

    # ---- Notes from Underground: title, author's note, Part I ---------------------------------
    nt = centred(h0, "NOTES FROM UNDERGROUND[1]")
    heading(nt, NU, "nu-title")
    nov = nt.getnext()
    assert text(nov) == "a novel"
    heading(nov, "A novel")
    p1 = nov.getnext()
    assert text(p1) == "PART I" and text(p1.getnext()) == "underground", text(p1)
    remove(p1.getnext())
    heading(p1, "Part I: Underground")
    note = one(h0.all("p", cls="footnote"), "footnote")
    t = text(note)
    assert t.startswith("[1] The author of the diary and the diary itself are, of course, imaginary.")
    assert t.endswith(" concerning certain events in his life.—Author's Note."), t[-60:]
    remove(note)
    set_text(note, t[len("[1] "):-len("—Author's Note.")])
    note.attrib.pop("class")
    p1.addprevious(new("p", "Author's Note"))
    p1.addprevious(note)
    assert not h0.xpath("//h:sup") and not h0.xpath("//*[contains(@class,'fnanchor')]")
    pts = [p for p in h0.xpath("//h:p") if "center" in (p.get("class") or "").split()
           and re.fullmatch(r"[IVX]+", text(p))]
    assert [text(p) for p in pts] == ROMAN, [text(p) for p in pts]
    for i, p in enumerate(pts):
        pid = f"nu-1-{i + 1}"
        heading(p, f"Chapter {ROMAN[i]}", pid)
        toc.append((href(0, "nu-title") if i == 0 else href(0, pid), f"Part I, Chapter {ROMAN[i]} ({NU})"))

    # ---- Part II: heading (end of h-0), epigraph and chapters (h-1) ----------------------------
    p2 = centred(h0, "PART II")
    assert p2.getnext() is None, "PART II should end page 0"
    heading(p2, "Part II: À Propos of the Wet Snow", "nu-2")
    h1 = pg(1)
    poem = one(h1.all("div", cls="poem"), "Part II epigraph")
    assert poem.getparent() is h1.body() and h1.body().index(poem) == 0
    remove(p2)
    poem.addprevious(p2)      # the Part II heading opens page h-1, with its epigraph
    spans = list(poem)
    assert all(local(s) == "span" for s in spans)
    assert text(spans[0]) == "à propos of the wet snow"
    assert text(spans[-1]) == "Nekrassov (translated by Juliet Soskice)."
    lines = [text(s) for s in spans[1:-1]]
    assert len(lines) == 14 and lines[0] == "When from dark error's subjugation" \
        and lines[-1] == "At memories of foul disgrace.", lines
    ep = new("p", lines[0], **{"class": "poem"})
    for s in lines[1:] + ["Nekrassov."]:
        br = etree.SubElement(ep, f"{{{XHTML}}}br")
        br.tail = "\n" + s
    poem.addprevious(ep)
    remove(poem)
    pts = [p for p in h1.xpath("//h:p") if "center" in (p.get("class") or "").split()
           and re.fullmatch(r"[IVX]+", text(p))]
    assert [text(p) for p in pts] == ROMAN[:10], [text(p) for p in pts]
    for i, p in enumerate(pts):
        pid = f"nu-2-{i + 1}"
        heading(p, f"Chapter {ROMAN[i]}", pid)
        toc.append((href(1, "nu-2") if i == 0 else href(1, pid), f"Part II, Chapter {ROMAN[i]} ({NU})"))
    close = one([p for p in h1.xpath("//h:p") if text(p).startswith("[The notes of this paradoxalist")],
                "closing note")
    assert text(close) == ("[The notes of this paradoxalist do not end here, however. He could not "
                           "refrain from going on with them, but it seems to us that we may stop here.]")
    it = one(list(close), "closing note <i>")
    assert local(it) == "i" and close.text == "[" and it.tail == "]"
    close.text, it.tail = None, None

    # ---- the five one-chapter stories ----------------------------------------------------------
    for n, old, new_t, pid in STORIES:
        p = centred(pg(n), old)
        heading(p, new_t, pid)
        st = p.getnext()
        assert text(st) == "a story", (old, text(st))
        heading(st, "A story")
        toc.append((href(n, pid), new_t))
    rep(pg(2), r"\(yes,'Penates,' I remember", "(yes, 'Penates,' I remember")

    # ---- end: colophon, publisher's lists, transcriber's note; licence page ------------------
    h3 = pg(3)
    body = h3.body()
    last = one([p for p in body if local(p) == "p" and text(p).startswith('"What is it? Give over')],
               "last paragraph of Mr. Prohartchin")
    assert text(last).endswith("What would happen then?\"")
    kids = list(body)
    back = kids[kids.index(last) + 1:]
    bt = " | ".join(text(e) for e in back)
    for s in ("Printed in Great Britain by Richard Clay & Sons", "NOVELS BY FYODOR DOSTOEVSKY",
              "NOVELS BY IVAN TURGENEV", "NEW YORK THE MACMILLAN COMPANY", "Transcriber's Notes:",
              "New original cover art"):
        assert s in bt, s
    assert len(back) == 16 and all(len(text(e)) < 600 for e in back), [text(e)[:40] for e in back]
    for e in back:
        remove(e)
    lic = pg(4)
    assert lic.xpath("//*[@id='pg-footer']")
    book.drop_page(f"{PFX}4.htm")

    # ---- checks ---------------------------------------------------------------------------------
    for p in book.pages():
        b = p.body()
        assert not p.all("p", cls="footnote") and not p.xpath("//h:sup"), p.name
        assert "[" not in text(b) and "]" not in text(b), p.name
        for el in p.xpath("//h:p"):
            assert not re.search(r"\b(?![IVXLC]+\b)[A-Z]{3,}\b", text(el)), (p.name, text(el)[:80])

    # ---- table of contents ----------------------------------------------------------------------
    assert len(toc) == 31, len(toc)
    rewrite_toc(book, toc)
    assert [t for s, t in book.toc_titles()] == [t for s, t in toc]
    for src, t in book.toc_titles():
        f, _, aid = src.partition("#")
        assert len(book.page(f).xpath(f"//*[@id='{aid}']")) == 1, (src, t)
