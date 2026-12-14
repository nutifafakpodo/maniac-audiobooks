"""On Liberty — John Stuart Mill, 1859, with W. L. Courtney's 1901 Introduction
(Walter Scott Publishing Co. edition; Project Gutenberg #34901) — cleaning rules.

Spine: h-0 (PG header, title page, dedication, Courtney's Introduction I-III with its 5 footnotes,
CONTENTS, Humboldt epigraph, Chapters I-II), h-1 (footnotes 6-10 of Chapter II, Chapters III-V,
footnotes 11-14), h-2 (PG licence).

What this does (see POLICY.md):
  * Opening: deletes the PG header (header#pg-header), the h1 title "On Liberty. By John Stuart
    Mill.", the line "With an Introduction by W. L. Courtney, LL.D." and the publisher's imprint
    ("The Walter Scott Publishing Co., Ltd. / London and Felling-on-Tyne / New York and Melbourne"),
    and puts one clean opening paragraph in place of the h1 (it takes over the h1's TOC anchor):
    "On Liberty. By John Stuart Mill. With an introduction by W. L. Courtney."
    Mill's dedication to his wife (two short paragraphs of his own prose) is kept; the first
    chapter is titled "Dedication".
  * Keeps W. L. Courtney's Introduction (three numbered parts, about 4,000 words of readable prose
    about Mill's life, Harriet Taylor and the place of the essay). Its headings "INTRODUCTION. I.",
    "II.", "III." become "Introduction, Part I/II/III"; the signature "W. L. COURTNEY." is put in
    normal case; the dateline "London, July 5th, 1901." is kept.
  * Courtney's 5 footnotes are bare references ("Life of John Stuart Mill, chapter vi. (Walter
    Scott.)", "Autobiography, p. 190.", "Ibid., p. 242." ...): bodies, markers and the
    "FOOTNOTES:" heading are deleted.
  * Deletes the CONTENTS table (chapter list with page numbers) and the half-title "ON LIBERTY."
    before Chapter I. Both sat inside the "FOOTNOTES:" TOC entry, which the narrator skips whole,
    so Mill's epigraph from Humboldt ("The grand, leading principle ... —Wilhelm Von Humboldt:
    Sphere and Duties of Government.") was never read. The epigraph is kept and now opens
    Chapter I (Chapter I's TOC anchor moves from its h2 to the epigraph's blockquote).
  * Mill's own footnotes (6-14). Following the Russell module, Mill's explanatory prose is kept as
    plain paragraph(s) straight after the paragraph that carries the marker; bare citations go:
      - kept: 6 (two paragraphs on the Government Press Prosecutions of 1858 and Tyrannicide,
        after the "judges from their propriety;" paragraph, ch. II); 7 ("Thomas Pooley, Bodmin
        Assizes, July 31, 1857. In December following, he received a free pardon from the
        Crown.", after the Cornwall assizes paragraph, ch. II: the pardon is information, not a
        reference); 10 (the Sepoy insurrection and the Under-Secretary's speech, ch. II);
        13 (the lunacy commissions, ch. III); 14 (the Bombay Parsees, ch. IV; before, it was read
        out of place as its own chapter "FOOTNOTE:" between Chapters IV and V).
      - deleted: 8 ("George Jacob Holyoake, August 17, 1857; Edward Truelove, July, 1857."),
        9 ("Baron de Gleichen, Marlborough-Street Police Court, August 4, 1857."), 11 ("The Sphere
        and Duties of Government, from the German of Baron Wilhelm von Humboldt, pp. 11-13."),
        12 ("Sterling's Essays.").
      All 14 [n] markers and the four "FOOTNOTES:"/"FOOTNOTE:" headings and TOC entries go.
  * Greek: "(the πλεονεξἱα [Greek: pleonexia] of the Greeks)" (ch. IV) -> "(the pleonexia of the
    Greeks)": Mill's Greek word transliterated, the transcriber's "[Greek: ...]" dropped.
  * For the voice: "St. Simonians" (Introduction II, inside a quotation from the Autobiography)
    and "St. Paul" (ch. II) -> "Saint" (the narrator otherwise breaks the sentence after "St.",
    as in the Genealogy module); "primâ facie" -> "prima facie", "quâ" -> "qua", "à fortiori" ->
    "a fortiori"; ligature æ -> ae in "cæteris paribus", "Deorum injuriæ Diis curæ".
  * Drops the PG licence page (h-2).
  * Chapter titles: Dedication; Introduction, Part I; Introduction, Part II; Introduction, Part III;
    Chapter I: Introductory; Chapter II: Of the Liberty of Thought and Discussion; Chapter III: Of
    Individuality, as One of the Elements of Well-Being; Chapter IV: Of the Limits to the Authority
    of Society over the Individual; Chapter V: Applications. The in-text h2 headings get the same
    wording.
  Kept on purpose: Mill's and Courtney's Latin, French and Italian phrases (ex vi termini, nisi
  prius, odium theologicum, Socratici viri, commission de lunatico, i maëstri di color che sanno,
  laisser-faire); Courtney's "The part which is italicised is noticeable." (the italics are lost in
  audio, but the words are his). The empty page-number spans are not read and stay for the page
  list. No OCR errors were found (a dictionary pass leaves only names, British spellings and the
  foreign phrases above; "civilizade" is Mill quoting another writer's coinage).
"""
import re
from lxml import etree
from epubtools import XHTML, remove, set_text, sub, text

