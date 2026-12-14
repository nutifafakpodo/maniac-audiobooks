"""The Analects — Confucius, tr. James Legge (Project Gutenberg #3330, the English translation
from Legge's "The Chinese Classics", vol. I).

The source is a plain-text Gutenberg file wrapped in one XHTML page (3330-0.txt.xhtml, plus the
licence page 3330-1). The digitizer kept the printed book's page breaks, so the <p>s are pages,
not paragraphs: sentences are cut at every page end, and some pages keep their hard line breaks
(<br/>), which Maniac reads as one "paragraph" per printed line. The TOC has only "Book I" and
"Book II", so Books II-XX were read as one 28,000-word chapter. Every chapter and every one of
Legge's numbered verses starts on a new line indented with 8 spaces (or non-breaking spaces),
which is how the text is rebuilt here.

What this does (see POLICY.md):
  * Opening: removes the PG header, the "note from the digitizer" (about page breaks and other
    PG files), and the title-page lines ("THE CHINESE CLASSICS / with a translation, critical and
    exegetical notes, prolegomena, and copious indexes / by James Legge / IN FIVE VOLUMES /
    CONFUCIAN ANALECTS THE GREAT LEARNING THE DOCTRINE OF THE MEAN"), and puts one clean opening
    paragraph before Book I. There is no translator's preface or introduction in this file.
  * Drops page 3330-1 (Project Gutenberg licence).
  * Rebuilds the text from the indentation: one heading per Book ("Book I: Hsio R" ...
    "Book XX: Yao Yueh"; the names are the books' traditional titles, their opening words, in
    Legge's romanization), and one paragraph per chapter, so the page-break splits and the
    line-per-paragraph pages are gone (2 pages start a chapter without the indent; they are
    recognised by the "CHAP." they start with).
  * Keeps the work's chapter numbering (the traditional division of each Book into chapters,
    by which the Analects are cited) as a short spoken heading "Chapter IV" (an <h3>) before
    each chapter's paragraph ("CHAP. IV." and "CHAPTER I." written out the same way). The label
    is its own block on purpose: Maniac deletes a run of 4+ short paragraphs starting
    "Chapter <numeral>" as a table of contents, which would swallow runs of short sayings.
    Six chapter numbers are misprinted in the source and are given their right number: II.18
    (printed XVII), III.18 (printed XVII), III.23 (printed XXXII), V.8 (printed VII), IX.23
    (printed XXV), XIV.47 (printed XLVI). Three labels lacking their full stop ("CHAP II",
    "CHAP III", "CHAP. XVII") are normalised.
  * Deletes Legge's verse numbers inside chapters ("1.", "2.", ...: his sub-divisions of the
    chapters, like Giles' verse numbers in The Art of War); the verses of a chapter are joined
    into its paragraph.
  * Legge's parenthesised supplied words keep the words and lose the brackets (12 places, e.g.
    "follows (the preparation of) the plain ground", "the (truly) virtuous man", "(They cannot do
    so) because"). In XIV.19 "considered WAN (the accomplished)" becomes "considered Wan, the
    accomplished", keeping Legge's gloss of the title as an apposition.
  * ALL-CAPS words in normal case: emphasis "THIS" (2), "THAT", "HE", "ME", "GOOD", "COMPLETE"
    (3), "RECIPROCITY" lowercased; names "YUNG ode", "FANG bird", "O FANG! O FANG!", "WAN" and the
    titles in XVI.14 ("FU ZAN", "HSIAO T'UNG", "CHUN FU ZAN", "K'WA HSIAO CHUN") in title case.
  * Rejoins 12 words split at a line-end hyphen ("well- defined", "adminis- trative",
    "Tsze- chang", "Kung- hsi", "Music- master", ...).
  * Typing errors fixed: III.19 "according to according to" -> "according to"; XII.4 "said Nui"
    -> "said Niu"; XII.11 "if, indeed; the prince" -> "if, indeed, the prince"; XII.22 "A Little
    while" -> "A little while"; full stops for commas before a quotation (V.18 "replied.",
    XV.41 "saying.", XVI.1 "said."); missing or doubled quotation marks in I.5, III.11, V.3,
    VII.13 and XII.9.
  * Chapter titles: Book I: Hsio R ... Book XX: Yao Yueh. The TOC entries "THE CHINESE CLASSICS",
    "IN FIVE VOLUMES" and the licence are removed; the nav and the NCX are rewritten with the 20
    Books.
"""
import re
from lxml import etree
from epubtools import NS, XHTML, text

