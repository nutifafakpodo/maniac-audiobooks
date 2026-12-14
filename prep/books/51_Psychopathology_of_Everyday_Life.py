"""Psychopathology of Everyday Life — Sigmund Freud, translated with an introduction by A. A. Brill
(Macmillan, New York, 1914; Project Gutenberg #67332) — cleaning rules.

Spine: h-0 (PG header and the 1914 title page), h-1 (Brill's Introduction), h-2 (CONTENTS),
h-3 ... h-14 (Chapters I-XII), h-15 (INDEX), h-16 (all 83 footnotes, the printer's colophon and
the Transcriber's Note), h-17 (PG licence).

What this does (see POLICY.md):
  * Opening: drops page h-0 (PG header; title page "PSYCHOPATHOLOGY OF EVERYDAY LIFE / By Professor
    Dr. SIGMUND FREUD, LL.D. / AUTHORIZED ENGLISH EDITION, WITH INTRODUCTION BY A. A. BRILL, Ph.B.,
    M.D. / Chief of Clinic of Psychiatry ... / NEW YORK / THE MACMILLAN COMPANY / 1914 /
    (All rights reserved)", read before as 15 fragments). One clean opening paragraph,
    "Psychopathology of Everyday Life. By Sigmund Freud. Translated by A. A. Brill.", now opens the
    Introduction chapter (it takes over the Introduction's TOC anchor).
  * Keeps Brill's short Introduction (about 250 words of prose on how Freud came to the book and
    on the translation). Its heading becomes "Introduction"; the signature "A. A. BRILL." becomes
    "A. A. Brill."; the dateline "New York." is kept.
  * Drops page h-2 (CONTENTS with page numbers), h-15 (the INDEX), h-16 (footnotes, see below,
    the printer's colophon "UNWIN BROTHERS, LIMITED, THE GRESHAM PRESS, WOKING AND LONDON" and the
    Transcriber's Note) and h-17 (PG licence). Maniac already skipped these, but they go from the
    spine and the TOC.
  * Footnotes. All 83 sat at the back of the book (h-16), so the narrator never read them; their
    [n] markers were mostly skipped, but four of them ([14], [32], [75], [78]) were read where
    Maniac split a long paragraph after the full stop before the marker ("¶ 14] According to...").
    All 83 markers go. Following the Mill and Russell modules, Freud's explanatory prose is kept
    as plain paragraph(s) straight after the paragraph that carries the marker (several notes in
    one paragraph keep their order); bare references go. See KEEP and DROP below:
      - kept (37): 2, 3, 4, 12, 18, 19, 20 (two paragraphs, with Jones on forgetting names),
        23 (Boileau's quatrain "Ce qu'on conçoit bien..." and "Boileau, Art Poétique."), 26 (the
        Cinna scene from Julius Caesar, five paragraphs), 30, 32, 33, 34, 36, 39, 40, 41, 42, 43,
        45, 48, 50, 51, 52, 55, 59 (two paragraphs of symptomatic actions), 62, 68, 70, 71, 75,
        76, 77, 78, 79, 81, 82. Note 79 is a sentence fragment ("Which naturally has nothing of
        the character of perception.", on "psychic factors and relations" in ch. XII), so it is
        read in place as a parenthesis: "relations (which naturally has nothing of the character
        of perception) of the unconscious".
        Citations inside kept notes are cut: note 2 "Cf. The Interpretation of Dreams, pp. 83-4,
        translated by A. A. Brill, The Macmillan Company, New York, and Allen, London."; note 20
        "Papers on Psycho-analysis, chap. iii. p. 49", "(p. 255)", "(p. 107)"; note 34 the two
        parentheses naming Pick's article and "Jenseits von Gut und Böse, ii., Hauptstück 68";
        note 26 the act and scene "iii. 3"; note 36 "(quoted by Jones, loc. cit., p. 38)";
        note 39 "Cited from Jones, loc. cit., p. 50."; note 43 "(Brill, Psychanalysis, its Theories and Practical Application,
        p. 197)"; note 48 "(cf. The Interpretation of Dreams, pp. 222-4, etc.)"; note 59 "(The
        Psychology of Dementia Præcox, translated by Peterson and Brill)" and "(“Une voie
        nouvelle en Psychologie—Freud et son ecole,” Cœnobium, Lugano, 1906)". In note 52
        "Cf. in Wallenstein" -> "Compare in Wallenstein".
      - deleted (46): bare references 1, 5-11, 15, 16, 21, 22, 24, 25, 28, 29, 31, 35, 37, 46,
        49, 53, 54, 58, 60, 63-67, 69, 72-74, 80, 83; the edition notes 44 and 61 ("Translated by
        A. A. Brill. ..."); 14 ("Those who are interested are referred to pp. 62, 73, and 97 of the
        author's work."); 17 ("Italics are mine."); 57 ("Cf. Oldham's ..."); the translator's
        remark 13 ("The examples are given by the editor.") and the glosses 27 (Ethyl alcohol),
        38 (the one-year volunteer), 47 ("Alas! the Venus of Medici is lost!", Brill's rendering
        of the German verse) and 56 ("medical questions").
  * Page references and citations in the running text are cut: "(p. 10)", "(p. 160)",
    "(p. 162)", "(cf. pp. 380-81)", "(cf. p. 72)", "(p. 38)", "(p. 28)" (ch. V);
    "(loc. cit., p. 374)" (ch. VI); "(p. 98)", "(“Contrib. à la psychopathologie de la vie
    quotidienne,” Arch. de Psychol., vi., 1906)" (ch. VIII); "(Psychanalysis, its Theories and
    Practical Application, p. 214)" (ch. IX); "(Zur Psychopathologie des Alltagslebens, 2nd
    Edition, p. 48)" and ", I. 3" after "Zentralblatt für Psychoanalyse" (ch. V). Freud's own
    references to pages of The Interpretation of Dreams in Chapter X ("On page 361 I indicated
    ...") are his subject matter and stay.
  * Greek: "the admonition γνῶθι σεαυτὁν" (end of ch. IX) -> "the admonition gnothi seauton".
  * Text fixes:
      - ch. XII: "the thermometer had stood at 98·6° F., evidently an exaggeration of 98·6° F."
        -> "at 986° F., evidently an exaggeration of 98.6° F." (Jones's example is the number
        986; as printed the sentence compares the number with itself).
      - ch. XII: "(a)It is a striking" -> "(a) It is a striking".
      - ch. XII: "An important conclusion can be drawn from, this combination" -> "from this".
      - ch. VI: "the word bloodcorpuscles" -> "blood corpuscles" (as two lines earlier).
      - ligatures æ/Æ -> ae/Ae (lapsus linguae x7, taedium vitae, praetor, Aeneas; Caesar x4 in kept
        notes 26 and 39).
  * Chapter titles: "Introduction", "Chapter I: Forgetting of Proper Names" ... "Chapter XII:
    Determinism, Chance, and Superstitious Beliefs" (wording of the book's own CONTENTS). The
    TOC had each chapter as a bare numeral ("I") with the ALL-CAPS title as a sub-entry, plus
    sub-entries "Ode to Apollo" (a poem title inside ch. III), "A. Lapses in Reading." /
    "B. Lapses in Writing." (ch. VI), "A. Forgetting of Impressions and Knowledge." /
    "B. Forgetting of Intentions." (ch. VII) and "Points of View." (ch. XII), which Maniac read
    as separate chapters (ch. VI's own opening was a 64-word chapter). These sub-entries are
    dropped from the TOC, so each of Freud's twelve chapters is one audiobook chapter; their
    in-text headings stay and are read. In the text the h2 numerals become "Chapter I" ... and
    the ALL-CAPS h3 titles are title-cased.
  Kept on purpose: Freud's own section numbers I.-VII. and his (a), (b) ... example letters;
  the French passages Freud quotes "in the original" (Brantôme, Maeder, Stekel's governess);
  Latin and German phrases; "[pause]" inside Jung's quoted associations; Brill's sentence "The
  words italicized are those that have been forgotten..." (ch. III). The empty page-number
  spans are not read and stay for the page list. The diagram in ch. I has no caption or alt text.
"""
import re
from lxml import etree
from epubtools import XHTML, local, remove, set_text, sub, text, titlecase

