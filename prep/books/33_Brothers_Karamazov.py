"""The Brothers Karamazov — Fyodor Dostoevsky, tr. Constance Garnett (Project Gutenberg #28054).

Spine: wrap0000 (cover), h-0 (PG header, title page "The Brothers Karamazov / Translated from
the Russian of / Fyodor Dostoyevsky / by Constance Garnett / The Lowell Press / New York", and
the Contents table), h-1, h-26, h-44, h-66 (heading-only pages: "PART I" + "Book I. The History
Of A Family", "PART II" + "Book IV. Lacerations", "PART III" + "Book VII. Alyosha", "PART IV" +
"Book X. The Boys"), h-2 ... h-100 (the chapters; every other Book heading, and "EPILOGUE",
sits in its own div.chapter at the top of the page of that Book's Chapter I),
h-101 (FOOTNOTES: Garnett's nine footnotes, a stray "<" and the PG Transcriber's Notes box
about the cover art), h-102 (PG licence).

This PG edition has no author's preface ("From the Author") and no dedication or epigraph;
nothing of that kind is dropped here. The text is clean: no page numbers, no foreign scripts.
A dictionary pass over every unusual word found only Russian names, French, Latin, German and
Polish phrases spoken by the characters, archaic Biblical forms, American spellings and
deliberate forms ("Sne-gi-ryov", "be-ne-ficial", "l-lying", "suverin", "Troo-roo-roo"), plus
the two misprints fixed below. Changes (see POLICY.md):
  * Opening: drops h-0 (PG header, the title page with the Lowell Press imprint, and the
    Contents table) and puts one clean opening paragraph at the top of Book I, Chapter I
    (inside div#pgepubid00004, the chapter's TOC anchor):
    "The Brothers Karamazov. By Fyodor Dostoevsky. Translated by Constance Garnett."
  * Drops the four heading-only pages and moves their two headings to the top of the next
    page, inside the div of that Book's Chapter I (its TOC anchor): "Part I" + "Book I. The
    History of a Family" to h-2 (after the opening paragraph), "Part II" + "Book IV.
    Lacerations" to h-27, "Part III" + "Book VII. Alyosha" to h-45, "Part IV" + "Book X. The
    Boys" to h-67. Otherwise Maniac folds each tiny page into the chapter title ("PART II —
    Book IV. Lacerations — Chapter I. Father Ferapont").
  * Headings in normal case: "PART I" ... "PART IV" -> "Part I" ... "Part IV", "EPILOGUE" ->
    "Epilogue". Book headings and chapter subtitles in title case with lower-case small
    words ("Book I. The History Of A Family" -> "Book I. The History of a Family", "A Young
    Man Bent On A Career" -> "A Young Man Bent on a Career"); "Chapter I." lines unchanged;
    the trailing full stop of "The Galloping Troika. The End Of The Prosecutor’s Speech." is
    dropped.
  * Footnotes: deletes the nine "[n]" markers (a#fnref-1 ... a#fnref-9, in sup) and drops the
    FOOTNOTES page h-101. The notes are Garnett's glosses: "In Russian, 'silen.'", "A
    proverbial expression in Russia.", "Grushenka.", "i.e. setter dog.", the Decabrist note
    ("—TRANSLATOR'S NOTE."), the canticle note, "i.e. a chime of bells.", the "long nose"
    note and "Gogol is meant.". The same page holds a stray "<" (div.pg_body_wrapper) and the
    PG Transcriber's Notes box ("New original cover art included with this eBook is granted
    to the public domain."), which go with it.
  * ALL CAPS in normal case: the letter signatures "—LISE." (twice, Book III ch. XI, h-25) ->
    "—Lise.", "K. HOHLAKOV." (h-57) -> "K. Hohlakov.", "D. KARAMAZOV." and the salutation
    "FATAL KATYA:" (h-80) -> "D. Karamazov.", "Fatal Katya:" (these were small capitals,
    <small>, which Maniac reads as capitals); the section heading "BIOGRAPHICAL NOTES"
    (Book VI ch. I, h-41) -> "Biographical Notes"; "THE END" (h-100) -> "The End".
  * Words broken at a line end in the printed book and left as "hyphen + space" (33 places,
    e.g. "over‐ scrupulously", "To- morrow", "Good- by", "dining‐ room", "re‐al‐ i‐ty"):
    the space is removed ("over‐scrupulously", "To-morrow", "Good-by", "re‐al‐i‐ty").
  * The 245 hyphens typed as U+2010 (‐) in the first books ("to‐day", "half‐brother",
    "good‐humored") are written as plain hyphens, like the rest of the book.
  * Misprints: "Protr Ilyitch intervened" -> "Pyotr Ilyitch intervened" (h-53); "He did
    Dernidov, the merchant" -> "He did Demidov, the merchant" (h-22, rn read for m).
  * Scripture references in Zossima's story (h-42) read as words: "the Gospel of St. John,
    chapter xii. verse 24:" -> "chapter twelve, verse 24:"; "the Epistle to the Hebrews,
    chapter x. verse 31." -> "chapter ten, verse 31." (lower-case roman numerals are spelt
    out letter by letter).
  * The æ ligature written "ae": Æsop (6) -> Aesop, Cæsar/Cæsars (6) -> Caesar/Caesars.
    (Œ/œ in Œcumenical, Phœbus, chef-d'œuvre are handled by prep's generic fixes.)
    "ï"/"ü" in Païssy, Miüsov, Adelaïda, naïve etc. are kept.
  * End: drops h-101 (footnotes, stray "<", transcriber's note) and the licence page h-102.
  * Kept: the bracketed "[Then followed the anecdote about Captain Snegiryov.]" in the
    prosecutor's speech (Book XII ch. VII) is the narrator's own; Zossima's section headings "(a)" ...
    "(i)" are Dostoevsky's.
  * Chapter titles: "Book I, Chapter I: Fyodor Pavlovitch Karamazov" ... "Book XII, Chapter
    XIV: The Peasants Stand Firm", "Epilogue, Chapter I: Plans for Mitya’s Escape" ...
    "Epilogue, Chapter III: Ilusha’s Funeral. The Speech at the Stone" (96 chapters). On a
    page that starts with a Book or Epilogue heading, the first TOC entry (the top of the
    page) is kept and given the chapter's title; the other entries for that page are removed.
    The TOC entries of the title page, Contents, Part pages, FOOTNOTES and licence go with
    their dropped pages. Chapter subtitles in title case, as in the text; no trailing stops.
"""
import re
from lxml import etree
from epubtools import XHTML, local, remove, set_text, sub, text, titlecase, unwrap

