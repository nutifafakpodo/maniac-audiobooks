"""Tao Te Ching — Laozi, tr. James Legge (Project Gutenberg #216, "The Tao Teh King, or the Tao
and its Characteristics", Legge's translation from The Sacred Books of the East vol. XXXIX,
without his introduction, notes or chapter titles).

The whole text is one page (216-h-0): PG header, title page, a two-line "Contents" table, then
"PART 1." (chapters 1-37) and "PART II." (chapters 38-81) as a flat run of <p>s and <pre>s.
Each <p> is one of Legge's numbered verses ("2. 1. All in the world ...": chapter 2, verse 1);
Legge's rhymed renderings are <pre> blocks, one printed line per line. The TOC has only the
title-page lines, "Contents", "PART 1." and "PART II.", so Maniac reads the book as two
chapters, the first titled with the whole title page.

What this does (see POLICY.md):
  * Opening: removes the PG header and the title-page lines ("THE TAO TEH KING, / OR / THE TAO
    AND ITS CHARACTERISTICS / by Lao-Tse / Translated by James Legge") and the "Contents" table
    (PART 1. / PART II.), and puts one clean opening paragraph at the top. There is no preface
    or introduction in this file.
  * Drops page 216-h-1 (Project Gutenberg licence).
  * Rebuilds the page as 81 chapters, each with a heading "Chapter 1" ... "Chapter 81" (the
    work's own division, by which it is cited), under two part headings "Part I" (before
    Chapter 1) and "Part II" (before Chapter 38), Legge's division of the book.
  * Deletes the chapter numbers and Legge's verse numbers ("Ch. 1. 1.", "2. 1.", "3.", ...,
    his sub-divisions of the chapters, like Giles' verse numbers in The Art of War); the 31
    paragraphs that held nothing but a number ("3.", "12.", "1.") are dropped. Each verse
    stays its own paragraph.
  * Legge's rhymed passages (<pre>) become one paragraph per verse line, so the narrator pauses
    at the end of each line instead of running the lines together ("throughout their void All
    creatures which through it do live Princes and kings ...").
  * Legge's parenthesised supplied words keep the words and lose the brackets (e.g. "(Those
    who) possessed in highest degree the attributes (of the Tao)", "The Tao is (like) the
    emptiness of a vessel", "Their court(-yards and buildings)"). In 73 a comma is put after
    "his daring (to do wrong, in defiance of the laws)" so the clause still closes without
    the bracket.
  * Deletes 8 parenthesised glosses that only give another name for a word already in the
    sentence: "the Great Tao (Way or Method)" (18), "the nursing-mother (the Tao)" (20), "the
    Tao (the Way or Course)" (25), "the One (the Tao)" and "the One (Tao)" (39), "the land (or
    place) of death" (50), "The great Tao (or way)" (53), "the Way (or Tao) of Heaven" (77).
  * Chapter titles: Chapter 1 ... Chapter 81. The nav and the NCX are rewritten with the 81
    chapters (Chapter 1 starts at the opening paragraph, Chapter 38 at the "Part II" heading).
    Book title in the metadata: "Tao Te Ching".
"""
import re
from lxml import etree
from epubtools import NS, XHTML, text

OPENING = "Tao Te Ching. By Laozi. Translated by James Legge."
PAGE = "216-h-0.htm"
LICENCE = "216-h-1.htm"
N_CHAPTERS = 81
PART_II = 38
# chapters whose first block is not "N. 1. ..." (no verse numbers, or the number stands alone)
ODD_START = {6, 11, 12, 20, 21, 24, 28, 40, 44, 45, 54, 58, 62, 68}

