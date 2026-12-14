"""The Interpretation of Dreams — Sigmund Freud, tr. A. A. Brill (Macmillan, 1913, from the third
German edition; Project Gutenberg #66048).

What this does (see POLICY.md):
  * Front and back matter: drops the PG header page (h-0: PG header, the transcriber's note about
    the cover, and the title page "THE INTERPRETATION OF DREAMS / BY Prof. Dr. SIGMUND FREUD, LL.D.
    / AUTHORISED TRANSLATION ... BY A. A. BRILL, Ph.B., M.D. / CHIEF OF THE NEUROLOGICAL DEPARTMENT
    ... / NEW YORK / THE MACMILLAN COMPANY / 1913"), the Contents table (h-5), Chapter "VIII
    Literary Index" with its second part "Psychoanalytic Literature of Dreams" (h-16: a numbered
    bibliography of 118 items, 1-118 plus 74a and 84a), the Index (h-17), the Footnotes page (h-18:
    185 footnotes A ... GC, the printer's colophon "Printed by Ballantyne, Hanson & Co., Edinburgh
    & London" and the Transcriber's Notes) and the PG licence (h-19).
    One clean opening paragraph is put at the top of the Introductory Remarks, followed by the
    title-page motto, Freud's own epigraph "Flectere si nequeo superos, Acheronta movebo" (he
    quotes it again at the end of Chapter VII). The half-title "THE INTERPRETATION OF DREAMS" at
    the head of h-6, read between the Translator's Preface and Chapter I, is deleted.
  * Kept: Freud's Introductory Remarks (his preface to the first edition), his Prefaces to the
    Second and Third Editions, and Brill's short Translator's Preface (about 470 words of readable
    prose about the book). Brill's signature "A. A. BRILL." becomes "A. A. Brill.".
  * Footnotes and reference markers: the 388 superscript links in the text, "[A]" ... "[GC]" to
    the footnotes and "[1]" ... "[118]" to the Literary Index, are deleted (one of them, "[D]", was
    also read in the heading and TOC title of Chapter I). The footnote bodies go with h-18.
  * Figures: the three diagrams of the psychic apparatus in VII (b) are images; their legends
    "Fig. 1." ... "Fig. 3." are deleted with the figure blocks.
  * Headings: "I<br/>THE SCIENTIFIC LITERATURE ..." etc. were read as a bare "I" (the pronoun)
    followed by an all-caps title; each chapter heading becomes one line "Chapter I: The
    Scientific Literature on the Problems of the Dream" ... "Chapter VII: The Psychology of the
    Dream Activities". The preface headings and Chapter II's sub-heading "THE ANALYSIS OF A SAMPLE
    DREAM" are put in title case; the lettered section headings lose their trailing full stops
    ("(g) The Affects in the Dream." -> "(g) The Affects in the Dream").
  * Layout: the four sources of dreams in Chapter I were a <dl> read as eight paragraphs ("I.",
    "External (objective) sensory stimuli.", "II.", ...); each pair becomes one paragraph
    ("I. External (objective) sensory stimuli."). The placard dream in VI (c) prints its
    either/or as a three-row table ("the" / "It is requested to shut eye(s)." / "an"), which was
    read as "the", "It is requested to shut eye(s).", "an"; it becomes one line "It is requested
    to shut the, or an, eye(s)."
  * Translator's apparatus: the line "Translated by Bayard Taylor." under the Faust quotation in
    VI (a) (Brill's credit for the English verse) and Brill's German gloss "[“Gemüth”]" inside a
    quotation in Chapter I are deleted.
  * Greek script: "from the root νέχυς" -> "from the root nekys" (VI (g)); the six "Ψ-system(s)"
    in VII (b)-(e) -> "Psi-system(s)".
  * Typing errors, each listed in TYPOS: "Popovic̓" (a stray combining comma) -> "Popović",
    "(Antiquities of the Jews, bk. ii. chap, iii.)" -> "(Antiquities of the Jews, book II, chapter
    III)", the decimals "28·6", "13·2", "6·7" (middle dot) -> "28.6" ..., and the space left
    before a removed marker in "Weed-Hallam [33])".
  * Spoken forms, listed in SPEECH: the page citations "p. 474", "(p. 16)" ... (178) -> "page 474",
    "(page 16)"; "pp. 137–138" (3) -> "pages 137 to 138"; "(P. 37)." -> "(Page 37)."; "cf."/"Cf."
    (25) -> "compare"/"Compare"; "comp. p. 29" -> "compare page 29"; "l.c." (3) -> "loc. cit.";
    "vid. supra" -> "vide supra"; "vol. xi.," -> "volume XI,"; "St." (5; St. Helena, St. Angelo, St. Paul's) -> "Saint";
    "Professor extraord." -> "Professor extraordinarius"; Brill's system abbreviations "Unc." (37)
    and "Forec." (36) -> "Unconscious" / "Foreconscious" (with the full stop kept where it also
    ends the sentence); the twelve "=" in Brill's glosses of German words -> ", meaning"
    ("Knoedel = dumplings" -> "Knoedel, meaning dumplings"; "(joy = German Freude)" -> "(joy, in
    German Freude)"). "&c." is done by prep.py; two of its results that end inside <em> before a
    comma or bracket lose the stray full stop ("room, et cetera.," -> "room, et cetera,";
    "(et cetera.)." -> "(et cetera).").
  * Chapter titles: the TOC had the title page, Contents, separate entries for "THE ANALYSIS OF A
    SAMPLE DREAM", "Dream of July 23–24, 1895" and "Analysis" inside Chapter II, an entry for the
    example dream "II. “A Beautiful Dream”" inside VI (a), and all-caps titles with "[D]". The
    chapters are now: Introductory Remarks, Preface to the Second Edition, Preface to the Third
    Edition, Translator's Preface, Chapter I ... Chapter VII, with the lettered sections as
    "Chapter V (a): Recent and Indifferent Impressions in the Dream" ... "Chapter VII (f): The
    Unconscious and Consciousness—Reality".
Kept on purpose: Freud's (and the authors' he quotes) citations, now read as "page n"; his own
numbering of example dreams ("I.", "II." ...) and of Maury's and Vold's observations; the in-text
cross-references to pages of the printed book ("see page 116"); Brill's parenthetical explanations
of German word-play ("(German, Nachen)", "Knoedel, meaning dumplings"), without which the
interpretations cannot be followed; the bracket "[of numbness]" in a quotation (it completes the
sense); Latin, French, Italian and German quotations; the "Mem-", "P-" systems; the section title
"(e) The Primary and Secondary Processes—Regression" as printed by Brill.
"""
import re
from lxml import etree
from epubtools import NS, XHTML, remove, set_text, sub, text, titlecase

