"""The Idiot — Fyodor Dostoevsky, tr. Eva Martin (Project Gutenberg #2638).

Spine: wrap0000 (cover image), h-0 (PG header, title page "The Idiot / by Fyodor Dostoyevsky /
Translated by Eva Martin", Contents table of the four parts), h-1 ... h-9 (the novel; each part
opens a page with a div.chapter holding an h2 "PART I" and an h3 "I.", the other chapters are
bare h3 numerals "II." ... "XVI."), h-10 (a "Transcriber’s Notes" box about the cover art),
h-11 (PG licence). The OEBPS folder also holds stray 52881-h-*.htm files that are not in the
manifest or spine; they are never read and are left alone.

The Gutenberg text is clean: no page numbers, footnotes, foreign scripts or editorial
numbering; a dictionary pass over every unusual word found only Russian names, the French the
characters speak, British spellings and Martin's own forms (caligraphy, Pouschkin, Wheugh).
Changes (see POLICY.md):
  * Opening: drops h-0 (PG header, title page, Contents) and puts one clean opening paragraph
    "The Idiot. By Fyodor Dostoevsky. Translated by Eva Martin." at the top of Part I
    (inside div#pgepubid00002, the TOC anchor of Part I and its Chapter I).
  * Headings in normal case: the h2s "PART I" ... "PART IV" -> "Part I" ... "Part IV" (keeping
    their <a id="partNN"> anchors); the h3 chapter numerals "I." ... "XVI." -> "Chapter I" ...
    "Chapter XVI" (a bare "I." is read as the pronoun).
  * Translator's glosses: deletes the six bracketed glosses inserted into the text:
    "troikas [Sledges drawn by three horses abreast.]" (Part I ch. XVI), "Pavlofsk, [One of the
    fashionable summer resorts near St. Petersburg.]" and "“Petersburg Side.” [One of the
    quarters of St. Petersburg.]" (Part II ch. II, V), "uniform [Civil Service clerks in Russia
    wear uniform.]" (Part III ch. IX), "“Podkoleosin” [A character in Gogol’s comedy, The Wedding.]"
    and "Kammenny Ostrof, [“Stone Island,” a suburb and park of St. Petersburg]" (Part IV ch. I, V).
  * All-caps (small capitals in the source) in normal case: the letter salutations
    "DEAR COLIA" -> "Dear Colia", "PRINCE LEF NICOLAIEVITCH" -> "Prince Lef Nicolaievitch",
    "GAVRILA ARDOLIONOVITCH" -> "Gavrila Ardolionovitch", the signature "NAPOLÉON" ->
    "Napoléon", and the heading of Hippolyte's paper "MY NECESSARY EXPLANATION." ->
    "My Necessary Explanation.". "IOU’s" stays.
  * Typos: "Muiskhin looked disturbed" -> "Muishkin" (Part II ch. XI);
    "Prince Lef Nicolaievitch” said Lebedef solemnly" -> "Nicolaievitch,” said Lebedeff"
    (Part I ch. I); "what this means” cried" -> "means,” cried" (Part II ch. VIII);
    "“Nastasia Philipovna.” said the prince" -> "Philipovna,” said" (Part I ch. XVI);
    "into the prince s face" -> "prince’s face" (Part III ch. IX); missing full stops added after
    "said the young man", "asked the prince" (Part II ch. II, III) and "kissed the old man’s
    hands" (Part IV ch. IV).
  * End: drops h-10 (Transcriber’s Notes about the cover art) and the PG licence page h-11.
  * Chapter titles: Part I, Chapter I ... Part I, Chapter XVI; Part II, Chapter I ... XII;
    Part III, Chapter I ... X; Part IV, Chapter I ... XII. The TOC entries of the title page,
    Contents and licence are removed; each "PART N" entry (the part div, which is also the
    position of its Chapter I) becomes "Part N, Chapter I" and the separate "I." entry is
    removed.
"""
import re
from lxml import etree
from epubtools import XHTML, remove, unwrap, set_text, sub, text

