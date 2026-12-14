"""The Will to Power, Volume Two (Books III and IV) — Friedrich Nietzsche, tr. Anthony M. Ludovici
(Complete Works ed. Oscar Levy, vol. 15, though the e-text title page says "Volume Seventeen";
 T. N. Foulis 1913; Project Gutenberg #52915).

What this does (see POLICY.md):
  * Front and back matter: deletes the PG header (header#pg-header) and everything after it up to
    the Translator's Preface heading in h-0: the title page and imprint ("THE WILL TO POWER / AN
    ATTEMPTED / TRANSVALUATION OF ALL VALUES / By / FRIEDRICH NIETZSCHE / TRANSLATED BY / ANTHONY M.
    LUDOVICI / VOL. II / BOOKS III AND IV / The Complete Works ... / Edited by Dr Oscar Levy / Volume
    Seventeen / T.N. FOULIS / 13 & 15 FREDERICK STREET / EDINBURGH: AND LONDON / 1913", the portrait,
    the "CONTENTS OF VOL. II." list with its page numbers). Drops the PG licence page (h-5). One clean
    opening paragraph goes in front of the Translator's Preface (the TOC anchor pgepubid00008 moves
    onto it).
  * Ludovici's Translator's Preface (about 3,200 words of readable prose guiding the reader through
    the four parts of Book III and Book IV) is kept, with its signature written "Anthony M.
    Ludovici." instead of capitals. Its citations of aphorism numbers are kept (the numbers are in
    the text) but spoken in full: "(Aph. 510)" -> "(Aphorism 510)" (10 more), "(Aphs. 651-656)" ->
    "(Aphorisms 651 to 656)" and "(Aphs. 545-555)", "in Aph, 538 this volume" -> "in Aphorism 538
    of this volume", "(1st Essay, Aph. 13)" -> "(First Essay, Aphorism 13)", "such aphorisms as Nos.
    643" -> "such aphorisms as numbers 643", "(see Will to Power, vol. i. Aph. 132)" -> "volume I,
    Aphorism 132", "chapter ix...." -> "chapter 9....", and
    "Part I., with which" / "In Part II. Nietzsche" / "through Part II. (Dionysus)" lose the full
    stop after the numeral (10) so it is not read as the end of a sentence.
  * Footnotes: all 19 markers and all 19 footnote bodies are deleted. All are the translator's
    (signed "Tr." or "TR." or plainly his): the dream-bell gloss, "vergleichen", the Stendhal source,
    "See Beyond Good and Evil, in this edition, Aph. 13", Verri, Faust ("Two souls..."), Spencer's
    Data of Ethics, "Berliner", "Rausch", "How the music makes one sleep!", Bowring's Fisherman,
    "Naturalist", the note on aristocracy, "the Olympian", Disraeli's Tancred, Carlyle, the
    Prologue in Heaven, "Unthier/Überthier", and the note on Nietzsche's loneliness.
  * Kept on purpose: the aphorism numbers 466-1067 (the standard numbering of this posthumous
    compilation), Nietzsche's own numbered and lettered lists and the sections I-IV of "Art in the
    Birth of Tragedy", his bracketed asides ("[of which Kant speaks with so much assurance]"), and
    his French, Latin and Italian quotations.
  * Headings, written in normal case without trailing full stops: "TRANSLATOR'S PREFACE.",
    "THIRD BOOK." -> "Third Book", "THE PRINCIPLES OF A NEW VALUATION.", "FOURTH BOOK" -> "Fourth
    Book", "DISCIPLINE AND BREEDING."; the seven part numerals ("I.", "II.", "III", "IV.", "I.",
    "II.", "III.") become "Part I" ... "Part IV" (a bare "I." is read as the pronoun) and the part
    names under them ("THE WILL TO POWER IN SCIENCE.", ... "ETERNAL RECURRENCE.") are written in
    normal case. Subheading "(b) The Starting-point of Epistemology.>" loses the stray ">".
    Attributions in capitals: "—HERBERT SPENCER." (twice) -> "—Herbert Spencer.", "MANZONI" ->
    "Manzoni", "—GALIANI." -> "—Galiani.".
  * Layout: two small brace tables are written as sentences. Aphorism 585: "To recognise that
    something / is thus or thus: } Antagonism in / the degrees of / To act so that something will /
    be thus or thus: } energy in / various natures." -> "To recognise that something is thus or
    thus, to act so that something will be thus or thus: antagonism in the degrees of energy in
    various natures." Aphorism 899: "New barbarians / Cynics / Experimentalists / Conquerors / The
    union of intellectual / superiority with well-being / and an overflow of strength." -> "New
    barbarians—Cynics, Experimentalists, Conquerors—the union of intellectual superiority with
    well-being and an overflow of strength."
  * Text fixes (OCR / typing slips), each listed in TYPOS: a stray italic "\\r" ("understand \\r it"),
    "Books I, and II.", "An to what" -> "As to what", "As a matter or fact", "By mean? of it",
    "Dionysian artist him who" -> "artist, him who", "in man's power By laying ... created it.
    Nietzsche wished" -> "power. By laying ... created it, Nietzsche wished", "false,:—" ->
    "false,—", "Third propositio:" -> "Third proposition", "variability—-the", "in a a life",
    "cases,,", "cases In which", "pussions", "pacivist" (2) -> "pacifist", "En oligarchic" -> "an oligarchic",
    "quite! useless", "would have! been", "Life s eternal" -> "Life's eternal", "quantity o;
    energy", "rolling back over in calculable ages" -> "incalculable ages", and lost full stops
    between sentences ("misfortunes come they are" -> "come—they are", "highest values, Method",
    "to be real, Its", "social system, A rebel", "community And", "dynamometer The", "strength The
    feeling").
  * Spoken forms: "—Inf. xv. 85." -> "—Inferno, canto 15, line 85."; ligatures "æ"/"Æ" written
    "ae"/"Ae" (aesthetic, causae, formulae, amoebae, Caesar...); "œ" is done by prep.py.
  * Greek, transliterated: "πρῶτον ψεῡδος" -> "proton pseudos", "τέλει" -> "telei", "παῑς παίζων"
    -> "pais paizon", "μηδὲν ἄγαν" -> "meden agan", "ἐγκράτεια" -> "enkrateia", "ἄσκησις" ->
    "askesis".
  * Chapter titles (TOC): Translator's Preface; Book III, Part I: The Will to Power in Science;
    Book III, Part II: The Will to Power in Nature; Book III, Part III: The Will to Power in Society
    and the Individual; Book III, Part IV: The Will to Power in Art; Book IV, Part I: The Order of
    Rank; Book IV, Part II: Dionysus; Book IV, Part III: Eternal Recurrence. The title-page,
    Contents, "THE PRINCIPLES OF A NEW VALUATION.", "I. THE WILL TO POWER IN SCIENCE.", "DISCIPLINE
    AND BREEDING.", "I. THE ORDER OF RANK." and licence entries are removed (each book's first part
    starts at the book heading).
"""
import re
from lxml import etree
from epubtools import XHTML, remove, set_text, sub, text