PFX = "45969567688998893_66048-h-"
OPENING = "The Interpretation of Dreams. By Sigmund Freud. Translated by A. A. Brill."
MOTTO = "“Flectere si nequeo superos, Acheronta movebo.”"
ROMAN = ["I", "II", "III", "IV", "V", "VI", "VII"]
BODY = [1, 2, 3, 4] + list(range(6, 16))   # h-1..h-4 prefaces, h-6..h-15 Chapters I-VII

CHAPTERS = {   # h2 id -> (old heading text, new heading / TOC title)
    "pgepubid00006": ("I THE SCIENTIFIC LITERATURE ON THE PROBLEMS OF THE DREAM",   # TOC: + "[D]"
                      "Chapter I: The Scientific Literature on the Problems of the Dream"),
    "pgepubid00007": ("II METHOD OF DREAM INTERPRETATION", "Chapter II: Method of Dream Interpretation"),
    "pgepubid00011": ("III THE DREAM IS THE FULFILMENT OF A WISH", "Chapter III: The Dream Is the Fulfilment of a Wish"),
    "pgepubid00012": ("IV DISTORTION IN DREAMS", "Chapter IV: Distortion in Dreams"),
    "pgepubid00013": ("V THE MATERIAL AND SOURCES OF DREAMS", "Chapter V: The Material and Sources of Dreams"),
    "pgepubid00018": ("VI THE DREAM-WORK", "Chapter VI: The Dream-Work"),
    "pgepubid00028": ("VII THE PSYCHOLOGY OF THE DREAM ACTIVITIES", "Chapter VII: The Psychology of the Dream Activities"),
}
PREFACES = {"pgepubid00001": "Introductory Remarks", "pgepubid00002": "Preface to the Second Edition",
            "pgepubid00003": "Preface to the Third Edition", "pgepubid00004": "Translator’s Preface"}
