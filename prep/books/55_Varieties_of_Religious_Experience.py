"""The Varieties of Religious Experience: A Study in Human Nature — William James (Gifford Lectures,
Edinburgh 1901-1902; Longmans, Green, and Co., 1917 printing; Project Gutenberg #621) — cleaning rules.

What this does (see POLICY.md):
  * Front and back matter: drops the PG header page (h-0), the title page with the Contents list
    (h-1: "The Varieties of Religious Experience / A Study in Human Nature / Being the Gifford
    Lectures ... 1901-1902 / By / William James / Longmans, Green, And Co, / New York, London,
    Bombay, Calcutta, and Madras / 1917", then "Contents" and its list), the Footnotes page (h-11:
    James's 363 footnotes, mostly source references, some with side remarks) and the PG licence
    (h-13). The Index ("Index." and its 622 entries with page numbers) at the end of h-8, after
    the Postscript, is deleted with its div; its TOC entry goes.
  * Opening: one clean paragraph "The Varieties of Religious Experience: A Study in Human Nature.
    Being the Gifford Lectures on Natural Religion, delivered at Edinburgh in 1901 and 1902. By
    William James." goes at the top of h-2, before James's dedication; the Preface's TOC anchor
    moves onto it (so no separate "Opening" chapter is made). The dedication, printed as three
    lines "To / C. P. G. / IN FILIAL GRATITUDE AND LOVE" (and not read before, because it sat before
    the Preface anchor), becomes one line "To C. P. G., in filial gratitude and love."
  * Footnote markers: the 363 superscript links "1" ... "363" to h-11 (read glued to words, e.g.
    "And the like.1", "says Professor J. R. Seeley,31") are deleted; where a marker sat between two
    spans with no space ("great.57Consequently", "another.182Sometimes") a space is put in its place.
    The Appendix's opening line "(See note to p. 121.)", which only points to a footnote, is deleted.
  * Page numbers: the 531 "[pg 011]" page-break spans (read 414 times, e.g. "Sir William [pg 002]
    Hamilton's") are deleted.
  * Chapter titles (TOC and in-text h1 headings), from "Lecture I. Religion And Neurology." style to
    "Lecture I: Religion and Neurology" ... "Lectures XVI and XVII: Mysticism" ... "Lecture XX:
    Conclusions", "Preface", "Postscript". The TOC entry "Appendix" (an appendix of two mind-cure
    case histories at the end of Lectures IV and V; James's own footnote calls it "Appendix to this
    lecture") becomes "Appendix to Lectures IV and V", in the heading too. The three TOC entries
    "1.", "2.", "3." inside Mysticism (James's numbered sub-sections answering his three points)
    are dropped so they stay part of the Mysticism chapter; the in-text "1." ... "3." are kept.
  * Missing spaces between spans in the source, each asserted once (TYPOS_SPAN): "strongerthan",
    "thouto", "voiceunbroken", "conceptionsof", "metaphysicallyalso", "essentiaand", "whois";
    "'en’[threw it]" -> "'en’ [threw it]"; and 14 closing quotation marks run into the next word
    because a span.tei-q is followed by a text span with no space ("of a presence.’But the
    difference", "‘I will,’my heart panted", "‘soldered’on") get a space after them.
  * Spoken forms (SPEECH): "(See below, p. 515 ff.)" -> "(See below, page 515 and following.)";
    "(Ibid., p. 71.)" -> "(Ibid., page 71.)"; "[Compare p. 132 above.]" -> "[Compare page 132
    above.]"; "pages 511-519" / "pages 131-133" -> "pages 511 to 519" / "pages 131 to 133";
    "in vol. vi. of the American Journal" -> "in volume VI of the American Journal"; "i.e.," ->
    "that is,"; "St." (5: St. Michael, St. John of God, St. Francis, St. Paul twice) -> "Saint";
    "“2d." / "“3d." in a numbered mind-cure diary -> "“2nd." / "“3rd."; the all-caps "the ONE"
    (Voice of the Silence) -> "the One"; ligature æ -> ae (20: aesthetic, anaesthetic, formulae,
    mediaeval, praeeminet, saecula, saeculorum).
Kept on purpose: James's own bracketed insertions and omissions in quotations ("[Details of
ill-health are given which I omit.]", "[Yet]", "[Compare page 132 above.]" ...); his cross-references
to pages of the printed book; his numbered lists ("1. Ineffability", "(1)", "a. Asceticism") and the
questionnaire "Q." lines; Latin, French and German quotations and verse; the Appendix (prose case
histories, not a list or table); the Preface's place and date "Harvard University, March, 1902.".
"""
import re
from lxml import etree
from epubtools import XHTML, remove, set_text, sub, text

PFX = "477418048616625921_621-h-"
OPENING = ("The Varieties of Religious Experience: A Study in Human Nature. Being the Gifford Lectures "
           "on Natural Religion, delivered at Edinburgh in 1901 and 1902. By William James.")
