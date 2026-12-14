"""An Enquiry Concerning Human Understanding — David Hume, 1777 text as edited by L. A. Selby-Bigge
(2nd ed., 1902; Project Gutenberg #9662) — cleaning rules.

Spine: wrap0000 (cover), h-0 (PG header, title page, CONTENTS, Sections I-IX), h-1 (Sections X-XII,
FOOTNOTES, INDEX), h-2 (empty page), h-3 (PG licence).

What this does (see POLICY.md):
  * Opening: deletes the PG header (header#pg-header), the two h1s "DAVID HUME" / "AN ENQUIRY
    CONCERNING HUMAN UNDERSTANDING.", the h4 "Extracted from:" and the ALL-CAPS blockquote with the
    Selby-Bigge imprint ("ENQUIRIES CONCERNING THE HUMAN UNDERSTANDING ... REPRINTED FROM THE
    POSTHUMOUS EDITION OF 1777 ... SECOND EDITION, 1902"), and the CONTENTS h2 with its link list
    (Maniac skipped it, but it is apparatus). One clean opening paragraph,
    "An Enquiry Concerning Human Understanding. By David Hume.", now opens Section I and takes over
    Section I's TOC anchor (pgepubid00003). The ebook has no Selby-Bigge introduction and no
    Advertisement by Hume, so nothing else is lost at the front.
  * Selby-Bigge's paragraph numbers 1-132 (span.mnumtag at the head of 132 paragraphs, read as
    "1. Moral philosophy ...", "129. There is, indeed ...") are editorial numbering keyed to his
    index: all 132 are deleted. Hume's own enumerations ("First", "Secondly", the 1.-9. list in
    the note on the reason of animals) are kept.
  * Footnotes. The book has 34, all Hume's own, in a "FOOTNOTES." section at the end of h-1 that
    Maniac skipped whole (it was never read). Following the On Liberty / Russell modules, Hume's
    explanatory prose is kept as plain paragraph(s) straight after the paragraph that carries the
    marker (label "Footnote n: (return)" dropped); bare citations, cross-references and glosses go:
      - kept (20 notes): 1 (innate ideas and Locke, 3 paragraphs), 5 (contrast or contrariety),
        6 (the word Power), 7 (reason and experience, 5 paragraphs), 9 (Locke's division of
        arguments: its marker sat on the Section VI heading "OF PROBABILITY", so it follows
        Section VI's first paragraph), 11 (Locke on power), 12 (the nisus), 15 (vis inertiae,
        Newton, Malebranche), 16 (power relative, 2 paragraphs), 17 (false sensation of
        liberty), 18 (definitions of cause), 19 (why men surpass animals in reasoning, 12
        paragraphs with Hume's own 1.-9.), 21 (the Indian prince and frost), 22 (miracle
        defined), 24 (the Jansenist miracles of the Abbe Paris, 10 paragraphs), 30 (inferring
        new effects), 31 (Berkeley), 32 (physical points), 33 (general ideas), 34 (ex nihilo).
      - deleted (14 notes): 2 "Resemblance.", 3 "Contiguity.", 4 "Cause and effect." (one-word
        labels for examples whose principles the sentence before has just named);
        8 (a 136-word Latin quotation from Cicero, De Finibus V, with its citation "Cicero de
        Finibus. Lib. v."); 10 "Section II." and 14 "Section XII." (cross-references);
        13 "[Greek: theos apo maechanaes.]" (Greek gloss on "intelligent principle");
        20 "Plutarch, in vita Catonis."; 23 "Hist. lib. iv. cap. 81. Suetonius gives nearly the
        same account in vita Vesp."; 25 "Lucret."; 26 "Nov. Org. lib. ii. aph. 29.";
        27 "Luciani [Greek: symp. ae Lapithai]."; 28 "Luciani [Greek: eunouchos]."; 29 "Luciani
        and Dio." (source citations).
      All 34 markers (superscript links, which Maniac dropped silently except "OF PROBABILITY9."
      in a chapter title), the "FOOTNOTES." heading and its TOC entry go. One space left before
      a marker ("observation 19.") is closed up.
  * Drops Selby-Bigge's analytical INDEX (h2 "INDEX." and blockquote.index, about 3,900 words,
    read as 34 chapters named "Animals — Antiquity — Appearances" etc.) and its 136 TOC entries
    ("INDEX." and 135 headwords).
  * Text fixes in the notes and text:
      - "<i>  priori</i>" (an accented "a" lost) -> "a priori", 4 times (Section IV Part II,
        notes 7, 12, 16: "abstract reasoning priori", "by considering priori", "could not know it
        priori", "we can priori draw no inference");
      - encoding errors for e-acute: "Abb(c) Paris" (3x) and "the Abbh(c)" -> "Abbe" with accent,
        "curu(c)s" and "cur(c)s" -> "cures" with accent; "VelleÃ¯ty" -> "Velleity";
      - OCR: "contradition" -> "contradiction" (Section X), "goverment" -> "government"
        (Section VIII), "Due de Chatillon" -> "Duc de Chatillon", "Amaud" -> "Arnaud" (m for rn),
        "Byasses" -> "Biasses" (Hume's spelling elsewhere: "biasses"), "why could not they
        Measure it" -> "measure";
      - for the voice: "Mons." -> "Monsieur" (2x), "St. Paul" -> "Saint Paul" (as in the On
        Liberty module), "See Sect. 7." -> "See Section VII.";
      - small-caps names in the notes put in normal case: TIBERIUS, NERO, Sir ISAAC NEWTON, DES
        CARTES, MALEBRANCHE, CARTESIANS, LOCKE (3x), CLARKE, CUDWORTH; and "the WHOLE" (2x,
        Section VIII) -> "the whole".
  * Headings: in-text h2/h3/h4 were ALL CAPS with full stops ("SECTION 1.", "OF THE ORIGIN OF
    IDEAS.", "PART I."); now "Section I", "Of the Origin of Ideas", "Part I".
  * Drops the empty page h-2 and the PG licence page h-3.
  * Chapter titles (one chapter per Section, or per Part where Hume divides a Section):
    Section I: Of the Different Species of Philosophy; Section II: Of the Origin of Ideas;
    Section III: Of the Association of Ideas; Section IV: Sceptical Doubts Concerning the
    Operations of the Understanding, Part I / Part II; Section V: Sceptical Solution of These
    Doubts, Part I / Part II; Section VI: Of Probability; Section VII: Of the Idea of Necessary
    Connexion, Part I / Part II; Section VIII: Of Liberty and Necessity, Part I / Part II;
    Section IX: Of the Reason of Animals; Section X: Of Miracles, Part I / Part II; Section XI:
    Of a Particular Providence and of a Future State; Section XII: Of the Academical or
    Sceptical Philosophy, Part I / Part II / Part III.
  Kept on purpose: Hume's 18th-century spellings (encrease, recal, chace, compleated, synonimous,
  bigotted, phaenomena, Des Cartes, Heraut); his Latin phrases in the text (avidum genus
  auricularum, vis inertiae, Ex nihilo, nihil fit, lieutenant de Police, Recueil des Miracles);
  "Mr. Locke", "Dr. Berkeley", "Dr. Tillotson" (Maniac does not break after them).
"""
import re
from lxml import etree
from epubtools import XHTML, remove, set_text, sub, text

