"""The Possessed (or, The Devils) — Fyodor Dostoevsky, tr. Constance Garnett (Project Gutenberg #8117).

Spine: wrap0000 (cover), h-0 (PG header, title page "THE POSSESSED / or, The Devils / A Novel In
Three Parts / By Fyodor Dostoevsky / Translated From The Russian By Constance Garnett / 1916", the
Contents table, Dostoevsky's two epigraphs (Pushkin's "Devils" and Luke viii. 32-37), then "PART I"
and Part I, Chapters I-II), h-1 ... h-9 (the rest of the chapters; Ebookmaker splits the HTML into
chunks, several chapters to a page, and the "PART II"/"PART III" headings sit directly above their
Chapter I on the same page), h-9 ends with "THE END" and the PG Transcriber's Notes box, h-10 (PG
licence).

This edition has no translator's introduction or preface; the only front matter is the title page,
the Contents table and Dostoevsky's own epigraphs, which are kept. (Garnett's 1916 text has no
"At Tihon's" chapter; nothing is missing here that the source has.) The text is clean: no page
numbers, no foreign scripts, no paragraphs split by page breaks (the paragraphs that start in lower
case follow a quoted verse and are the book's own layout). A dictionary pass over every unusual word
found only Russian names, the French that Stepan Trofimovitch and others speak, British spellings
and deliberate forms ("dread-ful-ly", "tr-r-rembles", "orchade"), plus the misprints below.
Changes (see POLICY.md):
  * Opening: removes the PG header, the title page (the h1 and the "A Novel In Three Parts", "By
    Fyodor Dostoevsky", "Translated From The Russian By Constance Garnett", "1916" lines) and the
    Contents heading and table, and puts one clean opening paragraph in place of the h1 (it takes
    the h1's TOC anchor, pgepubid00000):
    "The Possessed. By Fyodor Dostoevsky. Translated by Constance Garnett."
    Dostoevsky's two epigraphs follow it unchanged, except that the reference "Luke, ch. viii.
    32-37." is written "Luke, chapter eight, verses 32 to 37." (lower-case roman numerals are spelt
    out letter by letter).
  * Headings in normal case: "PART I" ... "PART III" -> "Part I" ... "Part III"; chapter headings
    in title case without a trailing full stop ("CHAPTER II. PRINCE HARRY. MATCHMAKING." ->
    "Chapter II. Prince Harry. Matchmaking", "CHAPTER II. NIGHT (continued)" -> "Chapter II. Night
    (continued)"). The subtitle of Part I, Chapter I, "SOME DETAILS OF THE BIOGRAPHY OF THAT HIGHLY
    RESPECTED GENTLEMAN STEPAN TROFIMOVITCH VERHOVENSKY." is written in sentence case.
  * Dostoevsky's own numbered sections inside the chapters (centred "I", "II", ... 101 of them) are
    written as figures "1", "2", ... so that "I" is not read as the pronoun. The numbering itself
    is unchanged; note the source has no section "V" in Part I, Chapter IV (it goes IV, VI, VII),
    which is left as it is.
  * ALL CAPS in normal case: the small-capital first words of 14 chapters ("IN UNDERTAKING to
    describe" -> "In undertaking to describe", "EIGHT DAYS HAD PASSED." -> "Eight days had
    passed.", "ALL THE CRIMES AND VILLAINIES THAT had" -> "All the crimes and villainies that had",
    etc.); the title of Lebyadkin's poem "“A NOBLE PERSONALITY" -> "“A Noble Personality"; "THE
    END" -> "The End".
  * Footnotes: deletes Garnett's five footnotes (each a <pre> "* ..." block after the paragraph)
    and their "*" markers: "From lebyed, a swan." (swan.*), "In the poorer quarters of Russian
    towns a single room is often let out ..." (corner*), "The reference is to a poem of
    Derzhavin's." (Derzhavin.*), "The reference is to the legend current in the sect of
    Flagellants.—Translator's note." (Sabaoth,*), "February 19, 1861, the day of the Emancipation
    of the Serfs, is meant.—Translator's note." (February 19,*).
  * Misprints: "what will … Laputin say?" -> "Liputin" (Stepan Trofimovitch means Liputin; there
    is no Laputin in the novel); "matter-of fact tone" -> "matter-of-fact tone".
  * "a portrait of the Tsar Nikolas I, painted" -> "the Tsar Nikolas the First, painted" so "I,"
    is not read as the pronoun.
  * The æ ligature written "ae": Mæcenas, archæologist, Cæsarism, æsthetic (5), æsthetics,
    mediæval, primæval, Æsthete. (Œ/œ in manœuvre(s) are handled by prep's generic fixes.)
  * End: removes the PG Transcriber's Notes box after "The End" ("New original cover art ...")
    and drops the licence page h-10.
  * Kept: the epigraphs; the bracketed "[He grinned.]" inside Pyotr Stepanovitch's thoughts
    (Part II, Chapter VI) is the author's; the French phrases; "N.B." and "Henry IV".
  * Chapter titles: "Part I, Chapter I: Introductory" ... "Part III, Chapter VIII: Conclusion"
    (5 + 10 + 8 = 23 chapters). The title-page entry becomes Part I, Chapter I (so the opening
    paragraph and epigraphs start the first chapter) and the Contents, "PART I" and "CHAPTER I"
    entries are removed; the "PART II"/"PART III" entries become that part's Chapter I and the
    chapter's own entry is removed.
"""
import re
from lxml import etree
from epubtools import XHTML, local, remove, set_text, sub, text, titlecase

