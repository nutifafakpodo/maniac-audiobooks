"""Meditations — Marcus Aurelius, tr. Meric Casaubon (Project Gutenberg #2680, Everyman text).

What this does (see POLICY.md):
  * Opening: drops the PG title/header page (h-0) and its "BOOKS" link list, and puts one
    clean opening paragraph at the top of the Introduction.
  * Drops NOTES (h-15) and GLOSSARY + Gutenberg's "Paragraphs with First Lines" index (h-16).
  * Introduction: drops the closing list of English translations (bibliography), deletes the
    12 parenthetical Greek glosses, transliterates the 2 Greek words that are part of a sentence.
  * Books I-XII: Casaubon's Greek words that carry the sentence are transliterated; small-caps
    emphasis is lowercased; a handful of OCR errors fixed (incl. stray capitals and full stops lost
    between sentences); three section numerals get their full stop.
    Casaubon's own section numbering (I., II., ...) is kept, as POLICY.md says.
  * Book I: Casaubon's preface page ("His First Book, concerning Himself") becomes the start of
    the Book I chapter; the source citation "Book vi. Num. xlviii." is removed from its epigraph;
    the epigraph paragraph split mid-sentence is rejoined.
  * Appendix (Fronto letters): the 48 inline footnote bodies and their markers are deleted (one
    footnote wrongly holds body text, "and edited in the year 1823.", which is moved back into the
    sentence it belongs to); split paragraphs rejoined; all-caps salutations put in normal case;
    OCR errors and hyphens-for-dashes fixed.
  * Chapter titles: Introduction, Book I ... Book XII, Appendix: Correspondence of Marcus Aurelius and Fronto.
"""
import re
from lxml import etree
from epubtools import XHTML, remove, set_text, sub, text, titlecase

GREEK = "[Ͱ-Ͽἀ-῿]"
ROMAN = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII"]
ORDINAL = ["FIRST", "SECOND", "THIRD", "FOURTH", "FIFTH", "SIXTH", "SEVENTH", "EIGHTH",
           "NINTH", "TENTH", "ELEVENTH", "TWELFTH"]
OPENING = "Meditations. By Marcus Aurelius. Translated by Meric Casaubon."


def rep(page, pattern, repl, n=1, flags=0):
    """Regex replacement inside one page's body that must hit exactly n times."""
    k = sub(page.body(), pattern, repl, flags)
    assert k == n, f"{page.name}: {pattern!r} matched {k} times, expected {n}"


def one(page, q):
    hits = page.xpath(q)
    assert len(hits) == 1, f"{page.name}: {q} matched {len(hits)}"
    return hits[0]


def h2_text(page):
    return [text(h) for h in page.xpath("//h:h2")]


def join_next(p):
    """Append the following <p> to p (a page break split one sentence) and delete it."""
    nxt = p.getnext()
    assert nxt is not None and etree.QName(nxt).localname == "p", "expected a following <p>"
    p_last = p[-1] if len(p) else None
    joiner = " "
    if p_last is not None:
        p_last.tail = (p_last.tail or "").rstrip() + joiner + (nxt.text or "").lstrip()
    else:
        p.text = (p.text or "").rstrip() + joiner + (nxt.text or "").lstrip()
    for c in list(nxt):
        p.append(c)
    remove(nxt)


# Greek words that are part of Casaubon's (or the Introduction's) sentences -> transliteration.
TRANSLIT = {
    "1": [("ἁπάθεια", "apatheia"), ("ἀταραξία", "ataraxia")],
    "2": [("εὐπατρίδαι", "eupatridai")],
    "5": [("οἰκονομίαν", "oikonomian"), ("κόσμος", "kosmos"), ("καθότι παρειλήφαμεν", "kathoti pareilephamen")],
    "6": [("συμβαίνειν", "symbainein", 2), ("τοῦτο ἔφερεν ἀυτῷ", "touto epheren auto"),
          ("κατορθώσεις", "katorthoseis"), ("εὔμοιρος", "eumoiros")],
    "8": [("κόσμος", "kosmos"), ("μέλος", "melos"), ("μέρος", "meros"), ("εὐδαιμονία", "eudaimonia"),
          ("ἀγαθὸς δαίμων", "agathos daimon")],
    "9": [("τάσις", "tasis"), ("ἀκτῖνες", "aktines"), ("ἐκτείνεσθαι", "ekteinesthai")],
    "11": [("ἔμφρων", "emphron", 2), ("σύμφρων", "symphron", 2), ("ὑπέρφρων", "hyperphron", 2),
           ("Νόμος", "Nomos"), ("νέμων", "nemon"), ("ἀξιοπίστως", "axiopistos")],
    "13": [("θεοφόρητος", "theophoretos")],
}