OPENING = "An Enquiry Concerning Human Understanding. By David Hume."
PFX = "8707180038853951001_9662-h-"
ROMAN = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII"]

SECTIONS = {   # roman -> (h2 text in source, h3 text in source, title, parts)
    "I": ("SECTION 1.", "OF THE DIFFERENT SPECIES OF PHILOSOPHY.", "Of the Different Species of Philosophy", 0),
    "II": ("SECTION II", "OF THE ORIGIN OF IDEAS.", "Of the Origin of Ideas", 0),
    "III": ("SECTION III.", "OF THE ASSOCIATION OF IDEAS.", "Of the Association of Ideas", 0),
    "IV": ("SECTION IV.", "SCEPTICAL DOUBTS CONCERNING THE OPERATIONS OF THE UNDERSTANDING.",
           "Sceptical Doubts Concerning the Operations of the Understanding", 2),
    "V": ("SECTION V.", "SCEPTICAL SOLUTION OF THESE DOUBTS.", "Sceptical Solution of These Doubts", 2),
    "VI": ("SECTION VI", "OF PROBABILITY.", "Of Probability", 0),          # after marker 9 is removed
    "VII": ("SECTION VII.", "OF THE IDEA OF NECESSARY CONNEXION.", "Of the Idea of Necessary Connexion", 2),
    "VIII": ("SECTION VIII.", "OF LIBERTY AND NECESSITY.", "Of Liberty and Necessity", 2),
    "IX": ("SECTION IX.", "OF THE REASON OF ANIMALS.", "Of the Reason of Animals", 0),
    "X": ("SECTION X", "OF MIRACLES.", "Of Miracles", 2),
    "XI": ("SECTION XI.", "OF A PARTICULAR PROVIDENCE AND OF A FUTURE STATE.",
           "Of a Particular Providence and of a Future State", 0),
    "XII": ("SECTION XII.", "OF THE ACADEMICAL OR SCEPTICAL PHILOSOPHY.",
            "Of the Academical or Sceptical Philosophy", 3),
}

