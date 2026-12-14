"""A General Introduction to Psychoanalysis — Sigmund Freud, authorized translation with a preface by
G. Stanley Hall (Horace Liveright, 1920; Project Gutenberg #38219).

What this does (see POLICY.md):
  * Front and back matter: removes the PG header (h-0 header#pg-header), the frontispiece caption
    "SCHWIND, The Dream of the Prisoner / See page 109 for analysis" (the picture itself goes with
    it), the title page (h1 "A General Introduction / to / Psychoanalysis" and the imprint block
    "BY PROF. SIGMUND FREUD, LL.D. / AUTHORIZED TRANSLATION WITH A PREFACE BY G. STANLEY HALL /
    PRESIDENT, CLARK UNIVERSITY / HORACE LIVERIGHT PUBLISHER NEW YORK / Published, 1920, by Horace
    Liveright, Inc. / Printed in the United States of America / Copyright, 1920, by Edward L.
    Bernays") and the Contents table. At the end of h-4: the printer's "END", the Index (letter
    links and the whole index paragraph) and the transcriber's table of corrected typographical
    errors. Spine pages dropped: h-5 (Footnotes) and h-6 (PG licence).
    One clean opening paragraph is put before Hall's Preface (and carries the Preface's TOC anchor).
  * Kept: G. Stanley Hall's Preface (about 1,000 words of readable prose about Freud and his
    place in psychology, compared with Wundt), with its signature "G. STANLEY HALL." put in normal
    case ("G. Stanley Hall.") and the dateline "Clark University, April, 1920."
  * Footnotes: the 39 markers "[1]" ... "[39]" (a.fnanchor) are deleted (Maniac read four of them,
    "[6]", "[10]", "[28]", "[34]", as a stray "[" and a new paragraph "6] Or another professor ..."). Of the 39 notes, two are
    Freud's own prose and are now read as paragraphs right after the paragraph that carried the
    marker (the Case of Wagner pattern): note 33 (Eleventh Lecture, after "broken faith ... a
    broken leg": "While revising these pages I chanced upon a newspaper article ..." and the
    article itself, its all-caps headline "THE PUNISHMENT OF GOD / A BROKEN ARM FOR BROKEN FAITH"
    becoming "The Punishment of God: A Broken Arm for Broken Faith.") and note 36 (Fourteenth
    Lecture: "I do not mention another obvious interpretation of this "3" ..."). The other 37 are
    dropped with h-5: translator's glosses of German and French word-play ("Aufstossen" instead of
    "anstossen.", "There are fagots and fagots."), sources of examples ("From C. G. Jung."), citations
    ("Compare S. Freud, Totem and Taboo, 1913.", note 22 "Josef Breuer, in the years 1880-1882. Cf.
    also my lectures ... 1909.", note 34 "... Chap. VII, Sec. (b) pp. 422 et seq.") and "See
    frontispiece".
  * Headings: each lecture was read as three lines, "FIFTH LECTURE" / "THE DREAM" (the Part title,
    repeated over every lecture as a running head) / "Difficulties and Preliminary Approach" (the
    lecture's own title, p.subhead). Each lecture heading becomes one line, e.g. "Fifth Lecture:
    Difficulties and Preliminary Approach", and the subhead paragraph is removed; Lectures 1-4 have
    no subhead, their title is the small text ("First Lecture: Introduction", "Third Lecture: The
    Psychology of Errors (Continued)"). The Part headings "PART I / THE PSYCHOLOGY OF ERRORS",
    "II / THE DREAM" (read as a bare "II"), "III / GENERAL THEORY OF THE NEUROSES" become "Part I:
    The Psychology of Errors", "Part II: The Dream", "Part III: General Theory of the Neuroses".
  * Drop capitals: the 28 lecture openings "I DO not", "WE begin", "ONE day", "MAY I bring" ... (a
    span.letra plus the capitalised rest of the word) become "I do not", "We begin", "One day",
    "May I bring" ...
  * All caps: the speaker names in the verse quotations, "OCTAVIO." (5, Wallenstein), "PORTIA:"
    (Merchant of Venice), "SULEIKA:", "HATEM:" (Goethe), become "Octavio.", "Portia:", "Suleika:",
    "Hatem:".
  * Freud's schema of the causes of neurosis (Twenty-Third Lecture) is a table read as eleven
    fragments ("Cause of the", "neurosis == Disposition as", "determined by", "libido fixation",
    "| + accidental", ...). It becomes two sentences using the printed words: "Cause of the
    neurosis equals disposition as determined by libido fixation, plus accidental experiences
    (traumatic element). Disposition as determined by libido fixation equals sexual constitution
    (pre-historic experience), plus infantile experience."
  * Greek script: "the Greek word, νλη," -> "the Greek word, hyle," (Holz, Tenth Lecture);
    "Satyros, σἁ Τὑρος," -> "Satyros, sa Tyros," (Fifteenth); "the ’Ανἁγχη" -> "the Ananke"
    (Twenty-Second).
  * Typing errors, each listed in TYPOS: libidio (2) -> libido, noctural -> nocturnal, optomistic
    -> optimistic, stubborness -> stubbornness, perservation -> perseveration (Meringer's term),
    pseudopia -> pseudopodia, appercus -> aperçus (Hall's Preface), ononism -> onanism (the PG
    transcriber "corrected" anonism to ononism), "She it going" -> "She is going", Lichtenberg
    "(1742-1749)" -> "(1742-1799)".
  * Spoken forms, listed in SPEECH: "* * *" (the omission marks in the Portia quotation, 3) -> "…";
    Rank's "(Psychopathology of Everyday Life, 2d ed., p. 48)" -> "(..., second edition, page 48)";
    "(Vol. 1, page 336)" -> "(Volume 1, page 336)"; "St. Vitus' Dance" -> "Saint Vitus' Dance";
    "cf." / "Cf." -> "compare" / "Compare"; the theatre-ticket price "1 Fl. 50 Kr." (8) -> "1 florin
    50 kreuzer" and "150 Fl." -> "150 florins" (the translator himself writes "150 florins" and "one
    florin and a half"). "viz." is done by prep.py.
  * Chapter titles: the TOC had the title page, separate empty "PART I ..." / "II THE DREAM" / "III
    ..." entries (Maniac merged them with the next lecture: "II THE DREAM — FIFTH LECTURE THE
    DREAM"), all-caps lecture titles that repeated the Part name instead of the lecture's title,
    "INDEX" and the licence. Now: Preface, then "First Lecture: Introduction" ... "Twenty-Eighth
    Lecture: Analytical Therapy" (the Part entries are renamed to the first lecture of the Part,
    whose own entry is removed, so each Part heading starts that lecture's chapter).
Kept on purpose: Hall's Preface; Freud's own numbering of examples and points ("1.", "2." ...,
"a).", "(a).") and the citations of authors and years in the text; the translator's in-text
explanations of German word-play (the slips cannot be followed without them); the Latin, French
and German words and quotations; "foeces" (period spelling); the dialogue labels "Q." in the
Wallenstein quotation.
"""
import copy
import re
from lxml import etree
from epubtools import NS, XHTML, remove, set_text, sub, text

