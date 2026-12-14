"""The Will to Power, Volume One (Books I and II) — Friedrich Nietzsche, tr. Anthony M. Ludovici
(Complete Works ed. Oscar Levy, vol. 14, T. N. Foulis 1914; Project Gutenberg #52914).

What this does (see POLICY.md):
  * Front and back matter: deletes the PG header (header#pg-header) and everything after it up to
    the Translator's Preface heading in h-0: the title page and imprint ("THE WILL TO POWER / AN
    ATTEMPTED TRANSVALUATION OF ALL VALUES / BY / FRIEDRICH NIETZSCHE / TRANSLATED BY / ANTHONY M.
    LUDOVICI / VOL. I / BOOKS I AND II / The Complete Works ... / Edited by Dr Oscar Levy / Volume
    Fourteen / T.N. FOULIS / 13 & 15 FREDERICK STREET / EDINBURGH: AND LONDON / 1914", the portrait,
    and the "CONTENTS OF VOL. I." list with its page numbers). Drops the PG licence page (h-4) and
    the closing heading "END OF VOL. I.". One clean opening paragraph goes in front of the
    Translator's Preface (the TOC anchor pgepubid00007 moves onto it).
  * Ludovici's Translator's Preface (about 1,800 words of readable prose about the book, the
    1870 origin story of the idea, the plan of the work) is kept with its signature, written
    "Anthony M. Ludovici." instead of capitals. Nietzsche's own Preface (sections 1-4) is kept.
  * Footnotes: all 17 markers ([1]..[10], numbering restarts per file) and all 17 footnote bodies
    are deleted. Every body is the translator's: "TRANSLATOR'S NOTE"s on Kant's terms, Thekla,
    Parsifal, Weir Mitchell's rest cure, Herbert Spencer, "virtue", Goethe's letter to Herder (with
    the German), Darwinism, "gnoti seauton"; the source of the Goethe quotation in the preface;
    "See Note on p. 11."; the German originals "zerdachtere" and "Thue Recht und scheue Niemand";
    the gloss "The morality of custom."; Goethe's Venetian Epigram 67 in German and English.
    Two stray "**" markers that have no note ("happiness **("pleasure")", "a liar.")**") go too.
  * Kept on purpose: the aphorism numbers 1-465 (the standard numbering of this posthumous
    compilation, the way the book is cited, like the numbered sections of Meditations), Nietzsche's
    own numbered and lettered lists, his bracketed asides ("[which is essentially a sense of
    exoticism]"), his Latin, French, German and Italian phrases, and the Bible quotations.
  * Headings, written in normal case without trailing full stops: "TRANSLATOR'S PREFACE." ->
    "Translator's Preface", "PREFACE." -> "Preface", "FIRST BOOK." -> "First Book", "EUROPEAN
    NIHILISM." -> "European Nihilism", "A PLAN." -> "A Plan", "SECOND BOOK." -> "Second Book",
    "CRITICISM OF THE HIGHEST VALUES THAT HAVE PREVAILED HITHERTO." -> normal case; the five part
    numerals "I.", "II.", "III." become "Part I", "Part II", "Part III" (a bare "I." is read as the
    pronoun) and the part names under them ("NIHILISM.", "CONCERNING THE HISTORY OF EUROPEAN
    NIHILISM.", "CRITICISM OF RELIGION.", "A CRITICISM OF MORALITY.", "CRITICISM OF PHILOSOPHY.")
    are written in normal case; the subheading "2. CONCERNING THE HISTORY OF CHRISTIANITY." ->
    "2. Concerning the History of Christianity.". The stray numeral "I." printed above "A PLAN."
    is deleted: the book's own Contents has "A Plan" unnumbered and then "I. Nihilism", so the
    body read "I. A Plan ... I. Nihilism".
  * Layout: the brace group "modern virtuee } / modern intellect } as forms of disease. / modern
    science }" (aphorism 50) becomes one sentence "modern virtue, modern intellect, modern
    science—as forms of disease." The two paragraphs "Either one thing or the other is true..."
    and "The priest, the shepherd of souls..." are printed twice in a row in the e-text
    (aphorism 51); the second copy is deleted.
  * Text fixes (OCR / typing slips), each listed in TYPOS: words run together over a page-number
    anchor ("objection;they", "mostgifted", "you,59 or" where "59" is the tail of page 259),
    "theprimum", "1God", "prerequisities", "Gennius", "Epicurians", "Voltaires conclusion",
    "Pauls logic", "I none essential point", a stray italic "I" in "what is closely I related to it", "as a matter, of fact", "number of, different",
    "fatalistic, submission", "the people.. Our", "(4). The", the second "(d)" that should be
    "(c)" in aphorism 69, "nonentity:. for", "ideal maw." -> "ideal man;", "tout comprendre à est
    tout pardonner" -> "tout comprendre c'est tout pardonner.", and four lost full stops between
    sentences ("its charm Essentially", "insignificant Who", "into it They", "thought Are").
  * Spoken forms, listed in SPEECH: "St. Paul" -> "Saint Paul"; "(see Mark vi. 11:" -> "(see Mark
    6, verse 11:"; "(Matt. xxi. 18, 19)" -> "(Matthew 21, verses 18 and 19)"; "Henri Fréd. Amiel"
    -> "Henri Frédéric Amiel"; in the Translator's Preface "pages 8-9" -> "pages 8 to 9" and
    "(p. 293)" -> "(page 293)", "volumes i. and ii." -> "volumes I and II". Ligatures "æ" written "ae" (anaemic, aesthetic, Caesar, formulae...).
  * Greek, transliterated: "ἀδιαφορία" (twice) -> "adiaphoria", "πολις" -> "polis", "έποχή" ->
    "epoche", "ὰπάθεια" -> "apatheia", "πραῢτης" -> "praotes".
  * Chapter titles (TOC): Translator's Preface, Preface, Book I: European Nihilism (the Plan),
    Book I, Part I: Nihilism, Book I, Part II: The History of European Nihilism, Book II, Part I:
    Criticism of Religion, Book II, Part II: A Criticism of Morality, Book II, Part III: Criticism
    of Philosophy. Parts II of Book I and III of Book II had no TOC entry (they were read as part
    of the chapter before), so their headings get ids and new nav/NCX entries. The title-page,
    Contents, "EUROPEAN NIHILISM.", "I. A PLAN.", "CRITICISM OF THE HIGHEST VALUES...", "END OF
    VOL. I." and licence entries are removed.
"""
import re
from lxml import etree
from epubtools import NS, XHTML, remove, set_text, sub, text

