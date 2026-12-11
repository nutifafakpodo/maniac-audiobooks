"""The Iliad of Homer, prose translation by Lang, Leaf and Myers (Project Gutenberg #3059, 1911 revised edition).

What this module does (see POLICY.md):
  * Title page (h-0): PG header, credentials columns, imprint and HTML Contents table replaced by one
    opening paragraph; the "Done into English…" and "Contents" TOC entries are dropped.
  * Prefatory Note (h-1): small caps names written normally, dot leaders and "Books X.—XVI." ranges
    made speakable, and the two paragraphs that only explain the footnote/bracket apparatus dropped.
  * Two prefatory sonnets (h-2): given their own TOC entry; the initials A.L. / E.M. spelled out.
  * Books I-XXIV: 47 translator footnotes (p.footnote) and their 47 asterisk markers removed;
    the four bracketed translator glosses removed; the square brackets that only mark suspected
    interpolations dropped (their words kept); listed OCR typos fixed.
  * Chapter titles: (Maniac's "Opening"), "Prefatory Note", "Note to Revised Edition", "Two Sonnets", "Book I" …
  * PG licence page (h-27) dropped.
"""
import os, re
from lxml import etree
from epubtools import NS, XHTML, remove, unwrap, set_text, sub, text

PFX = "5312725024517001301_3059-"
BOOK_PAGES = range(3, 27)          # h-3 = Book I … h-26 = Book XXIV
ROMAN = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII", "XIII", "XIV",
         "XV", "XVI", "XVII", "XVIII", "XIX", "XX", "XXI", "XXII", "XXIII", "XXIV"]

OPENING = "The Iliad of Homer. Done into English prose by Andrew Lang, Walter Leaf, and Ernest Myers."

# The translators' own bracketed explanations inside Homer's text (not Homer): removed with the space before.
GLOSSES = [
    (20, r"\s*\[from\s+which\s+the\s+orators\s+spoke\]"),
    (20, r"\s*\[probably\s+a\s+lament\s+for\s+departing\s+summer\]"),
    (21, r"\s*\[i\.e\.,\s+in\s+a\s+pitched\s+battle\s+there\s+is\s+little\s+plunder,[^\[\]]*?storming\s+a\s+town\]"),
    (26, r"\s*\[in\s+his\s+reference\s+to\s+Agamemnon\]"),
]

# OCR / transcription errors: (page, pattern, replacement, expected count)
TYPOS = [
    (4, r"\bvanguished\b", "vanquished", 2),
    (17, r"\bwrondrously\b", "wondrously", 1),
    (26, r"\bthe inner hail\b", "the inner hall", 1),
    (13, r"\bremedeless\b", "remediless", 1),
    (12, r"than kine, tho drag\b", "than kine, to drag", 1),
    (25, r"\btoo with with games\b", "too with games", 1),
    (None, r"\bson of nobie Peleus\b", "son of noble Peleus", 1),
    (None, r"\bthough they were sotty\b", "though they were sorry", 1),
    (None, r"\bto the earth, yd verily\b", "to the earth, yet verily", 1),
    (None, r"\bAnchises amids the spurs\b", "Anchises amid the spurs", 1),
    (None, r"\bwrar-cry\b", "war-cry", 1),
]


def pg(book, n):
    return book.page(f"{PFX}h-{n}.htm")


def expect(n, want, what):
    assert n == want, f"Iliad: expected {want} {what}, found {n}"


def fix_title_page(book):
    p = pg(book, 0)
    h1 = p.xpath("//h:h1[@id='pgepubid00000']")
    expect(len(h1), 1, "title h1")
    assert text(h1[0]).upper().startswith("THE ILIAD OF HOMER"), text(h1[0])
    h4 = p.xpath("//h:h4")
    expect(len(h4), 2, "title-page h4 blocks")
    assert "Done into English Prose" in text(h4[0]) and "REVISED EDITION" in text(h4[1])
    h5 = p.xpath("//h:h5")
    expect(len(h5), 1, "imprint h5")
    assert "MACMILLAN" in text(h5[0])
    contents = p.xpath("//h:h2[@id='pgepubid00002']")
    expect(len(contents), 1, "Contents heading")
    tables = p.xpath("//h:table")
    expect(len(tables), 1, "Contents table")
    for el in h4 + h5 + contents + tables + p.xpath("//h:hr") + p.xpath("//h:header[@id='pg-header']"):
        remove(el)
    # One clean opening paragraph in place of the title (keeps the id the TOC points to).
    h1 = h1[0]
    new = etree.Element(f"{{{XHTML}}}p", id="pgepubid00000")
    new.text = OPENING
    new.tail = h1.tail
    h1.getparent().replace(h1, new)
    rest = [text(b) for b in p.blocks() if text(b)]
    expect(rest, [OPENING], "opening paragraph only on the title page")