KEEP_NOTES = {   # note number -> (number of <p>, start of first <p>)
    1: (3, "It is probable that no more was meant by those, who denied innate ideas"),
    5: (1, "For instance, Contrast or Contrariety is also a connexion among Ideas"),
    6: (1, "The word, Power, is here used in a loose and popular sense."),
    7: (5, "Nothing is more useful than for writers, even, on moral, political, or physical subjects"),
    9: (1, "Mr. Locke divides all arguments into demonstrative and probable."),
    11: (1, "Mr. Locke, in his chapter of power, says that"),
    12: (1, "It may be pretended, that the resistance which we meet with in bodies"),
    15: (1, "I need not examine at length the vis inertiae"),
    16: (2, "According to these explications and definitions, the idea of power is relative"),
    17: (1, "The prevalence of the doctrine of liberty may be accounted for, from another cause"),
    18: (1, "Thus, if a cause be defined, that which produces any thing"),
    19: (12, "Since all reasonings concerning facts or causes is derived merely from custom"),
    21: (1, "No Indian, it is evident, could have experience that water did not freeze"),
    22: (1, "Sometimes an event may not, in itself, seem to be contrary to the laws of nature"),
    24: (10, "This book was writ by Mons. Montgeron"),
    30: (1, "In general, it may, I think, be established as a maxim"),
    31: (1, "This argument is drawn from Dr. Berkeley;"),
    32: (1, "Whatever disputes there may be about mathematical points"),
    33: (1, "It seems to me not impossible to avoid these absurdities and contradictions"),
    34: (1, "That impious maxim of the ancient philosophy, Ex nihilo, nihil fit"),
}
DROP_NOTES = {   # note number -> its paragraphs
    2: ["Resemblance."],
    3: ["Contiguity."],
    4: ["Cause and effect."],
    8: None,                                  # Latin quotation from Cicero + citation (checked below)
    10: ["Section II."],
    13: ["[Greek: theos apo maechanaes.]"],
    14: ["Section XII."],
    20: ["Plutarch, in vita Catonis."],
    23: ["Hist. lib. iv. cap. 81. Suetonius gives nearly the same account in vita Vesp."],
    25: ["Lucret."],
    26: ["Nov. Org. lib. ii. aph. 29."],
    27: ["Luciani [Greek: symp. ae Lapithai]."],
    28: ["Luciani [Greek: eunouchos]."],
    29: ["Luciani and Dio."],
}

# (page, pattern, replacement, expected count); spaces in patterns match any whitespace.
# Applied after the notes are moved: notes 1-19 now sit in h-0 next to their markers, 20-34 in h-1.
TEXT = [
    ("1", r"Abb\(c\) Paris", "Abbé Paris", 2),
    ("1", r"Miracles de l'Abb\(c\)$", "Miracles de l'Abbé", 1),   # italic title; "Paris" follows the </i>
    ("1", r"the Abbh\(c\);", "the Abbé;", 1),
    ("1", r"rectors or curu\(c\)s of Paris", "rectors or curés of Paris", 1),
    ("1", r"rectors or cur\(c\)s of Paris", "rectors or curés of Paris", 1),
    ("0", r"^VelleÃ¯ty,$", "Velleity,", 1),
    ("1", r"from which contradition there", "from which contradiction there", 1),
    ("0", r"laws and forms of goverment had", "laws and forms of government had", 1),
    ("1", r"the Due de Chatillon", "the Duc de Chatillon", 1),
    ("1", r"Pascal, Racine, Amaud, Nicole", "Pascal, Racine, Arnaud, Nicole", 1),
    ("0", r"8\. Byasses from prejudice", "8. Biasses from prejudice", 1),
    ("0", r"why could not they Measure it", "why could not they measure it", 1),
    ("1", r"\bMons\. ", "Monsieur ", 2),
    ("1", r"like that of St\. Paul\.", "like that of Saint Paul.", 1),
    ("0", r"argument\. See Sect\. 7\.", "argument. See Section VII.", 1),
    ("0", r"The history of a TIBERIUS or a NERO", "The history of a Tiberius or a Nero", 1),
    ("0", r"Sir ISAAC NEWTON", "Sir Isaac Newton", 1),
    ("0", r"DES CARTES insinuated", "Des Cartes insinuated", 1),
    ("0", r"MALEBRANCHE and other CARTESIANS", "Malebranche and other Cartesians", 1),
    ("0", r"LOCKE, CLARKE, and CUDWORTH", "Locke, Clarke, and Cudworth", 1),
    ("0", r"\bLOCKE\b", "Locke", 2),
    ("0", r"the WHOLE,", "the whole,", 2),
    ("0", r"notice and observation \.", "notice and observation.", 1),
]