OPENING = "The Analects. By Confucius. Translated by James Legge."
PAGE = "3330-0.txt.xhtml"
LICENCE = "3330-1.txt.xhtml"
ROMAN = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII", "XIII", "XIV",
         "XV", "XVI", "XVII", "XVIII", "XIX", "XX"]
NAMES = {  # source heading -> title-case name
    "HSIO R.": "Hsio R", "WEI CHANG.": "Wei Chang", "PA YIH.": "Pa Yih", "LE JIN.": "Le Jin",
    "KUNG-YE CH'ANG.": "Kung-ye Ch'ang", "YUNG YEY.": "Yung Yey", "SHU R.": "Shu R",
    "T'AI-PO.": "T'ai-po", "TSZE HAN.": "Tsze Han", "HEANG TANG.": "Heang Tang",
    "HSIEN TSIN.": "Hsien Tsin", "YEN YUAN.": "Yen Yuan", "TSZE-LU.": "Tsze-lu",
    "HSIEN WAN.": "Hsien Wan", "WEI LING KUNG.": "Wei Ling Kung", "KE SHE.": "Ke She",
    "YANG HO.": "Yang Ho", "WEI TSZE.": "Wei Tsze", "TSZE-CHANG.": "Tsze-chang",
    "YAO YUEH.": "Yao Yueh"}
CHAPTER_COUNTS = [16, 24, 26, 26, 27, 28, 37, 21, 30, 18, 25, 24, 30, 47, 41, 14, 26, 11, 25, 3]
# (book, right chapter number) -> number printed in the source
MISNUMBERED = {("II", "XVIII"): "XVII", ("III", "XVIII"): "XVII", ("III", "XXIII"): "XXXII",
               ("V", "VIII"): "VII", ("IX", "XXIII"): "XXV", ("XIV", "XLVII"): "XLVI"}

# (book, chapter, old, new): each old string must occur exactly once in that chapter
FIXES = [
    # missing / doubled quotation marks, full stops for commas, typing errors
    ("I", "V", "The Master said, To rule", "The Master said, 'To rule"),
    ("III", "XI", "look on this;— pointing", "look on this;'— pointing"),
    ("III", "XIX", "according to according to", "according to"),
    ("V", "III", "of me, Ts'ze? The Master", "of me, Ts'ze?' The Master"),
    ("V", "XVIII", "The Master replied. 'He was loyal.'", "The Master replied, 'He was loyal.'"),
    ("VII", "XIII", "'I did not think'' he said", "'I did not think,' he said"),
    ("XII", "IV", "said Nui;", "said Niu;"),
    ("XII", "IX", "'With two tenths, said the duke", "'With two tenths,' said the duke"),
    ("XII", "XI", "'if, indeed; the prince", "'if, indeed, the prince"),
    ("XII", "XXII", "'A Little while ago", "'A little while ago"),
    ("XV", "XLI", "asked, saying. 'Is it the rule", "asked, saying, 'Is it the rule"),
    ("XVI", "I", "Confucius said. 'Ch'iu, the superior", "Confucius said, 'Ch'iu, the superior"),
    # words split at a line-end hyphen
    ("III", "VIII", "well- defined", "well-defined"),
    ("V", "XVIII", "Tsze- wan", "Tsze-wan"),
    ("VI", "VII", "Min Tsze- ch'ien", "Min Tsze-ch'ien"),
    ("VIII", "XIII", "ill- governed", "ill-governed"),
    ("XI", "II", "adminis- trative", "administrative"),
    ("XI", "XXV", "Kung- hsi Hwa", "Kung-hsi Hwa"),
    ("XIV", "XIV", "Kung- shu Wan", "Kung-shu Wan"),
    ("XIV", "XIX", "family- minister", "family-minister"),
    ("XV", "XLI", "Music- master", "Music-master"),
    ("XVIII", "II", "thrice- repeated", "thrice-repeated"),
    ("XVIII", "XI", "Po- kwo", "Po-kwo"),
    ("XIX", "III", "Tsze- chang asked", "Tsze-chang asked"),
    # ALL CAPS
    ("II", "VIII", "is THIS to be", "is this to be"),
    ("II", "XXI", "there be THAT—", "there be that—"),
    ("III", "II", "the YUNG ode", "the Yung ode"),
    ("V", "V", "assurance of THIS.", "assurance of this."),
    ("VI", "II", "Yen Hui; HE loved", "Yen Hui; he loved"),
    ("IX", "VIII", "The FANG bird", "The Fang bird"),
    ("XI", "XIX", "of the GOOD man", "of the good man"),
    ("XIV", "XIII", "constituted a COMPLETE man", "constituted a complete man"),
    ("XIV", "XIII", "might be reckoned a COMPLETE man", "might be reckoned a complete man"),
    ("XIV", "XIII", "may be reckoned a COMPLETE man", "may be reckoned a complete man"),
    ("XIV", "XIX", "considered WAN (the accomplished).", "considered Wan, the accomplished."),
    ("XV", "XXIII", "Is not RECIPROCITY such", "Is not reciprocity such"),
    ("XVI", "XIV", "called by him FU ZAN. She calls herself HSIAO T'UNG.",
     "called by him Fu Zan. She calls herself Hsiao T'ung."),
    ("XVI", "XIV", "call her CHUN FU ZAN, and,", "call her Chun Fu Zan, and,"),
    ("XVI", "XIV", "call her K'WA HSIAO CHUN.", "call her K'wa Hsiao Chun."),
    ("XVI", "XIV", "also call her CHUN FU ZAN.", "also call her Chun Fu Zan."),
    ("XVII", "V", "he has invited ME?", "he has invited me?"),
    ("XVIII", "V", "'O FANG! O FANG!", "'O Fang! O Fang!"),
]
N_PARENS = 12