PFX = "3296883695642402674_52914-"
OPENING = ("The Will to Power: An Attempted Transvaluation of All Values, Volume One. "
           "By Friedrich Nietzsche. Translated by Anthony M. Ludovici.")

TITLE_PAGE = ["THE WILL TO POWER", "AN ATTEMPTED TRANSVALUATION OF ALL VALUES", "BY", "FRIEDRICH NIETZSCHE",
              "TRANSLATED BY", "ANTHONY M. LUDOVICI", "VOL. I", "BOOKS I AND II",
              "The Complete Works of Friedrich Nietzsche", "The First Complete and Authorised English Translation",
              "Edited by Dr Oscar Levy", "Volume Fourteen", "T.N. FOULIS", "13 & 15 FREDERICK STREET",
              "EDINBURGH: AND LONDON", "1914", "CONTENTS OF VOL. I."]

# (page, pattern, replacement, expected count). A space in a pattern matches any whitespace.
TYPOS = [
    (0, r"open to objection;$", "open to objection; ", 1),           # ";<pagenum>they"
    (1, r"hold the most$", "hold the most ", 1),                     # "most<pagenum>gifted"
    (2, r"^59 or what is useful", " or what is useful", 1),          # "[Pg 259]" -> "59" left in text
    (2, r"feeling is the$", "feeling is the ", 1),                   # "the<i>primum mobile</i>"
    (2, r"a belief in 1God\.", "a belief in God.", 1),
    (3, r"\bprerequisities\b", "prerequisites", 1),
    (3, r"^Gennius lies", "Genius lies", 1),
    (3, r"\bEpicurians\b", "Epicureans", 1),
    (0, r"^Voltaires$", "Voltaire's", 1),                            # <i>Voltaires</i> conclusion
    (2, r"^Pauls$", "Paul's", 1),                                    # <i>Pauls</i> logic
    (0, r"—I none essential point", "—In one essential point", 1),
    (1, r"as a matter, of fact,", "as a matter of fact,", 1),
    (0, r"an enormous number of, different interests", "an enormous number of different interests", 1),
    (0, r"^fatalistic, submission to the", "fatalistic submission to the", 1),
    (1, r"towards the people\.\. Our", "towards the people. Our", 1),
    (1, r"^\(4\)\. $", "(4) ", 1),
    (0, r"from the leap into nonentity:\. for", "from the leap into nonentity: for", 1),
    (2, r"^ideal maw\.$", "ideal man;", 1),                          # <i>ideal maw.</i> at bottom
    (0, r"^tout comprendre à est tout pardonner\"$", "tout comprendre c'est tout pardonner.\"", 1),
    (0, r"and its charm Essentially a mask", "and its charm. Essentially a mask", 1),
    (1, r"is really insignificant Who", "is really insignificant. Who", 1),
    (1, r"His life into it They likewise", "His life into it. They likewise", 1),
    (3, r"presupposes thought Are we", "presupposes thought. Are we", 1),
    (3, r"happiness \*\*\(\"pleasure\"\)", "happiness (\"pleasure\")", 1),
    (2, r"powerful man is always a liar\.\"\)\*\*$", "powerful man is always a liar.\")", 1),
]
SPEECH = [
    (1, r"\bSt\. Paul\b", "Saint Paul", 1),
    (1, r"\(see Mark vi\. 11:", "(see Mark 6, verse 11:", 1),
    (1, r"\(Matt\. xxi\. 18, 19\):", "(Matthew 21, verses 18 and 19):", 1),
    (2, r"Henri Fréd\. Amiel\.", "Henri Frédéric Amiel.", 1),
    (0, r"on pages 8-9, 107, 323,", "on pages 8 to 9, 107, 323,", 1),
    (0, r"by his pity \(p\. 293\)", "by his pity (page 293)", 1),
    (0, r"collected in volumes i\. and ii\. of", "collected in volumes I and II of", 1),
]
GREEK = [
    (0, "ἀδιαφορία", "adiaphoria", 1),
    (3, "ἀδιαφορία", "adiaphoria", 1),
    (2, "πολις", "polis", 1),
    (2, "έποχή", "epoche", 1),
    (3, "ὰπάθεια", "apatheia", 1),
    (3, "πραῢτης", "praotes", 1),
]