def fix_prefatory(book):
    p = pg(book, 1)
    body = p.body()
    # small caps: L<small>EAF</small> -> Leaf (4 names)
    smalls = p.all("small")
    expect(len(smalls), 4, "small-caps names in the Prefatory Note")
    for s in smalls:
        assert s.text and s.text.isupper() and len(s) == 0, s.text
        s.text = s.text.lower()
        unwrap(s)
    h2 = p.xpath("//h:h2")
    expect(len(h2), 1, "Prefatory Note heading")
    assert text(h2[0]) == "PREFATORY NOTE.", text(h2[0])
    expect(sub(h2[0], r"PREFATORY NOTE\.", "Prefatory Note"), 1, "Prefatory Note heading text")
    h3 = p.xpath("//h:h3[@id='pgepubid00004']")
    expect(len(h3), 1, "Note to Revised Edition heading")
    assert text(h3[0]) == "NOTE TO REVISED EDITION"
    set_text(h3[0], "Note to Revised Edition")
    # Speakable ranges: "Books X.—XVI." -> "Books X to XVI" (3 in the list, 2 in the text).
    expect(sub(body, r"\bBooks ([IVX]+)\.—([IVX]+)\.(?=\s)", r"Books \1 to \2"), 5, "Books ranges")
    # Dot leaders in the list of who translated what: "Books I to IX . . . . . W. Leaf." -> "Books I to IX: W. Leaf."
    letter = p.all("p", "letter")
    expect(len(letter), 2, "p.letter blocks in the Prefatory Note")
    expect(sub(letter[0], r"\s*(?:\.\s*){4}(?=[A-Z]\.)", ": "), 3, "dot leaders")
    expect(sub(body, r"\bBooks X to XVI Would\b", "Books X to XVI would"), 1, "capital 'Would' after range")
    expect(sub(body, r"\bMr\. R\.W\. Raper\b", "Mr. R. W. Raper"), 1, "Raper initials")
    # Drop the two paragraphs that only explain the footnotes and square brackets we remove.
    drop = [b for b in p.all("p") if text(b).startswith(("The text followed has been that of La Roche",
                                                           "The use of square brackets has in this edition"))]
    expect(len(drop), 2, "apparatus paragraphs in the notes")
    assert "footnote" in text(drop[0]) and "brackets" in text(drop[0])
    assert "footnotes" in text(drop[1]) and "interpolation" in text(drop[1])
    for b in drop:
        remove(b)


def fix_sonnets(book):
    p = pg(book, "2")
    ps = p.all("p", "noindent")
    expect(len(ps), 2, "sonnets")
    assert text(ps[0]).startswith("The sacred soil of Ilios") and text(ps[1]).startswith("Athwart the sunrise")
    expect(sub(ps[0], r"^(\s*)A\.L\.(\s*)$", r"\1Andrew Lang\2"), 1, "A.L. signature")
    expect(sub(ps[1], r"^(\s*)E\.M\.(\s*)$", r"\1Ernest Myers\2"), 1, "E.M. signature")
    div = p.xpath("//h:body/h:div[@class='chapter']")
    expect(len(div), 1, "sonnet page div")
    div[0].set("id", "two-sonnets")


def fix_books(book):
    # Book I page opens with a stand-alone "THE ILIAD OF HOMER" heading (repeats the book title).
    p3 = pg(book, 3)
    dup = p3.xpath("//h:div[@id='pgepubid00005']")
    expect(len(dup), 1, "duplicate title div in Book I")
    assert text(dup[0]) == "THE ILIAD OF HOMER"
    remove(dup[0])

    notes = runs = glosses = opens = closes = 0
    for i, n in enumerate(BOOK_PAGES):
        p = pg(book, n)
        body = p.body()
        h2 = p.xpath("//h:h2")
        expect(len(h2), 1, f"heading on h-{n}")
        want = f"BOOK {ROMAN[i]}."
        assert text(h2[0]) == want, (n, text(h2[0]))
        sub(h2[0], r"BOOK ([IVXL]+)\.", r"Book \1")
        # Footnote bodies.
        for el in p.all("p", "footnote"):
            remove(el); notes += 1
        # Their markers: plain '*' runs glued to the text (no wrapper element).
        runs += sub(body, r"\*+", "")
        # Translator glosses in brackets.
        for gp, pat in GLOSSES:
            if gp == n:
                k = sub(body, pat, "", re.S)
                expect(k, 1, f"gloss {pat!r} on h-{n}")
                glosses += k
        # One interpolation ends inside the sentence's own full stop: "…about the crest.]." -> "…about the crest."
        if n == 24:
            expect(sub(body, r"about the crest\.\]\.", "about the crest.]"), 1, "'crest.].' on h-24")
        # Remaining brackets mark suspected interpolations: keep the words, drop the brackets.
        opens += sub(body, r"\[", "")
        closes += sub(body, r"\]", "")
    expect(notes, 47, "footnote paragraphs")
    expect(runs, 47, "footnote marker runs")
    expect(glosses, 4, "bracketed glosses")
    expect(opens, 32, "interpolation '[' brackets")
    expect(closes, 32, "interpolation ']' brackets")


