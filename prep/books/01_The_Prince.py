"""The Prince (Gutenberg #1232, tr. W. K. Marriott) — cleaning rules.

Keeps Marriott's Introduction (readable prose) minus its bibliography, the
Dedication, the 26 chapters and the two appended works (Valentino, Castruccio).
Removes the 48 translator footnotes, the editorial 1.-6. numbering in ch. XX,
the "Æt." date junk in the intro headings, and gives the book one opening line.
"""
import re
from lxml import etree
from epubtools import NS, XHTML, remove, set_text, sub, text, titlecase

OPENING = "The Prince. By Niccolò Machiavelli. Translated by W. K. Marriott."
PAGE = "649227996494006468_1232-h-{}.htm"

ROMAN = r"[IVXLC]+"


def tc(s):
    """Title case for an ALL-CAPS heading that holds no roman numerals.
    epubtools.titlecase keeps any word made only of I/V/X/L/C/D/M (e.g. DID, CIVIL),
    so re-case those here."""
    s = titlecase(re.sub(r"\s+", " ", s).strip().rstrip("."))
    s = re.sub(r"\b[A-Z]{2,}\b", lambda m: m.group(0)[0] + m.group(0)[1:].lower(), s)
    return s


def chapter_title(raw):
    """'CHAPTER XVIII.[1] CONCERNING ...' -> 'Chapter XVIII: Concerning ...'"""
    m = re.fullmatch(rf"CHAPTER ({ROMAN})\.(?:\[\d+\])?\s+(.+)", raw.strip())
    assert m, raw
    return f"Chapter {m.group(1)}: {tc(m.group(2))}"


INTRO_TITLES = {
    "INTRODUCTION": "Introduction",
    "YOUTH — Æt. 1-25—1469-94": "Youth",
    "OFFICE — Æt. 25-43—1494-1512": "Office",
    "LITERATURE AND DEATH — Æt. 43-58—1512-27": "Literature and Death",
    "THE MAN AND HIS WORKS": "The Man and His Works",
    "DEDICATION": "Dedication",
}

VALENTINO = ("Description of the Methods Adopted by the Duke Valentino When Murdering "
             "Vitellozzo Vitelli, Oliverotto da Fermo, the Signor Pagolo, and the Duke di Gravina Orsini")
CASTRUCCIO = "The Life of Castruccio Castracani of Lucca"

# Maniac cuts TOC titles at 110 characters (mid-phrase ellipsis). For the three longer ones the
# TOC gets a leading part of the heading, ending at a natural break; the body keeps the full heading.
SHORT_TOC = {
    "Chapter IV: Why the Kingdom of Darius, Conquered by Alexander, Did Not Rebel Against the "
    "Successors of Alexander at His Death":
        "Chapter IV: Why the Kingdom of Darius, Conquered by Alexander, Did Not Rebel",
    "Chapter V: Concerning the Way to Govern Cities or Principalities Which Lived Under Their Own "
    "Laws Before They Were Annexed":
        "Chapter V: Concerning the Way to Govern Cities or Principalities Which Lived Under Their Own Laws",
    VALENTINO: "Description of the Methods Adopted by the Duke Valentino",
}


def new_title(t):
    new = _new_title(t)
    return SHORT_TOC.get(new, new) if new else new


def _new_title(t):
    t = re.sub(r"\s+", " ", t or "").strip()
    if t in ("Translated by W. K. Marriott", "Contents", "THE PRINCE",
             "CASTRUCCIO CASTRACANI 1284-1328"):
        return None                                    # folded into neighbouring chapter
    if t in INTRO_TITLES:
        return INTRO_TITLES[t]
    if t.startswith("CHAPTER "):
        return chapter_title(t)
    if t.startswith("DESCRIPTION OF THE METHODS ADOPTED BY THE DUKE VALENTINO"):
        return VALENTINO
    if t == "THE LIFE OF CASTRUCCIO CASTRACANI OF LUCCA":
        return CASTRUCCIO
    if t == "THE FULL PROJECT GUTENBERG™ LICENSE":
        return t                                       # PG footer; Maniac already skips it
    raise AssertionError(f"unexpected TOC entry {t!r}")