OPENING = "Psychopathology of Everyday Life. By Sigmund Freud. Translated by A. A. Brill."
PFX = "4870139436257692183_67332-h-"

CHAPTERS = [   # (page, numeral, ALL-CAPS h3 title, title)
    (3, "I", "FORGETTING OF PROPER NAMES", "Forgetting of Proper Names"),
    (4, "II", "FORGETTING OF FOREIGN WORDS", "Forgetting of Foreign Words"),
    (5, "III", "FORGETTING OF NAMES AND ORDER OF WORDS", "Forgetting of Names and Order of Words"),
    (6, "IV", "CHILDHOOD AND CONCEALING MEMORIES", "Childhood and Concealing Memories"),
    (7, "V", "MISTAKES IN SPEECH", "Mistakes in Speech"),
    (8, "VI", "MISTAKES IN READING AND WRITING", "Mistakes in Reading and Writing"),
    (9, "VII", "FORGETTING OF IMPRESSIONS AND RESOLUTIONS", "Forgetting of Impressions and Resolutions"),
    (10, "VIII", "ERRONEOUSLY CARRIED-OUT ACTIONS", "Erroneously Carried-out Actions"),
    (11, "IX", "SYMPTOMATIC AND CHANCE ACTIONS", "Symptomatic and Chance Actions"),
    (12, "X", "ERRORS", "Errors"),
    (13, "XI", "COMBINED FAULTY ACTS", "Combined Faulty Acts"),
    (14, "XII", "DETERMINISM—CHANCE—AND SUPERSTITIOUS BELIEFS", "Determinism, Chance, and Superstitious Beliefs"),
]
SUBENTRIES = {"Ode to Apollo", "A. Lapses in Reading.", "B. Lapses in Writing.",
              "A. Forgetting of Impressions and Knowledge.", "B. Forgetting of Intentions.",
              "Points of View."}