def fix_typos(book):
    for n, pat, rep, want in TYPOS:
        pages = [pg(book, n)] if n is not None else [pg(book, k) for k in BOOK_PAGES]
        pat = pat.replace(" ", r"\s+")             # the source wraps lines inside paragraphs
        got = sum(sub(p.body(), pat, rep) for p in pages)
        expect(got, want, f"typo {pat!r}")


def add_sonnets_toc(book, title="Two Sonnets"):
    """Insert a TOC entry for the unheaded sonnet page (h-2) right after 'Note to Revised Edition'."""
    href = f"{PFX}h-2.htm.xhtml#two-sonnets"
    assert book.nav and book.ncx
    for path in book.nav:
        t = etree.parse(path)
        a = t.getroot().xpath("//h:nav//h:a[@id='np-5']", namespaces=NS)
        expect(len(a), 1, "nav entry np-5")
        li = a[0].getparent()
        new_li = etree.Element(f"{{{XHTML}}}li")
        new_a = etree.SubElement(new_li, f"{{{XHTML}}}a", href=href, id="np-sonnets")
        new_a.text = title
        new_li.tail = li.tail
        li.addnext(new_li)
        t.write(path, xml_declaration=True, encoding="utf-8")
    for path in book.ncx:
        t = etree.parse(path)
        root = t.getroot()
        np5 = root.xpath("//ncx:navPoint[@id='np-5']", namespaces=NS)
        expect(len(np5), 1, "NCX navPoint np-5")
        N = NS["ncx"]
        np_ = etree.Element(f"{{{N}}}navPoint", id="np-sonnets", playOrder="0")
        lab = etree.SubElement(np_, f"{{{N}}}navLabel")
        etree.SubElement(lab, f"{{{N}}}text").text = title
        etree.SubElement(np_, f"{{{N}}}content", src=href)
        np_.tail = np5[0].tail
        np5[0].addnext(np_)
        for k, el in enumerate(root.xpath("//ncx:navPoint", namespaces=NS), 1):
            el.set("playOrder", str(k))
        t.write(path, xml_declaration=True, encoding="utf-8")


def fix_toc(book):
    titles = [t for _, t in book.toc_titles()]
    assert titles[:3] == ["THE ILIAD OF HOMER", titles[1], "Contents"] and titles[1].startswith("Done into English"), titles[:3]
    assert titles[3:6] == ["PREFATORY NOTE.", "NOTE TO REVISED EDITION", "THE ILIAD OF HOMER"], titles[3:6]
    assert titles[6:30] == [f"BOOK {r}." for r in ROMAN], titles[6:30]

    def fn(src, t):
        f = os.path.basename(src)
        if f.startswith(f"{PFX}h-0.htm"):
            # With its own TOC entry the one-line title page gets merged into the next chapter
            # ("Title Page — Prefatory Note"); without one, Maniac reads it as its own "Opening" chapter.
            return None
        if f.endswith("#pgepubid00005"):            # stand-alone "THE ILIAD OF HOMER" before Book I
            return None
        if t == "PREFATORY NOTE.":
            return "Prefatory Note"
        if t == "NOTE TO REVISED EDITION":
            return "Note to Revised Edition"
        m = re.fullmatch(r"BOOK ([IVXL]+)\.", t or "")
        if m:
            return f"Book {m.group(1)}"
        return t
    book._edit_toc(fn)
    add_sonnets_toc(book)
    book.drop_page(f"{PFX}h-27.htm")              # Project Gutenberg licence


def fix(book):
    fix_title_page(book)
    fix_prefatory(book)
    fix_sonnets(book)
    fix_books(book)
    fix_typos(book)
    fix_toc(book)
    want = ["Prefatory Note", "Note to Revised Edition", "Two Sonnets"] + [f"Book {r}" for r in ROMAN]
    got = [t for _, t in book.toc_titles()]
    expect(got, want, "final TOC titles")
