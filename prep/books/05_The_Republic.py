"""The Republic of Plato, tr. Benjamin Jowett (3rd ed., 1888; Project Gutenberg #55201).

Policy: the audiobook is Plato's ten books. Jowett's Preface and Introduction and
Analysis are dropped, as are the Index, the title pages and the printer's colophon.
Inside the books we delete Jowett's marginal summaries (span.sidenote), Stephanus
markers (span.stpagenum), the 1888 page numbers (span.pagenum), footnote bodies
(div.footnote) and their reference numbers (a#FnAnchor...), one Greek gloss, Jowett's
bracketed glosses, three parenthetical glosses of his with nothing behind them in the
Greek (545c, 511e) and his arithmetic in the nuptial-number passage. Small capitals
become lower case, headings become 'Book I' ... 'Book X'.
"""
import re
from epubtools import remove, set_text, sub, text, NS

PFX = "8115129362315994774_55201-h-"
OPENING = "The Republic. By Plato. Translated by Benjamin Jowett."
ROMAN = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X"]
GREEK = re.compile(r"[Ͱ-Ͽἀ-῿]")


def page(book, n):
    return book.page(f"{PFX}{n}.htm.xhtml")


def fix(book):
    # ---- front and back matter -------------------------------------------------
    # -0: PG header, half-title, contents, title page, Preface, start of Introduction.
    # -1, -2: Introduction and Analysis.  -12, -13: Index F-Z.  -14: THE END + colophon.
    # -15: Project Gutenberg licence.
    p0 = page(book, 0)
    assert p0.xpath("//h:h2[@id='pref']") and p0.xpath("//h:h2[@id='intro']"), "Preface/Introduction not in -0"
    for n in (0, 1, 2, 12, 13, 14, 15):
        book.drop_page(f"{PFX}{n}.htm.xhtml")

    # -3 opens with the end of the Introduction; Plato starts at h2#pgepubid00002.
    p3 = page(book, 3)
    h = p3.xpath("//h:h2[@id='pgepubid00002']")
    assert len(h) == 1 and text(h[0]) == "THE REPUBLIC.", "Book I title heading not found"
    h = h[0]
    body = p3.body()
    assert h.getparent() is body
    for el in list(body):
        if el is h:
            break
        body.remove(el)
    # Replace the "THE REPUBLIC." heading with the one opening paragraph.
    op = h.makeelement(f"{{{NS['h']}}}p", {})
    op.text = OPENING
    op.tail = h.tail
    body.replace(h, op)

    # -11 ends Book X, then the Index A-E from h3#Index on.
    p11 = page(book, 11)
    ix = p11.xpath("//h:h3[@id='Index']")
    assert len(ix) == 1 and ix[0].getparent() is p11.body(), "Index heading not found in -11"
    ix = ix[0]
    prev = ix.getprevious()
    while ix.getnext() is not None:
        p11.body().remove(ix.getnext())
    p11.body().remove(ix)
    assert "describing" in text(prev) or text(prev) == "", "unexpected text before the Index"

    # ---- apparatus inside the ten books ------------------------------------------
    counts = {"sidenote": 0, "stpagenum": 0, "pagenum": 0, "footnote": 0, "fnanchor": 0}
    for n in range(3, 12):
        pg = page(book, n)
        for key, els in (("footnote", pg.all("div", "footnote")),
                         ("fnanchor", pg.all("a", id_prefix="FnAnchor")),
                         ("sidenote", pg.all("span", "sidenote")),
                         ("stpagenum", pg.all("span", "stpagenum")),
                         ("pagenum", pg.all("span", "pagenum"))):
            for el in els:
                if el.getparent() is not None:      # may sit inside something already removed
                    remove(el)
                    counts[key] += 1
    # Measured on PG #55201 (Books I-X only); fail loudly if the edition differs.
    assert counts == {"sidenote": 735, "stpagenum": 1356, "pagenum": 338,
                      "footnote": 119, "fnanchor": 119}, counts
    book.log.append(counts)

    # ---- Greek: the only Greek left in the books is a pure-Greek gloss in Book VI,
    # 'playing upon the name (οὐρανός, ὁρατός).' Delete it with its parentheses.
    greek = [el for n in range(3, 12) for el in page(book, n).all("span", "transl")]
    assert len(greek) == 1, [text(g) for g in greek]
    g = greek[0]
    prev = g.getprevious()
    before = prev.tail if prev is not None else g.getparent().text
    m = re.search(r"upon the name\s+\($", before)
    assert m and (g.tail or "").startswith(")"), "Greek gloss context changed"
    before = before[:m.start()] + "upon the name"
    if prev is not None:
        prev.tail = before
    else:
        g.getparent().text = before
    g.tail = g.tail[1:]
    remove(g)
    for n in range(3, 12):
        assert not any(GREEK.search(t) for t in page(book, n).body().itertext()), f"Greek left in -{n}"

    # ---- Jowett's bracketed glosses inside the dialogue (POLICY: translators' glosses go).
    # Each must be found exactly once.
    # (page, words before, gloss, words after): the gloss and the space before it go.
    glosses = [
        (4, "a common", "Eleusinian", "pig, but"),
        (10, "son of Ariston", "the best", "has decided"),
        (11, "The largest", "or fixed stars", "is spangled"),
        (11, "the seventh", "or sun", "is brightest"),
        (11, "the eighth", "or moon", "coloured by"),
        (11, "second and fifth", "Saturn and Mercury", "are in colour"),
        (11, "the third", "Venus", "has the whitest"),
        (11, "the fourth", "Mars", "is reddish"),
        (11, "the sixth", "Jupiter", "is in whiteness"),
    ]
    ws = lambda s: r"\s+".join(map(re.escape, s.split()))
    rxs = [(n, rf"(\b{ws(a)})\s+\[{ws(g)}\](?=\s+{ws(b)})", r"\1") for n, a, g, b in glosses]
    # Homer, Od. x. 495: Jowett supplies the half-line that Plato does not quote.
    rxs.append((5, r"(?<=‘)\[To\s+him\s+even\s+after\s+death\s+did\s+Persephone\s+grant\s+mind,\]\s+(?=that\s+he\s+alone)", ""))
    # Unbracketed parenthetical glosses with no counterpart in the Greek:
    # 545c 'τιμοκρατία ... ἐξ ἀριστοκρατίας' and 511e 'πίστιν'. (page, before, gloss, after)
    for n, a, g, b in [
        (9, "how timocracy", "the government of honour", "arises out of"),
        (9, "out of aristocracy", "the government of the best", ". Clearly,"),
        (8, "understanding to the second, faith", "or conviction", "to the third"),
    ]:
        rxs.append((n, rf"(\b{ws(a)})\s+\({ws(g)}\)(?=\s*{ws(b)})", r"\1"))
    for n, rx, repl in rxs:
        k = sub(page(book, n).body(), rx, repl)
        assert k == 1, (n, rx, k)
    # '...by involution and evolution [<i>or</i> squared and cubed] obtaining...' spans a tag.
    hits = [i for i in page(book, 9).all("i")
            if i.text == "or" and (i.tail or "").startswith(" squared and cubed]")]
    assert len(hits) == 1, hits
    i = hits[0]
    prev = i.getprevious()
    head = prev.tail if prev is not None else i.getparent().text
    m = re.search(r"evolution\s+\[$", head)
    assert m, head[-40:]
    head = head[:m.start()] + "evolution"
    if prev is not None:
        prev.tail = head
    else:
        i.getparent().text = head
    i.tail = i.tail[len(" squared and cubed]"):]
    remove(i)
    # Book VIII, the nuptial number: Jowett's arithmetic in parentheses ('(400 = 4 × 100)',
    # '(i.e. omitting fractions)' ...) is his commentary, not Plato's Greek.
    nup = [p for p in page(book, 9).all("p") if "The base of these (3) with a third" in text(p)]
    assert len(nup) == 1
    for g in ["(3)", "(4)", "(20)", "(400 = 4 × 100)", "(i.e. omitting fractions)",
              "(7 × 7 = 49 × 100 = 4900)",
              "(than the perfect square which includes the fractions, sc. 50)",
              "(of a square the side of which is five = 50 + 50 = 100)",
              "(27 × 100 = 2700 + 4900 + 400 = 8000)"]:
        k = sub(nup[0], r"\s+" + ws(g), "")
        assert k == 1, (g, k)
    assert not re.search(r"\d", text(nup[0])), text(nup[0])
    for n in range(3, 12):
        left = [t for t in page(book, n).body().itertext() if "[" in t or "]" in t]
        assert not left, (n, left)

    # ---- typing errors in the source, listed one by one
    for n, rx, repl in [(8, r"be saved\.Such an one", "be saved. Such an one")]:
        k = sub(page(book, n).body(), rx, repl)
        assert k == 1, (n, rx, k)

    # ---- small capitals: the source writes them in capitals ('W<smcap>ITH</smcap>',
    # 'S<smcap>OCRATES</smcap>'); the capital before the span stays, the rest goes lower case.
    sc = 0
    for n in range(3, 12):
        for el in page(book, n).all("span", "smcap"):
            assert len(el) == 0 and el.text and el.text.isupper(), text(el)
            el.text = el.text.lower()
            sc += 1
    assert sc == 16, sc

    # ---- headings inside the text: 'BOOK II.' -> 'Book II'
    heads = []
    for n in range(3, 12):
        for el in page(book, n).xpath("//h:h3[starts-with(@id, 'Book')]"):
            m = re.fullmatch(r"BOOK ([IVX]+)\.?", text(el))
            assert m, text(el)
            set_text(el, f"Book {m.group(1)}")
            heads.append(m.group(1))
    assert heads == ROMAN, heads

    # ---- table of contents
    def title(t):
        t = (t or "").strip()
        if t == "THE REPUBLIC.":                       # its heading became the opening paragraph
            return None
        if re.fullmatch(r"(?:INDEX\. )?[A-Z]\.", t):     # Index letters A-E left in -11
            return None
        m = re.fullmatch(r"BOOK ([IVX]+)\.?", t)
        if m:
            return f"Book {m.group(1)}"
        return t
    book.retitle(title)
    book.set_meta(title="The Republic", author="Plato")
    titles = [t for _, t in book.toc_titles()]
    assert titles == [f"Book {r}" for r in ROMAN], titles