SECTIONS = {   # h3 id -> (chapter, letter, title)
    "pgepubid00014": ("V", "a", "Recent and Indifferent Impressions in the Dream"),
    "pgepubid00015": ("V", "b", "Infantile Experiences as the Source of Dreams"),
    "pgepubid00016": ("V", "c", "Somatic Sources of Dreams"),
    "pgepubid00017": ("V", "d", "Typical Dreams"),
    "pgepubid00019": ("VI", "a", "The Condensation Work"),
    "pgepubid00021": ("VI", "b", "The Work of Displacement"),
    "pgepubid00022": ("VI", "c", "Means of Representation in the Dream"),
    "pgepubid00023": ("VI", "d", "Regard for Presentability"),
    "pgepubid00024": ("VI", "e", "Examples—Arithmetic Speeches in the Dream"),
    "pgepubid00025": ("VI", "f", "Absurd Dreams—Intellectual Performances in the Dream"),
    "pgepubid00026": ("VI", "g", "The Affects in the Dream"),
    "pgepubid00027": ("VI", "h", "Secondary Elaboration"),
    "pgepubid00029": ("VII", "a", "Forgetting in Dreams"),
    "pgepubid00030": ("VII", "b", "Regression"),
    "pgepubid00031": ("VII", "c", "The Wish-Fulfilment"),
    "pgepubid00032": ("VII", "d", "Waking caused by the Dream—The Function of the Dream—The Anxiety Dream"),
    "pgepubid00033": ("VII", "e", "The Primary and Secondary Processes—Regression"),
    "pgepubid00034": ("VII", "f", "The Unconscious and Consciousness—Reality"),
}

# (pattern, replacement, expected count over h-1..h-15). A space matches any whitespace.
TYPOS = [
    (r"Popovic̓", "Popović", 1),
    (r"bk\. ii\. chap, iii\.\)", "book II, chapter III)", 1),
    (r"(?<=\d)·(?=\d)", ".", 3),
    (r"Weed-Hallam \)", "Weed-Hallam)", 1),   # space left before a removed marker
]
SPEECH = [
    (r"\bpp\. (\d+)–(\d+)", r"pages \1 to \2", 3),
    (r"\bcomp\. p\. (?=\d)", "compare page ", 1),
    (r"\bp\. (?=\d)", "page ", 176),
    (r"\(P\. 37\)\.", "(Page 37).", 1),
    (r"\(see p\. $", "(see page ", 1),     # "(see p. <a>316</a>)"
    (r"^cf\.$", "compare", 20),           # all set in <em>
    (r"^Cf\.$", "Compare", 5),
    (r"\bl\.c\.", "loc. cit.", 3),
    (r"\bvid\. supra\b", "vide supra", 1),
    (r"\bvol\. xi\.,", "volume XI,", 1),
    (r"adjoining room, et cetera\.$", "adjoining room, et cetera", 1),   # prep.py's "&c." before "</em>,"
    (r"^et cetera\.$", "et cetera", 1),                                  # "<em>&c.</em>)."
    (r"\bSt\. (?=Helena|Angelo|Paul)", "Saint ", 5),
    (r"Professor extraord\. ", "Professor extraordinarius ", 1),
    (r"\bUnc\.(?= [A-Z]|$)", "Unconscious.", 6),
    (r"\bUnc\.", "Unconscious", 31),
    (r"\bForec\.(?= [A-Z]|$)", "Foreconscious.", 8),
    (r"\bForec\.", "Foreconscious", 28),
    (r"\(joy = German Freude\)", "(joy, in German Freude)", 1),
    (r" = ", ", meaning ", 11),
    (r"Ψ-system", "Psi-system", 6),
]


def para(s, id=None):
    el = etree.Element(f"{{{XHTML}}}p")
    el.text = s
    el.tail = "\n"
    if id:
        el.set("id", id)
    return el