PFX = "7619559012110870686_52915-"
OPENING = ("The Will to Power: An Attempted Transvaluation of All Values, Volume Two. "
           "By Friedrich Nietzsche. Translated by Anthony M. Ludovici.")

TITLE_PAGE = ["THE WILL TO POWER", "AN ATTEMPTED", "TRANSVALUATION OF ALL VALUES", "By", "FRIEDRICH NIETZSCHE",
              "TRANSLATED BY", "ANTHONY M. LUDOVICI", "VOL. II", "BOOKS III AND IV",
              "The Complete Works of Friedrich Nietzsche", "The First Complete and Authorised English Translation",
              "Edited by Dr Oscar Levy", "Volume Seventeen", "T.N. FOULIS", "13 & 15 FREDERICK STREET",
              "EDINBURGH: AND LONDON", "1913", "CONTENTS OF VOL. II."]

# (page, pattern, replacement, expected count). A space in a pattern matches any whitespace.
TYPOS = [
    (0, r"^ Books I, and II\.,", " Books I and II,", 1),
    (0, r"^An to what art means", "As to what art means", 1),
    (0, r"As a matter or fact", "As a matter of fact", 1),
    (0, r"By mean\? of it", "By means of it", 1),
    (0, r"upon the Dionysian artist him who", "upon the Dionysian artist, him who", 1),
    (0, r"in man's power By laying", "in man's power. By laying", 1),
    (0, r"human will that created it\. Nietzsche wished", "human will that created it, Nietzsche wished", 1),
    (0, r"Epistemology\.>$", "Epistemology.", 1),
    (0, r"were false,:—and", "were false,—and", 1),
    (1, r"^Third propositio:$", "Third proposition", 1),             # <i>Third propositio:</i>: The
    (0, r"variability—-the", "variability—the", 1),
    (1, r"in those cases In which one", "in those cases in which one", 1),
    (1, r"in a a life after death", "in a life after death", 1),
    (3, r"In most cases,, however", "In most cases, however", 1),
    (3, r"^value of the pussions\.$", "value of the passions.", 1),
    (1, r"\bpacivist\b", "pacifist", 2),
    (1, r"^it constitutes En oligarchic", "it constitutes an oligarchic", 1),
    (0, r"causality is quite! useless", "causality is quite useless", 1),
    (4, r"would have! been reached", "would have been reached", 1),
    (4, r"Life s eternal fruitfulness", "Life's eternal fruitfulness", 1),
    (4, r"quantity o; energy", "quantity of energy", 1),
    (4, r"rolling back over in calculable ages", "rolling back over incalculable ages", 1),
    (0, r"misfortunes come they are cheats", "misfortunes come—they are cheats", 1),
    (0, r"are the highest values, $", "are the highest values. ", 1),   # , <i>Method in research</i>
    (0, r"to be real,$", "to be real.", 1),                         # <i>... to be real,</i> Its "reality"
    (1, r"the social system, A rebel", "the social system. A rebel", 1),
    (1, r"stands for the community And the same", "stands for the community. And the same", 1),
    (2, r"by means of a dynamometer The result", "by means of a dynamometer. The result", 1),
    (2, r"or of a people's strength The feeling", "or of a people's strength. The feeling", 1),
    (0, r"^HERBERT SPENCER\.$", "Herbert Spencer.", 2),
    (3, r"^MANZONI$", "Manzoni", 1),
    (3, r"^GALIANI\.$", "Galiani.", 1),
]
SPEECH = [
    (0, r"^ vol\. i\. Aph\. 132\)\.", " volume I, Aphorism 132).", 1),
    (0, r"in Aph, 538 this volume", "in Aphorism 538 of this volume", 1),
    (0, r"\(1st Essay, Aph\. 13\)", "(First Essay, Aphorism 13)", 1),
    (0, r"\(Aphs\. (\d+)-(\d+)\)", r"(Aphorisms \1 to \2)", 2),
    (0, r"\bAph\. (?=\d)", "Aphorism ", 10),
    (0, r"\bPart ([IV]+)\.(?=[,)]| [a-z(]| Nietzsche)", r"Part \1", 10),
    (0, r"such aphorisms as Nos\. 643", "such aphorisms as numbers 643", 1),
    (0, r"new edition, chapter ix\.\.\.\.", "new edition, chapter 9....", 1),
    (3, r"^ xv\. 85\.$", ", canto 15, line 85.", 1),                # <i>Inf.</i> xv. 85.
]
GREEK = [
    (0, "πρῶτον ψεῡδος", "proton pseudos", 1),
    (1, "τέλει", "telei", 1),
    (2, "παῑς παίζων", "pais paizon", 1),
    (3, "μηδὲν ἄγαν", "meden agan", 1),
    (3, "ἐγκράτεια", "enkrateia", 1),
    (3, "ἄσκησις", "askesis", 1),
]