DEDICATION = "To C. P. G., in filial gratitude and love."
BODY = [2, 3, 4, 5, 6, 7, 8]
QUOTE_GLUED = 14

TITLES = {   # TOC title -> new title (also written into the in-text heading)
    "Preface.": "Preface",
    "Lecture I. Religion And Neurology.": "Lecture I: Religion and Neurology",
    "Lecture II. Circumscription of the Topic.": "Lecture II: Circumscription of the Topic",
    "Lecture III. The Reality Of The Unseen.": "Lecture III: The Reality of the Unseen",
    "Lectures IV and V. The Religion Of Healthy-Mindedness.": "Lectures IV and V: The Religion of Healthy-Mindedness",
    "Appendix": "Appendix to Lectures IV and V",
    "Lectures VI And VII. The Sick Soul.": "Lectures VI and VII: The Sick Soul",
    "Lecture VIII. The Divided Self, And The Process Of Its Unification.":
        "Lecture VIII: The Divided Self, and the Process of Its Unification",
    "Lecture IX. Conversion.": "Lecture IX: Conversion",
    "Lecture X. Conversion—Concluded.": "Lecture X: Conversion—Concluded",
    "Lectures XI, XII, And XIII. Saintliness.": "Lectures XI, XII, and XIII: Saintliness",
    "Lectures XIV And XV. The Value Of Saintliness.": "Lectures XIV and XV: The Value of Saintliness",
    "Lectures XVI And XVII. Mysticism.": "Lectures XVI and XVII: Mysticism",
    "Lecture XVIII. Philosophy.": "Lecture XVIII: Philosophy",
    "Lecture XIX. Other Characteristics.": "Lecture XIX: Other Characteristics",
    "Lecture XX. Conclusions.": "Lecture XX: Conclusions",
    "Postscript.": "Postscript",
}
DROP_TOC = {"1.", "2.", "3.", "Index."}

# Words run together because the source has no space between two spans: (end of the first
# element's text, start of the following element's text).
TYPOS_SPAN = [("stronger", "than"), ("thou", "to"), ("voice", "unbroken"), ("conceptions", "of"),
              ("metaphysically", "also"), ("essentia", "and"), ("who", "is")]

# (pattern, replacement, expected count over BODY). Matches stay inside one text node.
SPEECH = [
    (r"\(See below, p\.\s*$", "(See below, page ", 1),           # "p. <a>515</a> ff.)"
    (r"^\s*ff\.\)$", " and following.)", 1),
    (r"\(Ibid\., p\. 71\.\)", "(Ibid., page 71.)", 1),
    (r"\[Compare p\.\s*$", "[Compare page ", 1),                 # "[Compare p. <a>132</a> above.]"
    (r"^511-519$", "511 to 519", 1),                             # link text after "pages "
    (r"^131-133$", "131 to 133", 1),
    (r"in vol\. vi\. of the American", "in volume VI of the American", 1),
    (r"\bi\.e\.,", "that is,", 1),
    (r"\bSt\. (?=Michael|John of God|Francis|Paul)", "Saint ", 5),
    (r"^2d\. I am Soul", "2nd. I am Soul", 1),
    (r"^3d\. A sort of inner vision", "3rd. A sort of inner vision", 1),
    (r"discern the ONE—", "discern the One—", 1),
    (r"æ", "ae", 20),
]


def subs(pages, rules, what):
    for pat, repl, n in rules:
        k = sum(sub(p.body(), pat, repl) for p in pages)
        assert k == n, f"{what} {pat!r}: expected {n}, found {k}"