# Kept footnotes: number -> list of (old, new) exact replacements on the note's collapsed text
# (applied to its first paragraph unless the pair is given as (index, old, new)).
KEEP = {
    2: [(" Cf. The Interpretation of Dreams, pp. 83-4, translated by A. A. Brill, The Macmillan "
         "Company, New York, and Allen, London.", "")],
    3: [], 4: [], 12: [], 18: [], 19: [],
    20: [(" Papers on Psycho-analysis, chap. iii. p. 49:—", ":—"),
         (1, "Turgentev’s Smoke (p. 255) the", "Turgentev’s Smoke the"),
         (1, "Fathers and Children (p. 107), writes", "Fathers and Children, writes")],
    23: [], 26: [("occurs in Julius Cæsar, iii. 3:", "occurs in Julius Cæsar:")], 30: [], 32: [], 33: [],
    34: [(" (“Zur Psychologie des Vergessens bei Geistes- und Nervenkranken,” Archiv. f. "
          "Kriminal-Anthropologie u. Kriminalistik, von H. Gross)", ""),
         (" (Jenseits von Gut und Böse, ii., Hauptstück 68):", ":")],
    36: [("favourable ones” (quoted by Jones, loc. cit., p. 38).", "favourable ones.”")],
    39: [(" Cited from Jones, loc. cit., p. 50.", "")],
    40: [], 41: [], 42: [],
    43: [("than cheques” (Brill, Psychanalysis, its Theories and Practical Application, p. 197).",
          "than cheques.”")],
    45: [],
    48: [(" (cf. The Interpretation of Dreams, pp. 222-4, etc.).", ".")],
    50: [], 51: [],
    52: [("Cf. in Wallenstein", "Compare in Wallenstein")],
    55: [],
    59: [(1, " (The Psychology of Dementia Præcox, translated by Peterson and Brill)", ""),
         (1, " (“Une voie nouvelle en Psychologie—Freud et son ecole,” Coenobium, Lugano, 1906)", "")],
    62: [], 68: [], 70: [], 71: [], 75: [], 76: [], 77: [], 78: [], 79: [], 81: [], 82: [],
}
# Kept notes that are a sentence fragment: read in place, as a parenthesis, instead of after the paragraph
INLINE_NOTES = {79: ("Which naturally has nothing of the character of perception.",
                     " (which naturally has nothing of the character of perception)")}