def fix(book):
    # ---------- Opening: replace title page + blurb with one paragraph ----------
    h0 = book.page(PAGE.format(0))
    assert h0.xpath("//h:h1[normalize-space()='The Prince']"), "title page h1 missing"
    blurb = book.page(PAGE.format(1)).all("p", cls="letter")
    assert len(blurb) == 1 and text(blurb[0]).startswith("Nicolo Machiavelli, born at Florence"), "blurb missing"
    intro = book.page(PAGE.format(2))
    div = intro.xpath("//h:div[@id='pgepubid00003']")
    assert len(div) == 1 and text(div[0]).startswith("INTRODUCTION"), "Introduction div missing"
    p = etree.Element(f"{{{XHTML}}}p")
    p.text = OPENING
    p.tail = "\n\n"
    div[0].insert(0, p)                                # inside the Introduction's TOC anchor
    # title page (h-0) and blurb page (h-1) leave the spine; their TOC entries go too
    book.drop_page(PAGE.format(0) + ".")
    book.drop_page(PAGE.format(1) + ".")

    # ---------- Footnotes: 48 bodies (p.footnote) + 48 in-text markers ----------
    notes, refs = [], []
    for page in book.pages():
        notes += page.all("p", cls="footnote")
        refs += page.all("a", id_prefix="fnref-")
    assert len(notes) == 48, f"expected 48 footnotes, found {len(notes)}"
    assert len(refs) == 48, f"expected 48 footnote markers, found {len(refs)}"
    for el in notes + refs:
        remove(el)

    # ---------- Intro: drop the bibliography at the end of THE MAN AND HIS WORKS ----------
    h6 = book.page(PAGE.format(6))
    head = [p for p in h6.all("p", cls="p2") if text(p) == "The following is a list of the works of Machiavelli:"]
    assert len(head) == 1, "bibliography lead-in missing"
    tail = [head[0]] + list(head[0].itersiblings())
    assert len(tail) == 5 and text(tail[1]).startswith("Principal works.") \
        and text(tail[-1]).startswith("Minor works."), [text(x)[:30] for x in tail]
    for el in tail:
        remove(el)

    # ---------- Ch. XX: editorial 1.-6. paragraph numbers ----------
    h27 = book.page(PAGE.format(27))
    n = 0
    for p in h27.all("p"):
        if p.text and re.match(r"\s*[1-6]\. [A-Z]", p.text):
            p.text = re.sub(r"^\s*[1-6]\. ", "", p.text, count=1)
            n += 1
    assert n == 6, f"ch. XX: expected 6 numbered paragraphs, found {n}"

    # ---------- Ch. XXVI: Marriott's English verse rendering of the Petrarch quotation ----------
    # Machiavelli quotes Petrarch in Italian; Marriott appends Edward Dacre's 1640 English
    # rendering and its attribution in the same p.poem. That is translator's gloss (POLICY), and
    # the parallel Christopher Pitt rendering of the Virgil in ch. XVII goes with the footnotes.
    # Keep the four Italian lines, drop the blank line, the English quatrain and "Edward Dacre, 1640."
    h33 = book.page(PAGE.format(33))
    poem = [p for p in h33.all("p", cls="poem") if text(p).startswith("Virtu contro al Furore")]
    assert len(poem) == 1, "ch. XXVI Petrarch quotation missing"
    brs = poem[0].xpath("./h:br", namespaces=NS)
    assert len(brs) == 10 and brs[2].tail.strip() == "Negli italici cuor non e ancor morto." \
        and brs[4].tail.strip().startswith("Virtue against fury") \
        and brs[9].tail.strip() == "Edward Dacre, 1640.", [b.tail for b in brs]
    for br in brs[3:]:
        poem[0].remove(br)                             # lxml drops each br's tail with it
    brs[2].tail = brs[2].tail.rstrip() + "\n"

    # ---------- Castruccio: all-caps emphasis -> sentence case ----------
    h35 = book.page(PAGE.format(35))
    n = sub(h35.body(), r"\(Francesco\) had always shown to HIM,", "(Francesco) had always shown to him,")
    assert n == 1, f"Castruccio 'HIM': expected 1, found {n}"

    # ---------- Castruccio: drop the 'CASTRUCCIO CASTRACANI 1284-1328' sub-heading ----------
    sub_h = [h for h in h35.all("h3") if text(h) == "CASTRUCCIO CASTRACANI 1284-1328"]
    assert len(sub_h) == 1, "Castruccio sub-heading missing"
    remove(sub_h[0])

    # ---------- Part title 'THE PRINCE': move it inside Chapter I's TOC anchor ----------
    # (its own TOC entry is dropped, so left in place it would end the Dedication chapter)
    h8 = book.page(PAGE.format(8))
    part = h8.xpath("//h:div[@id='pgepubid00009']")
    ch1 = h8.xpath("//h:div[@id='pgepubid00010']")
    assert len(part) == 1 and len(ch1) == 1 and text(part[0]) == "THE PRINCE", "part title missing"
    h2 = part[0].xpath("./h:h2", namespaces=NS)[0]
    set_text(h2, "The Prince")
    h2.tail = "\n\n"
    ch1[0].insert(0, h2)
    remove(part[0])

    # ---------- In-text headings: same clean wording as the chapter titles ----------
    seen = 0
    for page in book.pages():
        for h in page.all("h2"):
            t = text(h)
            if t in INTRO_TITLES:
                set_text(h, INTRO_TITLES[t]); seen += 1
            elif t.startswith("CHAPTER "):
                set_text(h, chapter_title(t)); seen += 1
            elif t.startswith("DESCRIPTION OF THE METHODS"):
                set_text(h, VALENTINO); seen += 1
            elif t == "THE LIFE OF CASTRUCCIO CASTRACANI OF LUCCA":
                set_text(h, CASTRUCCIO); seen += 1
        for p in page.all("p", cls="center"):
            t = text(p)
            if t == "BY NICOLO MACHIAVELLI":
                set_text(p, "By Nicolo Machiavelli"); seen += 1
            elif t == "WRITTEN BY NICOLO MACHIAVELLI":
                set_text(p, "Written by Nicolo Machiavelli"); seen += 1
            elif t == "And sent to his friends ZANOBI BUONDELMONTI And LUIGI ALAMANNI":
                set_text(p, "And sent to his friends Zanobi Buondelmonti and Luigi Alamanni"); seen += 1
    # 6 intro/dedication + 26 chapters + 2 appended works + 3 centred lines
    assert seen == 37, f"expected 37 headings rewritten, got {seen}"

    # ---------- Table of contents ----------
    book.retitle(new_title)
    book.set_meta(title="The Prince", author="Niccolò Machiavelli")
