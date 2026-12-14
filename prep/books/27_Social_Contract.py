"""The Social Contract and Discourses — Jean-Jacques Rousseau, tr. G. D. H. Cole (Project Gutenberg
#46333; Everyman's Library, Dent 1920 printing of the 1913 edition, with Cole's Introduction).

Spine: h-0 (PG header, Google note, title page, Introduction, A Note on Books, Bibliography, Contents,
Social Contract Book I chs. I-VI), h-1 and h-2 (Social Contract to the end, Discourse on the Arts
and Sciences, first part), h-3 (its second part, Discourse on Inequality: Dedication, Preface,
Introduction, First Part), h-4 (Second Part, Appendix, Discourse on Political Economy), h-5 (PG licence).

What this does (see POLICY.md):
  * Opening: deletes everything in h-0 before the INTRODUCTION heading (PG header, the PG title line,
    the "Images of the original pages are available through the the Google Books Library Project"
    note, the title-page picture, title page "THE SOCIAL CONTRACT & DISCOURSES / BY / JEAN JACQUES
    ROUSSEAU / LONDON & TORONTO / PUBLISHED BY J. M. DENT & SONS / ... / 1920", the series page
    "EVERYMAN'S LIBRARY / EDITED BY ERNEST RHYS / PHILOSOPHY AND THEOLOGY / ... / TRANSLATED WITH
    INTRODUCTION BY G. D. H. COLE, FELLOW OF MAGDALEN COLLEGE, OXFORD" and the "Contents" link) and
    puts one clean opening paragraph at the top of the Introduction chapter (the Introduction's TOC
    anchor moves onto it). The TOC entries of the title page and series page are removed.
  * Keeps G. D. H. Cole's Introduction (about 14,000 words of readable prose about Rousseau, his
    times and the ideas of the three Discourses and the Social Contract). In it: Cole's one footnote
    (a gloss on "general" will) and its marker are deleted; his references "(Book II, chap. vii)" are
    made speakable ("(Book II, Chapter VII)", 19 of them; "(See also Book I, chap, iv, init.)" ->
    "(See also the beginning of Book I, Chapter IV.)"); the page reference "(p. 197, note 2)" is
    deleted; "G. D. H. COLE." -> "G. D. H. Cole."; OCR errors fixed (see TYPOS).
  * Drops Cole's "A Note on Books" (a short reading list of studies and editions), the
    BIBLIOGRAPHY (lists of Rousseau's works, translations, editions, letters and lives) and the
    CONTENTS (with Rousseau's one-line summaries of the four books, which appear only there), with
    their TOC entries.
  * The Social Contract: the half-title "THE SOCIAL CONTRACT / OR / PRINCIPLES OF POLITICAL / RIGHT"
    becomes one heading "The Social Contract, or Principles of Political Right"; the Virgil epigraph
    stays as a line ("Foederis aequas dicamus leges. Vergil, Aeneid, Book XI."); "FOREWORD" ->
    "Foreword". Each "BOOK I" ... "BOOK IV" heading is merged into the first chapter of the book (its
    TOC anchor moves to the book heading, whose TOC entry is removed), so the short preambles of
    Books I and III open chapter I. The "CHAPTER II" lines (separate h5s that Maniac read at the end
    of the previous chapter) are deleted and the chapter headings read "Chapter II: The First
    Societies" etc.
  * Footnotes (68 markers, 68 bodies, read at the end of each chapter without their markers):
      - Almost all are Rousseau's own notes (prose by the author, often long: the meaning of
        "citizen", Venice, Calvin, Machiavelli, the Roman comitia, the clergy, women, printing,
        egoism and self-respect, distributive justice). As in The Problems of Philosophy, these are
        kept as plain paragraphs, moved to directly after the paragraph that carries their marker,
        and only the markers and "[n]" labels go (54 notes).
      - Deleted (14): Cole's note in the Introduction; bare references ("See a short treatise of
        Plutarch's...", "Montesquieu, The Greatness and Decadence of the Romans, ch. i.", "In the
        Politicus.", "Pensées philosophiques (Diderot).", "Of the Rights of the Most Christian Queen
        ... 1667.", "See Appendix.", "See the 'faculty of self-improvement'" on the Appendix heading);
        notes that only cite and translate a Latin quotation printed in the text (Tacitus, Histories
        i. 16; Justin; Juvenal; Ovid; Tacitus, Hist. iv. 17; and the English of the Ovid epigraph
        "Here I am, a barbarian, because men understand me not.").
      - Inside kept notes: Cole's bracketed English versions of Latin quotations are deleted
        (["Fools called 'humanity' ... Agricola, 31."], ["Where they create solitude ... Agricola,
        31."], [For all those are called and considered tyrants ...]), as are his remarks
        "(Rousseau quotes the Italian.)" (twice) and the English of the Latin motto in the Palatine
        of Posen note ("I prefer liberty with danger to peace with slavery."). Citation locators
        are made speakable or dropped: "(History of Florence, Book vii)" -> "(History of
        Florence)", "(Discourses on Livy, Bk. v, ch. xi)" -> "(Discourses on Livy)", "(Book ii, ch.
        ix)" -> "(Book II, Chapter IX)", "(Nicomachean Ethics, Book viii, chapter x)" -> "(...,
        Book VIII, Chapter X)", "(Judges xi. 24)" -> "(Judges, chapter 11, verse 24)".
  * Discourse on the Arts and Sciences: title lines in normal case ("A Discourse" / "Which won the
    prize at the Academy of Dijon in 1750, on this question proposed by the Academy:" / "Has the
    restoration of the arts and sciences had a purifying effect upon morals?"); epigraph "Barbaras
    his ego sum" -> "Barbarus hic ego sum ... Ovid."; "Decipimur specie recti. Horace."; headings
    Preface, Moral Effects of the Arts and Sciences, The First Part, The Second Part. The Greek
    "τύπτω" (in Rousseau's note on Cyrus' lesson) -> "typto".
  * Discourse on Inequality: title lines in normal case; Aristotle epigraph kept in Latin ("qua
    bene" -> "quae bene"), its citation "Aristotle, Politics, Bk. i, ch. 2." -> "Aristotle,
    Politics, Book I.", the line break inside its one sentence removed, Cole's bracketed English
    of it deleted; "DEDICATION / TO THE / REPUBLIC OF
    GENEVA" -> one heading "Dedication to the Republic of Geneva"; the small-caps salutation and
    signature written normally; "A DISSERTATION / ON THE ORIGIN ..." -> one heading; "APPENDIX[1]"
    -> "Appendix". Verse citations without line numbers ("Persius, Satire III.", "Juvenal, Satire
    XV.", "Lucan, Book I."); Latin "humanâ quâ", "modô", "invitâ", "dextrâ" without circumflexes,
    "Qua lacrimas" -> "Quae lacrimas".
  * Discourse on Political Economy: heading in normal case; the Greek "οἰκός" and "νόμος" ->
    "oikos" and "nomos"; "œrarium" -> "aerarium". Rousseau's own section numbers I.-III. are kept.
  * "æ"/"Æ" written "ae"/"Ae" throughout (34: Cæsar, Lacedæmon, mediæval, curiæ, Encyclopædia ...).
  * Chapter headings in the text and the TOC in title case ("CIVIL", which titlecase() would keep
    as if it were a roman numeral, -> "Civil").
  * OCR / typesetting errors, each listed in TYPOS below, checked where possible against the
    Wikisource transcription of the 1913 printing (proofread for the Social Contract, raw OCR for
    the Discourse on Inequality) and the Wikisource text of the Political Economy; e.g. "as I
    elusive", "were were", "is is", "I nave promised", "fixed by they Sovereign", "If is easier",
    "the Due de Beaufort", "that pur reason", "any other Are", "vigorous in light", "very fang",
    "longs of kings", "love theft fellow-citizens", "a very had officer", "the same tilings",
    "oar men of letters", "always the must just", "carried an in this manner", "a consolation For
    the severity", "what advantage Would accrue", stray "I"s and semicolons, and lost full stops
    between sentences. The XHTML breaks lines inside sentences and some fixes span an <i>, so
    fix_text() lets a space match any white space and, where a match crosses a tag, rewrites that
    one paragraph's text (losing only the italics).
  * Drops the PG licence page (h-5).
  * Chapter titles: Introduction; The Social Contract: Foreword; Book I, Chapter I: Subject of the
    First Book ... Book IV, Chapter IX: Conclusion; Discourse on the Arts and Sciences: Preface,
    Introduction, The First Part, The Second Part; Discourse on the Origin of Inequality:
    Dedication, Preface, Introduction, The First Part, The Second Part, Appendix; Discourse on
    Political Economy.
"""
import re
from lxml import etree
from epubtools import XHTML, local, remove, set_text, sub, text, titlecase