PFX = "8117-h-"
OPENING = "The Possessed. By Fyodor Dostoevsky. Translated by Constance Garnett."
ROMAN = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X"]
CHAPTERS = {"I": 5, "II": 10, "III": 8}
# Section numerals in each chapter, in order (part, chapter) -> roman numerals
SECTIONS = {
    ("I", "I"): ROMAN[:9], ("I", "II"): ROMAN[:8], ("I", "III"): ROMAN[:10],
    ("I", "IV"): ["I", "II", "III", "IV", "VI", "VII"], ("I", "V"): ROMAN[:8],
    ("II", "I"): ROMAN[:7], ("II", "II"): ROMAN[:4], ("II", "III"): ROMAN[:4],
    ("II", "IV"): ROMAN[:3], ("II", "V"): ROMAN[:3], ("II", "VI"): ROMAN[:7],
    ("II", "VII"): ROMAN[:2], ("II", "VIII"): [], ("II", "IX"): [], ("II", "X"): ROMAN[:3],
    ("III", "I"): ROMAN[:4], ("III", "II"): ROMAN[:4], ("III", "III"): ROMAN[:3],
    ("III", "IV"): ROMAN[:4], ("III", "V"): ROMAN[:6], ("III", "VI"): ROMAN[:3],
    ("III", "VII"): ROMAN[:3], ("III", "VIII"): [],
}
# Small-capital first words of chapters (each occurs once in the book)
OPENERS = {
    "IN UNDERTAKING to describe": "In undertaking to describe",
    "THERE WAS ANOTHER being": "There was another being",
    "ABOUT A WEEK had passed": "About a week had passed",
    "SHATOV WAS NOT PERVERSE but": "Shatov was not perverse but",
    "VARVARA PETROVNA rang": "Varvara Petrovna rang",
    "EIGHT DAYS HAD PASSED.": "Eight days had passed.",
    "HE WALKED THE LENGTH of": "He walked the length of",
    "THE NEXT DAY, at two": "The next day, at two",
    "VIRGINSKY LIVED IN HIS OWN house": "Virginsky lived in his own house",
    "HE WOULD NOT SEE ME.": "He would not see me.",
    "FROM THE LARGE BALLROOM of": "From the large ballroom of",
    "THAT MORNING MANY people": "That morning many people",
    "THE CATASTROPHE WITH Liza": "The catastrophe with Liza",
    "ALL THE CRIMES AND VILLAINIES THAT had": "All the crimes and villainies that had",
}
FOOTNOTES = {  # page: (marker regex, replacement, start of the footnote <pre>)
    2: [(r"derived from a swan\.\*", "derived from a swan.", "* From lebyed, a swan."),
        (r"hadn’t a corner\* of", "hadn’t a corner of", "* In the poorer quarters of Russian towns")],
    3: [(r"from Derzhavin\.\* But", "from Derzhavin. But", "* The reference is to a poem of Derzhavin’s.")],
    5: [(r"God of Sabaoth,\* has", "God of Sabaoth, has",
         "* The reference is to the legend current in the sect of Flagellants.—Translator’s note.")],
    8: [(r"since February 19,\* their", "since February 19, their",
         "*February 19, 1861, the day of the Emancipation of the Serfs, is meant.—Translator’s note.")],
}
LIGATURES = [(r"Mæcenas", "Maecenas", 1), (r"archæologist", "archaeologist", 1),
             (r"Cæsarism", "Caesarism", 1), (r"æsthetic\b", "aesthetic", 5),
             (r"æsthetics", "aesthetics", 1), (r"mediæval", "mediaeval", 1),
             (r"primæval", "primaeval", 1), (r"\bÆsthete", "Aesthete", 1)]


def rep(page, pattern, repl, n=1, flags=0):
    """Regex replacement inside one page's body that must hit exactly n times."""
    k = sub(page.body(), pattern, repl, flags)
    assert k == n, f"{page.name}: {pattern!r} matched {k} times, expected {n}"