KEEP_START = {   # first words of each kept note (after its label), as a check
    2: "This is the usual way", 3: "Finer observation reduces", 4: "I am not fully convinced",
    12: "I assert this", 18: "It turned out that she", 19: "Similar mistakes dealing with Officer 666",
    20: "It may be observed that aristocrats", 23: "", 26: "A similar situation occurs in Julius",
    30: "In the course of the conference", 32: "If we inquire of a person", 33: "During the days when I",
    34: "A. Pick", 36: "Darwin on forgetting.", 39: "In Bernard Shaw’s", 40: "Women, with their fine",
    41: "Dr. Ferenczi reports", 42: "E. Jones remarks", 43: "For the sake of the unity",
    45: "A second publication of Meringer", 48: "The Oedipus dream", 50: "The self-inflicted injury",
    51: "The case is then identical", 52: "It is evident that the situation", 55: "Psychoanalytic research",
    59: "Here is another small collection", 62: "This is not a perfect error.", 68: "This continued action",
    70: "As an explanation of Macbeth", 71: "For the sake of simplicity", 75: "This is another excellent",
    76: "These conceptions of strict", 77: "Proceeding from other points", 78: "For example, the fantasies",
    79: "Which naturally has nothing", 81: "Thus far this explanation", 82: "I can perhaps give",
}
DROP = {
    1: "Monatsschrift f. Psychiatrie.",
    5: "The Psychology of Dementia Præcox, translated by F. Peterson and A. A. Brill.",
    6: "The Psychology of Dementia Præcox, p. 45.",
    7: "Zentralb. f. Psychoanalyse, I. 9, 1911.",
    8: "“Analyse eines Falles von Namenvergessen,” Zentralb. f. Psychoanalyse, Jahrg. 11, Heft 2, 1911.",
    9: "Published in the Monatsschrift f. Psychiatrie u. Neurologie, 1899.",
    10: "“Enquête sur les premiers souvenirs de l’enfance,” L’Année psychologique, iii., 1897.",
    11: "“Study of Early Memories,” Psychological Review, 1901.",
    13: "The examples are given by the editor.",
    14: "Those who are interested are referred to pp. 62, 73, and 97 of the author’s work.",
    15: "Neue Freie Presse, August 23, 1900: “Wie man sich versprechen kann.”",
    16: "Völker psychologie, vol. i., pt. i., p. 371, etc., 1900.",
    17: "Italics are mine.",
    21: "Zentralb. f. Psychoanalyse, ii., Jahrg. I. Cf. also Brill’s Psychanalysis: Its Theories and "
        "Practical Application, p. 202. Saunders, Philadelphia and London.",
    22: "Jones, Papers on Psycho-analysis, p. 60.",
    24: "The Interpretation of Dreams, p. 208.",
    25: "Bleuler, Affektivität Suggestibilität, Paranoia, p. 121, Halle. Marhold, 1906.",
    27: "Ethyl alcohol is, of course, the chemical name for ordinary alcohol.",
    28: "Jones, Psycho-analysis, p. 66.",
    29: "Zentralbl. f. Psychoanalyse, i. 12.",
    31: "Brill, loc. cit., p. 197.",
    35: "Cf. Hans Gross, Kriminal Psychologie, 1898.",
    37: "Cf. Bernheim, Neue Studien über Hypnotismus, Suggestion und Psychotherapie, 1892.",
    38: "Young men of education who can pass the examination and pay for their maintenance serve "
        "one instead of two years’ compulsory service.",
    44: "Translated by A. A. Brill.",
    46: "Jones, loc. cit., p. 79.",
    47: "Alas! the Venus of Medici is lost!",
    49: "New York Medical Journal, September, 1912. Reprinted in large form as Chapter X of "
        "Psychanalysis, etc., Saunders, Philadelphia.",
    53: "“Selbstbestrafung wegen Abortus von Dr. J. E. G. van Emden,” Haag (Holland), Zentralb. f. "
        "Psychoanalyse, ii. 12.",
    54: "“Beitrag zur Symbolik im Alltag von Ernest Jones,” Zentralb. f. Psychoanalyse, i. 3, 1911.",
    56: "The term “medical questions” is a common periphrasis for “sexual questions.”",
    57: "Cf. Oldham’s “I wear my pen as others do their sword.”",
    58: "Maeder, “Contribution à la psychologie de la vie quotidienne,” Arch. des psychologie, T. vi. 1906.",
    60: "“Das Verlieren als Symptom-handlung,” Zentralb. f. Psychoanalyse, i. 10-11.",
    61: "Translated by A. A. Brill. The Macmillan Company, New York; George Allen Company, London.",
    63: "Loc. cit., p. 191.",
    64: "Nouvelles contributions, etc., Arch. de Psych., vi. 1908.",
    65: "Loc. cit., p. 42.",
    66: "Zentralb. f. Psychoanalyse, ii. 9.",
    67: "Zentralb. f. Psychoanalyse, ii. 5.",
    69: "Alfred Adler, “Drei Psychoanalysen von Zahlen einfällen und obsedierenden Zahlen,” Psych. "
        "Neur. Wochenschr., No. 28, 1905.",
    72: "Loc. cit., p. 36.",
    73: "“Ein Beitrag zur Kenntnis des Zahlentraumes,” Zentralb. f. Psychoanalyse, i. 12.",
    74: "“Unconscious Manipulation of Numbers” (ibid., ii. 5, 1912).",
    80: "Zentralb. f. Psychoanalyse, ii. 5.",
    83: "Cf. here The Interpretation of Dreams, p. 483. Macmillan: New York; and Allen: London.",
}