TOC = {
    "pgepubid00008": "Translator's Preface",
    "pgepubid00022": "Book III, Part I: The Will to Power in Science",
    "pgepubid00132": "Book III, Part II: The Will to Power in Nature",
    "pgepubid00207": "Book III, Part III: The Will to Power in Society and the Individual",
    "pgepubid00264": "Book III, Part IV: The Will to Power in Art",
    "pgepubid00319": "Book IV, Part I: The Order of Rank",
    "pgepubid00416": "Book IV, Part II: Dionysus",
    "pgepubid00451": "Book IV, Part III: Eternal Recurrence",
}
DROP = {f"pgepubid0000{i}" for i in range(7)} | {"pgepubid00023", "pgepubid00025", "pgepubid00320",
                                                  "pgepubid00322"}
# (page, id, old numeral, new numeral, old name, new name)
PARTS = [
    (0, "pgepubid00025", "I.", "Part I", "THE WILL TO POWER IN SCIENCE.", "The Will to Power in Science"),
    (1, "pgepubid00132", "II.", "Part II", "THE WILL TO POWER IN NATURE.", "The Will to Power in Nature"),
    (1, "pgepubid00207", "III", "Part III", "THE WILL TO POWER AS EXEMPLIFIED IN SOCIETY AND THE INDIVIDUAL.",
     "The Will to Power as Exemplified in Society and the Individual"),
    (2, "pgepubid00264", "IV.", "Part IV", "THE WILL TO POWER IN ART.", "The Will to Power in Art"),
    (2, "pgepubid00322", "I.", "Part I", "THE ORDER OF RANK.", "The Order of Rank"),
    (3, "pgepubid00416", "II.", "Part II", "DIONYSUS.", "Dionysus"),
    (4, "pgepubid00451", "III.", "Part III", "ETERNAL RECURRENCE.", "Eternal Recurrence"),
]


