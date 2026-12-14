"""The Gallic War (with the Civil War) — Julius Caesar, tr. W. A. McDevitte and W. S. Bohn,
Everyman's Library edition with an introduction by Thomas De Quincey (Project Gutenberg #10657).

The e-text is made from a plain-text file: six spine pages split by size, not by chapter, so the
chapters come only from the table of contents. What this does (see POLICY.md):

  * Opening: drops the PG header, the transcriber's note (about "**" error marks and the accent
    notation used in the Index), the Everyman's Library series pages (series list, binding notice,
    the Glanvill motto, the "first published 1915, reprinted 1923, 1929" line) and the title
    lines. One opening paragraph takes the place of all this; it carries the TOC anchor of the
    Introduction, so it opens chapter 1.
  * De Quincey's Introduction (readable prose about Caesar) is kept. Its heading becomes
    "Introduction by Thomas De Quincey"; "[Greek: teras]" becomes "teras" (the gloss "or portentous
    revelation" follows); a stray backtick after "merely," goes. Kept: his own numbered list of
    provinces ("1. France (Gallia), 2. Belgium ...") which is part of his sentence.
  * Dropped: the Everyman BIBLIOGRAPHY (editions and translations, 1469-1912), the CONTENTS and the
    duplicate title "THE COMMENTARIES OF CAIUS JULIUS CAESAR".
  * Dropped: the INDEX (end of page 0-3 and all of page 0-4) and the PG licence page (0-5).
  * Editors' chapter numbers "I.—", "XIV.-", "XXXVII—", "VI-.-", "CXIL—" (644: 643 opening a
    paragraph, one inside Book VI's paragraph "... the Suevi. X.—In the meanwhile").
  * Translator's glosses in brackets, deleted with their brackets: six "[i.e. ...]" (dates, the
    hour "12 (noon)—1 P.M.", "of the Germans", "the Belgae", "by the Roman soldiers", "for
    cowardice arising thence"), four "[B.C. ...]" years, "[on April 12th]", "[Roman, not quite
    eighteen English]", "[lit. of the heads of the Helvetii]", "[viz. Tolosa, Toulouse]", "[Rome]"
    after "the city", "[Aquitania]" after "these regions"; in parentheses "(i.e. in the Aeduan)"
    and "(the inaccessible)" after "Adyta". The transcriber's "[**error in original: should be
    CORFINIUM]" is dropped and the misprint "Confinium" corrected.
  * "[viz.]" (3) becomes "namely,"; "viz.:" becomes "namely:" (the generic pass handles "viz.,").
  * All other square brackets (401 pairs) are the translator's supplied words ("[saying]",
    "[our] Province", "[Caesar]") or, in Civil War Book III ch. XIX, a passage he marks as doubtful:
    the words are kept and only the brackets dropped.
  * The census list of Book I ch. XXIX keeps its lines; the "———-" rule above the total goes.
  * Accent notation "mat['e]riel" (2) -> "matériel".
  * Typing errors: Apolloma -> Apollonia, Indutiormarus -> Indutiomarus, Lemovice -> Lemovices,
    Menappii and Menapu -> Menapii, Titurus -> Titurius, Sexovii -> Lexovii, Spinthur -> Spinther,
    Literius -> Luterius, centurian -> centurion, vinae -> vineae, "seek them, out" -> "seek them
    out", "It-is" -> "It is", "total was:-" -> "total was:", and two stray page numbers ("with
    40 Ambiorix", "to his 30 sentiments").
  * Book V ch. XXVII opens "C. Arpineius": the narrator split off the lone "C." as a paragraph of
    its own once the chapter number was gone, so the praenomen is written out, "Caius Arpineius".
  * Headings in the text in title case: "The Gallic War", "Book I" ... "Book VIII", "Continuation
    of Caesar's Gallic War, Ascribed to Aulus Hirtius", "Preface" (Hirtius' own, kept), "The Civil
    War", "Book I" ... "Book III".
  * Chapter titles: "Introduction by Thomas De Quincey", "Book I" ... "Book VII", "Book VIII:
    Continuation by Aulus Hirtius", "The Civil War, Book I" ... "The Civil War, Book III".
"""
import re
from lxml import etree
from epubtools import XHTML, remove, set_text, sub, text, local

OPENING = "The Gallic War. By Julius Caesar. Translated by W. A. McDevitte and W. S. Bohn."
ROMAN = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII"]