# (chapter, old, new): glosses giving another name for a word already in the sentence.
GLOSSES = [
    (18, "the Great Tao (Way or Method) ceased", "the Great Tao ceased"),
    (20, "I value the nursing-mother (the Tao).", "I value the nursing-mother."),
    (25, "the designation of the Tao (the Way or Course).", "the designation of the Tao."),
    (39, "have got the One (the Tao) are—", "have got the One are—"),
    (39, "the results of the One (Tao).", "the results of the One."),
    (50, "tend to the land (or place) of death", "tend to the land of death"),
    (53, "The great Tao (or way) is very level", "The great Tao is very level"),
    (77, "May not the Way (or Tao) of Heaven", "May not the Way of Heaven"),
    # not a gloss: a comma so the supplied clause still closes once its brackets are gone
    (73, "(to do wrong, in defiance of the laws) is put to death",
     "(to do wrong, in defiance of the laws), is put to death"),
]
N_PARENS = 297   # supplied words whose brackets are dropped (305 parentheses - 8 glosses)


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
    ids = [e.get("id") for e in els]
    i1, i2 = ids.index("pgepubid00005"), ids.index("pgepubid00006")
    assert text(els[i1]) == "PART 1." and text(els[i2]) == "PART II."
    front = els[:i1]
    assert front[0].get("id") == "pg-header"
    assert [text(e) for e in front if text(e)][1:] == [
        "THE TAO TEH KING,", "OR", "THE TAO AND ITS CHARACTERISTICS", "by Lao-Tse",
        "Translated by James Legge", "Contents", "PART 1. PART II."], [text(e) for e in front]

    # ---- split into chapters: [(chapter, [("p" | "verse", text or [lines])])] ----------------
    chapters = []
    verse_no = 0
    dropped_numbers = 0
    for e in els[i1 + 1:]:
        if e is els[i2]:
            assert len(chapters) == PART_II - 1
            continue
        tag = etree.QName(e).localname
        if tag == "pre":
            lines = [ln.strip() for ln in "".join(e.itertext()).split("\n") if ln.strip()]
            if lines:
                chapters[-1][1].append(("verse", lines))
            continue
        assert tag in ("p", "div"), e.tag
        s = text(e)
        if not s:
            continue
        nxt = len(chapters) + 1
        m = re.match(r"(?:Ch\. )?(\d+)\.(?: |$)", s)
        if m and int(m.group(1)) == nxt and (re.match(r"(?:Ch\. )?\d+\. 1\. ", s) or nxt in ODD_START):
            chapters.append((nxt, []))
            verse_no = 0
            s = s[m.end():]
            if s.startswith("1. "):
                verse_no, s = 1, s[3:]
            if not s:
                dropped_numbers += 1
                continue
            chapters[-1][1].append(("p", s))
            continue
        m = re.match(r"(\d+)\.(?: |$)", s)
        if m:
            assert int(m.group(1)) == verse_no + 1, (nxt - 1, verse_no, s[:60])
            verse_no += 1
            s = s[m.end():]
            if not s:
                dropped_numbers += 1
                continue
        chapters[-1][1].append(("p", s))
    assert [c for c, _ in chapters] == list(range(1, N_CHAPTERS + 1)), [c for c, _ in chapters]
    assert dropped_numbers == 31, dropped_numbers

    # ---- glosses, then brackets of supplied words ---------------------------------------------
    content = {c: blocks for c, blocks in chapters}

    def join(blocks):
        return "\n".join(b if k == "p" else "\n".join(b) for k, b in blocks)

    for ch, old, new_s in GLOSSES:
        hits = [(i, j) for i, (k, b) in enumerate(content[ch])
                for j, s in enumerate([b] if k == "p" else b) if old in s]
        assert len(hits) == 1 and join(content[ch]).count(old) == 1, (ch, old, hits)
        i, j = hits[0]
        k, b = content[ch][i]
        if k == "p":
            content[ch][i] = (k, b.replace(old, new_s))
        else:
            b[j] = b[j].replace(old, new_s)
    n = 0

    def unbracket(s):
        nonlocal n
        s, k = re.subn(r"\(([^()]*)\)", r"\1", s)
        n += k
        return re.sub(r"  +", " ", s)

    for ch, blocks in content.items():
        content[ch] = [(k, unbracket(b) if k == "p" else [unbracket(x) for x in b])
                       for k, b in blocks]
    assert n == N_PARENS, n
    for ch, blocks in content.items():
        s = join(blocks)
        assert not re.search(r"\d|[()\[\]]", s), (ch, s)
        caps = set(re.findall(r"\b[A-Z]{2,}\b", s))
        assert not caps, (ch, caps)

    # ---- rebuild the page --------------------------------------------------------------------
    for e in els:
        body.remove(e)
    body.text = "\n"
    body.append(new("p", OPENING, id="tao-opening"))
    body.append(new("h2", "Part I", id="part-I"))
    toc = [("tao-opening", "Chapter 1")]
    for ch, blocks in chapters:
        if ch == PART_II:
            body.append(new("h2", "Part II", id="part-II"))
            toc.append(("part-II", f"Chapter {ch}"))
        elif ch > 1:
            toc.append((f"chapter-{ch}", f"Chapter {ch}"))
        body.append(new("h3", f"Chapter {ch}", id=f"chapter-{ch}"))
        for k, b in content[ch]:
            if k == "p":
                body.append(new("p", b))
            else:
                for line in b:
                    body.append(new("p", line, **{"class": "verse"}))
    page.dirty = True

    # ---- table of contents and metadata --------------------------------------------------------
    href = [h for h in book.spine if h.endswith(PAGE + ".xhtml")][0]
    rewrite_toc(book, [(f"{href}#{anchor}", title) for anchor, title in toc])
    book.set_meta(title="Tao Te Ching", author="Laozi")
