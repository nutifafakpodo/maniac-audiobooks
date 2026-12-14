"""The Confessions — Saint Augustine, tr. E. B. Pusey (Project Gutenberg #3296).

The text sits on four spine pages: h-0 (PG header, title page, CONTENTS, Books I-IV), h-1
(Books V-VIII), h-2 (Books IX-X), h-3 (Books XI-XIII). h-4 holds the closing line
"GRATIAS TIBI DOMINE" followed by the PG licence. The e-text has no translator's preface,
no footnotes, no Scripture references, no Greek script and no page numbers.

What this does (see POLICY.md):
  * Opening: deletes everything in h-0 before the BOOK I heading: the PG header, the title page
    ("THE CONFESSIONS / OF / SAINT AUGUSTINE", "By Saint Augustine", "Bishop of Hippo",
    "Translated by E. B. Pusey (Edward Bouverie)", "AD 401"), the CONTENTS list of the thirteen
    books, and the empty spacer paragraphs and rules between them. One clean opening paragraph
    is put before the Book I heading (the Book I TOC anchor moves from the heading to this
    paragraph, so it opens the Book I chapter). The TOC entry of the title page is removed.
  * Book headings "BOOK I" ... "BOOK XIII" are put in normal case ("Book I" ...).
  * All-caps passages in sentence case (both are small capitals in the printed Pusey):
    Book VII, "Yet verily, I AM that I AM." -> "I Am that I Am" (so "AM" is not read as "A.M.");
    "it arrived at THAT WHICH IS." -> "That Which Is".
  * Typing error: Book XII, "this being the law my confession" -> "the law of my confession".
  * End: the closing line "GRATIAS TIBI DOMINE" (h-4) is kept in sentence case,
    "Gratias tibi Domine", as the last paragraph of Book XIII (moved to the end of h-3); the
    licence page h-4 is then dropped from the spine with its TOC entry.
  * Metadata: title "The Confessions", author "Saint Augustine" (PG has "Saint of Hippo Augustine").
  * Chapter titles: Book I ... Book XIII.

Left as they are (Augustine's or Pusey's words, not apparatus): the Latin words Augustine
discusses ("cogo (collect) and cogito (re-collect)", "ago and agito, facio and factito",
"balneum ... Balaneion", the hymn line "Deus Creator omnium" whose metre he analyses); the
quoted verses of Terence, Virgil and Ambrose; Pusey's "i.e." (5x); his spellings ("Monnica",
"Euodius", "burthen", "lanthorn"); "Latinum" in the Virgil line of Book I (probably for
"Latium", but not certain, so not changed).
"""
import re
from lxml import etree
from epubtools import XHTML, local, remove, set_text, sub, text

OPENING = "The Confessions. By Saint Augustine. Translated by E. B. Pusey."
PFX = "3296-h-"
ROMAN = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII", "XIII"]


def rep(page, pattern, repl, n=1, flags=0):
    """Regex replacement inside one page's body that must hit exactly n times."""
    k = sub(page.body(), pattern, repl, flags)
    assert k == n, f"{page.name}: {pattern!r} matched {k} times, expected {n}"


def one(page, q):
    hits = page.xpath(q)
    assert len(hits) == 1, f"{page.name}: {q} matched {len(hits)}"
    return hits[0]


def fix(book):
    h0, h1, h3 = book.page(f"{PFX}0.htm"), book.page(f"{PFX}1.htm"), book.page(f"{PFX}3.htm")

    # ---- front matter (start of h-0) -------------------------------------------------------
    b1 = one(h0, "//h:h2[@id='pgepubid00001']")
    assert text(b1) == "BOOK I", text(b1)
    body = h0.body()
    assert b1.getparent() is body
    front = []
    for el in body:
        if el is b1:
            break
        front.append(el)
    assert [local(e) for e in front] == (
        ["header", "div", "h1", "p", "div", "div", "p", "div", "div", "p", "hr", "p", "p"]
        + ["p"] * 13 + ["p", "hr", "p", "div"]), [local(e) for e in front]
    assert front[0].get("id") == "pg-header"
    ft = " | ".join(text(e) for e in front)
    for s in ("THE CONFESSIONS OF SAINT AUGUSTINE", "By Saint Augustine", "Bishop of Hippo",
              "Translated by E. B. Pusey (Edward Bouverie)", "AD 401", "CONTENTS", "BOOK XIII"):
        assert s in ft, s
    # nothing but the PG header, the title page and the contents list
    assert [text(e) for e in front[1:]] == (
        ["", "THE CONFESSIONS OF SAINT AUGUSTINE", "", "By Saint Augustine", "Bishop of Hippo", "",
         "Translated by E. B. Pusey (Edward Bouverie)", "AD 401", "", "", "", "CONTENTS"]
        + [f"BOOK {r}" for r in ROMAN] + ["", "", "", ""]), [text(e) for e in front[1:]]
    toc_entries = [e for e in front if "toc" in (e.get("class") or "").split()]
    assert [text(e) for e in toc_entries] == [f"BOOK {r}" for r in ROMAN]
    for e in front:
        remove(e)

    opening = etree.Element(f"{{{XHTML}}}p")
    opening.text = OPENING
    opening.tail = "\n"
    b1.addprevious(opening)
    # The "BOOK I" TOC entry points at h2#pgepubid00001; move that id to the opening paragraph
    # so it starts the Book I chapter instead of making a separate "Opening" chapter.
    del b1.attrib["id"]
    opening.set("id", "pgepubid00001")

    # ---- book headings --------------------------------------------------------------------
    heads = []
    for p in book.pages():
        heads += [h for h in p.all("h2") if re.fullmatch(r"BOOK [IVXL]+", text(h))]
    assert [text(h) for h in heads] == [f"BOOK {r}" for r in ROMAN], [text(h) for h in heads]
    for h in heads:
        set_text(h, "Book " + text(h).split()[1])

    # ---- all-caps passages and a typing error -------------------------------------------------
    rep(h1, r"Yet verily, I AM that I AM\.", "Yet verily, I Am that I Am.")
    rep(h1, r"arrived at THAT WHICH IS\.", "arrived at That Which Is.")
    rep(h3, r"this being the law my confession", "this being the law of my confession")

    # ---- end of book: closing line and PG licence (h-4) ----------------------------------------
    h4 = book.page(f"{PFX}4.htm")
    kids = list(h4.body())
    assert [local(e) for e in kids] == ["div", "div", "footer"], [local(e) for e in kids]
    assert text(kids[0]) == "GRATIAS TIBI DOMINE", text(kids[0])
    assert text(kids[1]) == "" and kids[2].get("id") == "pg-footer"
    last = h3.body()[-1]
    assert local(last) == "p" and text(last).endswith("so shall it be opened. Amen."), text(last)[-60:]
    close = etree.Element(f"{{{XHTML}}}p")
    close.text = "Gratias tibi Domine"
    close.tail = "\n"
    last.addnext(close)
    book.drop_page(f"{PFX}4.htm")

    # ---- metadata and table of contents --------------------------------------------------------
    book.set_meta(title="The Confessions", author="Saint Augustine")
    titles = {"THE CONFESSIONS OF SAINT AUGUSTINE": None}
    for r in ROMAN:
        titles[f"BOOK {r}"] = f"Book {r}"
    seen = set()

    def retitle(t):
        if t in titles:
            seen.add(t)
            return titles[t]
        assert t in titles.values(), f"unexpected TOC entry {t!r}"
        return t
    book.retitle(retitle)
    assert seen == set(titles), set(titles) - seen