# Chapter numbers at the start of a paragraph: "I.—", "I.-", "XXXVII—", "XLIIL-", "VI-.-".
NUMERAL = re.compile(r"\A\s*[IVXLC]+(?:-\.-|\.?[—-])\s*")

# (page, regex, replacement, count): glosses, notes and typing errors; each must match exactly.
FIXES = [
    # De Quincey's introduction
    ("0", r"merely,`", "merely,", 1),
    ("0", r"\[Greek: teras\]", "teras", 1),
    # translator's glosses
    ("0", r"\s*\[B\.C\. 58\]", "", 1),
    ("0", r"\s*\[B\.C\. 107\]", "", 1),
    ("0", r"\s*\[B\.C\. 59\]", "", 1),
    ("0", r"\s*\[B\.C\. 61\]", "", 1),
    ("0", r"\s*\[on April 12th\]", "", 1),
    ("0", r"\s*\[Roman, not quite eighteen English\]", "", 1),
    ("0", r"\s*\[lit\. of the heads of the Helvetii\]", "", 1),
    ("0", r"\s*\[namely, Tolosa, Toulouse\]", "", 1),        # "[viz. ...", after the generic pass
    ("0", r"the city \[Rome\] from", "the city from", 1),
    ("0", r"these regions \[Aquitania\], he", "these regions, he", 1),
    ("0", r"\s*———-", "", 1),
    ("3", r"Adyta \(the inaccessible\),", "Adyta,", 1),
    ("2", r"Confinium\s*\[\*\*error in original: should be CORFINIUM\]", "Corfinium", 1),
    # "viz." the generic pass does not catch
    ("0", r"\[viz\.\]", "namely,", 3),
    ("0", r"\bviz\.:", "namely:", 1),
    # accent notation
    ("3", r"mat\['e\]riel", "matériel", 2),
    # typing errors and stray page numbers
    ("3", r"\bApolloma\b", "Apollonia", 1),
    ("1", r"\bIndutiormarus\b", "Indutiomarus", 1),
    ("1", r"\bLemovice,", "Lemovices,", 1),
    ("1", r"\bMenappii\b", "Menapii", 1),
    ("0", r"\bMenapu\b", "Menapii", 1),
    ("0", r"\bTiturus\b", "Titurius", 1),
    ("0", r"the Aulerci and the Sexovii", "the Aulerci and the Lexovii", 1),
    ("3", r"Lentulus Spinthur", "Lentulus Spinther", 1),
    ("2", r"with Literius,", "with Luterius,", 1),
    ("2", r"\bcenturian\b", "centurion", 1),
    ("2", r"turrets, and vinae to", "turrets, and vineae to", 1),
    ("0", r"to seek them, out", "to seek them out", 1),
    ("1", r"for the war with 40 Ambiorix", "for the war with Ambiorix", 1),
    ("1", r"brings over to his 30 sentiments", "brings over to his sentiments", 1),
]


def one(page, q):
    hits = page.xpath(q)
    assert len(hits) == 1, f"{page.name}: {q} matched {len(hits)}"
    return hits[0]


def rep(el, pattern, repl, n=1, flags=0):
    k = sub(el, pattern, repl, flags)
    assert k == n, f"{pattern!r} matched {k} times, expected {n}"


def byid(page, i):
    return one(page, f"//*[@id='{i}']")


def make(tag, s, id=None):
    el = etree.Element(f"{{{XHTML}}}{tag}")
    if id:
        el.set("id", id)
    el.text = s
    el.tail = "\n\n"
    return el


def drop_between(first, stop):
    """Remove first and its following siblings up to (not including) stop. Returns their texts."""
    gone, el = [], first
    while el is not None and el is not stop:
        nxt = el.getnext()
        gone.append(text(el))
        remove(el)
        el = nxt
    assert el is stop, "stop element not reached"
    return gone


def drop_ie(page):
    """Delete the glosses written '[<i>i.e.</i> ...]' (the <i> splits them across text nodes)."""
    n = 0
    for i in page.xpath("//h:i"):
        if i.text != "i.e.":
            continue
        prev = i.getprevious()
        before = prev.tail if prev is not None else i.getparent().text
        if not (before or "").rstrip().endswith("["):
            continue                     # De Quincey's own "(i.e. simply ...)" and "(i.e. in the Aeduan)"
        m = re.match(r"[^\]\[]*\]", i.tail or "")
        assert m, repr(i.tail)
        before = re.sub(r"\s*\[\s*\Z", "", before)
        if prev is not None:
            prev.tail = before
        else:
            i.getparent().text = before
        i.tail = i.tail[m.end():]
        remove(i)
        n += 1
    return n