def fix(book):
    P = {n: book.page(f"{PFX}{n}.html") for n in BODY}

    # ---------- Front and back matter pages ----------
    h0 = book.page(f"{PFX}0.html")
    assert "START OF THE PROJECT GUTENBERG EBOOK" in text(h0.body()), "h-0 is not the PG header"
    h1 = book.page(f"{PFX}1.html")
    t1 = text(h1.body())
    assert t1.startswith("The Varieties of Religious Experience A Study in Human Nature Being the Gifford") \
        and "Longmans, Green, And Co" in t1 and t1.endswith("Postscript. Index. Footnotes"), t1[:80]
    h11 = book.page(f"{PFX}11.html")
    t11 = text(h11.body())
    assert t11.startswith("Footnotes 1. As with many ideas") and t11.endswith("See also pp. 148, 149."), t11[-60:]
    assert len(h11.xpath("//h:*[starts-with(@id,'note_')]")) == 363, "expected 363 footnote bodies"
    h13 = book.page(f"{PFX}13.html")
    assert "THE FULL PROJECT GUTENBERG" in text(h13.body()), "h-13 is not the PG licence"
    for n in (0, 1, 11, 13):
        book.drop_page(f"{PFX}{n}.html")

    # ---------- Index (end of h-8, after the Postscript) ----------
    idx = P[8].xpath("//h:h1[@id='pgepubid00021']")
    assert len(idx) == 1 and text(idx[0]) == "Index.", "Index heading missing"
    div = idx[0].getparent()
    assert text(div).startswith("Index. Absolute, oneness with the, 419.") and text(div).endswith("Young, 256."), \
        text(div)[-40:]
    assert len(div.xpath(".//*[local-name()='p']")) == 0, "Index div holds prose paragraphs"
    remove(div)

    # ---------- Footnote markers and page numbers ----------
    refs = [a for n in BODY for a in P[n].xpath("//h:a[contains(@href,'-h-11.html')]")]
    assert len(refs) == 363, f"expected 363 footnote markers, found {len(refs)}"
    glued = 0
    for a in refs:
        assert re.fullmatch(r"\d{1,3}", text(a)), text(a)
        nxt = a.getnext()                             # "great.</span><a>57</a><span>Consequently"
        if not a.tail and nxt is not None and re.match(r"[A-Za-z]", nxt.text or ""):
            nxt.text = " " + nxt.text; glued += 1
        remove(a)
    assert glued == 2, f"markers glued to the next word: {glued}"
    pbs = [s for n in BODY for s in P[n].all("span", cls="tei-pb")]
    for s in pbs:
        assert re.fullmatch(r"\[pg [0-9ivx]+\]", text(s)), text(s)
        remove(s)
    assert len(pbs) == 531, f"page numbers: {len(pbs)}"

    # ---------- Opening and dedication (h-2) ----------
    h2 = P[2]
    ded = [p for p in h2.all("p") if text(p) == "IN FILIAL GRATITUDE AND LOVE"]
    assert len(ded) == 1, "dedication missing"
    d3 = ded[0]
    d2 = d3.getprevious()
    d1 = d2.getprevious()
    assert text(d1) == "To" and text(d2) == "C. P. G.", (text(d1), text(d2))
    set_text(d1, DEDICATION)
    remove(d2)
    remove(d3)
    pref = h2.xpath("//h:h1[@id='pgepubid00001']")
    assert len(pref) == 1 and text(pref[0]) == "Preface.", "Preface heading missing"
    del pref[0].attrib["id"]
    op = etree.Element(f"{{{XHTML}}}p")
    op.text = OPENING
    op.tail = "\n"
    op.set("id", "pgepubid00001")                   # the Preface's TOC entry now starts here
    d1.addprevious(op)

    # ---------- Appendix: drop the pointer to a removed footnote ----------
    see = [p for p in P[3].all("p") if text(p) == "(See note to p. 121.)"]
    assert len(see) == 1, "Appendix pointer missing"
    remove(see[0])

    # ---------- Missing spaces between spans ----------
    for a, b in TYPOS_SPAN:
        hits = []
        for n in BODY:
            for el in P[n].root.iter(f"{{{XHTML}}}span"):
                prev = el.getprevious()
                if prev is None or (prev.tail or "") != "" or not (el.text or "").startswith(b):
                    continue
                if text(prev).endswith(a) and re.match(re.escape(b) + r"\b", el.text):
                    hits.append(el)
        assert len(hits) == 1, f"{a}|{b}: {len(hits)}"
        hits[0].text = " " + hits[0].text
    # a closing quotation mark (end of a span.tei-q) run into the next word: "presence.’But"
    qfix = 0
    for n in BODY:
        for q in P[n].all("span", cls="tei-q"):
            nxt = q.getnext()
            if not q.tail and nxt is not None and re.match(r"[A-Za-z]", nxt.text or "") \
                    and text(q).endswith(("’", "”")):
                nxt.text = " " + nxt.text; qfix += 1
    assert qfix == QUOTE_GLUED, f"closing quotes glued to the next word: {qfix}"
    tw = [el for el in P[5].root.iter(f"{{{XHTML}}}span") if (el.text or "").startswith("[threw")]
    assert len(tw) == 1 and text(tw[0].getprevious()) == "‘whipped 'en’", "[threw it]"
    tw[0].text = " " + tw[0].text

    # ---------- Spoken forms ----------
    subs([P[n] for n in BODY], SPEECH, "speech")

    # ---------- Headings and TOC ----------
    seen = 0
    for n in BODY:
        for h in P[n].all("h1") + P[n].all("h2"):
            t = text(h)
            if t in TITLES:
                set_text(h, TITLES[t]); seen += 1
    assert seen == len(TITLES), f"expected {len(TITLES)} headings, got {seen}"

    def new_title(t):
        t = re.sub(r"\s+", " ", t or "").strip()
        if t in TITLES:
            return TITLES[t]
        if t in DROP_TOC:
            return None
        if t in TITLES.values():
            return t
        raise AssertionError(f"unexpected TOC entry {t!r}")
    book.retitle(new_title)
    book.set_meta(title="The Varieties of Religious Experience: A Study in Human Nature", author="William James")

    # ---------- Final checks ----------
    for n in BODY:
        body = text(P[n].body())
        assert "[pg " not in body, n
        assert "æ" not in body, n
        assert not re.search(r"[’”][A-Za-z]", body), (n, re.search(r".{20}[’”][A-Za-z].{10}", body).group(0))