OPENING = "The Social Contract and Discourses. By Jean-Jacques Rousseau. Translated by G. D. H. Cole."
PFX = "46333-h-"

# Footnotes that are not Rousseau's prose: (footnote id, start of its text).
DROP_NOTES = {
    "Footnote_1_1": "The term \"general\" will means",              # Cole, Introduction
    "Footnote_2_3": "See a short treatise of Plutarch's",
    "Footnote_2_13": "Montesquieu, The Greatness and Decadence",
    "Footnote_2_24": "Tacitus, Histories, i. 16.",
    "Footnote_3_25": "In the Politicus.",
    "Footnote_1_49": "Here I am, a barbarian",
    "Footnote_4_57": "Pensées philosophiques (Diderot).",
    "Footnote_1_60": "See Appendix.",
    "Footnote_2_61": "Justin. Hist, ii, 2.",
    "Footnote_4_63": "Nature avows she gave",
    "Footnote_5_64": "Ovid, Metamorphoses xi, 127.",
    "Footnote_6_65": "Tacitus, Hist. iv, 17.",
    "Footnote_7_66": "Of the Rights of the Most Christian Queen",
    "Footnote_1_68": "See the \"faculty of self-improvement\"",
}

# (regex, replacement, expected count over the whole book). Text fixes; see the docstring.
TYPOS = [
    # Introduction (Cole)
    (r"and as I elusive", "and as elusive", 1),
    (r"were were imposed", "were imposed", 1),
    (r"His doctrine I of", "His doctrine of", 1),
    (r"nor a I will", "nor a will", 1),
    (r"associations Which exercise", "associations which exercise", 1),
    (r"political endeavour For the General", "political endeavour. For the General", 1),
    (r"human societies! the other", "human societies; the other", 1),
    (r"the higher! idea", "the higher idea", 1),
    (r"sure and certain, rule", "sure and certain rule", 1),
    (r"not on, any determinate", "not on any determinate", 1),
    (r"mis\s+application", "misapplication", 1),
    (r"perversion of man's, \"natural goodness", "perversion of man's \"natural goodness", 1),
    (r"beyond they inessential", "beyond the inessential", 1),
    (r"Humbly speaking", "Humanly speaking", 1),                      # quoting Book II, ch. vi
    # The Social Contract
    (r"importance of the subject I\s+shall be asked", "importance of the subject. I shall be asked", 1),
    (r"which does not exist No one", "which does not exist. No one", 1),
    (r"what it is, is is always", "what it is, is always", 1),
    (r"later on that It cannot", "later on that it cannot", 1),
    (r"social contract in his\s+natural liberty", "social contract is his natural liberty", 1),
    (r"change its nature, and becomes\s+property", "change its nature, and become property", 1),
    (r"fixed by they\s+Sovereign", "fixed by the Sovereign", 1),
    (r"whom I nave promised", "whom I have promised", 1),
    (r"be mindful of maxim;", "be mindful of this maxim;", 1),
    (r"while in monarchies these who", "while in monarchies those who", 1),
    (r"governor\. If is easier", "governor. It is easier", 1),
    (r"product does; not repay", "product does not repay", 1),
    (r"relaxed; by this inverse", "relaxed; but this inverse", 1),
    (r"into oligarchy and I would add", "into oligarchy; and I would add", 1),
    (r"possibility than cannot", "possibility that cannot", 1),
    (r"the Due de Beaufort", "the Duc de Beaufort", 1),
    (r"what was my will and it is", "what was my will; and it is", 1),
    (r"affairs of the State What does it matter to me\? the State",
     "affairs of the State, \"What does it matter to me?\" the State", 1),
    (r"\bcurcur\b", "couscous", 1),                                   # Wikisource (proofread) has couscous
    # Rousseau's notes to the Social Contract
    (r"every vote—must be counted", "every vote must be counted", 1),
    (r"as a gift The Thlascalans", "as a gift. The Thlascalans", 1),
    (r"to enfeeble it A little", "to enfeeble it. A little", 1),
    (r"\s*\[\"Fools called 'humanity' what was a part of slavery,\" Tacitus, Agricola, 31\.\]", "", 1),
    (r"\s*\[\"Where they create solitude, they call it peace,\" Tacitus, Agricola, 31\.\]", "", 1),
    (r"\s*\[For all those are called and considered tyrants, who hold perpetual power in a State that has known\s+liberty\.\]", "", 1),
    (r"\s*\(Rousseau quotes the Italian\.\)", "", 1),
    (r"\s*Rousseau quotes the Italian\.", "", 1),
    (r"\(Discourses on Livy, Bk\. v, ch\. xi\)", "(Discourses on Livy)", 1),
    (r"\(History of Florence, Book vii\)", "(History of Florence)", 1),
    (r"\(Book ii, ch\. ix\)", "(Book II, Chapter IX)", 1),
    (r"\(Nicomachean Ethics, Book viii, chapter x\)", "(Nicomachean Ethics, Book VIII, Chapter X)", 1),
    (r"\(Judges xi\. 24\)", "(Judges, chapter 11, verse 24)", 1),
    (r" I prefer liberty with danger to peace with slavery\.", "", 1),
    # Discourse on the Arts and Sciences (and Rousseau's notes to it)
    (r"still-worse than ignorance", "still worse than ignorance", 1),
    (r"made illustrious by I peasants", "made illustrious by peasants", 1),
    (r"the same tilings", "the same things", 1),
    (r"Intrepid warriors I permit", "Intrepid warriors! permit", 1),
    (r"a very had officer", "a very bad officer", 1),
    (r"a little more Strength", "a little more strength", 1),
    (r"the destruction; and defamation", "the destruction and defamation", 1),
    (r"see with, pleasure", "see with pleasure", 1),
    (r"can ever\s+suggest He cites", "can ever suggest. He cites", 1),
    (r"their-kings", "their kings", 1),
    (r"one of the big boys, of the school", "one of the big boys of the school", 1),
    (r"τύπτω", "typto", 1),
    (r"encourage it The Sultan", "encourage it. The Sultan", 1),
    (r"by oar men of letters", "by our men of letters", 1),
    # Discourse on Inequality
    (r"would not despise; the vanities", "would not despise the vanities", 1),
    (r"setting: aside", "setting aside", 1),
    (r"sentient being; except", "sentient being, except", 1),
    (r"natural law to man, an the only", "natural law to man, as the only", 1),
    (r"sufficiently, considered", "sufficiently considered", 1),
    (r"that pur reason", "that our reason", 1),
    (r"any other Are than", "any other fire than", 1),
    (r"a kind of society, must already", "a kind of society must already", 1),
    (r"vigorous in light\.", "vigorous in fight.", 1),
    (r"very fang, however", "very long, however", 1),
    (r"gods and longs of kings", "gods and kings of kings", 1),
    (r"happiness and I virtue", "happiness and virtue", 1),
    (r"there must have been; a time", "there must have been a time", 1),
    (r"the more obscure; and uncertain", "the more obscure and uncertain", 1),
    (r"Montaigne; censures", "Montaigne censures", 1),
    (r"caused to be I punished", "caused to be punished", 1),
    (r"laws and magistrates those who", "laws and magistrates; those who", 1),
    (r"love theft fellow-citizens", "love their fellow-citizens", 1),
    (r"live among beasts\?", "live among bears?", 1),               # French "avec les ours"
    (r"in his qua bene", "in his quae bene", 1),
    (r"what advantage Would accrue", "what advantage would accrue", 1),
    (r"\bQua lacrimas", "Quae lacrimas", 1),
    (r"humanâ quâ", "humana qua", 1),
    (r"\bmodô\b", "modo", 1),
    (r"invitâ", "invita", 1),
    (r"dextrâ", "dextra", 1),
    (r"Persius, Satire iii, 71\.", "Persius, Satire III.", 1),
    (r"Juvenal, Satire xv, 151\.", "Juvenal, Satire XV.", 1),
    (r"Lucan\. i, 376\.", "Lucan, Book I.", 1),
    (r"Aristotle, Politics, Bk\. i, ch\. 2\.", "Aristotle, Politics, Book I.", 1),
    # Discourse on Political Economy
    (r"derived from οἰκός, a house, and νόμος, law", "derived from oikos, a house, and nomos, law", 1),
    (r"oerarium", "aerarium", 1),                                     # prep.py has made œ -> oe
    (r"always the must just", "always the most just", 1),
    (r"hurtful; to that", "hurtful to that", 1),
    (r"subject, and to; ruin", "subject, and to ruin", 1),
    (r"carried an in this manner", "carried on in this manner", 1),
    (r"might be, is would be", "might be, it would be", 1),
    (r"a consolation For the severity", "a consolation for the severity", 1),
]

