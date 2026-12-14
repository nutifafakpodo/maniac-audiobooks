"""Crime and Punishment — Fyodor Dostoevsky, tr. Constance Garnett (Project Gutenberg #2554).

Spine: h-0 (PG header, title page "CRIME AND PUNISHMENT / By Fyodor Dostoevsky / Translated By
Constance Garnett", CONTENTS link list), h-1 (Translator's Preface), h-2 (heading-only page:
"CRIME AND PUNISHMENT" half-title and "PART I"), h-3 ... h-41 (the chapters; each later part
heading sits in its own div.chapter at the top of the page of its Chapter I), h-42 (Epilogue I
and II, then an empty PG note box), h-43 (PG licence).

The Gutenberg text is clean: no page numbers, no foreign scripts, no OCR damage found (a
dictionary pass over every unusual word turned up only Russian names, French and German
phrases spoken by the characters, British spellings and deliberate forms such as Polenka's
lisped "bwoken" and Marmeladov's "con-so-la-tion"). Changes (see POLICY.md):
  * Opening: drops h-0 (PG header, the title page and the CONTENTS list) and puts one clean
    opening paragraph at the top of the Translator's Preface (inside div#pgepubid00001, which
    carries the preface's TOC anchor, so it is not a separate chapter).
  * Keeps Constance Garnett's Translator's Preface whole (about 900 words of readable prose on
    Dostoevsky's life); heading in normal case. "Under Nicholas I. (that ..." is written
    "Under Nicholas the First (that ..." so "I." is not read as the pronoun.
  * Drops h-2: the "CRIME AND PUNISHMENT" half-title (the opening paragraph already gives the
    title) and the heading-only "PART I" page, whose heading is moved to the top of Part I,
    Chapter I (inside div#pgepubid00004, its TOC anchor). Otherwise Maniac folds the tiny page
    into the chapter title ("CRIME AND PUNISHMENT — PART I — CHAPTER I").
  * Headings in normal case: "PART II" -> "Part II", "CHAPTER IV" -> "Chapter IV",
    "TRANSLATOR’S PREFACE" -> "Translator’s Preface", "EPILOGUE" -> "Epilogue". The two
    Epilogue sub-headings "I" and "II" become "Chapter I" and "Chapter II" (a bare "I" is read
    as the pronoun).
  * Footnotes: deletes Garnett's three footnotes (p.footnote) and their "[*]" markers:
    "The emancipation of the serfs in 1861 is meant.—TRANSLATOR’S NOTE." (Part II ch. V),
    "A religious sect.—TRANSLATOR’S NOTE." (Part VI ch. II) and "Dostoevsky appears to have
    forgotten that it is after sunset ...—TRANSLATOR." (Part VI ch. VIII).
  * All-caps letter signatures in normal case: "PULCHERIA RASKOLNIKOV." (Part I ch. III) ->
    "Pulcheria Raskolnikov.", "P. LUZHIN." (Part III ch. II) -> "P. Luzhin.". "IOU" stays.
  * The æ ligature written "ae": æsthetic, æsthetics, æsthetically, anæmic (one each).
    "ï" in Svidrigaïlov, Zaraïsk, naïve etc. is kept.
  * End: removes the empty PG note box after Epilogue II (it has only whitespace and a full
    stop) and drops the licence page h-43.
  * Chapter titles: Translator’s Preface; Part I, Chapter I ... Part I, Chapter VII; Part II,
    Chapter I ... Part VI, Chapter VIII; Epilogue, Chapter I; Epilogue, Chapter II. The TOC
    entries of the title page, half-title and Part headings are removed (each Part heading's
    anchor opens that part's Chapter I).
"""
import re
from lxml import etree
from epubtools import XHTML, local, remove, set_text, sub, text

PFX = "2554-h-"
OPENING = "Crime and Punishment. By Fyodor Dostoevsky. Translated by Constance Garnett."
ROMAN = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII"]
# Part -> (page of its Chapter I, anchor id of the Part div, anchor id of its Chapter I div)
PARTS = {"II": (10, "pgepubid00011", "pgepubid00012"), "III": (17, "pgepubid00019", "pgepubid00020"),
         "IV": (23, "pgepubid00026", "pgepubid00027"), "V": (29, "pgepubid00033", "pgepubid00034"),
         "VI": (34, "pgepubid00039", "pgepubid00040")}
CHAPTERS = {"I": 7, "II": 7, "III": 6, "IV": 6, "V": 5, "VI": 8}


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


def new(tag, s, tail="\n    "):
    el = etree.Element(f"{{{XHTML}}}{tag}")
    el.text = s
    el.tail = tail
    return el