PFX = "28054-h-"
OPENING = "The Brothers Karamazov. By Fyodor Dostoevsky. Translated by Constance Garnett."
ROMAN = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII", "XIII", "XIV"]
# chapters per Book (and Epilogue), for the final check
CHAPTERS = {"I": 5, "II": 8, "III": 11, "IV": 7, "V": 7, "VI": 3, "VII": 4, "VIII": 8,
            "IX": 9, "X": 7, "XI": 10, "XII": 14, "Epilogue": 3}
# heading-only page -> (part, book heading, page of the Book's Chapter I, its div id, its heading)
HEADING_PAGES = {
    1: ("I", "Book I. The History Of A Family", 2, "pgepubid00004", "Chapter I. Fyodor Pavlovitch Karamazov"),
    26: ("II", "Book IV. Lacerations", 27, "pgepubid00032", "Chapter I. Father Ferapont"),
    44: ("III", "Book VII. Alyosha", 45, "pgepubid00053", "Chapter I. The Breath Of Corruption"),
    66: ("IV", "Book X. The Boys", 67, "pgepubid00078", "Chapter I. Kolya Krassotkin"),
}
FOOTNOTE_PAGES = [17, 20, 33, 40, 42, 45, 73, 82, 89]


def rep(page, pattern, repl, n=1, flags=0):
    """Regex replacement inside one page's body that must hit exactly n times."""
    k = sub(page.body(), pattern, repl, flags)
    assert k == n, f"{page.name}: {pattern!r} matched {k} times, expected {n}"


def one(page, q):
    hits = page.xpath(q)
    assert len(hits) == 1, f"{page.name}: {q} matched {len(hits)}"
    return hits[0]


def heading_text(el, s):
    """Set a heading's text but keep its empty <a id> anchor."""
    assert all(not text(c) for c in el), text(el)
    el.text = None
    for c in el:
        c.tail = None
    if len(el):
        el[-1].tail = s
    else:
        el.text = s


def new(tag, s, tail="\n\n"):
    el = etree.Element(f"{{{XHTML}}}{tag}")
    el.text = s
    el.tail = tail
    return el