ROMAN = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X",
         "XI", "XII", "XIII", "XIV", "XV", "XVI", "XVII", "XVIII"]
# TOC anchors of the chapters of the Social Contract, book by book.
BOOKS = {"I": range(11, 20), "II": range(21, 33), "III": range(34, 52), "IV": range(53, 62)}
BOOK_HEADS = {"I": 10, "II": 20, "III": 33, "IV": 52}
ARTS, INEQ = "Discourse on the Arts and Sciences", "Discourse on the Origin of Inequality"


def tc(s):
    """titlecase() keeps words made only of roman-numeral letters: 'CIVIL' would stay in capitals."""
    return re.sub(r"\bCIVIL\b", "Civil", titlecase(s))


def pid(n):
    return f"pgepubid{n:05d}"


def one(page, q):
    hits = page.xpath(q)
    assert len(hits) == 1, f"{page.name}: {q} matched {len(hits)}"
    return hits[0]


def by_id(book, n):
    hits = [(p, e) for p in book.pages() for e in p.xpath(f"//*[@id='{pid(n)}']")]
    assert len(hits) == 1, (n, len(hits))
    return hits[0][1]


def para(s):
    p = etree.Element(f"{{{XHTML}}}p")
    p.text = s
    p.tail = "\n"
    return p