OPENING = "A General Introduction to Psychoanalysis. By Sigmund Freud. Translated by G. Stanley Hall."

ORD = ["First", "Second", "Third", "Fourth", "Fifth", "Sixth", "Seventh", "Eighth", "Ninth", "Tenth",
       "Eleventh", "Twelfth", "Thirteenth", "Fourteenth", "Fifteenth", "Sixteenth", "Seventeenth",
       "Eighteenth", "Nineteenth", "Twentieth", "Twenty-First", "Twenty-Second", "Twenty-Third",
       "Twenty-Fourth", "Twenty-Fifth", "Twenty-Sixth", "Twenty-Seventh", "Twenty-Eighth"]
# lecture n -> (small text in the h2, subhead or None, title)
PART = {1: "THE PSYCHOLOGY OF ERRORS", 2: "THE DREAM", 3: "GENERAL THEORY OF THE NEUROSES"}
LECTURES = {
    1: ("INTRODUCTION", None, "Introduction"),
    2: ("THE PSYCHOLOGY OF ERRORS", None, "The Psychology of Errors"),
    3: ("THE PSYCHOLOGY OF ERRORS—(Continued)", None, "The Psychology of Errors (Continued)"),
    4: ("THE PSYCHOLOGY OF ERRORS—(Conclusion)", None, "The Psychology of Errors (Conclusion)"),
    5: (PART[2], "Difficulties and Preliminary Approach", None),
    6: (PART[2], "Hypothesis and Technique of Interpretation", None),
    7: (PART[2], "Manifest Dream Content and Latent Dream Thought", None),
    8: (PART[2], "Dreams of Childhood", None),
    9: (PART[2], "The Dream Censor", None),
    10: (PART[2], "Symbolism in the Dream", None),
    11: (PART[2], "The Dream-Work", None),
    12: (PART[2], "Analysis of Sample Dreams", None),
    13: (PART[2], "Archaic Remnants and Infantilism in the Dream", None),
    14: (PART[2], "Wish Fulfillment", None),
    15: (PART[2], "Doubtful Points and Criticism", None),
    16: (PART[3], "Psychoanalysis and Psychiatry", None),
    17: (PART[3], "The Meaning of the Symptoms", None),
    18: (PART[3], "Traumatic Fixation—The Unconscious", None),
    19: (PART[3], "Resistance and Suppression", None),
    20: (PART[3], "The Sexual Life of Man", None),
    21: (PART[3], "Development of the Libido and Sexual Organizations", None),
    22: (PART[3], "Theories of Development and Regression—Etiology", None),
    23: (PART[3], "The Development of the Symptoms", None),
    24: (PART[3], "Ordinary Nervousness", None),
    25: (PART[3], "Fear and Anxiety", None),
    26: (PART[3], "The Libido Theory and Narcism", None),
    27: (PART[3], "Transference", None),
    28: (PART[3], "Analytical Therapy", None),
}
PARTS = {   # h2 id -> (old heading text, new heading, first lecture)
    "pgepubid00002": ("PART I THE PSYCHOLOGY OF ERRORS", "Part I: The Psychology of Errors", 1),
    "pgepubid00007": ("II THE DREAM", "Part II: The Dream", 5),
    "pgepubid00019": ("III GENERAL THEORY OF THE NEUROSES", "Part III: General Theory of the Neuroses", 16),
}
# the 28 drop-capital openings, in order, as they read once joined
DROPCAPS = ["I DO", "WE", "AT", "WE", "ONE", "WE", "WE", "WE", "WE", "WE", "IF", "I HOPE", "LET", "MAY",
            "LET", "I AM", "IN", "I SAID", "IN", "ONE", "I AM", "WE", "IN", "IN", "PROBABLY",
            "REPEATEDLY", "WE", "YOU"]