def pg(book, n):
    return book.page(f"{PFX}h-{n}.htm")


def H(tag):
    return f"{{{XHTML}}}{tag}"


def expect(n, want, what):
    assert n == want, f"Will to Power II: expected {want} {what}, found {n}"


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


def para(s):
    p = etree.Element(H("p"))
    p.text = s
    p.tail = "\n"
    return p


def fix_front(book):
    h0 = pg(book, 0)
    hdr = by_id(h0, "pg-header")
    tp = by_id(h0, "pgepubid00008")
    assert text(tp) == "TRANSLATOR'S PREFACE.", text(tp)
    doomed, el = [], hdr.getnext()
    while el is not tp:
        doomed.append(el)
        el = el.getnext()
    got = [text(e) for e in doomed if text(e)]
    assert got[:18] == TITLE_PAGE, got[:18]
    assert len(got) == 19 and got[18].startswith("Third Book. the Principles of a New Valuation.") \
        and got[18].endswith("III. Eternal Recurrence 422"), got[18:]
    remove(hdr)
    for e in doomed:
        remove(e)
    set_text(tp, "Translator's Preface")
    del tp.attrib["id"]
    p = para(OPENING)
    p.set("id", "pgepubid00008")
    tp.addprevious(p)
    sig = [q for q in h0.all("p") if text(q) == "ANTHONY M. LUDOVICI."]
    expect(len(sig), 1, "Translator's Preface signature")
    set_text(sig[0], "Anthony M. Ludovici.")
    assert pg(book, 5).xpath("//*[@id='pg-footer']"), "h-5 is not the PG licence"
    book.drop_page(f"{PFX}h-5.htm")