def block_of(el):
    b = el.getparent()
    while local(b) not in ("p", "h4", "h5", "h6", "div", "li", "td"):
        b = b.getparent()
    return b


def fix_text(pages, pat, repl):
    """Replace pat (a space in it matches any run of white space, as the XHTML breaks lines).
    Within one text node if possible; otherwise in the text of the one paragraph it spans
    (only italics and spans inside, which are flattened: nothing the narrator reads is lost)."""
    rx = re.compile(pat.replace(" ", r"\s+"))
    k = sum(sub(p.body(), rx.pattern, repl) for p in pages)
    if k:
        return k
    for p in pages:
        for blk in p.all("p"):
            new, n = rx.subn(repl, text(blk))
            if n:
                inner = [c for c in blk.iterdescendants() if isinstance(c.tag, str)]
                assert all(local(c) in ("i", "em", "span") and not c.get("id") for c in inner), new[:80]
                set_text(blk, new)
                k += n
    return k


def fix(book):
    pages = [book.page(f"{PFX}{i}.htm") for i in range(5)]
    h0, h1, h2, h3, h4 = pages

    # ---- front matter (start of h-0) -------------------------------------------------------
    intro = one(h0, f"//h:h4[@id='{pid(3)}']")
    assert text(intro) == "INTRODUCTION"
    body = h0.body()
    front = []
    for el in body:
        if el is intro:
            break
        front.append(el)
    ft = " | ".join(text(e) for e in front)
    for s in ("START OF THE PROJECT GUTENBERG EBOOK", "Google Books Library Project", "J. M. DENT",
              "EVERYMAN'S LIBRARY", "FELLOW OF MAGDALEN COLLEGE", "Contents"):
        assert s in ft, s
    assert len(front) == 31, len(front)
    for e in front:
        remove(e)
    set_text(intro, "Introduction")
    opening = para(OPENING)
    intro.addprevious(opening)
    del intro.attrib["id"]
    opening.set("id", pid(3))                     # the Introduction chapter starts here

    # ---- Introduction: Cole's references, page reference, signature ---------------------------
    def chap(m):
        return f"Book {m.group(1)}, Chapter {m.group(2).upper()}"
    k = sub(h0.body(), r"Book\s+([IV]+)[,.]\s+chap[.,]\s+([ivx]+)\b", chap)
    assert k == 20, k
    k = sub(h0.body(), r"\(See also Book I, Chapter IV, init\.\)", "(See also the beginning of Book I, Chapter IV.)")
    assert k == 1
    k = sub(h0.body(), r" \(p\. 197, note 2\)", "")
    assert k == 1
    sig = [p for p in h0.all("p") if text(p) == "G. D. H. COLE."]
    assert len(sig) == 1
    set_text(sig[0], "G. D. H. Cole.")

    # ---- A Note on Books, Bibliography, Contents -------------------------------------------------
    start = one(h0, f"//h:h4[@id='{pid(4)}']")
    sc = one(h0, f"//h:h3[@id='{pid(7)}']")
    assert start.getparent() is body and sc.getparent() is body
    cut, el = [], start
    while el is not sc:
        cut.append(el)
        el = el.getnext()
    ct = " | ".join(text(e) for e in cut)
    for s in ("A NOTE ON BOOKS", "G. D. H. C.", "BIBLIOGRAPHY", "PRINCIPAL WORKS", "CONTENTS",
              "Which treats of legislation."):
        assert s in ct, s
    prev = start.getprevious()                    # the <hr> before A NOTE ON BOOKS
    for e in cut:
        remove(e)

    # ---- The Social Contract: half-title, epigraph, Foreword -------------------------------------
    assert text(sc) == "THE SOCIAL CONTRACT"
    seq = [sc.getnext()]
    for _ in range(7):
        seq.append(seq[-1].getnext())
    assert [text(e) for e in seq] == [
        "OR", "PRINCIPLES OF POLITICAL", "RIGHT", "", "Foederis æquas",
        "Dicamus leges. (Vergil, Æneid XI.)", "", "FOREWORD"], [text(e) for e in seq]
    set_text(sc, "The Social Contract, or Principles of Political Right")
    for e in seq[0:3] + seq[4:6]:
        remove(e)
    seq[3].addnext(para("Foederis aequas dicamus leges. Vergil, Aeneid, Book XI."))
    set_text(seq[7], "Foreword")

    # ---- Social Contract headings: BOOK n + CHAPTER n + title --------------------------------
    n_chap = 0
    for bk, ids in BOOKS.items():
        head = by_id(book, BOOK_HEADS[bk])
        assert text(head) == f"BOOK {bk}", text(head)
        set_text(head, f"Book {bk}")
        for i, n in enumerate(ids):
            h = by_id(book, n)
            lab = h.getprevious()
            assert local(lab) == "h5" and text(lab) in (f"CHAPTER {ROMAN[i]}", f"CHAPTER {ROMAN[i]}."), text(lab)
            remove(lab)
            set_text(h, f"Chapter {ROMAN[i]}: {tc(text(h))}")
            n_chap += 1
        # the book heading opens chapter I: move chapter I's TOC anchor onto it
        first = by_id(book, ids[0])
        del first.attrib["id"]
        head.set("id", pid(ids[0]))
    assert n_chap == 48

    # ---- Discourse on the Arts and Sciences: title, epigraphs, headings ------------------------
    d = by_id(book, 62)
    assert text(d) == "A DISCOURSE"
    set_text(d, "A Discourse")
    w = d.getnext()
    assert text(w) == "WHICH WON THE PRIZE AT THE ACADEMY OF DIJON IN 1750, ON THIS QUESTION PROPOSED BY THE ACADEMY:"
    set_text(w, "Which won the prize at the Academy of Dijon in 1750, on this question proposed by the Academy:")
    q = by_id(book, 63)
    assert w.getnext() is q and text(q) == "HAS THE RESTORATION OF THE ARTS AND SCIENCES HAD A PURIFYING EFFECT UPON MORALS?"
    set_text(q, "Has the restoration of the arts and sciences had a purifying effect upon morals?")
    del q.attrib["id"]
    ep = q.getnext()
    assert text(ep).startswith("Barbaras his ego sum, qui non intelligor illis.—OVID.")
    epi = {"ep": ep}                               # rewritten after its footnote marker is gone
    pref = ep.getnext().getnext()
    assert text(pref) == "PREFACE"
    set_text(pref, "Preface")
    m = by_id(book, 64)
    assert text(m) == "MORAL EFFECTS OF THE ARTS AND SCIENCES"
    set_text(m, "Moral Effects of the Arts and Sciences")
    hor = m.getnext()
    assert text(hor) == "Decipimur specie recti.—HORACE."
    set_text(hor, "Decipimur specie recti. Horace.")
    for n in (65, 66, 71, 72):
        h = by_id(book, n)
        assert text(h) in ("THE FIRST PART", "THE SECOND PART"), text(h)
        set_text(h, titlecase(text(h)))

    # ---- Discourse on Inequality: title, epigraph, Dedication, headings ------------------------
    d = by_id(book, 67)
    assert text(d) == "A DISCOURSE"
    set_text(d, "A Discourse")
    w = d.getnext()
    assert text(w) == "ON A SUBJECT PROPOSED BY THE ACADEMY OF DIJON:"
    set_text(w, "On a subject proposed by the Academy of Dijon:")
    q = by_id(book, 68)
    assert w.getnext() is q and text(q) == "WHAT IS THE ORIGIN OF INEQUALITY AMONG MEN, AND IS IT AUTHORISED BY NATURAL LAW?"
    set_text(q, "What is the origin of inequality among men, and is it authorised by natural law?")
    del q.attrib["id"]
    ar = [p for p in h3.all("p") if text(p).startswith("Non in depravatis, sed in his qua bene")]
    assert len(ar) == 1 and text(ar[0]).endswith("considerandum est quid sit naturale.")
    set_text(ar[0], text(ar[0]))                   # drops the <br/> that split it into two lines
    tr = [p for p in h3.all("p") if text(p).startswith("[We should consider what is natural")]
    assert len(tr) == 1 and text(tr[0]).endswith("rightly ordered according to nature.]")
    remove(tr[0])
    ded = [h for h in h3.all("h6") if text(h) == "DEDICATION"]
    assert len(ded) == 1
    to, rep_ = ded[0].getnext(), ded[0].getnext().getnext()
    assert text(to) == "TO THE" and text(rep_) == "REPUBLIC OF GENEVA"
    set_text(rep_, "Dedication to the Republic of Geneva")
    remove(ded[0])
    remove(to)
    sal = [s for s in h3.all("span") if text(s) == "MOST HONOURABLE, MAGNIFICENT AND SOVEREIGN LORDS"]
    assert len(sal) == 1
    sal[0].text = "Most honourable, magnificent and sovereign lords"
    sig = [s for s in h3.all("span") if text(s) == "J. J. ROUSSEAU."]
    assert len(sig) == 1
    sig[0].text = "J. J. Rousseau."
    h = by_id(book, 69)
    assert text(h) == "PREFACE"
    set_text(h, "Preface")
    h = by_id(book, 70)
    nxt = h.getnext()
    assert text(h) == "A DISSERTATION" and text(nxt) == "ON THE ORIGIN AND FOUNDATION OF THE INEQUALITY OF MANKIND"
    set_text(h, "A Dissertation on the Origin and Foundation of the Inequality of Mankind")
    remove(nxt)
    h = by_id(book, 74)
    assert text(h) == "A DISCOURSE ON POLITICAL ECONOMY"
    set_text(h, "A Discourse on Political Economy")

    # ---- footnotes ------------------------------------------------------------------------
    notes = {}
    for p in pages:
        for div in p.all("div", cls="footnote"):
            ids = div.xpath(".//h:a[starts-with(@id, 'Footnote_')]/@id", namespaces={"h": XHTML})
            assert len(ids) == 1
            notes[ids[0]] = div
    marks = [a for p in pages for a in p.xpath("//h:a[contains(@class, 'fnanchor')]")]
    targets = [a for p in pages for a in p.all("a", id_prefix="FNanchor_")]
    assert len(notes) == len(marks) == len(targets) == 68, (len(notes), len(marks), len(targets))
    after = {}                                     # block -> last element inserted after it
    kept = dropped = 0
    for a in marks:
        fid = a.get("href").split("#")[1]
        div = notes.pop(fid)
        body_text = re.sub(r"^\[\d+\] ", "", text(div))
        if fid in DROP_NOTES:
            assert body_text.startswith(DROP_NOTES[fid]), (fid, body_text[:60])
            remove(div)
            dropped += 1
        else:
            blk = block_of(a)
            assert local(blk) == "p", (fid, local(blk))
            for lab in div.xpath(".//h:a[starts-with(@id, 'Footnote_')] | .//h:a[h:span[@class='label']]",
                                 namespaces={"h": XHTML}):
                remove(lab)
            ps = div.xpath("./h:p", namespaces={"h": XHTML})
            assert ps and len(ps) == len(div), fid
            ps[0].text = (ps[0].text or "").lstrip()
            anchor = after.get(blk, blk)
            for p in ps:
                anchor.addnext(p)
                anchor = p
            after[blk] = anchor
            remove(div)
            kept += 1
        remove(a)
    for t in targets:
        remove(t)
    assert not notes and (kept, dropped) == (54, 14), (kept, dropped, list(notes))
    for p in pages:
        t = text(p.body())
        assert not re.search(r"\[\d+\]", t), p.name

    # Ovid epigraph and Appendix heading (their markers are gone now)
    ep = epi["ep"]
    assert text(ep) == "Barbaras his ego sum, qui non intelligor illis.—OVID.", text(ep)
    set_text(ep, "Barbarus hic ego sum, qui non intelligor illis. Ovid.")
    h = by_id(book, 73)
    assert text(h) == "APPENDIX", text(h)
    set_text(h, "Appendix")

    # ---- text fixes -----------------------------------------------------------------------
    for pat, repl, n in TYPOS:
        k = fix_text(pages, pat, repl)
        assert k == n, f"{pat!r}: {k} replacements, expected {n}"
    k = sum(sub(p.body(), "æ", "ae") + sub(p.body(), "Æ", "Ae") for p in pages)
    assert k == 34, k
    for p in pages:
        t = text(p.body())
        assert not re.search("[æÆ]", t), p.name
        assert not re.search(r"[Ͱ-Ͽἀ-῿]", t), p.name     # no Greek left

    # ---- licence page ------------------------------------------------------------------------
    lic = book.page(f"{PFX}5.htm")
    assert lic.xpath("//*[@id='pg-footer']")
    book.drop_page(f"{PFX}5.htm")

    # ---- table of contents ------------------------------------------------------------------
    titles = {n: None for n in (0, 1, 2, 4, 5, 6, 8, 9, 10, 20, 33, 52, 63, 68)}
    titles[3] = "Introduction"
    titles[7] = "The Social Contract: Foreword"
    for bk, ids in BOOKS.items():
        for i, n in enumerate(ids):
            titles[n] = None                       # filled from the TOC text below
    titles.update({
        62: f"{ARTS}: Preface", 64: f"{ARTS}: Introduction",
        65: f"{ARTS}: The First Part", 66: f"{ARTS}: The Second Part",
        67: f"{INEQ}: Dedication", 69: f"{INEQ}: Preface", 70: f"{INEQ}: Introduction",
        71: f"{INEQ}: The First Part", 72: f"{INEQ}: The Second Part", 73: f"{INEQ}: Appendix",
        74: "Discourse on Political Economy",
    })
    chapter_of = {n: (bk, ROMAN[i]) for bk, ids in BOOKS.items() for i, n in enumerate(ids)}
    seen = set()

    def retitle(src, t):
        frag = src.split("#")[-1]
        m = re.fullmatch(r"pgepubid(\d{5})", frag)
        if not m:
            assert "GUTENBERG" in (t or "").upper(), f"unexpected TOC entry {src} {t!r}"
            return t
        n = int(m.group(1))
        assert n in titles, (n, t)
        seen.add(n)
        if n in chapter_of:
            bk, ch = chapter_of[n]
            name = tc(t)
            if name == "The Same (Continued)":
                name = "How the Sovereign Authority Maintains Itself (Continued)"
            return f"Book {bk}, Chapter {ch}: {name}"
        return titles[n]
    book._edit_toc(retitle)                        # like book.retitle, but keyed on the anchor
    assert seen == set(titles), set(titles) - seen
    book.set_meta(title="The Social Contract and Discourses", author="Jean-Jacques Rousseau")