def fix(book):
    pg = lambda n: book.page(f"{PFX}{n}.htm")

    # ---- opening: drop h-0 (PG header, title page, Contents) -----------------------------------
    h0 = pg(0)
    t0 = text(h0.body())
    assert h0.xpath("//*[@id='pg-header']") and "by Constance Garnett" in t0 and "The Lowell Press" in t0
    assert [text(x) for x in h0.xpath("//h:h2[not(@id='pg-header-heading')]")] == ["Contents"]
    assert not [p for p in h0.all("p") if len(text(p)) > 200]
    book.drop_page(f"{PFX}0.htm")

    # ---- heading-only Part pages -> top of the Book's Chapter I on the next page -------------
    for n, (part, booktitle, nxt, aid, chap) in HEADING_PAGES.items():
        hp = pg(n)
        assert [text(x) for x in hp.xpath("//h:h2")] == [f"PART {part}", booktitle], hp.name
        assert not hp.xpath("//h:p") and text(hp.body()) == f"PART {part} {booktitle}", hp.name
        book.drop_page(f"{PFX}{n}.htm")
        np_ = pg(nxt)
        div = one(np_, f"//h:div[@id='{aid}']")
        ch = one(np_, "//h:h2")
        assert text(ch) == chap and ch.getparent() is div, (np_.name, text(ch))
        if n == 1:
            ch.addprevious(new("p", OPENING))
        ch.addprevious(new("h2", f"Part {part}"))
        ch.addprevious(new("h2", booktitle))   # title-cased below

    # ---- headings: normal case / title case ---------------------------------------------------
    n_book = n_chap = 0
    for p in book.pages():
        for hh in p.xpath("//h:h2"):
            t = text(hh)
            if re.fullmatch(r"PART [IV]+", t):
                heading_text(hh, "Part " + t.split()[1])
            elif t == "EPILOGUE":
                heading_text(hh, "Epilogue")
            elif re.fullmatch(r"Part [IV]+", t) and not len(hh):
                pass                                    # moved above
            elif re.fullmatch(r"Book [IVX]+\. .+", t):
                if len(hh):
                    heading_text(hh, titlecase(t))
                else:
                    hh.text = titlecase(t)
                n_book += 1
            elif (hh.get("id") or "").startswith("pg-") or t == "FOOTNOTES":
                pass
            else:
                m = re.fullmatch(r"Chapter [IVX]+\. (.+)", t)
                assert m, (p.name, t)
                br = [c for c in hh if local(c) == "br"]
                assert len(br) == 1 and " ".join(br[0].tail.split()) == m.group(1), (p.name, t)
                br[0].tail = "\n" + titlecase(m.group(1).rstrip("."))
                n_chap += 1
    assert (n_book, n_chap) == (12, 96), (n_book, n_chap)

    # ---- footnote markers and the FOOTNOTES page (h-101) ---------------------------------------
    for n in FOOTNOTE_PAGES:
        p = pg(n)
        marks = p.all("a", id_prefix="fnref-")
        assert len(marks) == 1 and re.fullmatch(r"\[\d\]", text(marks[0])), (p.name, [text(m) for m in marks])
        assert local(marks[0][0]) == "sup"
        remove(marks[0])
    for p in book.pages():
        assert not p.all("a", id_prefix="fnref-") and not p.xpath("//h:sup"), p.name
    h101 = pg(101)
    fns = h101.all("p", cls="footnote")
    assert len(fns) == 9 and text(fns[2]) == "[3] Grushenka." and text(fns[8]) == "[9] Gogol is meant."
    assert text(one(h101, "//h:h2")) == "FOOTNOTES"
    t101 = text(h101.body())
    assert t101.endswith("Transcriber’s Notes New original cover art included with this eBook is granted to the public domain."), t101[-200:]
    assert len(t101) < 1500
    book.drop_page(f"{PFX}101.htm")

    # ---- licence (h-102) ----------------------------------------------------------------------
    assert pg(102).xpath("//*[@id='pg-footer']")
    book.drop_page(f"{PFX}102.htm")

    # ---- ALL CAPS and small capitals ----------------------------------------------------------
    rep(pg(25), r"—LISE\.", "—Lise.", n=2)
    smalls = {57: ["OHLAKOV"], 80: ["ATAL", "ATYA", "ARAMAZOV"]}
    for n, want in smalls.items():
        p = pg(n)
        sm = p.xpath("//h:small")
        assert [s.text for s in sm] == want, (p.name, [s.text for s in sm])
        for s in sm:
            s.text = s.text.lower()
            unwrap(s)
    assert "K. Hohlakov." in [text(x) for x in pg(57).all("p")]
    t80 = [text(x) for x in pg(80).all("p")]
    assert any(x.startswith("Fatal Katya: To-morrow I will get the money") for x in t80)
    assert "Your slave and enemy, D. Karamazov." in t80
    set_text(one(pg(41), "//h:p[normalize-space(.)='BIOGRAPHICAL NOTES']"), "Biographical Notes")
    set_text(one(pg(100), "//h:p[normalize-space(.)='THE END']"), "The End")

    # ---- broken hyphenation and U+2010 hyphens -----------------------------------------------
    k = sum(sub(p.body(), r"(\w[-‐])\s+(?=[a-z])", r"\1") for p in book.pages())
    assert k == 33, k
    k = sum(sub(p.body(), "‐", "-") for p in book.pages())
    assert k == 245, k

    # ---- misprints ----------------------------------------------------------------------------
    rep(pg(53), r"\bProtr Ilyitch intervened", "Pyotr Ilyitch intervened")
    rep(pg(22), r"\bDernidov, the merchant", "Demidov, the merchant")

    # ---- scripture references ------------------------------------------------------------------
    rep(pg(42), r"St\. John, chapter xii\.\s+verse 24:", "St. John, chapter twelve, verse 24:")
    rep(pg(42), r"Hebrews, chapter x\.\s+verse 31\.", "Hebrews, chapter ten, verse 31.")

    # ---- æ ligature ----------------------------------------------------------------------------
    rep(pg(14), r"Æsop", "Aesop")
    rep(pg(23), r"Æsop", "Aesop", n=3)
    rep(pg(85), r"Æsop", "Aesop", n=2)
    rep(pg(38), r"Cæsar", "Caesar", n=5)
    rep(pg(77), r"Cæsar", "Caesar")
    for p in book.pages():
        t = text(p.body())
        assert "æ" not in t and "Æ" not in t, p.name

    # ---- table of contents -------------------------------------------------------------------
    # Group the remaining entries by page; keep the first entry of each page and give it the
    # title of the page's "Chapter N. ..." entry, prefixed with the current Book (or Epilogue).
    entries = book.toc_titles()
    cur = "I"
    plan, pages_seen, chap_of_page = {}, [], {}
    moved = {f"{PFX}{nxt}.htm": b.split(".")[0].split()[1] for _, b, nxt, _, _ in HEADING_PAGES.values()}
    for src, t in entries:
        f = src.split("#")[0]
        for frag, b in moved.items():
            if frag in f:
                cur = b      # its Book heading's TOC entry went with the dropped heading page
        m = re.fullmatch(r"Book ([IVX]+)\. .+", t)
        if m:
            cur = m.group(1)
        elif t == "EPILOGUE":
            cur = "Epilogue"
        elif re.fullmatch(r"PART [IV]+", t):
            pass
        else:
            m = re.fullmatch(r"Chapter ([IVX]+)\. (.+)", t)
            assert m, (src, t)
            assert f not in chap_of_page, (src, t)
            label = f"Book {cur}" if cur != "Epilogue" else "Epilogue"
            chap_of_page[f] = f"{label}, Chapter {m.group(1)}: {titlecase(m.group(2)).rstrip('.')}"
        if f not in pages_seen:
            pages_seen.append(f)
            plan[src] = f
        else:
            plan[src] = None
    assert set(chap_of_page) == set(pages_seen), set(pages_seen) ^ set(chap_of_page)

    def fn(src, t):
        assert src in plan, f"unexpected TOC entry {src} {t!r}"
        f = plan[src]
        return None if f is None else chap_of_page[f]
    book._edit_toc(fn)

    final = [t for s, t in book.toc_titles()]
    assert len(final) == sum(CHAPTERS.values()), len(final)
    want = []
    for b, k in CHAPTERS.items():
        label = f"Book {b}" if b != "Epilogue" else "Epilogue"
        want += [f"{label}, Chapter {r}" for r in ROMAN[:k]]
    assert [t.split(":")[0] for t in final] == want, final
    for src, t in book.toc_titles():
        f, _, aid = src.partition("#")
        assert book.page(f).xpath(f"//*[@id='{aid}']"), (src, t)
        assert not t.endswith((".", ",")), t