def P(s, id=None):
    el = etree.Element(f"{{{XHTML}}}p")
    el.text = s
    if id:
        el.set("id", id)
    el.tail = "\n"
    return el


def ws(pattern):
    return pattern.replace(" ", r"\s+")


def one_id(page, i):
    r = page.xpath(f"//*[@id='{i}']")
    assert len(r) == 1, f"id {i!r}: found {len(r)}"
    return r[0]


def lname(el):
    return etree.QName(el).localname


def toc_plan():
    """TOC anchor number -> new title (None = entry deleted)."""
    plan = {0: None, 1: None, 2: None}
    n = 3
    for r in ROMAN:
        _, _, title, parts = SECTIONS[r]
        head = f"Section {r}: {title}"
        if not parts:
            plan[n], plan[n + 1] = head, None              # h2, h3
            n += 2
        else:
            plan[n], plan[n + 1], plan[n + 2] = head + ", Part I", None, None   # h2, h3, PART I
            for k in range(2, parts + 1):
                plan[n + 1 + k] = f"{head}, Part {ROMAN[k - 1]}"
            n += 2 + parts
    assert n == 40, n
    return plan


def fix(book):
    h0, h1 = book.page(PFX + "0.htm"), book.page(PFX + "1.htm")
    pages = {"0": h0, "1": h1}

    # ---------- Front matter -> one opening paragraph ----------
    remove(one_id(h0, "pg-header"))
    t1 = one_id(h0, "pgepubid00000")
    t2 = t1.getnext()
    assert lname(t1) == "h1" and text(t1) == "DAVID HUME", text(t1)
    assert lname(t2) == "h1" and text(t2) == "AN ENQUIRY CONCERNING HUMAN UNDERSTANDING.", text(t2)
    ext = one_id(h0, "pgepubid00001")
    assert text(ext) == "Extracted from:", text(ext)
    imp = ext.getnext()
    assert lname(imp) == "blockquote" and text(imp).startswith("ENQUIRIES CONCERNING THE HUMAN UNDERSTANDING") \
        and text(imp).endswith("SECOND EDITION, 1902"), text(imp)
    con = one_id(h0, "pgepubid00002")
    assert text(con) == "CONTENTS", text(con)
    con_list = con.getnext()
    assert lname(con_list) == "div" and text(con_list).startswith("I. Of the Different Species of Philosophy") \
        and text(con_list).endswith("Footnotes Index"), text(con_list)
    for el in (t1, t2, ext, imp, con, con_list):
        remove(el)
    s1 = one_id(h0, "pgepubid00003")
    assert text(s1) == "SECTION 1.", text(s1)
    del s1.attrib["id"]
    s1.addprevious(P(OPENING, id="pgepubid00003"))

    # ---------- Selby-Bigge's paragraph numbers 1-132 ----------
    tags = h0.all("span", cls="mnumtag") + h1.all("span", cls="mnumtag")
    assert len(tags) == 132, len(tags)
    for n, sp in enumerate(tags, 1):
        assert text(sp) == f"{n}.", (n, text(sp))
        par = sp.getparent()
        assert lname(par) == "p" and par.index(sp) == 0 and not (par.text or "").strip(), n
        remove(sp)
        par.text = (par.text or "").lstrip()

    # ---------- Footnotes ----------
    after = {}                                       # marker paragraph -> last element placed after it
    for n in range(1, 35):
        pg = h0 if n <= 19 else h1
        a1 = one_id(pg, f"footnotetag{n}")
        a2 = a1.getnext()
        assert a2 is not None and a2.get("href", "").endswith(f"#footnote{n}") and text(a2) == str(n), n
        host = a1.getparent()
        remove(a2)
        remove(a1)
        body = one_id(h1, f"footnote{n}")
        div = body.getparent()
        bq = div.getparent()
        assert lname(bq) == "blockquote" and bq.get("class") == "footnote", n
        assert text(div).startswith(f"Footnote {n}: (return)"), (n, text(div)[:40])
        ps = div.xpath("./h:p", namespaces={"h": XHTML})
        texts = [text(p) for p in ps]
        if n in DROP_NOTES:
            if n == 8:
                assert len(ps) == 2 and texts[0].startswith("'Naturane nobis, inquit, datum dicam") \
                    and texts[1] == "Cicero de Finibus. Lib. v.", texts
            else:
                assert texts == DROP_NOTES[n], (n, texts)
            remove(bq)
            continue
        count, start = KEEP_NOTES[n]
        assert len(ps) == count and texts[0].startswith(start), (n, len(ps), texts[0][:60])
        if lname(host) == "h3":                      # note 9, on the Section VI heading
            assert n == 9 and text(host) == "OF PROBABILITY.", text(host)
            host = host.getnext()
            assert lname(host) == "p" and text(host).startswith("Though there be no such thing as Chance"), text(host)
        assert lname(host) == "p", (n, host.tag)
        anchor = after.get(host, host)
        for p in ps:
            p.tail = "\n"
            anchor.addnext(p)
            anchor = p
        after[host] = anchor
        assert not div.xpath(".//h:p", namespaces={"h": XHTML})
        remove(bq)
    fh = one_id(h1, "pgepubid00040")
    assert text(fh) == "FOOTNOTES." and not h1.all("blockquote", cls="footnote"), text(fh)
    remove(fh)
    for pg in (h0, h1):
        assert not pg.xpath("//*[local-name()='sup']"), "footnote marker left"

    # ---------- Index ----------
    ih = one_id(h1, "pgepubid00041")
    assert text(ih) == "INDEX.", text(ih)
    idx = h1.all("blockquote", cls="index")
    assert len(idx) == 1 and text(idx[0]).startswith("Abstraction"), text(idx[0])[:40]
    remove(idx[0])
    remove(ih)

    # ---------- "a priori" with the "a" lost ----------
    fixed = 0
    for pg in (h0, h1):
        for i in pg.all("i"):
            m = re.fullmatch(r"\s+priori(\.?)", i.text or "")
            if m and len(i) == 0:
                i.text = "a priori" + m.group(1)
                fixed += 1
    assert fixed == 4, fixed

    # ---------- Text fixes ----------
    for pg, pat, rep, n in TEXT:
        got = sub(pages[pg].body(), ws(pat), rep, re.M)
        assert got == n, f"{pat!r}: expected {n}, found {got}"

    # ---------- In-text headings ----------
    h2s = [h for pg in (h0, h1) for h in pg.all("h2")]
    h3s = [h for pg in (h0, h1) for h in pg.all("h3")]
    h4s = [h for pg in (h0, h1) for h in pg.all("h4")]
    assert len(h2s) == len(h3s) == 12, (len(h2s), len(h3s))
    for r, h2, h3 in zip(ROMAN, h2s, h3s):
        src2, src3, title, _ = SECTIONS[r]
        assert text(h2) == src2 and text(h3) == src3, (r, text(h2), text(h3))
        set_text(h2, f"Section {r}")
        set_text(h3, title)
    parts = [text(h) for h in h4s]
    assert parts == ["PART I.", "PART II."] * 5 + ["PART I.", "PART II.", "PART III."], parts
    for h in h4s:
        set_text(h, "Part " + text(h)[5:-1])

    # ---------- Pages, TOC, metadata ----------
    assert not text(book.page(PFX + "2.htm").body()), "h-2 not empty"
    book.drop_page(PFX + "2.htm")
    lic = book.page(PFX + "3.htm")
    assert text(lic.body()).startswith("*** END OF THE PROJECT GUTENBERG EBOOK AN ENQUIRY CONCERNING HUMAN UNDERSTANDING ***"), \
        text(lic.body())[:80]
    book.drop_page(PFX + "3.htm")

    plan = toc_plan()
    seen = set()

    def fn(src, t):
        m = re.search(r"#pgepubid(\d+)$", src or "")
        assert m, f"unexpected TOC entry {src!r} {t!r}"
        k = int(m.group(1))
        if k >= 40:                                   # FOOTNOTES., INDEX. and its 135 headwords
            return None
        seen.add(k)
        return plan[k]
    book._edit_toc(fn)
    assert seen == set(plan), sorted(set(plan) - seen)
    book.set_meta(title="An Enquiry Concerning Human Understanding", author="David Hume")