# Clear OCR / typing errors, page by page: (regex, replacement, expected count).
OCR = {
    "1": [(r"St\. Augus-tine", "St. Augustine", 1)],
    "2": [(r"but that\s+It\s+was the mercy", "but that it was the mercy", 1)],
    "5": [(r"\bCadiciant's,", "Cadicianus,", 1)],
    "6": [(r"I cannot so much as conceive\s+For indeed", "I cannot so much as conceive. For indeed", 1),
          (r"prescribed unto us our\s+physicians", "prescribed unto us by our physicians", 1),
          (r"shall\s+We\s+find to contain", "shall we find to contain", 1)],
    "7": [(r"\bXXIII Consider", "XXIII. Consider", 1),
          (r"\bXXXIV He that seeth", "XXXIV. He that seeth", 1),
          (r"hath Seen all", "hath seen all", 1),
          (r"co- operate", "co-operate", 1)],
    "8": [(r"already often\s+Seen\s+and known", "already often seen and known", 1)],
    "9": [(r"thou mayest he well pleased", "thou mayest be well pleased", 1),
          (r"shall ranslated\s+\(sp\.\),", "shall be translated,", 1),
          (r"let thy speech In always", "let thy speech be always", 1),
          (r"if it continue, what it\s+the better\?", "if it continue, what is it the better?", 1),
          (r"what is it the worse\s+And so is it", "what is it the worse? And so is it", 1),
          (r"relations are to be observed\s+The first,", "relations are to be observed: The first,", 1),
          (r"or\s+in\s+regard of the soul\s+But it is", "or in regard of the soul. But it is", 1),
          (r"received a blow indeed\s+But if", "received a blow indeed. But if", 1),
          (r"masters be sensible of\s+It\?", "masters be sensible of it?", 1),
          (r"met with\s+Some\s+obstacle", "met with some obstacle", 1)],
    "10": [(r"is a kind of death\s+And all this while", "is a kind of death. And all this while", 1),
           (r"put this question to thyself\s+What matter", "put this question to thyself: What matter", 1)],
    "11": [(r"contemnplative", "contemplative", 1),
           (r"\bXXIV Let it always", "XXIV. Let it always", 1),
           (r"void of reason ir no\?", "void of reason or no?", 1),
           (r"O wisely\s+spoken I and", "O wisely spoken! and", 1),
           (r"shall come to pass\s+With thine", "shall come to pass. With thine", 1),
           (r"remember this, that\s+Unto\s+reasonable", "remember this, that unto reasonable", 1)],
    "14": [(r"\bPronto\b", "Fronto", 6),
           (r"to fit my had luck", "to fit my bad luck", 1),
           (r"will lie low anti,", "will lie low and,", 1),
           (r"give sonic notion", "give some notion", 1),
           (r"at this tine\s+I could", "at this time I could", 1),
           (r"your encomtum\.", "your encomium.", 1),
           (r"Would summnon all,", "Would summon all,", 1),
           (r"the empperor writes", "the emperor writes", 1),
           (r"had been Wont\b", "had been wont", 1),
           (r"from time second to", "from the second to", 1),
           (r"in all my day's:", "in all my days:", 1),
           (r"bound by any' man's", "bound by any man's", 1),
           (r"I know that lie was\s+educated", "I know that he was educated", 1),
           (r"to be tinder the charge", "to be under the charge", 1),
           (r"write anything SO delightful", "write anything so delightful", 1),
           (r"says Fronto,'\s*'envy", "says Fronto, 'envy", 1),
           (r"a letter of Fronto's\s+Here is something", "a letter of Fronto's: 'Here is something", 1),
           # hyphens standing for dashes
           (r"Anicetus-you know who I mean-did", "Anicetus—you know who I mean—did", 1),
           (r"cloaked-for so we\s+were commanded to appear-I", "cloaked—for so we were commanded to appear—I", 1),
           (r"MASTER,-I am well", "MASTER,—I am well", 1),
           (r"summon us all-why", "summon us all—why", 1),
           (r"things of wool-dicing", "things of wool—dicing", 1),
           (r"oil-cellar-I mean", "oil-cellar—I mean", 1),
           # punctuation lost where a footnote marker or line break sat: sentences run together
           (r"to\s+speak the truth\s+although the context", "to speak the truth, although the context", 1),
           (r"pulled out by the\s+roots\s+a rare thing", "pulled out by the roots—a rare thing", 1),
           (r"heel\s+and knee and leg not many could", "heel and knee and leg—not many could", 1),
           (r"heart of the man it is that which", "heart of the man—it is that which", 1),
           (r"the same MS\. he found", "the same manuscript he found", 1),
           (r"written at different periods(?=\s*$)", "written at different periods:", 1),
           # all-caps salutations and openings -> normal case
           (r"'AURELIUS CÆSAR to his friend FRONTO, greeting\.", "'Aurelius Cæsar to his friend Fronto, greeting.", 1),
           (r"To MY MASTER\.", "To my master.", 2),
           (r"'MY DEAREST MASTER,—", "'My dearest master,—", 1),
           (r"'MY BELOVED MASTER,—", "'My beloved master,—", 1),
           (r"'M\. CÆSAR to his MASTER M\. FRONTO, greeting\.", "'M. Cæsar to his master M. Fronto, greeting.", 1),
           (r"M\. CORNELIUS FRONTO was a Roman", "M. Cornelius Fronto was a Roman", 1)],
}