PFX = "2638-h-"
OPENING = "The Idiot. By Fyodor Dostoevsky. Translated by Eva Martin."
ROMAN = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII", "XIII",
         "XIV", "XV", "XVI"]
# Part -> (first page, id of the part div, number of chapters)
PARTS = {"I": (1, "pgepubid00002", 16), "II": (4, "pgepubid00019", 12),
         "III": (6, "pgepubid00032", 10), "IV": (8, "pgepubid00043", 12)}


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
    assert h0.xpath("//*[@id='pg-header']") and "Contents" in t0 and "Translated by Eva Martin" in t0
    assert not [p for p in h0.xpath("//h:p | //h:div[not(*)] | //h:td")
                if len(text(p)) > 400], "long text on the title page"
    assert not h0.xpath("//*[@class='chapter']")
    book.drop_page(f"{PFX}0.htm")

    # ---- headings: "PART I" -> "Part I", "I." -> "Chapter I" ------------------------------------
    for part, (n, pid, k) in PARTS.items():
        p = pg(n)
        div = one(p, f"//h:div[@id='{pid}']")
        h2 = one(p, "//h:h2")
        assert h2.getparent() is div and text(h2) == f"PART {part}", (p.name, text(h2))
        a = one(p, "//h:h2/h:a")
        assert not text(a) and a.tail.strip() == f"PART {part}"
        a.tail = f"Part {part}"
        if part == "I":
            el = etree.Element(f"{{{XHTML}}}p")
            el.text = OPENING
            el.tail = "\n\n"
            h2.addprevious(el)
    numerals = []
    for n in range(1, 10):
        for h3 in pg(n).xpath("//h:h3"):
            t = text(h3)
            m = re.fullmatch(r"([IVX]+)\.", t)
            assert m and not len(h3), (n, t)
            numerals.append(m.group(1))
            set_text(h3, f"Chapter {m.group(1)}")
    want = [r for _, _, k in PARTS.values() for r in ROMAN[:k]]
    assert numerals == want, numerals
    for n in range(1, 10):
        assert not pg(n).xpath("//h:h1 | //h:h4"), n

    # ---- translator's glosses in brackets ------------------------------------------------------
    rep(pg(3), r"troikas \[Sledges drawn by three horses abreast\.\]\s+are", "troikas are")
    rep(pg(4), r"Pavlofsk, \[One of the fashionable summer resorts near St\.\s+Petersburg\.\]\s+and",
        "Pavlofsk, and")
    rep(pg(4), r"Side\.” \[One of the quarters of St\.\s+Petersburg\.\]\s+He", "Side.” He")
    rep(pg(7), r"uniform \[Civil\s+Service clerks in Russia wear uniform\.\]—", "uniform—")
    rep(pg(8), r"“Podkoleosin” \[A character in Gogol’s comedy, The Wedding\.\]\s+was",
        "“Podkoleosin” was")
    rep(pg(8), r"Ostrof, \[“Stone Island,” a suburb and park of St\.\s+Petersburg\]\s+to",
        "Ostrof, to")
    for n in range(1, 10):
        assert "[" not in text(pg(n).body()) and "]" not in text(pg(n).body()), n

    # ---- small capitals and all-caps -----------------------------------------------------------
    smalls = {4: ["EAR", "OLIA"], 5: ["RINCE", "EF", "ICOLAIEVITCH"],
              8: ["AVRILA", "RDOLIONOVITCH", "APOLÉON"]}
    for n, words in smalls.items():
        p = pg(n)
        sm = p.xpath("//h:small")
        assert [text(s) for s in sm] == words, (n, [text(s) for s in sm])
        for s in sm:
            assert not len(s)
            s.text = s.text.lower()
            unwrap(s)
    for p in book.pages():
        assert not p.xpath("//h:small"), p.name
    rep(pg(4), r"“Dear Colia,—", "“Dear Colia,—")
    rep(pg(5), r"“Prince Lef\s+Nicolaievitch,—", "“Prince Lef Nicolaievitch,—")
    rep(pg(8), r"“Gavrila Ardolionovitch,—", "“Gavrila Ardolionovitch,—")
    rep(pg(8), r"Ne mentez jamais! Napoléon \(votre", "Ne mentez jamais! Napoléon (votre")
    hd = one(pg(6), "//h:p[@class='center']")
    assert text(hd) == "MY NECESSARY EXPLANATION."
    set_text(hd, "My Necessary Explanation.")

    # ---- typos --------------------------------------------------------------------------------
    rep(pg(5), r"\bMuiskhin looked disturbed", "Muishkin looked disturbed")
    rep(pg(1), r"Nicolaievitch” said Lebedef solemnly", "Nicolaievitch,” said Lebedeff solemnly")
    rep(pg(5), r"what this means” cried Ivan", "what this means,” cried Ivan")
    rep(pg(3), r"“Nastasia Philipovna\.” said the prince", "“Nastasia Philipovna,” said the prince")
    rep(pg(7), r"into the prince\s+s face", "into the prince’s face")
    rep(pg(4), r"(“I can tell you all about Colia,” said the young man)(?=\s*$)", r"\1.")
    rep(pg(4), r"(“Have you quite taken up your quarters here\?” asked the prince)(?=\s*$)", r"\1.")
    rep(pg(8), r"(Poor Colia cried himself, and kissed the old man’s hands)(?=\s*$)", r"\1.")

    # ---- end: Transcriber's Notes box, licence ------------------------------------------------
    h10 = pg(10)
    t10 = text(h10.body())
    assert t10.startswith("Transcriber’s Notes") and "cover art" in t10 and len(t10) < 200, t10
    book.drop_page(f"{PFX}10.htm")
    lic = pg(11)
    assert lic.xpath("//*[@id='pg-footer']")
    book.drop_page(f"{PFX}11.htm")

    # ---- table of contents --------------------------------------------------------------------
    part_of = {pid: part for part, (_, pid, _) in PARTS.items()}
    state = {"part": None, "seen": []}

    def fn(src, t):
        aid = src.split("#")[1] if "#" in src else ""
        if aid in part_of:
            assert t == f"PART {part_of[aid]}", (src, t)
            state["part"] = part_of[aid]
            state["skip_one"] = True
            state["seen"].append(f"Part {state['part']}, Chapter I")
            return f"Part {state['part']}, Chapter I"
        m = re.fullmatch(r"([IVX]+)\.", t or "")
        assert m and state["part"], f"unexpected TOC entry {src} {t!r}"
        if m.group(1) == "I":
            # the chapter-I entry sits at the same place as its part's entry
            assert state.pop("skip_one", False), (src, t)
            return None
        title = f"Part {state['part']}, Chapter {m.group(1)}"
        state["seen"].append(title)
        return title
    # _edit_toc walks nav then NCX; reset the running part between the two passes.
    orig = book.nav, book.ncx
    for nav, ncx in ((orig[0], []), ([], orig[1])):
        book.nav, book.ncx = nav, ncx
        state.update(part=None, seen=[])
        book._edit_toc(fn)
    book.nav, book.ncx = orig
    final = [t for s, t in book.toc_titles()]
    want = [f"Part {part}, Chapter {r}" for part, (_, _, k) in PARTS.items() for r in ROMAN[:k]]
    assert final == want, final
    from epubtools import NS
    ncx = [t.text for path in book.ncx
           for t in etree.parse(path).getroot().xpath("//ncx:navLabel/ncx:text", namespaces=NS)]
    assert ncx == want, ncx
    for src, t in book.toc_titles():
        f, _, aid = src.partition("#")
        assert book.page(f).xpath(f"//*[@id='{aid}']"), (src, t)