OPENING = "On Liberty. By John Stuart Mill. With an introduction by W. L. Courtney."
PFX = "3393378386882946330_34901-h-"

TITLES = {          # TOC label (and in-text h2 text) -> new title
    "INTRODUCTION. I.": "Introduction, Part I",
    "II.": "Introduction, Part II",
    "III.": "Introduction, Part III",
    "CHAPTER I. INTRODUCTORY.": "Chapter I: Introductory",
    "CHAPTER II. OF THE LIBERTY OF THOUGHT AND DISCUSSION.":
        "Chapter II: Of the Liberty of Thought and Discussion",
    "CHAPTER III. OF INDIVIDUALITY, AS ONE OF THE ELEMENTS OF WELL-BEING.":
        "Chapter III: Of Individuality, as One of the Elements of Well-Being",
    "CHAPTER IV. OF THE LIMITS TO THE AUTHORITY OF SOCIETY OVER THE INDIVIDUAL.":
        "Chapter IV: Of the Limits to the Authority of Society over the Individual",
    "CHAPTER V. APPLICATIONS.": "Chapter V: Applications",
}

KEEP_NOTES = {6: 2, 7: 1, 10: 1, 13: 1, 14: 1}         # note number -> number of <p> in its body
DROP_NOTES = {
    1: "Life of John Stuart Mill, chapter vi. (Walter Scott.)",
    2: "Autobiography, p. 190.",
    3: "Ibid., p. 242.",
    4: "Autobiography, pp. 246, 247.",
    5: "Cf. an instructive page in the Autobiography, p. 252.",
    8: "George Jacob Holyoake, August 17, 1857; Edward Truelove, July, 1857.",
    9: "Baron de Gleichen, Marlborough-Street Police Court, August 4, 1857.",
    11: "The Sphere and Duties of Government, from the German of Baron Wilhelm von Humboldt, pp. 11-13.",
    12: "Sterling's Essays.",
}
NOTE_START = {
    6: "These words had scarcely been written, when, as if to give them an emphatic contradiction,",
    7: "Thomas Pooley, Bodmin Assizes, July 31, 1857. In December following, he received a free pardon",
    10: "Ample warning may be drawn from the large infusion of the passions of a persecutor,",
    13: "There is something both contemptible and frightful in the sort of evidence",
    14: "The case of the Bombay Parsees is a curious instance in point.",
}