def fix_footnotes(book):
    anchors = bodies = 0
    for n in range(5):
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
            remove(div)
            bodies += 1
    expect(anchors, 19, "footnote markers")
    expect(bodies, 19, "footnote bodies")


def fix_headings(book):
    heading(pg(book, 0), "pgepubid00022", "THIRD BOOK.", "Third Book")
    heading(pg(book, 0), "pgepubid00023", "THE PRINCIPLES OF A NEW VALUATION.", "The Principles of a New Valuation")
    heading(pg(book, 2), "pgepubid00319", "FOURTH BOOK", "Fourth Book")
    heading(pg(book, 2), "pgepubid00320", "DISCIPLINE AND BREEDING.", "Discipline and Breeding")
    for n, i, old, new, old_name, new_name in PARTS:
        el = heading(pg(book, n), i, old, new)
        name = nxt(el)
        assert text(name) == old_name, (i, text(name))
        set_text(name, new_name)
    for n in range(5):
        for el in pg(book, n).xpath("//h:h1|//h:h2|//h:h3|//h:h4|//h:h5|//h:p[@class='title' or @class='title2']"):
            assert not re.search(r"\b(?![IVXLC]+\b)[A-Z]{3,}", text(el)), text(el)


def cells(table):
    return " ".join(text(td) for td in table.xpath(".//h:td", namespaces={"h": XHTML}) if text(td))


def fix_tables(book):
    t1 = pg(book, 0).xpath("//h:table")
    expect(len(t1), 1, "table in h-0")
    assert cells(t1[0]) == ("To recognise that something } Antagonism in is thus or thus: } the degrees of "
                           "To act so that something will } energy in be thus or thus: } various natures."), cells(t1[0])
    t1[0].addprevious(para("To recognise that something is thus or thus, to act so that something will be thus "
                           "or thus: antagonism in the degrees of energy in various natures."))
    remove(t1[0])
    t3 = pg(book, 3).xpath("//h:table")
    expect(len(t3), 1, "table in h-3")
    assert cells(t3[0]) == ("New barbarians Cynics The union of intellectual Experimentalists superiority with "
                           "well-being Conquerors and an overflow of strength."), cells(t3[0])
    t3[0].addprevious(para("New barbarians—Cynics, Experimentalists, Conquerors—the union of intellectual "
                           "superiority with well-being and an overflow of strength."))
    remove(t3[0])


def fix_text(book):
    # stray italic "\r" in "as the epistemologists understand <i>\r</i> it"
    r = [i for i in pg(book, 0).all("i") if text(i) == "\\r"]
    expect(len(r), 1, "stray \\r")
    assert re.match(r" it, never takes", r[0].tail or ""), r[0].tail
    r[0].tail = r[0].tail.lstrip()
    remove(r[0])
    # "—<i>Inf.</i> xv. 85." -> "—Inferno, canto 15, line 85."
    inf = [i for i in pg(book, 3).all("i") if text(i) == "Inf."]
    expect(len(inf), 1, "Inf. citation")
    set_text(inf[0], "Inferno")
    bad = []
    for n, pat, rep, want in TYPOS + SPEECH + GREEK:
        got = sub(pg(book, n).body(), pat.replace(" ", r"\s+"), rep, re.M)
        if got != want:
            bad.append((n, pat, got, want))
    assert not bad, bad
    k = sum(sub(pg(book, n).body(), "æ", "ae") + sub(pg(book, n).body(), "Æ", "Ae") for n in range(5))
    expect(k, 49, "æ ligatures")
    for n in range(5):
        t = "".join(pg(book, n).body().itertext())
        left = re.findall(r"[Ͱ-Ͽἀ-῿]|\[\d+\]|\bAphs?\.|\\r|TRANSLATOR'S NOTE|\bSt\. |[A-Z]{4,}", t)
        assert not left, (n, left)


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
    fix_tables(book)
    fix_text(book)
    fix_toc(book)
    book.set_meta(title="The Will to Power, Volume Two", author="Friedrich Nietzsche")