def rep_all(book, pattern, repl, n=1, flags=0):
    """Regex replacement over the whole book that must hit exactly n times."""
    k = sum(sub(p.body(), pattern, repl, flags) for p in book.pages())
    assert k == n, f"{pattern!r} matched {k} times, expected {n}"


def one(page, q):
    hits = page.xpath(q)
    assert len(hits) == 1, f"{page.name}: {q} matched {len(hits)}"
    return hits[0]


def new(tag, s, tail="\n\n"):
    el = etree.Element(f"{{{XHTML}}}{tag}")
    el.text = s
    el.tail = tail
    return el


def roman_to_int(r):
    vals = {"I": 1, "V": 5, "X": 10}
    n = 0
    for i, c in enumerate(r):
        v = vals[c]
        n += -v if i + 1 < len(r) and vals[r[i + 1]] > v else v
    return n


def fix(book):
    pg = lambda n: book.page(f"{PFX}{n}.htm")

    # ---- opening: PG header, title page, Contents (h-0) ---------------------------------------
    h0 = pg(0)
    hdr = one(h0, "//*[@id='pg-header']")
    remove(hdr)
    h1 = one(h0, "//h:h1")
    assert h1.get("id") == "pgepubid00000" and text(h1) == "THE POSSESSED or, The Devils"
    op = new("p", OPENING)
    h1.addprevious(op)
    remove(h1)
    op.set("id", "pgepubid00000")
    lines = h0.xpath("//h:div[@class='h2' or @class='h3']")
    assert [text(d) for d in lines] == ["A Novel In Three Parts", "By Fyodor Dostoevsky",
                                        "Translated From The Russian By Constance Garnett", "1916"]
    for d in lines:
        remove(d)
    contents = one(h0, "//h:h2[@id='pgepubid00001']")
    assert text(contents) == "Contents"
    table = contents.getnext()
    assert local(table) == "table" and "CHAPTER VIII. CONCLUSION" in text(table) and len(text(table)) < 1200
    remove(table)
    remove(contents)
    pres = h0.all("pre")  # the two epigraphs, then Stepan Trofimovitch's "Vyek, and vyek" in Part I, Ch. I
    assert len(pres) == 3 and text(pres[2]).startswith("‘Vyek, and vyek")
    assert text(pres[0]).startswith("“Strike me dead") and text(pres[0]).endswith("A. Pushkin.")
    assert text(pres[1]).endswith("Luke, ch. viii. 32-37.")
    rep(h0, r"Luke, ch\. viii\. 32-37\.", "Luke, chapter eight, verses 32 to 37.")
    # nothing but the opening, the epigraphs and empty spacers before "PART I"
    body = h0.body()
    before = []
    for el in body:
        if el.get("id") == "pgepubid00002":
            break
        if text(el):
            before.append(text(el)[:30])
    assert before == [OPENING[:30], "“Strike me dead, the track has", "“And there was one herd of man"], before

    # ---- headings -----------------------------------------------------------------------------
    n_part = n_chap = 0
    for p in book.pages():
        for hh in p.xpath("//h:h2"):
            t = text(hh)
            assert not len(hh), (p.name, t)
            if (hh.get("id") or "").startswith("pg-"):
                continue
            m = re.fullmatch(r"PART ([IV]+)", t)
            if m:
                hh.text = f"Part {m.group(1)}"
                n_part += 1
                continue
            m = re.fullmatch(r"CHAPTER ([IVX]+)\. (.+)", t)
            assert m, (p.name, t)
            title = m.group(2).rstrip(".")
            if title == "NIGHT (continued)":
                title = "Night (continued)"
            else:
                title = titlecase(title)
            hh.text = f"Chapter {m.group(1)}. {title}"
            n_chap += 1
    assert (n_part, n_chap) == (3, 23), (n_part, n_chap)
    sub_t = one(h0, "//h:p[normalize-space(.)='SOME DETAILS OF THE BIOGRAPHY OF THAT HIGHLY RESPECTED "
                    "GENTLEMAN STEPAN TROFIMOVITCH VERHOVENSKY.']")
    set_text(sub_t, "Some details of the biography of that highly respected gentleman Stepan "
                    "Trofimovitch Verhovensky.")

    # ---- section numerals -> figures ----------------------------------------------------------
    found = {}
    part = chap = None
    for p in book.pages():
        for el in p.body().iter():
            if not isinstance(el.tag, str):
                continue
            if local(el) == "h2":
                t = text(el)
                m = re.fullmatch(r"Part ([IV]+)", t)
                if m:
                    part = m.group(1)
                m = re.fullmatch(r"Chapter ([IVX]+)\. .+", t)
                if m:
                    chap = m.group(1)
                    found[(part, chap)] = []
            elif local(el) == "p" and "centered" in (el.get("class") or "").split():
                t = text(el)
                if re.fullmatch(r"[IVX]+", t):
                    found[(part, chap)].append(t)
                    set_text(el, str(roman_to_int(t)))
    assert found == SECTIONS, {k: v for k, v in found.items() if SECTIONS.get(k) != v}

    # ---- ALL CAPS ------------------------------------------------------------------------------
    for old, newt in OPENERS.items():
        rep_all(book, re.escape(old), newt)
    rep(pg(4), r"“A NOBLE PERSONALITY", "“A Noble Personality")
    set_text(one(pg(9), "//h:p[normalize-space(.)='THE END']"), "The End")

    # ---- footnotes -----------------------------------------------------------------------------
    for n, notes in FOOTNOTES.items():
        p = pg(n)
        fn = [x for x in p.all("pre") if text(x).startswith("*")]
        assert len(fn) == len(notes), (p.name, [text(x) for x in fn])
        for (mark, repl, start), x in zip(notes, fn):
            assert text(x).startswith(start), (p.name, text(x))
            assert len(text(x)) < 200
            remove(x)
            rep(p, mark, repl)
    for p in book.pages():
        if p.name.endswith("10.htm.xhtml"):
            continue
        assert "*" not in text(p.body()), p.name

    # ---- misprints, regnal numeral ---------------------------------------------------------------
    rep(pg(0), r"what will … Laputin say\?", "what will … Liputin say?")
    rep(pg(3), r"matter-of fact tone", "matter-of-fact tone")
    rep(pg(1), r"the Tsar Nikolas\s+I, painted", "the Tsar Nikolas the First, painted")

    # ---- æ ligature ------------------------------------------------------------------------------
    for pat, repl, n in LIGATURES:
        rep_all(book, pat, repl, n)
    for p in book.pages():
        t = text(p.body())
        assert "æ" not in t and "Æ" not in t, p.name

    # ---- end: transcriber's note, licence ----------------------------------------------------
    h9 = pg(9)
    tn = [d for d in h9.all("div") if text(d).startswith("Transcriber’s Notes")]  # outer box, inner heading div
    assert len(tn) == 2 and tn[1].getparent() is tn[0], [text(d) for d in tn]
    assert text(tn[0]) == ("Transcriber’s Notes New original cover art included "
                           "with this eBook is granted to the public domain."), text(tn[0])
    remove(tn[0])
    assert text(h9.body()).endswith("rejected all idea of insanity. The End")
    lic = pg(10)
    assert lic.xpath("//*[@id='pg-footer']")
    book.drop_page(f"{PFX}10.htm")

    # ---- table of contents ---------------------------------------------------------------------
    entries = book.toc_titles()
    plan = {}
    cur_part = None
    pending_part = None
    for src, t in entries:
        aid = src.split("#")[1]
        if aid == "pgepubid00000":
            plan[aid] = "FIRST"
            continue
        if aid in ("pgepubid00001",):
            plan[aid] = None
            continue
        m = re.fullmatch(r"PART ([IV]+)", t)
        if m:
            cur_part = m.group(1)
            if cur_part == "I":
                plan[aid] = None
            else:
                pending_part = aid
            continue
        m = re.fullmatch(r"CHAPTER ([IVX]+)\. (.+)", t)
        assert m, (src, t)
        r, title = m.group(1), m.group(2).rstrip(".")
        title = "Night (continued)" if title == "NIGHT (continued)" else titlecase(title)
        name = f"Part {cur_part}, Chapter {r}: {title}"
        if cur_part == "I" and r == "I":
            plan["pgepubid00000"] = name
            plan[aid] = None
        elif pending_part:
            assert r == "I"
            plan[pending_part] = name
            plan[aid] = None
            pending_part = None
        else:
            plan[aid] = name

    def fn(src, t):
        aid = src.split("#")[1] if "#" in src else ""
        assert aid in plan, f"unexpected TOC entry {src} {t!r}"
        return plan[aid]
    book._edit_toc(fn)

    final = [t for s, t in book.toc_titles()]
    want = []
    for p_, k in CHAPTERS.items():
        want += [f"Part {p_}, Chapter {r}" for r in ROMAN[:k]]
    assert [t.split(":")[0] for t in final] == want, final
    for src, t in book.toc_titles():
        f, _, aid = src.partition("#")
        assert book.page(f).xpath(f"//*[@id='{aid}']"), (src, t)
        assert not t.endswith((".", ",")) and t == t.strip(), t

    book.set_meta(title="The Possessed")