# (page, pattern, replacement, expected count); spaces in patterns match any whitespace
TEXT = [
    ("1", r"\(the πλεονεξἱα \[Greek: pleonexia\] of the Greeks\)", "(the pleonexia of the Greeks)", 1),
    ("0", r"speculations of St\. Simonians", "speculations of Saint Simonians", 1),
    ("0", r"a barbarous people\. St\. Paul, a declared enemy", "a barbarous people. Saint Paul, a declared enemy", 1),
    ("0", r"^primâ facie$", "prima facie", 1),
    ("1", r"^quâ$", "qua", 1),
    ("1", r"^à fortiori$", "a fortiori", 1),
    ("1", r"^cæteris paribus$", "caeteris paribus", 1),
    ("1", r'"Deorum injuriæ Diis curæ\."', '"Deorum injuriae Diis curae."', 1),
]


def new_title(t):
    t = re.sub(r"\s+", " ", t or "").strip()
    if t == "On Liberty. By John Stuart Mill.":
        return "Dedication"
    if t in ("FOOTNOTES:", "FOOTNOTE:"):
        return None                                    # the footnote sections are gone
    if t in TITLES:
        return TITLES[t]
    if t in TITLES.values() or t == "Dedication" or re.fullmatch(r"\[Pg [ivxlc\d]+\]", t):
        return t                                       # page list, or already renamed
    raise AssertionError(f"unexpected TOC entry {t!r}")


def P(s, id=None):
    el = etree.Element(f"{{{XHTML}}}p")
    el.text = s
    if id:
        el.set("id", id)
    el.tail = "\n\n"
    return el


def ws(pattern):
    return pattern.replace(" ", r"\s+")


def one_id(page, i):
    r = page.xpath(f"//*[@id='{i}']")
    assert len(r) == 1, f"id {i!r}: found {len(r)}"
    return r[0]