def fix(book):
    pg = lambda n: book.page(f"{PFX}{n}.htm")

    # ---- opening: drop h-0 (PG header, title page, CONTENTS) -----------------------------------
    h0 = pg(0)
    t0 = text(h0.body())
    assert h0.xpath("//*[@id='pg-header']") and "CONTENTS" in t0 and "Translated By Constance Garnett" in t0
    assert len(h0.all("p")) > 40 and not [p for p in h0.all("p") if len(text(p)) > 200]
    book.drop_page(f"{PFX}0.htm")

    # ---- Translator's Preface (h-1) -------------------------------------------------------------
    h1 = pg(1)
    div = one(h1, "//h:div[@id='pgepubid00001']")
    h = one(h1, "//h:h2")
    assert text(h) == "TRANSLATOR’S PREFACE" and h.getparent() is div
    heading_text(h, "Translator’s Preface")
    h.addprevious(new("p", OPENING))
    rep(h1, r"Under Nicholas I\. \(that", "Under Nicholas the First (that")

    # ---- half-title and "PART I" (h-2) -> top of Part I, Chapter I (h-3) ----------------------
    h2p = pg(2)
    assert [text(x) for x in h2p.xpath("//h:h2")] == ["CRIME AND PUNISHMENT", "PART I"]
    assert not h2p.xpath("//h:p")
    book.drop_page(f"{PFX}2.htm")
    h3 = pg(3)
    div = one(h3, "//h:div[@id='pgepubid00004']")
    ch = one(h3, "//h:h2")
    assert text(ch) == "CHAPTER I" and ch.getparent() is div
    ch.addprevious(new("h2", "Part I"))

    # ---- headings in normal case -----------------------------------------------------------
    for n in range(3, 43):
        p = pg(n)
        for hh in p.xpath("//h:h2"):
            t = text(hh)
            m = re.fullmatch(r"(CHAPTER|PART) ([IVX]+)", t)
            if m:
                heading_text(hh, f"{m.group(1).title()} {m.group(2)}")
            else:
                assert t in ("Part I", "EPILOGUE"), (p.name, t)
    for part, (n, pid, cid) in PARTS.items():
        p = pg(n)
        assert text(one(p, f"//h:div[@id='{pid}']")) == f"Part {part}"
        assert text(one(p, f"//h:div[@id='{cid}']/h:h2")) == "Chapter I"
    h42 = pg(42)
    ep = one(h42, "//h:h2")
    assert text(ep) == "EPILOGUE"
    heading_text(ep, "Epilogue")
    subs = h42.xpath("//h:h3")
    assert [text(x) for x in subs] == ["I", "II"]
    for x, s in zip(subs, ["Chapter I", "Chapter II"]):
        set_text(x, s)

    # ---- footnotes ----------------------------------------------------------------------------
    notes = {14: "The emancipation of the serfs in 1861 is meant.—TRANSLATOR’S NOTE.",
             35: "A religious sect.—TRANSLATOR’S NOTE.",
             41: "Dostoevsky appears to have forgotten that it is after sunset"}
    marks = {14: r"struck,\[\*\]", 35: r"Wanderers\[\*\]", 41: r"early\.\[\*\]"}
    for n, start in notes.items():  # each page has one footnote
        p = pg(n)
        fn = p.all("p", cls="footnote")
        assert len(fn) == 1 and start in text(fn[0]), (p.name, [text(x) for x in fn])
        remove(fn[0])
        rep(p, marks[n], marks[n].replace(r"\[\*\]", "").replace("\\", ""))
    for p in book.pages():
        assert "[*]" not in text(p.body()) and not p.all("p", cls="footnote"), p.name

    # ---- all-caps letter signatures --------------------------------------------------------
    rep(pg(5), r"“PULCHERIA RASKOLNIKOV\.”", "“Pulcheria Raskolnikov.”")
    rep(pg(18), r"“P\. LUZHIN\.”", "“P. Luzhin.”")

    # ---- æ ligature --------------------------------------------------------------------------
    rep(pg(22), r"\bæsthetic louse", "aesthetic louse")
    rep(pg(29), r"\banæmic\b", "anaemic")
    rep(pg(40), r"\bæsthetically\b", "aesthetically")
    rep(pg(36), r"\bæsthetics\b", "aesthetics")
    for p in book.pages():
        assert "æ" not in text(p.body()), p.name

    # ---- end: empty PG note box, licence ---------------------------------------------------
    box = [d for d in h42.body() if local(d) == "div" and d.get("class") != "chapter" and len(d)]
    assert len(box) == 1 and re.fullmatch(r"[\s.]*", text(box[0])), [text(d) for d in box]
    remove(box[0])
    lic = pg(43)
    assert lic.xpath("//*[@id='pg-footer']")
    book.drop_page(f"{PFX}43.htm")

    # ---- table of contents ------------------------------------------------------------------
    titles = {"pgepubid00001": "Translator’s Preface",
              "pgepubid00048": "Epilogue, Chapter I", "pgepubid00049": None,
              "pgepubid00050": "Epilogue, Chapter II"}
    for part, (n, pid, cid) in PARTS.items():
        titles[pid] = f"Part {part}, Chapter I"
        titles[cid] = None
    seen = set()
    # The other entries are "CHAPTER II" ... in order; number them by the part they follow.
    chapter_ones = {cid for _, _, cid in PARTS.values()}
    cur = None
    for src, t in book.toc_titles():
        if "#pgepubid" not in src:
            continue
        aid = src.split("#")[1]
        if aid == "pgepubid00004":
            cur = "I"
        for part, (_, pid, _) in PARTS.items():
            if aid == pid:
                cur = part
        if aid in titles or aid in chapter_ones:
            continue
        assert cur and re.fullmatch(r"CHAPTER [IVX]+", t), (src, t)
        titles[aid] = f"Part {cur}, Chapter {t.split()[1]}"

    def fn(src, t):
        if "#" in src and src.split("#")[1] in titles:
            aid = src.split("#")[1]
            seen.add(aid)
            return titles[aid]
        assert "GUTENBERG" in t.upper(), f"unexpected TOC entry {src} {t!r}"
        return t
    book._edit_toc(fn)
    assert seen == set(titles), set(titles) - seen
    final = [t for s, t in book.toc_titles()]
    want = ["Translator’s Preface"]
    for part, k in CHAPTERS.items():
        want += [f"Part {part}, Chapter {r}" for r in ROMAN[:k]]
    want += ["Epilogue, Chapter I", "Epilogue, Chapter II"]
    assert final == want, final
    for src, t in book.toc_titles():
        f, _, aid = src.partition("#")
        assert book.page(f).xpath(f"//*[@id='{aid}']"), (src, t)
