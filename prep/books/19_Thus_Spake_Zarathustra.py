"""Thus Spake Zarathustra — Friedrich Nietzsche, tr. Thomas Common (Project Gutenberg #1998).

The source text is clean (no footnotes, page numbers or foreign scripts; the Gutenberg revision
fixed the typos), so the work here is apparatus, headings and the all-caps emphasis. Changes:
  * Opening: drops h-0 (Gutenberg header, "PG Editor's Note ... DW", the all-caps title page and
    the CONTENTS link list) and h-2 (a bare "THUS SPAKE ZARATHUSTRA." half-title), and puts one
    clean opening paragraph at the top of the Introduction (inside its TOC anchor, which is moved
    from the h2 to the wrapping div, so it is not read as a separate "Opening" chapter).
  * Drops Anthony M. Ludovici's "Appendix: Notes on Thus Spake Zarathustra" (h-89 to h-150,
    about 16,000 words): an editor's commentary keyed to chapters, paragraphs and verses
    ("see Notes on Chapter LVI., par. 10"), i.e. a NOTES section (POLICY.md). Also drops the
    Gutenberg licence page (h-151).
  * Keeps Elizabeth Forster-Nietzsche's Introduction ("How Zarathustra Came into Being"):
    readable prose about the author and the work. Its "Ecco Homo" typo becomes "Ecce Homo" and
    "the original MS." becomes "the original manuscript".
  * Headings in title case: "INTRODUCTION BY MRS FORSTER-NIETZSCHE." -> "Introduction by Mrs
    Forster-Nietzsche.", "XXIII. THE CHILD WITH THE MIRROR." -> "XXIII. The Child with the Mirror."
    etc. The part headings become "First Part.", "Second Part.", "Third Part.", "Fourth and Last
    Part." ("FIRST PART. ZARATHUSTRA'S DISCOURSES." lost its subtitle, which is repeated as its own
    heading before Discourse I; "THUS SPAKE ZARATHUSTRA. SECOND PART." lost the book title).
    The heading-only pages h-3 ("First Part.") and h-5 ("Zarathustra's Discourses.") are dropped
    and their headings moved to the top of h-4 (Prologue) and h-6 (Discourse I); otherwise Maniac
    folds these tiny TOC entries into the next chapter ("First Part — Chapter I").
    The subtitle of LX ("(OR THE YE-A AND AMEN LAY.)") and of the Introduction in title case;
    "“MIDDAY AND ETERNITY.” “GUIDE-POSTS TO A NEW WAY OF LIVING.”" (titles of a plan) and the
    signature "ELIZABETH FORSTER-NIETZSCHE." in the Introduction likewise.
  * Part epigraphs: Nietzsche's own citations "—ZARATHUSTRA, I., “Reading and Writing.”" are
    written "—Zarathustra, First Part, “Reading and Writing.”" so "I." is not read as the pronoun.
  * Section numbers glued to the end of a paragraph are split into their own paragraph, as
    everywhere else: "FOR I LOVE THEE, O ETERNITY! 2." ... "7." (LX), "O MAN, TAKE HEED! 4." (LXXIX),
    and "2. THE DESERTS GROW: ..." (LXXVI). Nietzsche's own section numbers are kept.
  * All-caps emphasis (the Gutenberg rendering of italics/spaced type: "I TEACH YOU THE SUPERMAN",
    "GOD IS DEAD", "MY", "THAT", "YE-A": 1205 words) is written in normal case: lower case,
    capital at the start of a sentence or after an opening double quote, "I" and "O" kept,
    Zarathustra / Superman / God / Persian capitalised, "O Eternity" in "For I love thee, O
    Eternity!". The ass's spelt-out "Y-E-A" is kept as letters. Total count is asserted.
  * Chapter titles: Introduction by Elizabeth Forster-Nietzsche; First Part: Zarathustra's
    Prologue; Chapter I: The Three Metamorphoses ... Chapter XXII; Second Part; Chapter XXIII ...;
    Third Part; Chapter XLV ...; Fourth and Last Part; Chapter LXI ... Chapter LXXX: The Sign.
"""
import re
from lxml import etree
from epubtools import XHTML, set_text, sub, text, titlecase, local