def parse_book_text(parts):
    """Raw text of one Book (its page elements, in order) -> [(printed chapter no., [verses])]."""
    s = "\n" + "\n".join(parts)
    units = re.split(r"\n[ \t ]{6,}(?=\S)", s)
    assert units[0].strip() == "", units[0][:80]
    chapters = []
    for u in units[1:]:
        u = re.sub(r"\s+", " ", u).strip()
        m = re.match(r"(?:CHAPTER|CHAP\.?) ([IVXL]+)\.? +(?:1\. +)?", u)
        if m:
            chapters.append((m.group(1), [u[m.end():]]))
            continue
        m = re.match(r"\d{1,2}\. +", u)
        assert m and chapters, u[:80]
        chapters[-1][1].append(u[m.end():])
    return chapters


def roman(n):
    out = ""
    for v, r in [(40, "XL"), (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")]:
        while n >= v:
            out += r
            n -= v
    return out


def new(tag, s, **attrs):
    el = etree.Element(f"{{{XHTML}}}{tag}", **attrs)
    el.text = s
    el.tail = "\n\n"
    return el


def rewrite_toc(book, entries):
    """Replace the whole TOC (nav and NCX) with entries [(href, title)]."""
    for path in book.nav:
        t = etree.parse(path)
        navs = t.getroot().xpath("//h:nav[@*[local-name()='type']='toc']", namespaces=NS)
        assert len(navs) == 1
        ol = navs[0].xpath("./h:ol", namespaces=NS)
        assert len(ol) == 1
        ol = ol[0]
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
        navmap = t.getroot().xpath("//ncx:navMap", namespaces=NS)
        assert len(navmap) == 1
        navmap = navmap[0]
        for c in list(navmap):
            navmap.remove(c)
        for k, (href, title) in enumerate(entries, 1):
            np_ = etree.SubElement(navmap, f"{{{N}}}navPoint", id=f"np-{k}", playOrder=str(k))
            lab = etree.SubElement(np_, f"{{{N}}}navLabel")
            etree.SubElement(lab, f"{{{N}}}text").text = title
            etree.SubElement(np_, f"{{{N}}}content", src=href)
        t.write(path, xml_declaration=True, encoding="utf-8")


def fix(book):
    page = book.page(PAGE)
    lic = book.page(LICENCE)
    assert lic.xpath("//*[@id='pg-footer']"), "licence page not where expected"
    book.drop_page(LICENCE)

    body = page.body()
    els = list(body)
    # ---- front matter: PG header, digitizer's note, title page --------------------------------
    ids = [e.get("id") for e in els]
    start = ids.index("id00008")
    front = els[:start]
    assert ids[:start] == ["pg-header", "id00000", "id00001", "id00002", "id00003", "id00004",
                           "id00005", "id00006", "id00007"], ids[:start]
    assert text(front[1]) == "A note from the digitizer"
    assert "preserves the original page breaks" in text(front[2])
    assert text(front[3]).startswith("The original Chinese of the CONFUCIAN ANALECTS")
    assert text(front[4]) == "THE CHINESE CLASSICS" and text(front[6]) == "by James Legge"
    assert text(front[8]) == "CONFUCIAN ANALECTS THE GREAT LEARNING THE DOCTRINE OF THE MEAN"

    # ---- split the rest into Books -----------------------------------------------------------
    books = []          # [roman, name, [raw texts]]
    for e in els[start:]:
        assert etree.QName(e).localname in ("p", "h2", "h4", "h5"), e.tag
        t = "".join(e.itertext())
        m = re.fullmatch(r"\s*(?:CONFUCIAN ANALECTS\.\s*)?BOOK ([IVX]+)\.\s+(.+?)\s*", t, re.S)
        if m:
            books.append([m.group(1), re.sub(r"\s+", " ", m.group(2)), []])
            continue
        # two pages begin a chapter without the 8-space indent the others have
        if re.match(r"(?:CHAPTER|CHAP\.?) ", t):
            t = "        " + t
        books[-1][2].append(t)
    assert [b[0] for b in books] == ROMAN, [b[0] for b in books]
    assert [b[1] for b in books] == list(NAMES), [b[1] for b in books]

    content = {}        # (book, chapter) -> paragraph text without the label
    order = []
    misnumbered = {}
    for (bk, name, parts), count in zip(books, CHAPTER_COUNTS):
        chapters = parse_book_text(parts)
        assert len(chapters) == count, (bk, len(chapters))
        for i, (printed, verses) in enumerate(chapters, 1):
            ch = roman(i)
            if printed != ch:
                misnumbered[(bk, ch)] = printed
            content[(bk, ch)] = " ".join(verses)
            order.append((bk, ch))
    assert misnumbered == MISNUMBERED, misnumbered

    for bk, ch, old, new_s in FIXES:
        s = content[(bk, ch)]
        assert s.count(old) == 1, (bk, ch, old, s.count(old))
        content[(bk, ch)] = s.replace(old, new_s)
    n = 0
    for key, s in content.items():
        content[key], k = re.subn(r"\(([^()]*)\)", r"\1", s)
        n += k
    assert n == N_PARENS, n
    for key, s in content.items():
        assert not re.search(r"\d|[()\[\]]|\w- ", s), (key, s)
        caps = set(re.findall(r"\b[A-Z]{2,}\b", s)) - {"I"}
        assert not caps, (key, caps)
        content[key] = re.sub(r"  +", " ", s)

    # ---- rebuild the page --------------------------------------------------------------------
    for e in els:
        body.remove(e)
    body.text = "\n"
    opening = new("p", OPENING, id="analects-opening")
    body.append(opening)
    toc = []
    for bk, name, _ in books:
        title = f"Book {bk}: {NAMES[name]}"
        hid = f"book-{bk}"
        body.append(new("h2", title, id=hid))
        toc.append(("analects-opening" if bk == "I" else hid, title))
        for b, ch in order:
            if b == bk:
                body.append(new("h3", f"Chapter {ch}"))
                body.append(new("p", content[(b, ch)]))
    page.dirty = True

    # ---- table of contents and metadata --------------------------------------------------------
    href = [h for h in book.spine if h.endswith(PAGE)][0]
    rewrite_toc(book, [(f"{href}#{anchor}", title) for anchor, title in toc])
    book.set_meta(title="The Analects", author="Confucius")