def fix(book):
    P = {str(i): book.page(f"2680-h-{i}.htm") for i in range(1, 15)}

    # ---- pages that are not narration -------------------------------------------------------
    h0 = book.page("2680-h-0.htm")
    assert h0.xpath("//*[@id='pg-header']") and h0.xpath("//*[@id='pgepubid00002']"), "h-0 is not the PG title page"
    h15 = book.page("2680-h-15.htm")
    assert h2_text(h15) == ["NOTES"], h2_text(h15)
    h16 = book.page("2680-h-16.htm")
    assert h2_text(h16) == ["GLOSSARY"] and h16.xpath("//h:h3[@id='pgepubid00021']"), h2_text(h16)
    book.drop_page("2680-h-0.htm")      # PG header, title lines, link list of books
    book.drop_page("2680-h-15.htm")     # editor's NOTES
    book.drop_page("2680-h-16.htm")     # GLOSSARY and "Paragraphs with First Lines" index

    # ---- Introduction -----------------------------------------------------------------------
    p1 = P["1"]
    div = one(p1, "//h:div[@id='pgepubid00003']")
    h2 = one(p1, "//h:div[@id='pgepubid00003']/h:h2")
    assert text(h2) == "INTRODUCTION"
    set_text(h2, "Introduction")
    opening = etree.Element(f"{{{XHTML}}}p")
    opening.text = OPENING
    opening.tail = "\n"
    div.insert(div.index(h2), opening)
    rep(p1, r"MARCUS AURELIUS ANTONINUS was born", "Marcus Aurelius Antoninus was born")
    biblio = div.xpath("./h:p", namespaces={"h": XHTML})[-1]
    assert text(biblio).startswith("The following is a list of the chief English translations"), text(biblio)[:80]
    remove(biblio)
    # Parenthetical Greek glosses after their English meaning: delete them (12).
    rep(p1, rf"\s*\((?:{GREEK}|\s)+\)", "", 12)
    rep(p1, r"proper\.\s+These were neither", "proper. These were neither")  # "(καθήκοντα)" stood between

    # ---- Book I preface page and epigraph ---------------------------------------------------
    p2 = P["2"]
    h = one(p2, "//h:div[@id='pgepubid00004']/h:h2[1]")
    assert text(h) == "HIS FIRST BOOK"
    set_text(h, "His First Book")
    h = one(p2, "//h:h3[@id='pgepubid00005']")
    assert text(h) == "concerning HIMSELF:"
    set_text(h, "Concerning Himself:")
    rep(p2, r"ANTONINUS Book vi\. Num\. xlviii\. Whensoever", "Antoninus: Whensoever")
    epi = [p for p in p2.xpath("//h:p") if text(p).startswith("Antoninus: Whensoever")]
    assert len(epi) == 1 and text(epi[0]).endswith("live with thee:")
    assert text(epi[0].getnext()).startswith("as industry in one")
    join_next(epi[0])

    # ---- Book headings, Greek, small caps, OCR ----------------------------------------------
    for i in range(12):
        page = P[str(i + 2)]
        heads = [x for x in page.xpath("//h:h2") if text(x) == f"THE {ORDINAL[i]} BOOK"]
        assert len(heads) == 1, (page.name, h2_text(page))
        set_text(heads[0], titlecase(f"THE {ORDINAL[i]} BOOK"))
    for k, pairs in TRANSLIT.items():
        for item in pairs:
            gk, lat = item[0], item[1]
            rep(P[k], r"\s+".join(map(re.escape, gk.split())), lat, item[2] if len(item) > 2 else 1)
    for k in P:
        if k != "14":
            left = re.findall(rf"{GREEK}+", text(P[k].body()))
            assert not left, f"{P[k].name}: Greek left {left}"
    smalls = [s for k in P for s in P[k].xpath("//h:small")]
    assert len(smalls) == 5, len(smalls)
    for s in smalls:
        t = "".join(s.itertext())
        assert t == t.upper(), t
        set_text(s, re.sub(r"\s+", " ", t.lower()))
    for k, items in OCR.items():
        if k == "14":
            continue
        for pat, new, n in items:
            rep(P[k], pat, new, n)

    # ---- Appendix ---------------------------------------------------------------------------
    p14 = P["14"]
    h = one(p14, "//h:div[@id='pgepubid00018']/h:h2")
    assert text(h) == "APPENDIX"
    set_text(h, "Appendix")
    sub_title = [p for p in p14.xpath("//h:p") if text(p).startswith("CORRESPONDENCE OF M. AURELIUS")]
    assert len(sub_title) == 1
    # footnote 2 wrongly holds the end of a body sentence: move it back first.
    fn2 = one(p14, "//h:p[@class='footnote'][h:a[@id='fn-13.2']]")
    assert text(fn2).endswith("Ad Verum imp. Aur. Caes., ii, 7. and edited in the year 1823."), text(fn2)
    collected = [p for p in p14.xpath("//h:p") if text(p).endswith("the whole being collected")]
    assert len(collected) == 1 and len(collected[0]) == 0
    collected[0].text = collected[0].text.rstrip() + " and edited in the year 1823.\n    "
    notes = p14.all("p", cls="footnote")
    assert len(notes) == 48 and all((n.xpath("./h:a/@id", namespaces={"h": XHTML}) or [""])[0].startswith("fn-13.") for n in notes)
    for n in notes:
        remove(n)
    marks = p14.all("a", id_prefix="fnref-13.")
    assert len(marks) == 48
    for a in marks:
        remove(a)
    set_text(sub_title[0], "Correspondence of M. Aurelius Antoninus and M. Cornelius Fronto")
    # "the education of M." / "Aurelius and of his colleague": one sentence split by a page break.
    edu = [p for p in p14.xpath("//h:p") if text(p).endswith("To him was entrusted the education of M.")]
    assert len(edu) == 1 and text(edu[0].getnext()).startswith("Aurelius and of his colleague")
    join_next(edu[0])
    for pat, new, n in OCR["14"]:
        rep(p14, pat, new, n)
    left = re.findall(rf"{GREEK}+", text(p14.body()))
    assert not left, left
    assert not re.search(r"\[\d+\]", text(p14.body()))

    # ---- ligatures (TTS) --------------------------------------------------------------------
    for k in P:
        sub(P[k].body(), "Æ", "Ae")
        sub(P[k].body(), "æ", "ae")

    # ---- table of contents ------------------------------------------------------------------
    titles = {"INTRODUCTION": "Introduction", "HIS FIRST BOOK": "Book I",
              "concerning HIMSELF:": None, "THE FIRST BOOK": None,
              "APPENDIX": "Appendix: Correspondence of Marcus Aurelius and Fronto"}
    for i in range(1, 12):
        titles[f"THE {ORDINAL[i]} BOOK"] = f"Book {ROMAN[i]}"
    seen = set()

    def retitle(t):
        if t in titles:
            seen.add(t)
            return titles[t]
        assert "GUTENBERG" in t.upper(), f"unexpected TOC entry {t!r}"
        return t
    book.retitle(retitle)
    assert seen == set(titles), set(titles) - seen