PFX = "1998-h-"
OPENING = ("Thus Spake Zarathustra: A Book for All and None. By Friedrich Nietzsche. "
           "Translated by Thomas Common.")
ROMAN = r"[IVXLC]+"

# All-caps words that keep a capital (proper nouns); everything else becomes lower case.
PROPER = {"ZARATHUSTRA": "Zarathustra", "ZARATHUSTRA’S": "Zarathustra’s", "SUPERMAN": "Superman",
          "GOD": "God", "PERSIAN": "Persian"}
KEEP = {"Y-E-A"}                          # the ass brays it letter by letter (roman numerals are kept too)
CAPS_WORDS = 1205                         # all-caps words converted in the body (checked below)
WORD = re.compile(r"[A-Za-z][A-Za-z’'\-]*[A-Za-z]|[A-Za-z]")


def rep(page, pattern, repl, n=1, flags=0):
    """Regex replacement inside one page's body that must hit exactly n times."""
    k = sub(page.body(), pattern, repl, flags)
    assert k == n, f"{page.name}: {pattern!r} matched {k} times, expected {n}"


def one(page, q):
    hits = page.xpath(q)
    assert len(hits) == 1, f"{page.name}: {q} matched {len(hits)}"
    return hits[0]


def h2(page):
    hs = page.xpath("//h:h2")
    assert len(hs) == 1, (page.name, [text(h) for h in hs])
    return hs[0]


def anchor_div(h):
    """Move the TOC anchor id from a heading to its wrapping div.chapter, so that text inserted at
    the top of the div belongs to the same chapter (Maniac cuts a file at the anchor)."""
    div = h.getparent()
    assert local(div) == "div" and div.get("class") == "chapter" and h.get("id") and not div.get("id")
    div.set("id", h.get("id"))
    del h.attrib["id"]
    return div


def para(s, tail="\n    "):
    el = etree.Element(f"{{{XHTML}}}p")
    el.text = s
    el.tail = tail
    return el


def split_number(page, src, new, num):
    """A section number glued to the end of a paragraph: 'FOO! 2.' -> 'FOO!' + a '2.' paragraph."""
    ps = [p for p in page.xpath("//h:p") if text(p) == src]
    assert len(ps) == 1, (page.name, src, len(ps))
    p = ps[0]
    assert (p.text or "").strip() == src, (page.name, src)
    p.text = "\n      " + new + "\n    "
    p.addnext(para(f"{num}."))


def split_leading_number(page, src, num):
    """'2. THE DESERTS GROW: ...' -> a '2.' paragraph + 'THE DESERTS GROW: ...'."""
    ps = [p for p in page.xpath("//h:p") if text(p) == f"{num}. {src}"]
    assert len(ps) == 1, (page.name, src, len(ps))
    p = ps[0]
    assert len(p) == 0
    p.text = "\n      " + src + "\n    "
    p.addprevious(para(f"{num}."))


# ---- all-caps emphasis -> normal case -----------------------------------------------------------
def is_caps(w):
    return len(re.sub(r"[^A-Z]", "", w)) >= 2 and not re.search(r"[a-z]", w)


def sentence_start(before):
    """True if a word preceded by `before` (text of the same paragraph) begins a sentence."""
    stripped = before.rstrip()
    if stripped.endswith("“"):                    # direct speech always opens with a capital here
        return True
    core = re.sub(r"[\s“‘\"'(—]+$", "", before)
    return core == "" or core[-1] in ".!?"


def convert(s, before, log):
    toks = list(WORD.finditer(s))
    out, pos = [], 0
    for i, m in enumerate(toks):
        w, new = m.group(0), m.group(0)
        if re.fullmatch(ROMAN, w):
            pass                                  # Frederick II, Frederick III
        elif is_caps(w) and w not in KEEP:
            new = PROPER.get(w, w.lower())
        elif (w == "A" and i + 1 < len(toks) and is_caps(toks[i + 1].group(0))
              and s[m.end():toks[i + 1].start()].strip() == ""):
            new = "a"                             # article inside an all-caps run
        if new != w:
            if sentence_start(before + s[:m.start()]):
                new = new[0].upper() + new[1:]
            log.append((w, new))
        out += [s[pos:m.start()], new]
        pos = m.end()
    out.append(s[pos:])
    return "".join(out)