def fix(book):
    P = {str(k): book.page(f"_10657-0-{k}.txt") for k in range(6)}

    # ---- licence and index pages --------------------------------------------------------------
    assert P["5"].xpath("//*[@id='pg-footer']")
    book.drop_page("_10657-0-5.txt")
    idx = [text(p) for p in P["4"].body()]
    assert len(idx) == 528 and idx[0].startswith("Caesar[=e]a, the chief city") \
        and idx[-1].startswith("Volcatius Tullus"), (len(idx), idx[0][:40], idx[-1][:40])
    assert all(re.match(r"[A-Z]", t) and len(t) < 2000 for t in idx)
    book.drop_page("_10657-0-4.txt")

    # index at the end of page 0-3, after the "* * *" that closes the Civil War
    p3 = P["3"]
    stars = byid(p3, "id00725")
    assert text(stars) == "* * * * *"
    assert text(byid(p3, "id00726")) == "INDEX"
    last = stars.getprevious()
    assert text(last).endswith("Such was the commencement of the Alexandrian war."), text(last)[-60:]
    gone = drop_between(stars, None)
    assert gone[2].startswith("N.B. The numerals refer to the book") and gone[-1].startswith("Caesar, hastens towards Gaul"), gone[-1][:40]
    assert len(gone) == 153, len(gone)

    # ---- front matter ----------------------------------------------------------------------------
    p0 = P["0"]
    body0 = p0.body()
    intro = byid(p0, "id00029")
    assert local(intro) == "h3" and text(intro) == "INTRODUCTION"
    by = byid(p0, "id00030")
    assert local(by) == "h5" and text(by) == "BY THOMAS DE QUINCEY"
    front = list(intro.itersiblings(preceding=True))
    words = " ".join(text(f) for f in front)
    for w in ["START OF THE PROJECT GUTENBERG", "[Transcriber's Note:", "Typographical errors in the original",
              "Cedilla [,x]", "EVERYMAN'S LIBRARY", "EDITED BY ERNEST RHYS", "TRANSLATED BY W. A. MACDEVITT",
              "THIS IS NO. 702", "THE ORDINARY EDITION IS BOUND IN CLOTH", "THE SAGES OF OLD LIVE AGAIN IN US",
              "GLANVILL", "FIRST PUBLISHED IN THIS EDITION, 1915"]:
        assert w in words, w
    assert len(words.split()) < 450, len(words.split())    # title pages only, no prose
    for f in front:
        remove(f)
    opening = make("p", OPENING, id="id00029")
    intro.addprevious(opening)
    del intro.attrib["id"]
    set_text(intro, "Introduction by Thomas De Quincey")
    remove(by)
    assert intro.getprevious() is opening and opening.getprevious() is None

    # bibliography, contents, duplicate title (id00050 .. id00056), Book I heading
    bib = byid(p0, "id00050")
    assert text(bib) == "BIBLIOGRAPHY"
    war = byid(p0, "id00057")
    gone = drop_between(bib, war)
    assert gone[1].startswith("Works: Latin folio, Rome, 1469") and gone[-1] == "THE COMMENTARIES OF CAIUS JULIUS CAESAR", gone
    assert [g for g in gone if g in ("CONTENTS", "THE WAR IN GAUL", "THE CIVIL WAR", "* * * * *")] == \
        ["* * * * *", "CONTENTS", "THE WAR IN GAUL", "THE CIVIL WAR"], gone
    assert len(gone) == 7, gone
    assert text(war) == "THE WAR IN GAUL"
    set_text(war, "The Gallic War")
    b1 = byid(p0, "id00058")
    assert text(b1) == "BOOK I"
    set_text(b1, "Book I")

    # ---- headings in the text ----------------------------------------------------------------------
    pages = [P[k] for k in "0123"]
    books = [h for pg in pages for h in pg.xpath("//h:h3") if text(h) != "Introduction by Thomas De Quincey"]
    assert [text(h) for h in books] == [f"BOOK {r}" for r in ROMAN[1:]] + ["BOOK II", "BOOK III"], [text(h) for h in books]
    for h in books:
        set_text(h, "Book " + text(h).split()[1])
    p2 = P["2"]
    h = byid(p2, "id00415")
    assert text(h) == "CONTINUATION OF CAESAR'S GALLIC WAR ASCRIBED TO AULUS HIRTIUS"
    set_text(h, "Continuation of Caesar's Gallic War, Ascribed to Aulus Hirtius")
    h = byid(p2, "id00416")
    assert text(h) == "PREFACE"
    set_text(h, "Preface")
    h = byid(p2, "id00476")
    assert text(h) == "THE CIVIL WAR"
    set_text(h, "The Civil War")
    h = byid(p2, "id00477")
    assert text(h) == "BOOK I"
    set_text(h, "Book I")

    # ---- chapter numbers -------------------------------------------------------------------------
    n = 0
    for pg in pages:
        for p in pg.xpath("//h:body//h:p"):
            if p.text and NUMERAL.match(p.text):
                p.text = NUMERAL.sub("", p.text, count=1)
                n += 1
    assert n == 643, n
    # The narrator splits a paragraph opening "C. " into a lone "C." paragraph (even with a
    # no-break space): write the praenomen out, as the translation does elsewhere ("Caius Trebonius").
    p = byid(P["1"], "id00247")
    assert p.text.startswith("C. Arpineius, a Roman knight"), p.text[:40]
    p.text = "Caius" + p.text[2:]
    rep(P["0"].body(), r"\bIt-is again told Caesar", "It is again told Caesar")
    rep(P["0"].body(), r"the total was:-", "the total was:")
    rep(P["1"].body(), r"the\s+Suevi\.\s+X\.—In\s+the\s+meanwhile", "the Suevi. In the meanwhile")
    for pg in pages:
        left = [text(p)[:40] for p in pg.xpath("//h:body//h:p") if re.match(r"[IVXLC]+\.?[—-]", text(p))]
        assert not left, left
        assert not re.search(r"\b[IVXLC]+\.—", text(pg.body())), pg.name

    # ---- glosses, notes, typing errors ----------------------------------------------------------
    assert drop_ie(p0) == 6
    rep(p0.body(), r"in their own \(\s*", "in their own ")                  # "(<i>i.e.</i> in the Aeduan)"
    ie = [i for i in p0.xpath("//h:i") if i.text == "i.e." and (i.tail or "").startswith(" in the Aeduan)")]
    assert len(ie) == 1
    i = ie[0]
    rest = re.sub(r"\A in the Aeduan\)\s*", " ", i.tail)
    i.tail = rest
    remove(i)
    rep(p0.body(), r"the Boii, in their own\s+territories", "the Boii, in their own territories")
    for k, pat, new, cnt in FIXES:
        rep(P[k].body(), pat.replace(" ", r"\s+"), new, cnt)    # the e-text wraps lines anywhere

    # ---- remaining brackets: the translator's supplied words (keep the words) ------------------
    total = 0
    for pg in pages:
        body = pg.body()
        total += sub(body, r"\[([^\[\]]*)\]", r"\1")
        assert "[" not in text(body) and "]" not in text(body), (pg.name, re.findall(r".{40}[\[\]].{40}", text(body))[:3])
    assert total == 401, total

    # ---- chapter list ----------------------------------------------------------------------------
    toc = {"id00005": None, "id00007": None, "id00008": None, "id00012": None, "id00025": None,
           "id00028": None, "id00029": "Introduction by Thomas De Quincey", "id00053": None,
           "id00056": None, "id00057": "Book I", "id00115": "Book II", "id00151": "Book III",
           "id00181": "Book IV", "id00220": "Book V", "id00279": "Book VI", "id00323": "Book VII",
           "id00414": "Book VIII: Continuation by Aulus Hirtius", "id00476": "The Civil War, Book I",
           "id00566": "The Civil War, Book II", "id00611": "The Civil War, Book III", "id00726": None}
    done = set()

    def fn(src, title):
        frag = src.split("#")[-1]
        assert frag in toc, f"unexpected TOC entry {title!r} -> {src}"
        done.add(frag)
        return toc[frag]
    book._edit_toc(fn)
    assert done == set(toc), set(toc) - done
    assert [t for _, t in book.toc_titles()] == [v for v in toc.values() if v], book.toc_titles()

    book.set_meta(title="The Gallic War", author="Julius Caesar")