SPEAKERS = {"OCTAVIO.": ("Octavio.", 5), "PORTIA:": ("Portia:", 1), "SULEIKA:": ("Suleika:", 1),
            "HATEM:": ("Hatem:", 1)}
GREEK = [("νλη", "hyle"), ("σἁ Τὑρος", "sa Tyros"), ("’Ανἁγχη", "Ananke")]
SCHEMA = ["Cause of the neurosis equals disposition as determined by libido fixation, plus accidental "
          "experiences (traumatic element).",
          "Disposition as determined by libido fixation equals sexual constitution (pre-historic "
          "experience), plus infantile experience."]

# (pattern, replacement, expected count over h-0..h-4). A space matches any whitespace.
TYPOS = [
    (r"\blibidio\b", "libido", 2),
    (r"\bnoctural\b", "nocturnal", 1),
    (r"\boptomistic\b", "optimistic", 1),
    (r"\bstubborness\b", "stubbornness", 1),
    (r"\bperservation\b", "perseveration", 1),
    (r"\bpseudopia\b", "pseudopodia", 1),
    (r"^appercus$", "aperçus", 1),            # set in <i>
    (r"\bononism\b", "onanism", 1),
    (r"\bShe it going\b", "She is going", 1),
    (r"Lichtenberg \(1742-1749\)", "Lichtenberg (1742-1799)", 1),
]
SPEECH = [
    (r"\* \* \*", "…", 3),
    (r", 2d ed\., p\. 48\)", ", second edition, page 48)", 1),
    (r"\(Vol\. 1, page 336\)", "(Volume 1, page 336)", 1),
    (r"\bSt\. Vitus", "Saint Vitus", 1),
    (r"^cf\.$", "compare", 1),                 # "(<i>cf.</i> the <i>Anthropophyteia</i>)"
    (r"\(Cf\. the ", "(Compare the ", 1),
    (r"\b150 Fl\. ", "150 florins ", 1),
    (r"\b1 Fl\. ", "1 florin ", 7),
    (r"\b50 Kr\.(?= I )", "50 kreuzer.", 1),     # the full stop also ends the sentence
    (r"\b50 Kr\.", "50 kreuzer", 6),
    (r"^Fl\.,$", "florin,", 1),                  # the dream text: "three for</i> 1 <i>Fl.,</i> 50 <i>Kr. and ..."
    (r"^Kr\. and those", "kreuzer and those", 1),
]