def one(page, q):
    hits = page.xpath(q)
    assert len(hits) == 1, f"{page.name}: {q} matched {len(hits)}"
    return hits[0]


def fix(book):
    P = {n: book.page(f"-h-{n}.htm.xhtml") for n in range(20)}
    body = [P[n] for n in BODY]

    # ---- front and back matter -------------------------------------------------------------
    assert P[0].xpath("//h:header[@id='pg-header']"), "h-0 is not the PG header"
    assert text(one(P[0], "//h:h1")) == "THE INTERPRETATION OF DREAMS"
    assert "THE MACMILLAN COMPANY" in text(P[0].body()) and "Flectere si nequeo superos" in text(P[0].body())
    assert text(one(P[5], "//h:h2")) == "CONTENTS" and P[5].xpath("//h:table")
    assert text(one(P[16], "//h:h2")) == "VIII LITERARY INDEX"
    assert text(one(P[16], "//h:h3")) == "PSYCHOANALYTIC LITERATURE OF DREAMS"
    items = P[16].xpath("//h:div[@class='footnote']")
    assert len(items) == 120 and not P[16].xpath("//h:p[@class='c006' and not(ancestor::h:div[@class='footnote'])]")
    assert text(one(P[17], "//h:h2")) == "INDEX" and P[17].xpath("//h:ul[contains(@class,'index')]")
    notes = P[18].xpath("//h:div[@class='footnote']")
    assert len(notes) == 185, len(notes)
    t18 = text(P[18].body())
    assert "Printed by Ballantyne, Hanson & Co." in t18 and "TRANSCRIBER’S NOTES" in t18
    assert P[19].xpath("//*[@id='pg-footer']"), "h-19 is not the PG licence"
    for n in (19, 18, 17, 16, 5, 0):
        book.drop_page(f"-h-{n}.htm.xhtml")

    # ---- opening paragraph + motto at the top of the Introductory Remarks --------------------
    h = one(P[1], "//h:h2[@id='pgepubid00001']")
    del h.attrib["id"]
    div = h.getparent()
    div.addprevious(para(OPENING, "pgepubid00001"))     # the TOC entry now starts here
    div.addprevious(para(MOTTO))

    # ---- footnote and bibliography reference markers ----------------------------------------
    refs = [a for pg in body for a in pg.xpath("//h:a[contains(@class,'pginternal') and h:sup]")]
    assert len(refs) == 388, len(refs)
    assert all(re.fullmatch(r"\[[A-Z]{1,2}\]|\[\d{1,3}\]", text(a)) for a in refs), \
        [text(a) for a in refs if not re.fullmatch(r"\[[A-Z]{1,2}\]|\[\d{1,3}\]", text(a))]
    for a in refs:
        remove(a)

    # ---- headings ----------------------------------------------------------------------------
    for n, (pid, new) in enumerate(PREFACES.items(), 1):
        h = P[n].xpath("//h:h2")
        assert len(h) == 1 and text(h[0]) == new.upper(), (pid, [text(x) for x in h])
        set_text(h[0], new)
    for pid, (old, new) in CHAPTERS.items():
        h = [x for pg in body for x in pg.xpath(f"//h:h2[@id='{pid}']")]
        assert len(h) == 1 and text(h[0]) == old, (pid, [text(x) for x in h])
        set_text(h[0], new)
    h = one(P[7], "//h:h3[@id='pgepubid00008']")
    assert text(h) == "THE ANALYSIS OF A SAMPLE DREAM"
    set_text(h, "The Analysis of a Sample Dream")
    for pid, (ch, letter, title) in SECTIONS.items():
        h = [x for pg in body for x in pg.xpath(f"//h:h3[@id='{pid}']")]
        assert len(h) == 1 and text(h[0]).rstrip(".") == f"({letter}) {title}", (pid, [text(x) for x in h])
        if text(h[0]).endswith("."):
            set_text(h[0], f"({letter}) {title}")

    # ---- half-title before Chapter I -------------------------------------------------------
    ht = one(P[6], "//h:div[contains(@class,'ph1')]")
    assert text(ht) == "THE INTERPRETATION OF DREAMS"
    remove(ht)

    # ---- figures -----------------------------------------------------------------------------
    figs = P[14].xpath("//h:div[contains(@class,'figcenter')]")
    assert [text(f) for f in figs] == ["Fig. 1.", "Fig. 2.", "Fig. 3."], [text(f) for f in figs]
    for f in figs:
        remove(f)

    # ---- the four dream sources (Chapter I) --------------------------------------------------
    dl = one(P[6], "//h:dl")
    dts, dds = dl.xpath("./h:dt", namespaces=NS), dl.xpath("./h:dd", namespaces=NS)
    pairs = [(text(a), text(b)) for a, b in zip(dts, dds)]
    assert pairs == [("I.", "External (objective) sensory stimuli."), ("II.", "Internal (subjective) sensory stimuli."),
                     ("III.", "Internal (organic) physical excitations."), ("IV.", "Purely psychical exciting sources.")], pairs
    for a, b in reversed(pairs):
        dl.addnext(para(f"{a} {b}"))
    remove(dl)

    # ---- the placard dream (VI c): table -> one line -----------------------------------------
    tb = one(P[12], "//h:table")
    assert [text(td) for td in tb.xpath(".//h:td", namespaces=NS)] == \
        ["", "the", "", "It is requested to shut", "", "eye(s).", "", "an", ""]
    p = para("It is requested to shut the, or an, eye(s).")
    p.set("class", "c017")
    tb.addprevious(p)
    remove(tb)

    # ---- translator's apparatus --------------------------------------------------------------
    lines = [d for d in P[12].xpath("//h:div[@class='line in16']") if text(d) == "Translated by Bayard Taylor."]
    assert len(lines) == 1
    remove(lines[0])
    k = sub(P[6].body(), r"emotion\s+\[“Gemüth”\]\s+we", "emotion we")
    assert k == 1, k
    sig = [d for d in P[4].xpath("//h:div[@class='line']") if text(d) == "A. A. BRILL."]
    assert len(sig) == 1
    set_text(sig[0], "A. A. Brill.")

    # ---- Greek -------------------------------------------------------------------------------
    g = P[13].xpath("//h:span[@lang='grc']")
    assert [text(x) for x in g] == ["νέχυς"], [text(x) for x in g]
    sp = g[0]
    prev = sp.getprevious()
    if prev is not None:
        prev.tail = (prev.tail or "") + "nekys" + (sp.tail or "")
    else:
        sp.getparent().text = (sp.getparent().text or "") + "nekys" + (sp.tail or "")
    sp.getparent().remove(sp)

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
        assert not re.search(r"[Ͱ-Ͽἀ-῿̀-ͯ]|\[\w{1,3}\]|\bUnc\.|\bForec\.| = |\bp\. \d", t), \
            (pg.name, re.findall(r".{20}(?:[Ͱ-Ͽἀ-῿̀-ͯ]|\[\w{1,3}\]|\bUnc\.|\bForec\.| = |\bp\. \d).{10}", t))

    # ---- table of contents -------------------------------------------------------------------
    new = {old + ("[D]" if pid == "pgepubid00006" else ""): t for pid, (old, t) in CHAPTERS.items()}
    new.update({t.upper(): t for t in PREFACES.values()})
    for ch, letter, title in SECTIONS.values():
        new[f"({letter}) {title}."] = new[f"({letter}) {title}"] = f"Chapter {ch} ({letter}): {titlecase(title)}"
    drop = {"THE ANALYSIS OF A SAMPLE DREAM", "Dream of July 23–24, 1895", "Analysis", "II. “A Beautiful Dream”"}
    seen = set()

    def retitle(t):
        if t in new:
            seen.add(t)
            return new[t]
        if t in drop:
            seen.add(t)
            return None
        assert re.fullmatch(r"[0-9]+|[ivxl]+|Pages", t), f"unexpected TOC entry {t!r}"
        return t                                       # page-list labels
    book.retitle(retitle)
    assert drop <= seen, drop - seen
    assert len(seen - drop) == len(CHAPTERS) + len(PREFACES) + len(SECTIONS), len(seen - drop)

    book.set_meta(title="The Interpretation of Dreams", author="Sigmund Freud")