def fix(book):
    h0, h1 = book.page(PFX + "0.htm"), book.page(PFX + "1.htm")
    pages = {"0": h0, "1": h1}

    # ---------- Front matter: PG header, title page -> one opening paragraph ----------
    hdr = one_id(h0, "pg-header")
    remove(hdr)
    h1t = one_id(h0, "pgepubid00001")
    assert etree.QName(h1t).localname == "h1" and text(h1t) == "On Liberty. By John Stuart Mill.", text(h1t)
    intro_by = h1t.getnext()
    assert text(intro_by) == "With an Introduction by W. L. Courtney, LL.D.", text(intro_by)
    tbrk = intro_by.getnext()
    assert tbrk.get("class") == "tbrk" and text(tbrk) == "", text(tbrk)
    imprint = tbrk.getnext()
    assert text(imprint) == ("The Walter Scott Publishing Co., Ltd. London and Felling-on-Tyne "
                             "New York and Melbourne"), text(imprint)
    for el in (intro_by, tbrk, imprint):
        remove(el)
    h1t.addprevious(P(OPENING, id="pgepubid00001"))
    remove(h1t)
    ded = [p for p in h0.all("p") if text(p).startswith("To the beloved and deplored memory of her")]
    assert len(ded) == 1, "dedication missing"

    # ---------- Footnotes ----------
    for n in range(1, 15):
        pg_m = h0 if n <= 10 else h1                       # page holding the marker
        pg_b = h0 if n <= 5 else h1                        # page holding the body
        a1 = one_id(pg_m, f"FNanchor_{n}_{n}")
        a2 = a1.getnext()
        assert a2 is not None and "fnanchor" in (a2.get("class") or "") and text(a2) == f"[{n}]", n
        para = a1.getparent()
        assert etree.QName(para).localname == "p", (n, para.tag)
        remove(a2)
        remove(a1)
        body = one_id(pg_b, f"Footnote_{n}_{n}")
        note = body.getparent().getparent()
        assert "footnote" in (note.get("class") or "").split(), n
        ps = note.xpath("./h:p", namespaces={"h": XHTML})
        first = ps[0]
        lab = body.getnext()
        assert text(lab) == f"[{n}]", n
        remove(lab)
        remove(body)
        first.text = (first.text or "").lstrip()
        if n in DROP_NOTES:
            assert len(ps) == 1 and text(first) == DROP_NOTES[n], (n, text(first))
        else:
            assert len(ps) == KEEP_NOTES[n] and text(first).startswith(NOTE_START[n]), (n, text(first)[:80])
            anchor = para
            for p in ps:
                anchor.addnext(p)
                p.tail = "\n\n"
                anchor = p
    blocks = [d for pg in (h0, h1) for d in pg.all("div", cls="footnotes")]
    assert len(blocks) == 4, len(blocks)
    heads = []
    for d in blocks:
        h3 = d.xpath("./h:h3", namespaces={"h": XHTML})
        heads.append(text(h3[0]))
        left = [text(x) for x in d.xpath(".//h:p", namespaces={"h": XHTML})]
        assert all(t in DROP_NOTES.values() for t in left), left
        remove(d)
    assert heads == ["FOOTNOTES:", "FOOTNOTES:", "FOOTNOTES:", "FOOTNOTE:"], heads
    assert not h0.xpath("//*[contains(@class,'fnanchor')]") and not h1.xpath("//*[contains(@class,'fnanchor')]")

    # ---------- CONTENTS, half-title; Humboldt epigraph opens Chapter I ----------
    contents = [p for p in h0.all("p", cls="bold2") if text(p) == "CONTENTS."]
    assert len(contents) == 1, "CONTENTS heading missing"
    table = contents[0].getnext()
    assert etree.QName(table).localname == "table" and text(table).startswith("CHAPTER I. PAGE INTRODUCTORY 1"), text(table)[:40]
    remove(table)
    remove(contents[0])
    half = [p for p in h0.all("p", cls="bold2") if text(p) == "ON LIBERTY."]
    assert len(half) == 1, "half-title missing"
    remove(half[0])
    epi = h0.all("blockquote")
    assert len(epi) == 1 and text(epi[0]).startswith("The grand, leading principle, towards which every argument") \
        and text(epi[0]).endswith("Wilhelm Von Humboldt: Sphere and Duties of Government."), text(epi[0])
    ch1 = one_id(h0, "pgepubid00028")
    assert text(ch1) == "CHAPTER I. INTRODUCTORY.", text(ch1)
    del ch1.attrib["id"]
    epi[0].set("id", "pgepubid00028")

    # ---------- Text fixes ----------
    for pg, pat, rep, n in TEXT:
        got = sub(pages[pg].body(), ws(pat), rep, re.M)
        assert got == n, f"{pat!r}: expected {n}, found {got}"
    sig = [p for p in h0.all("p", cls="right")]
    assert len(sig) == 1 and text(sig[0]) == "W. L. COURTNEY.", [text(p) for p in sig]
    set_text(sig[0], "W. L. Courtney.")

    # ---------- Headings: in-text h2s and the table of contents ----------
    seen = 0
    for pg in (h0, h1):
        for h in pg.all("h2"):
            t = text(h)
            if t in TITLES:
                set_text(h, TITLES[t]); seen += 1
            else:
                raise AssertionError(f"unexpected h2 {t!r}")
    assert seen == len(TITLES), f"expected {len(TITLES)} headings rewritten, got {seen}"

    # ---------- Licence page, TOC, metadata ----------
    lic = book.page(PFX + "2.htm")
    assert lic.xpath("//*[@id='pg-footer']") and not lic.xpath("//*[starts-with(@id,'pgepubid')]") \
        and text(lic.body()).startswith("*** END OF THE PROJECT GUTENBERG EBOOK ON LIBERTY ***"), "licence page not as expected"
    book.drop_page(PFX + "2.htm")
    book.retitle(new_title)
    book.set_meta(title="On Liberty", author="John Stuart Mill")