# TOC: fragment id -> new title (None = delete the entry)
TOC = {
    "pgepubid00007": "Translator's Preface",
    "pgepubid00012": "Preface",
    "pgepubid00015": "Book I: European Nihilism",
    "pgepubid00022": "Book I, Part I: Nihilism",
    "part-1-2": "Book I, Part II: The History of European Nihilism",
    "pgepubid00125": "Book II, Part I: Criticism of Religion",
    "pgepubid00225": "Book II, Part II: A Criticism of Morality",
    "part-2-3": "Book II, Part III: Criticism of Philosophy",
}
DROP = {f"pgepubid0000{i}" for i in range(7)} | {"pgepubid00017", "pgepubid00018", "pgepubid00126",
                                                  "pgepubid00399"}
NEW_TOC = [(0, "pgepubid00022", 0, "part-1-2"), (2, "pgepubid00225", 3, "part-2-3")]  # after (page, id): new (page, id)


def pg(book, n):
    return book.page(f"{PFX}h-{n}.htm")


def H(tag):
    return f"{{{XHTML}}}{tag}"


def expect(n, want, what):
    assert n == want, f"Will to Power I: expected {want} {what}, found {n}"


def by_id(page, i):
    el = page.xpath(f"//*[@id='{i}']")
    expect(len(el), 1, f"element #{i}")
    return el[0]


