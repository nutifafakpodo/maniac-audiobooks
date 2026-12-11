"""The Art of War (Gutenberg #132, tr. Lionel Giles) — cleaning rules.

The audiobook is Sun Tzu's thirteen chapters (POLICY.md): Giles' Preface,
Introduction, Bibliography and the PG e-text preface are dropped; inside the
chapters Giles' bracketed commentary (p.p1, plus one p.poem inside a note), his
citation footnotes and his verse numbers go. Sentences of Sun Tzu that the notes
had cut into pieces are joined back together.
"""
import re
from lxml import etree
from epubtools import NS, XHTML, remove, set_text, sub, text, titlecase

PAGE = "4901000339493177910_132-h-{}.htm"
CHAPTERS = range(9, 22)            # h-9 … h-21 hold Chapters I–XIII
OPENING = "The Art of War. By Sun Tzu. Translated by Lionel Giles."
DEDICATION_LINES = ["To my brother", "Captain Valentine Giles, R.G.", "in the hope that",
                    "a work 2400 years old", "may yet contain lessons worth consideration",
                    "by the soldier of today", "this translation", "is affectionately dedicated."]
DEDICATION = ("To my brother Captain Valentine Giles, R.G., in the hope that a work 2400 years old "
              "may yet contain lessons worth consideration by the soldier of today, "
              "this translation is affectionately dedicated.")
# verse number at the start of the paragraph's first text node; it is followed either by
# the verse text or (when the verse opens in italics, e.g. "7. <i>Heaven</i>") by the end of the node
VERSE_NO = re.compile(r"^\s*\d{1,2}(?:, ?\d{1,2})*\.?\s+(?=[A-Z(“\"‘]|\Z)")
ROMAN = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII", "XIII"]


def chapter_title(raw):
    """'Chapter VII. MANOEUVERING' -> 'Chapter VII: Manoeuvering'"""
    raw = re.sub(r"\s+", " ", raw).strip().replace("Œ", "OE").replace("œ", "oe")
    m = re.fullmatch(r"Chapter ([IVX]+)\. ([A-Za-z ]+)", raw)
    assert m, raw
    words = titlecase(m.group(2).upper())
    # epubtools.titlecase leaves words made only of roman-numeral letters in caps; none occur here,
    # but guard anyway
    words = re.sub(r"\b[A-Z]{2,}\b", lambda w: w.group(0)[0] + w.group(0)[1:].lower(), words)
    return f"Chapter {m.group(1)}: {words}"


def new_title(t):
    t = re.sub(r"\s+", " ", t or "").strip()
    if t.startswith("Chapter "):
        return chapter_title(t)
    if t == "THE FULL PROJECT GUTENBERG™ LICENSE":
        return t                                       # PG footer; Maniac already skips it
    raise AssertionError(f"unexpected TOC entry {t!r}")


def merge_into(a, b):
    """Append paragraph b's content to paragraph a (joined by a space), then delete b."""
    last = a[-1] if len(a) else None
    if last is not None and etree.QName(last).localname == "br":
        # a ended in a forced line break: drop it
        prev = last.getprevious()
        tail = last.tail or ""
        a.remove(last)
        if prev is not None:
            prev.tail = (prev.tail or "") + tail
        else:
            a.text = (a.text or "") + tail
        last = a[-1] if len(a) else None
    lead = " " + (b.text or "").lstrip()
    if last is not None:
        last.tail = (last.tail or "").rstrip() + lead
    else:
        a.text = (a.text or "").rstrip() + lead
    for c in list(b):
        a.append(c)
    b.getparent().remove(b)