# (page, pattern, replacement, expected count) on text nodes; spaces in patterns match any whitespace
TEXT = [
    (7, r"in a quite peculiar manner” \(p\. 10\)\.", "in a quite peculiar manner”.", 1),
    (7, r"prior to the forgetting \(p\. 160\)\. Thus", "prior to the forgetting. Thus", 1),
    (7, r"accentuated vowels” \(p\. 162\)\.", "accentuated vowels”.", 1),
    (7, r"^ \(cf\. pp\. 380-81\)\.”$", ".”", 1),            # tail of the <em> after note 17's marker
    (7, r"and contamination \(cf\. p\. 72\)\. It is", "and contamination. It is", 1),
    (7, r"the name “Breuer” \(p\. 38\), and who", "the name “Breuer”, and who", 1),
    (7, r"“Freuer-Breudian” method \(p\. 28\), was", "“Freuer-Breudian” method, was", 1),
    (7, r"^, I\. 3\.$", ".", 1),                             # "...Zentralblatt für Psychoanalyse, I. 3."
    (10, r"Meringer and Mayer \(p\. 98\):", "Meringer and Mayer:", 1),
    (11, r"the admonition γνῶθι σεαυτὁν leads", "the admonition gnothi seauton leads", 1),
    (14, r"stood at 98·6° F\., evidently an exaggeration of 98·6° F\.",
         "stood at 986° F., evidently an exaggeration of 98.6° F.", 1),
    (14, r"^\)It is a striking", ") It is a striking", 1),   # "(<span>a</span>)It"
    (14, r"can be drawn from, this combination", "can be drawn from this combination", 1),
    (8, r"^bloodcorpuscles$", "blood corpuscles", 1),         # "the word <em>bloodcorpuscles</em>"
]
# Parenthetical citations that wrap an inline element: (page, tag, element text, text before, text after, new before, new after)
INLINE = [
    (8, "abbr", "loc. cit.", r"in writing than in speaking \($", r"^, p\. 374\)\. He states", "in writing than in speaking", ". He states"),
    (10, "cite", "Arch. de Psychol.", r"described by A\. Maeder \(“Contrib\. à la psychopathologie de la vie quotidienne,” $",
         r"^, vi\., 1906\): “Il est", "described by A. Maeder", ": “Il est"),
    (11, "cite", "Psychanalysis, its Theories and Practical Application", r"what we really want’ \($", r"^, p\. 214\)\. His wife",
         "what we really want’", ". His wife"),
    (7, "cite", "Zur Psychopathologie des Alltagslebens", r"by Freud in Wallenstein \($", r"^, 2nd Edition, p\. 48\), not only",
         "by Freud in Wallenstein", ", not only"),
]
LIGATURES = {"æ": "ae", "Æ": "Ae"}             # in the narrated pages, after the notes are moved
TOTAL_LIGATURES = 15        # linguæ x7, tædium vitæ, prætor, Æneas in the text; Cæsar x4 in kept notes 26 and 39