def heading(page, i, old, new):
    el = by_id(page, i)
    assert text(el) == old, (i, text(el))
    set_text(el, new)
    return el


def nxt(el):
    """Next sibling element that has text."""
    n = el.getnext()
    while n is not None and not text(n):
        n = n.getnext()
    return n


def fix_front(book):
    h0 = pg(book, 0)
    hdr = by_id(h0, "pg-header")
    tp = by_id(h0, "pgepubid00007")
    assert text(tp) == "TRANSLATOR'S PREFACE.", text(tp)
    doomed, el = [], hdr.getnext()
    while el is not tp:
        doomed.append(el)
        el = el.getnext()
    got = [text(e) for e in doomed if text(e)]
    assert got[:17] == TITLE_PAGE, got[:17]
    assert len(got) == 18 and got[17].startswith("PREFACE 1 FIRST BOOK. EUROPEAN NIHILISM.") \
        and got[17].endswith("4. Concluding Remarks in the Criticism of Philosophy 378"), got[17:]
    remove(hdr)
    for e in doomed:
        remove(e)
    set_text(tp, "Translator's Preface")
    del tp.attrib["id"]
    p = etree.Element(H("p"), id="pgepubid00007")
    p.text = OPENING
    p.tail = "\n"
    tp.addprevious(p)
    sig = [q for q in h0.all("p") if text(q) == "ANTHONY M. LUDOVICI."]
    expect(len(sig), 1, "Translator's Preface signature")
    set_text(sig[0], "Anthony M. Ludovici.")
    # end of the volume
    end = by_id(pg(book, 3), "pgepubid00399")
    assert text(end) == "END OF VOL. I." and end.getnext() is None, text(end)
    remove(end)
    h4 = pg(book, 4)
    assert h4.xpath("//*[@id='pg-footer']"), "h-4 is not the PG licence"
    book.drop_page(f"{PFX}h-4.htm")


def fix_footnotes(book):
    anchors = bodies = 0
    for n in range(4):
        page = pg(book, n)
        for a in page.xpath("//h:a[contains(concat(' ', @class, ' '), ' fnanchor ')]"):
            assert re.fullmatch(r"\[\d+\]", text(a)), text(a)
            remove(a)
            anchors += 1
        for a in page.xpath("//h:a[starts-with(@id, 'FNanchor_')]"):
            assert not text(a) and not len(a)
            remove(a)
        for div in page.xpath("//h:div[@class='footnote']"):
            t = text(div)
            assert re.match(r"\[\d+\] ", t), t[:60]
            assert not [e for e in div.iter() if (e.get("id") or "").startswith("pgepubid")], t[:60]
            remove(div)
            bodies += 1
    expect(anchors, 17, "footnote markers")
    expect(bodies, 17, "footnote bodies")