def para(s, id=None, cls=None):
    el = etree.Element(f"{{{XHTML}}}p")
    el.text = s
    el.tail = "\n"
    if id:
        el.set("id", id)
    if cls:
        el.set("class", cls)
    return el


def one(page, q):
    hits = page.xpath(q)
    assert len(hits) == 1, f"{page.name}: {q} matched {len(hits)}"
    return hits[0]


def block_of(el):
    """The <p> that contains el."""
    while etree.QName(el).localname != "p":
        el = el.getparent()
    return el


def fix(book):
    P = {n: book.page(f"38219-h-{n}.htm.xhtml") for n in range(7)}
    body = [P[n] for n in range(5)]

    # ---- PG header, frontispiece caption, title page, Contents ------------------------------
    hdr = one(P[0], "//h:header[@id='pg-header']")
    remove(hdr)
    figs = P[0].xpath("//h:p[@class='figcenter']")
    assert len(figs) == 2 and text(figs[1]) == "SCHWIND, The Dream of the Prisoner See page 109 for analysis", \
        [text(f) for f in figs]
    for f in figs:
        remove(f)
    h1 = one(P[0], "//h:h1[@id='pgepubid00000']")
    assert text(h1) == "A General Introduction to Psychoanalysis"
    remove(h1)
    cb = one(P[0], "//h:p[@class='cb']")
    t = text(cb)
    assert t.startswith("BY PROF. SIGMUND FREUD, LL.D.") and t.endswith("Copyright, 1920, by Edward L. Bernays"), t
    remove(cb)
    toc = one(P[0], "//h:table[@data-summary='CONTENTS']")
    assert text(toc).startswith("CONTENTS PART ONE") and text(toc).endswith("Index403")
    remove(toc)

    # ---- opening paragraph before Hall's Preface --------------------------------------------
    h = one(P[0], "//h:h2[@id='pgepubid00001']")
    assert text(h) == "PREFACE"
    del h.attrib["id"]
    h.addprevious(para(OPENING, "pgepubid00001"))
    set_text(h, "Preface")       # drops the empty <a id="PREFACE"/>; nothing links to it any more
    sig = one(P[0], "//h:p[@class='r']")
    assert text(sig) == "G. STANLEY HALL."
    set_text(sig, "G. Stanley Hall.")

    # ---- end: "END", Index, transcriber's corrections ---------------------------------------
    b4 = P[4].body()
    kids = list(b4)
    i = [k for k, e in enumerate(kids) if text(e) == "END" and e.get("class") == "c"]
    assert len(i) == 1
    tail = kids[i[0]:]
    assert [e.get("id") for e in tail if e.get("id")] == ["pgepubid00033"] and text(tail[2]) == "INDEX"
    assert text(tail[-1]).startswith("The following typographical errors have been corrected by the etext transcriber:")
    assert text(tail[-2]).startswith("Abel, C., 195") and text(tail[-2]).endswith("Zurich school, 86")
    assert len(tail) == 6, len(tail)
    for e in tail:
        remove(e)

    # ---- footnotes: keep Freud's notes 33 and 36 as paragraphs, drop the rest ---------------
    notes = P[5].xpath("//h:div[@class='footnote']")
    assert len(notes) == 39, len(notes)
    assert P[6].xpath("//*[@id='pg-footer']"), "h-6 is not the PG licence"
    for n, page in ((33, P[1]), (36, P[2])):
        fn = one(P[5], f"//h:div[@class='footnote'][.//h:a[@id='Footnote_{n}_{n}']]")
        ps = [copy.deepcopy(p) for p in fn.xpath("./h:p", namespaces=NS)]
        for a in ps[0].xpath(".//h:a", namespaces=NS):
            remove(a)
        ps[0].text = (ps[0].text or "").lstrip()
        if n == 33:
            assert [text(p)[:40] for p in ps] == [
                "While revising these pages I chanced upo", "THE PUNISHMENT OF GOD A BROKEN ARM FOR B",
                "Mrs. Anna M. the wife of a soldier in th", "Yesterday Mrs. C. denied before a judge ",
                "The witness, Albertine M., however, test", "When M. was called as a witness in an ea",
                "The judge maintained the penal offense h"], \
                [text(p)[:40] for p in ps]
            set_text(ps[1], "The Punishment of God: A Broken Arm for Broken Faith.")
            del ps[1].attrib["class"]
        else:
            assert len(ps) == 1 and text(ps[0]).startswith("I do not mention another obvious interpretation of this \"3\"")
        anchor = one(page, f"//h:a[@id='FNanchor_{n}_{n}']")
        p = block_of(anchor)
        for q in reversed(ps):
            q.tail = "\n"
            p.addnext(q)
    refs = [a for pg in body for a in pg.xpath("//h:a[contains(@class,'fnanchor')]")]
    assert len(refs) == 39 and all(re.fullmatch(r"\[\d{1,2}\]", text(a)) for a in refs), len(refs)
    for a in refs:
        remove(a)
    for n in (6, 5):
        book.drop_page(f"38219-h-{n}.htm.xhtml")

    # ---- headings ----------------------------------------------------------------------------
    for pid, (old, new, first) in PARTS.items():
        h = [x for pg in body for x in pg.xpath(f"//h:h2[@id='{pid}']")]
        assert len(h) == 1 and text(h[0]) == old, (pid, [text(x) for x in h])
        set_text(h[0], new)
    titles = {}
    for n, (small, subhead, title) in LECTURES.items():
        h = [x for pg in body for x in pg.xpath(f"//h:h2[h:a[@id='LECTURE_{n}']]")]
        assert len(h) == 1 and text(h[0]) == f"{ORD[n - 1].upper()} LECTURE {small}", (n, [text(x) for x in h])
        if subhead:
            sh = h[0].getnext()
            assert local_is(sh, "p") and sh.get("class") == "subhead" and text(sh) == subhead, (n, text(sh))
            remove(sh)
            title = subhead
        else:
            assert h[0].getnext().get("class") != "subhead"
        titles[n] = f"{ORD[n - 1]} Lecture: {title}"
        set_text(h[0], titles[n])
    assert sum(len(pg.xpath("//h:p[@class='subhead']")) for pg in body) == 0

    # ---- drop capitals -----------------------------------------------------------------------
    caps = [s for pg in body for s in pg.xpath("//h:span[@class='letra']")]
    assert len(caps) == len(DROPCAPS), len(caps)
    for s, want in zip(caps, DROPCAPS):
        p = s.getparent()
        assert p.get("class") == "nind" and s.getprevious() is None and not (p.text or "").strip()
        p.text = s.text
        remove(s)
        m = re.match(r"(I )?([A-Z]+)\b", p.text)
        assert m and m.group(0) == want, (m and m.group(0), want)
        w = m.group(2)
        new = (m.group(1) or "") + (w.lower() if m.group(1) else w[0] + w[1:].lower())
        p.text = new + p.text[m.end():]

    # ---- speaker names in the verse quotations ------------------------------------------------
    for old, (new, want) in SPEAKERS.items():
        els = [e for pg in body for e in pg.xpath("//h:td | //h:td/h:span") if text(e) == old and
               not e.xpath("./h:span", namespaces=NS)]
        assert len(els) == want, (old, len(els))
        for e in els:
            set_text(e, new)

    # ---- the schema of the causes of neurosis (Twenty-Third Lecture) -------------------------
    tbs = [tb for tb in P[3].xpath("//h:table") if text(tb).startswith("Cause of the neurosis")]
    assert len(tbs) == 1
    assert text(tbs[0]) == ("Cause of the neurosis == Disposition as determined by libido fixation | + accidental "
                            "experiences (traumatic element) Sexual constitution (pre-historic experience) "
                            "Infantile experience"), text(tbs[0])
    prev = tbs[0].getprevious()
    assert text(prev).endswith("Let us combine these relations as follows:")
    for s in reversed(SCHEMA):
        tbs[0].addnext(para(s))
    remove(tbs[0])

    # ---- Greek -------------------------------------------------------------------------------
    gs = [sp for pg in body for sp in pg.xpath("//h:span[@title]") if re.search(r"[Ͱ-Ͽἀ-῿]", text(sp))]
    assert [text(g) for g in gs] == [g for g, _ in GREEK], [text(g) for g in gs]
    for sp, (_, tr) in zip(gs, GREEK):
        set_text(sp, tr)
        del sp.attrib["title"]

    # ---- typing errors and spoken forms ------------------------------------------------------
    bad = []
    for pat, new, want in TYPOS + SPEECH:
        rx = pat.replace(" ", r"\s+")
        k = sum(sub(pg.body(), rx, new, re.M) for pg in body)
        if k != want:
            bad.append((pat, k, want))
    assert not bad, bad
    for pg in body:
        t = text(pg.body())
        assert not re.search(r"[Ͱ-Ͽἀ-῿]|\[\d+\]|\*|\bFl\.|\bKr\.|\bp\. \d|==", t), \
            (pg.name, re.findall(r".{20}(?:[Ͱ-Ͽἀ-῿]|\[\d+\]|\*|\bFl\.|\bKr\.|\bp\. \d|==).{10}", t))

    # ---- table of contents -------------------------------------------------------------------
    new = {"PREFACE": "Preface"}
    drop = {"A General Introduction to Psychoanalysis", "INDEX"}
    for pid, (old, _, first) in PARTS.items():
        new[old] = titles[first]
    for n, (small, subhead, _) in LECTURES.items():
        old = f"{ORD[n - 1].upper()} LECTURE {small}"
        if n in (1, 5, 16):
            drop.add(old)
        else:
            new[old] = titles[n]
    seen = set()

    def retitle(t):
        if t in new:
            seen.add(t)
            return new[t]
        if t in drop:
            seen.add(t)
            return None
        raise AssertionError(f"unexpected TOC entry {t!r}")
    book.retitle(retitle)
    assert seen == set(new) | drop, (set(new) | drop) - seen

    book.set_meta(title="A General Introduction to Psychoanalysis", author="Sigmund Freud")


def local_is(el, name):
    return el is not None and etree.QName(el).localname == name