def ws(pattern):
    return pattern.replace(" ", r"\s+")


def one_id(page, i):
    r = page.xpath(f"//*[@id='{i}']")
    assert len(r) == 1, f"id {i!r}: found {len(r)}"
    return r[0]


def drop_inline(page, tag, eltext, pre, post, pre_new, post_new):
    """Delete '(<tag>eltext</tag>, ...)' where the parenthesis wraps an inline element."""
    els = [e for e in page.all(tag) if text(e) == eltext]
    assert len(els) == 1, (tag, eltext, len(els))
    el = els[0]
    prev, par = el.getprevious(), el.getparent()
    holder = (prev.tail if prev is not None else par.text) or ""
    m = re.search(ws(pre), holder)
    assert m, (eltext, holder[-80:])
    holder = holder[:m.start()] + pre_new
    if prev is not None:
        prev.tail = holder
    else:
        par.text = holder
    m = re.match(ws(post), el.tail or "")
    assert m, (eltext, (el.tail or "")[:80])
    el.tail = post_new + el.tail[m.end():]
    remove(el)


def new_title(t):
    t = re.sub(r"\s+", " ", t or "").strip()
    if t == "INTRODUCTION":
        return "Introduction"
    for _, num, caps, title in CHAPTERS:
        if t == num:
            return f"Chapter {num}: {title}"
        if t == caps:
            return None                                # the numeral entry carries the title
    if t in SUBENTRIES:
        return None                                    # in-chapter headings: no separate chapter
    if t in ("Introduction",) or re.fullmatch(r"Chapter [IVX]+: .+", t) or re.fullmatch(r"\[Pg [ivxlc\d]+\]", t):
        return t                                       # already renamed, or page list
    raise AssertionError(f"unexpected TOC entry {t!r}")