def fix_headings(book):
    h0, h1, h2, h3 = (pg(book, n) for n in range(4))
    heading(h0, "pgepubid00012", "PREFACE.", "Preface")
    heading(h0, "pgepubid00015", "FIRST BOOK.", "First Book")
    heading(h0, "pgepubid00017", "EUROPEAN NIHILISM.", "European Nihilism")
    stray = by_id(h0, "pgepubid00018")
    assert text(stray) == "I." and text(nxt(stray)) == "A PLAN.", text(nxt(stray))
    set_text(nxt(stray), "A Plan")
    remove(stray)
    # Book I, Part I and Part II
    p1 = heading(h0, "pgepubid00022", "I.", "Part I")
    assert text(nxt(p1)) == "NIHILISM.", text(nxt(p1))
    set_text(nxt(p1), "Nihilism")
    t2 = [q for q in h0.all("p", cls="title2") if text(q) == "II."]
    expect(len(t2), 1, "Book I part II numeral")
    t2[0].set("id", "part-1-2")
    set_text(t2[0], "Part II")
    assert text(nxt(t2[0])) == "CONCERNING THE HISTORY OF EUROPEAN NIHILISM."
    set_text(nxt(t2[0]), "Concerning the History of European Nihilism")
    # Book II
    heading(h1, "pgepubid00125", "SECOND BOOK.", "Second Book")
    b2 = heading(h1, "pgepubid00126", "CRITICISM OF THE HIGHEST VALUES THAT HAVE PREVAILED HITHERTO.",
                 "Criticism of the Highest Values That Have Prevailed Hitherto")
    one = nxt(b2)
    assert text(one) == "I." and text(nxt(one)) == "CRITICISM OF RELIGION.", text(one)
    set_text(nxt(one), "Criticism of Religion")
    set_text(one, "Part I")
    t = [q for q in h1.all("p", cls="title") if text(q) == "2. CONCERNING THE HISTORY OF CHRISTIANITY."]
    expect(len(t), 1, "all-caps subheading")
    set_text(t[0], "2. Concerning the History of Christianity.")
    p2 = heading(h2, "pgepubid00225", "II.", "Part II")
    assert text(nxt(p2)) == "A CRITICISM OF MORALITY."
    set_text(nxt(p2), "A Criticism of Morality")
    t3 = [q for q in h3.all("p", cls="title2") if text(q) == "III."]
    expect(len(t3), 1, "Book II part III numeral")
    t3[0].set("id", "part-2-3")
    set_text(t3[0], "Part III")
    assert text(nxt(t3[0])) == "CRITICISM OF PHILOSOPHY."
    set_text(nxt(t3[0]), "Criticism of Philosophy")
    # nothing else in capitals may be left in headings
    for n in range(4):
        for el in pg(book, n).xpath("//h:h1|//h:h2|//h:h3|//h:h4|//h:h5|//h:p[@class='title' or @class='title2']"):
            assert not re.search(r"\b(?![IVXLC]+\b)[A-Z]{3,}", text(el)), text(el)


def fix_layout(book):
    h0 = pg(book, 0)
    brace = [q for q in h0.all("p") if text(q).startswith("modern virtuee }")]
    expect(len(brace), 1, "brace group in aphorism 50")
    assert text(brace[0]) == "modern virtuee } modern intellect } as forms of disease. modern science }", \
        text(brace[0])
    set_text(brace[0], "modern virtue, modern intellect, modern science—as forms of disease.")
    either = [q for q in h0.all("p") if text(q).startswith("Either one thing or the other is true")]
    expect(len(either), 2, "copies of 'Either one thing...'")
    a, b = either
    assert text(a) == text(b) and text(nxt(a)) == text(nxt(b)) and nxt(nxt(a)) is b, "duplicate pair"
    assert text(nxt(b)).startswith("The priest, the shepherd of souls")
    remove(nxt(b))
    remove(b)