def fix(book):
    # ---------- Opening paragraph + Giles' short dedication ----------
    h0 = book.page(PAGE.format(0) + ".")
    h1 = h0.xpath("//h:h1[@id='pgepubid00000']")
    assert h1 and text(h1[0]).startswith("Sun Tzŭ on The Art of War"), "title page h1 missing"
    ded = [p for p in h0.all("p", cls="center") if text(p).startswith("To my brother")]
    assert len(ded) == 1, "dedication missing"
    lines = [re.sub(r"\s+", " ", s).strip() for s in "".join(ded[0].itertext()).split("\n")]
    assert [s for s in lines if s] == DEDICATION_LINES, lines

    first = book.page(PAGE.format(9) + ".").xpath("//h:div[@id='pgepubid00011']")
    assert len(first) == 1 and text(first[0]).startswith("Chapter I. LAYING PLANS"), "Chapter I div missing"
    for i, s in enumerate([OPENING, DEDICATION]):     # inside Chapter I's TOC anchor, before its heading
        p = etree.Element(f"{{{XHTML}}}p")
        p.text = s
        p.tail = "\n\n"
        first[0].insert(i, p)

    # ---------- Drop front matter: title page, PG etext preface, Giles' Preface,
    #            Introduction (5 parts), Bibliography + intro footnotes ----------
    expected = {1: "Preface to the Project Gutenberg Etext", 2: "Preface by Lionel Giles",
                3: "INTRODUCTION", 4: "The Text of Sun Tz", 5: "The Commentators",
                6: "Appreciations of Sun Tz", 7: "Apologies for War", 8: "Bibliography"}
    for n, head in expected.items():
        h2 = book.page(PAGE.format(n) + ".").all("h2")
        assert h2 and text(h2[0]).startswith(head), (n, h2 and text(h2[0]))
    for n in range(0, 9):
        book.drop_page(PAGE.format(n) + ".")

    # ---------- Chapters I–XIII ----------
    pages = [book.page(PAGE.format(n) + ".") for n in CHAPTERS]
    notes, poems, fns, verses, merged, shuai = 0, 0, 0, 0, 0, 0
    for idx, page in enumerate(pages):
        h2 = page.all("h2")
        assert len(h2) == 1 and text(h2[0]).startswith(f"Chapter {ROMAN[idx]}. "), text(h2[0])
        set_text(h2[0], chapter_title(text(h2[0])))

        # Giles' commentary: every p.p1 in a chapter file (the notes' citation markers go with them)
        for p in page.all("p", cls="p1"):
            remove(p); notes += 1
        for p in page.all("p", cls="poem"):          # Browning couplet quoted inside a note (ch. IV)
            assert "coarse thumb" in text(p), text(p)
            remove(p); poems += 1

        div = page.xpath("//h:div[@class='chapter']")
        assert len(div) == 1
        paras = div[0].xpath("./h:p", namespaces=NS)
        for p in paras:
            assert not p.get("class"), p.get("class")
            t = text(p)
            if re.match(r"\[\d+\] ", t):              # citation footnotes for the notes
                remove(p); fns += 1
                continue
            # Giles' verse numbers ("1.", "5, 6.", "9")
            if p.text and VERSE_NO.match(p.text):
                p.text = VERSE_NO.sub("", p.text, count=1)
                verses += 1
            assert "[" not in text(p) and "]" not in text(p), t[:80]

        # Rejoin sentences the notes had split: a paragraph that starts in lower case
        # continues the paragraph before it (91 cases). One split verse resumes with a
        # capital: XI. 30 "Asked if an army can be made to imitate the shuai-jan, | I should answer, Yes."
        paras = div[0].xpath("./h:p", namespaces=NS)
        for p in reversed(paras[1:]):
            prev = p.getprevious()
            if prev is None or not isinstance(prev.tag, str) or etree.QName(prev).localname != "p":
                assert not re.match(r"[a-z]", text(p)), (page.name, text(p)[:60])
                continue
            if re.match(r"[a-z]", text(p)):
                merge_into(prev, p); merged += 1
            elif text(prev) == "Asked if an army can be made to imitate the shuai-jan," \
                    and text(p).startswith("I should answer, Yes."):
                merge_into(prev, p); shuai += 1

    assert notes == 393, f"expected 393 commentary notes, found {notes}"
    assert poems == 1, poems
    assert fns == 16, f"expected 16 citation footnotes, found {fns}"
    assert verses == 383, f"expected 383 verse numbers, found {verses}"
    assert merged == 91, f"expected 91 split sentences to rejoin, found {merged}"
    assert shuai == 1, "XI. 30 split verse not found"

    # Transcriber's note box after Chapter XIII
    last = pages[-1]
    tn = [d for d in last.all("div") if text(d).startswith("Transcriber’s Notes")
          and d.get("style", "").startswith("margin-top")]
    assert len(tn) == 1, "transcriber's note missing"
    remove(tn[0])

    # ---------- Speech fixes inside Sun Tzu's text ----------
    # "Sun Tzŭ" -> "Sun Tzu": the breve trips up TTS voices (13 left in the chapters, one per
    # chapter's opening "Sun Tzu said:")
    n = sum(sub(page.body(), "Tzŭ", "Tzu") for page in pages)
    assert n == 13, f"expected 13 'Tzŭ', found {n}"

    # Typing error in the e-text (V. 6): "inexhausible" -> "inexhaustible"
    n = sum(sub(page.body(), r"\binexhausible\b", "inexhaustible") for page in pages)
    assert n == 1, f"expected 1 'inexhausible', found {n}"

    # ---------- Table of contents ----------
    book.retitle(new_title)
    book.set_meta(title="The Art of War", author="Sun Tzu")