def fix(book):
    pg = {n: book.page(f"{PFX}{n}.htm") for n in range(0, 18)}

    # ---------- Footnotes (before any page is dropped) ----------
    notes = pg[16]
    divs = notes.all("div", cls="footnote")
    assert len(divs) == 83, len(divs)
    assert set(KEEP) | set(DROP) == set(range(1, 84)) and not set(KEEP) & set(DROP)
    last_after = {}                                    # marker paragraph -> last element inserted after it
    for n in range(1, 84):
        anchors = [a for p in pg.values() for a in p.xpath(f"//*[@id='FNanchor_{n}']")]
        assert len(anchors) == 1 and text(anchors[0]) == f"[{n}]", n
        a = anchors[0]
        host = a.getparent()
        while local(host) not in ("p", "div"):
            host = host.getparent()
        if n in INLINE_NOTES:
            assert (a.tail or "").startswith(" of the unconscious"), (n, a.tail)
            a.tail = INLINE_NOTES[n][1] + a.tail
        remove(a)
        lab = one_id(notes, f"Footnote_{n}")
        div = lab.getparent().getparent()
        assert div in divs, n
        first = lab.getparent()
        remove(lab)
        first.text = (first.text or "").lstrip()
        kids = list(div)
        if n in DROP:
            assert len(kids) == 1 and text(first) == DROP[n], (n, text(first))
            remove(div)
            continue
        if n in INLINE_NOTES:
            assert len(kids) == 1 and text(first) == INLINE_NOTES[n][0], (n, text(first))
            remove(div)
            continue
        assert local(host) == "p" and local(host.getparent()) == "body", (n, local(host))
        if n == 23:                                    # empty label paragraph, verse, attribution
            assert text(first) == "" and len(kids) == 3, n
            assert text(kids[1]) == ("“Ce qu’on conçoit bien S’énonce clairement, Et les mots pour le dire "
                                     "Arrivent aisément.”"), text(kids[1])
            assert text(kids[2]) == "Boileau, Art Poétique.", text(kids[2])
            kids = kids[1:]
        else:
            assert all(local(k) == "p" for k in kids) and text(first).startswith(KEEP_START[n]), (n, text(first)[:60])
        for edit in KEEP[n]:
            i, old, new = edit if len(edit) == 3 else (0, *edit)
            t = text(kids[i])
            assert t.count(old) == 1, (n, old)
            set_text(kids[i], t.replace(old, new))
        anchor = last_after.get(host, host)
        for k in kids:
            anchor.addnext(k)
            k.tail = "\n"
            anchor = k
        last_after[host] = anchor
        assert text(div) == "", (n, text(div)[:60])
        remove(div)
    for p in pg.values():
        assert not p.xpath("//*[contains(@class,'fnanchor')]"), p.name

    # ---------- Citations and text fixes in the running text ----------
    for n, pat, rep, cnt in TEXT:
        got = sub(pg[n].body(), ws(pat), rep, re.M)
        assert got == cnt, f"{pat!r}: expected {cnt}, found {got}"
    for n, tag, eltext, pre, post, pre_new, post_new in INLINE:
        drop_inline(pg[n], tag, eltext, pre, post, pre_new, post_new)
    total = 0
    for lig, rep in LIGATURES.items():
        got = sum(sub(pg[n].body(), lig, rep) for n in range(1, 15))
        total += got
    assert total == TOTAL_LIGATURES, total

    # ---------- Opening paragraph, Introduction ----------
    intro = one_id(pg[1], "INTRODUCTION")
    assert local(intro) == "h2" and text(intro) == "INTRODUCTION", text(intro)
    del intro.attrib["id"]
    set_text(intro, "Introduction")
    op = etree.Element(f"{{{XHTML}}}p")
    op.text = OPENING
    op.set("id", "INTRODUCTION")                      # the Introduction's TOC entry now starts here
    op.tail = "\n"
    body = pg[1].body()
    body.insert(0, op)
    sig = pg[1].all("p", cls="right")
    assert len(sig) == 1 and text(sig[0]) == "A. A. BRILL.", [text(s) for s in sig]
    set_text(sig[0], "A. A. Brill.")

    # ---------- Chapter headings in the text ----------
    for n, num, caps, title in CHAPTERS:
        h2 = pg[n].all("h2")
        h3 = pg[n].all("h3")
        assert len(h2) == 1 and text(h2[0]) == num and len(h3) == 1 and text(h3[0]) == caps, n
        set_text(h2[0], f"Chapter {num}")
        set_text(h3[0], title)
    h4s = [text(h) for n in (5, 8, 9, 14) for h in pg[n].all("h4")]
    assert sorted(h4s) == sorted(SUBENTRIES), h4s

    # ---------- Pages dropped: title page, contents, index, notes, licence ----------
    assert text(pg[0].body()).endswith("NEW YORK THE MACMILLAN COMPANY 1914 (All rights reserved)"), text(pg[0].body())[-80:]
    assert text(pg[2].body()).startswith("CONTENTS CHAPTER PAGE Introduction v")
    assert text(pg[15].body()).startswith("INDEX Actions— Accidental, 192")
    assert text(pg[16].body()).startswith("FOOTNOTES:") and "Transcriber’s Note" in text(pg[16].body())
    assert not notes.all("div", cls="footnote"), "a footnote was left behind"
    assert text(pg[17].body()).startswith("*** END OF THE PROJECT GUTENBERG EBOOK")
    for n in (0, 2, 15, 16, 17):
        book.drop_page(f"{PFX}{n}.htm")
    book.retitle(new_title)
    book.set_meta(title="Psychopathology of Everyday Life", author="Sigmund Freud")