def fix_text(book):
    # the "(d)" in aphorism 69 that should be "(c)": "(d) Likewise in political economy"
    ds = [i for i in pg(book, 0).all("i") if text(i) == "(d)" and re.fullmatch(r"\s*Likewise in\s*", i.tail or "")
          and i.getnext() is not None and text(i.getnext()) == "political economy"]
    expect(len(ds), 1, "'(d) Likewise in political economy'")
    set_text(ds[0], "(c)")
    # a stray italic "I" in "(together with what is closely <i>I</i> related to it)"
    st = [i for i in pg(book, 2).all("i") if text(i) == "I" and re.match(r"\s+related to it\)", i.tail or "")]
    expect(len(st), 1, "stray italic I")
    prev = st[0].getprevious()
    assert (prev.tail if prev is not None else st[0].getparent().text).endswith("closely ")
    st[0].tail = st[0].tail.lstrip()
    remove(st[0])
    bad = []
    for n, pat, rep, want in TYPOS + SPEECH + GREEK:
        got = sub(pg(book, n).body(), pat.replace(" ", r"\s+"), rep, re.M)
        if got != want:
            bad.append((n, pat, got, want))
    assert not bad, bad
    k = sum(sub(pg(book, n).body(), "æ", "ae") + sub(pg(book, n).body(), "Æ", "Ae") for n in range(4))
    expect(k, 17, "æ ligatures")
    for n in range(4):
        t = "".join(pg(book, n).body().itertext())
        left = re.findall(r"[Ͱ-Ͽἀ-῿]|\[\d+\]|(?<!\*)\*\*(?!\*)|TRANSLATOR'S NOTE|\bSt\. ", t)
        assert not left, (n, left)


def add_toc(book):
    N = NS["ncx"]
    for m, after, n, new_id in NEW_TOC:
        href_after = f"{PFX}h-{m}.htm.xhtml#{after}"
        href_new = f"{PFX}h-{n}.htm.xhtml#{new_id}"
        for path in book.nav:
            t = etree.parse(path)
            a = t.getroot().xpath(f"//h:nav[@*[local-name()='type']='toc']//h:a[@href='{href_after}']",
                                  namespaces=NS)
            expect(len(a), 1, f"nav entry {after}")
            li = a[0].getparent()
            new_li = etree.Element(H("li"))
            new_a = etree.SubElement(new_li, H("a"), href=href_new, id=f"np-{new_id}")
            new_a.text = new_id
            new_li.tail = li.tail
            li.addnext(new_li)
            t.write(path, xml_declaration=True, encoding="utf-8")
        for path in book.ncx:
            t = etree.parse(path)
            root = t.getroot()
            prev = [c.getparent() for c in root.xpath("//ncx:navPoint/ncx:content", namespaces=NS)
                    if c.get("src") == href_after]
            expect(len(prev), 1, f"NCX navPoint {after}")
            np_ = etree.Element(f"{{{N}}}navPoint", id=f"np-{new_id}", playOrder="0")
            lab = etree.SubElement(np_, f"{{{N}}}navLabel")
            etree.SubElement(lab, f"{{{N}}}text").text = new_id
            etree.SubElement(np_, f"{{{N}}}content", src=href_new)
            np_.tail = prev[0].tail
            prev[0].addnext(np_)
            t.write(path, xml_declaration=True, encoding="utf-8")
    for path in book.ncx:
        t = etree.parse(path)
        root = t.getroot()
        for k, el in enumerate(root.xpath("//ncx:navPoint|//ncx:pageTarget", namespaces=NS), 1):
            el.set("playOrder", str(k))
        t.write(path, xml_declaration=True, encoding="utf-8")


def fix_toc(book):
    seen = set()

    def fn(src, t):
        frag = src.split("#", 1)[1] if "#" in src else ""
        if frag in DROP:
            seen.add(frag)
            return None
        if frag in TOC:
            seen.add(frag)
            return TOC[frag]
        if re.fullmatch(r"(\[Pg [ivxl\d]+\] ?)+|Pages", t or ""):
            return t
        raise AssertionError(f"unexpected TOC entry {src!r} {t!r}")

    book._edit_toc(fn)
    expect(len(seen), len(DROP) + len(TOC), "TOC entries handled")


def fix(book):
    fix_front(book)
    fix_footnotes(book)
    fix_headings(book)
    fix_layout(book)
    fix_text(book)
    add_toc(book)
    fix_toc(book)
    book.set_meta(title="The Will to Power, Volume One", author="Friedrich Nietzsche")