def text_slots(el):
    """(element, 'text'|'tail') slots of a block in reading order."""
    yield el, "text"
    for c in el:
        if isinstance(c.tag, str):
            yield from text_slots(c)
        yield c, "tail"


def decaps_block(el, log):
    seen = ""
    for node, attr in text_slots(el):
        s = getattr(node, attr)
        if not s:
            continue
        new = convert(s, seen, log)
        setattr(node, attr, new)
        seen += new


def fix(book):
    pages = {int(m.group(1)): p for p in book.pages() if (m := re.search(r"_1998-h-(\d+)\.htm", p.name))}
    assert sorted(pages) == list(range(152)), sorted(pages)

    # ---- pages that are not narration ------------------------------------------------------
    h0 = pages[0]
    assert h0.xpath("//*[@id='pg-header']") and text(one(h0, "//h:h1[@id='pgepubid00000']")) == \
        "THUS SPAKE ZARATHUSTRA A BOOK FOR ALL AND NONE"
    assert text(one(h0, "//h:div[@class='mynote']")).startswith("PG Editor’s Note:")
    assert text(h2(pages[2])) == "THUS SPAKE ZARATHUSTRA."
    assert len(pages[2].xpath("//h:p[normalize-space()]")) == 0          # nothing but the heading
    assert text(one(pages[89], "//h:h2")) == "APPENDIX."
    assert text(one(pages[90], "//h:h2")) == "NOTES ON “THUS SPAKE ZARATHUSTRA” BY ANTHONY M. LUDOVICI."
    assert text(one(pages[150], "//h:h2")) == "Chapter LXXX. The Sign."
    last = [p for p in pages[150].xpath("//h:p") if text(p)]
    assert [text(p) for p in last[-2:]] == ["ANTHONY M. LUDOVICI.", "London, February 1909."]
    assert pages[151].xpath("//*[@id='pg-footer']")
    book.drop_page(f"{PFX}0.htm")       # PG header, editor's note, title page, contents
    book.drop_page(f"{PFX}2.htm")       # half-title "THUS SPAKE ZARATHUSTRA."
    for i in range(89, 151):            # Ludovici's notes
        book.drop_page(f"{PFX}{i}.htm")
    book.drop_page(f"{PFX}151.htm")     # Gutenberg licence

    # ---- Introduction ----------------------------------------------------------------------
    p1 = pages[1]
    h = h2(p1)
    assert text(h) == "INTRODUCTION BY MRS FORSTER-NIETZSCHE."
    set_text(h, "Introduction by Mrs Forster-Nietzsche.")
    anchor_div(h).insert(0, para(OPENING))
    sub_h = one(p1, "//h:div[@class='ph3']")
    assert text(sub_h) == "HOW ZARATHUSTRA CAME INTO BEING."
    set_text(sub_h, "How Zarathustra Came into Being.")
    rep(p1, r"“MIDDAY AND ETERNITY\.” “GUIDE-POSTS TO A NEW WAY OF LIVING\.”",
        "“Midday and Eternity.” “Guide-Posts to a New Way of Living.”")
    rep(p1, r"^\s*ELIZABETH FORSTER-NIETZSCHE\.\s*$", "Elizabeth Forster-Nietzsche.", flags=re.M)
    rep(p1, r"In “Ecco Homo”", "In “Ecce Homo”")
    rep(p1, r"the original MS\. of which", "the original manuscript of which")

    # ---- part headings and their epigraphs --------------------------------------------------
    for i, old, new in [(28, "THUS SPAKE ZARATHUSTRA. SECOND PART.", "Second Part."),
                        (51, "THIRD PART.", "Third Part."),
                        (68, "FOURTH AND LAST PART.", "Fourth and Last Part."),
                        (4, "ZARATHUSTRA’S PROLOGUE.", "Zarathustra’s Prologue.")]:
        h = h2(pages[i])
        assert text(h) == old, (i, text(h))
        set_text(h, new)
    # h-3 ("FIRST PART. ...") and h-5 ("ZARATHUSTRA'S DISCOURSES.") hold only a heading. Maniac would
    # fold such a short TOC entry into the next chapter's title, so move each heading to the top
    # of the following page (inside the TOC anchor) and drop the heading-only page.
    for i, old, new in [(3, "FIRST PART. ZARATHUSTRA’S DISCOURSES.", "First Part."),
                        (5, "ZARATHUSTRA’S DISCOURSES.", "Zarathustra’s Discourses.")]:
        assert text(h2(pages[i])) == old, (i, text(h2(pages[i])))
        assert len(pages[i].xpath("//h:p[normalize-space()]|//h:div[@class='ph3']")) == 0, i
        anchor_div(h2(pages[i + 1])).insert(0, para(new))
        book.drop_page(f"{PFX}{i}.htm")
    rep(pages[28], r"”—ZARATHUSTRA, I\., “The Bestowing\s+Virtue\.”", "”—Zarathustra, First Part, “The Bestowing Virtue.”")
    rep(pages[51], r"”—ZARATHUSTRA, I\., “Reading and Writing\.”", "”—Zarathustra, First Part, “Reading and Writing.”")
    rep(pages[68], r"”—ZARATHUSTRA, II\., “The Pitiful\.”", "”—Zarathustra, Second Part, “The Pitiful.”")

    # ---- discourse headings I-LXXX --------------------------------------------------------
    toc_new = {}
    n = 0
    for i in list(range(6, 28)) + list(range(29, 51)) + list(range(52, 68)) + list(range(69, 89)):
        h = h2(pages[i])
        t = text(h)
        m = re.fullmatch(rf"({ROMAN})\. ([A-Z ’\-]+)\.", t)
        assert m, (i, t)
        title = titlecase(m.group(2))
        set_text(h, f"{m.group(1)}. {title}.")
        toc_new[t] = f"Chapter {m.group(1)}: {title}"
        n += 1
    assert n == 80, n
    seals = one(pages[67], "//h:div[@class='ph3'][contains(., 'AMEN LAY')]")
    assert text(seals) == "(OR THE YE-A AND AMEN LAY.)"
    set_text(seals, "(Or the Ye-a and Amen Lay.)")

    # ---- section numbers glued to a paragraph ----------------------------------------------
    for k in range(2, 8):
        split_number(pages[67], f"FOR I LOVE THEE, O ETERNITY! {k}.", "FOR I LOVE THEE, O ETERNITY!", k)
    split_number(pages[87], "O MAN, TAKE HEED! 4.", "O MAN, TAKE HEED!", 4)
    split_leading_number(pages[84], "THE DESERTS GROW: WOE HIM WHO DOTH THEM HIDE!", 2)
    rep(pages[67], r"FOR I LOVE THEE, O ETERNITY!", "For I love thee, O Eternity!", 7)

    # ---- all-caps emphasis ------------------------------------------------------------------
    log = []
    body_pages = [pages[i] for i in [1, 4] + list(range(6, 89))]
    for pg in body_pages:
        for el in pg.blocks():
            if local(el) == "h2":
                continue
            decaps_block(el, log)
    assert len(log) == CAPS_WORDS, len(log)
    for pg in body_pages:
        left = [w for w in WORD.findall(text(pg.body())) if is_caps(w) and w not in KEEP
                and not re.fullmatch(ROMAN, w)]
        assert not left, (pg.name, left)

    # ---- table of contents ------------------------------------------------------------------
    titles = {"INTRODUCTION BY MRS FORSTER-NIETZSCHE.": "Introduction by Elizabeth Forster-Nietzsche",
              "ZARATHUSTRA’S PROLOGUE.": "First Part: Zarathustra’s Prologue",
              "THUS SPAKE ZARATHUSTRA. SECOND PART.": "Second Part",
              "THIRD PART.": "Third Part",
              "FOURTH AND LAST PART.": "Fourth and Last Part"}
    for k, v in toc_new.items():
        titles.setdefault(k, v)
    seen = set()

    def retitle(t):
        if t in titles:
            seen.add(t)
            return titles[t]
        raise AssertionError(f"unexpected TOC entry {t!r}")
    book.retitle(retitle)
    assert seen == set(titles), set(titles) - seen
