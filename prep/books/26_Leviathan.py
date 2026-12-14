"""Leviathan — Thomas Hobbes, 1651 (Project Gutenberg #3207, Edward White and David Widger).

What this does (see POLICY.md):
  * Opening: the PG title page h-0 (PG header, "LEVIATHAN / By Thomas Hobbes / 1651", the 1651
    title-page and imprint lines "Printed for Andrew Crooke, at the Green Dragon...", and the
    transcriber's notes on the e-text) is emptied and replaced by one opening paragraph; its first
    TOC entry becomes "Dedication". Hobbes's dedicatory letter to Francis Godolphin (h-1, no TOC
    entry of its own) is kept and moved into that page, because Maniac folds a chapter holding only
    the opening line into the next one; h-1 is then dropped from the spine. The letter's all-caps lines are put in normal case
    ("To my most honor'd friend, Mr. Francis Godolphin of Godolphin.", "Honor'd Sir.",
    "Paris, Aprill 15/25, 1651.").
  * Drops the Contents page (h-2, a list of every chapter and margin note) and the PG licence (h-51).
  * Margin notes: the 1651 edition has running subject notes in the margin; the e-text prints them
    as headings (671 h3 elements, each also a TOC entry, which made 691 "chapters"), as 9 headings
    set as plain paragraphs ("A Person What", "Sinne What", "Of Sea And Land"...), and, in the
    catalogue of passions in Chapter VI, as 35 prefixes before an em dash ("Anger— Sudden Courage,
    ANGER."). All are removed, from the text and from the TOC. One margin heading had swallowed the
    first words of a sentence ("... Of Nature Secondly, by false"): "Secondly, by false" is put back
    in front of "Teachers, that either mis-interpret ...". A further 22 notes (listed in GLUED) are
    printed at the start of a paragraph and run straight into Hobbes's sentence ("Adhaerence To
    Private Men, From Ignorance Of The Causes Of Peace Ignorance of remote causes, disposeth men...",
    "Whether Christian, Having thus shewn...", the tail of the h3 note "Obedience To God And To The
    Civill Soveraign Not Inconsistent"); each note is cut and the paragraph starts with Hobbes's words.
  * Chapter XLVII, printed as a margin-style h3 inside the Chapter XLVI file, becomes a real
    chapter heading (h2) with its own TOC entry.
  * Chapter IX: Hobbes's tree diagram of the sciences ("the following Table", a <pre> outline
    "I. Science ... A. ... 1. ... a) ... 1] ...") is removed: as a table it cannot be read aloud. Hobbes's
    sentence that introduces it ("as I have divided them in the following Table.") is his own and
    stays, so the chapter ends by pointing to a table the listener does not hear; the listener note
    says the table is left out.
  * Paragraphs split mid-sentence where a margin note stood are rejoined (6: "And therefore" /
    "Therefore," / "It followeth therefore, that" + the next paragraph, whose first word is put in
    lower case); four paragraphs that lost their closing full stop get it back.
  * All-caps: Hobbes's capitals for defined terms and emphasis ("is called APPETITE, or DESIRE",
    "that great LEVIATHAN", "JESUS IS THE CHRIST") are written with a capital initial only, as the
    e-text writes his italics ("Appetite", "Leviathan", "Jesus is the Christ"); small words inside a
    capitalised run go to lower case. "FINIS" -> "Finis".
  * Headings: "CHAPTER II. OF IMAGINATION" -> "Chapter II: Of Imagination", "PART I. OF MAN" ->
    "Part I: Of Man", "THE INTRODUCTION" -> "The Introduction", "A REVIEW, AND CONCLUSION" ->
    "A Review, and Conclusion"; "KINDOME" (Part IV heading) -> "Kingdome", as in the text.
  * Ordinals written "the 14. Chapter" (the voice says "fourteen", and the player breaks the sentence
    at the full stop) become "the 14th Chapter", etc. (20 places, listed in ORDINALS).
  * Small fixes: "[of]" (editor's supplied word) and "[chapt. 16.]" lose their brackets
    ("chapter 16"); "4.1.&C" -> "4.1. et cetera"; "1,et cetera" -> "1, et cetera";
    "&c" without a full stop (7: "Hope, Feare, &c, and", "(1 Epist, 4. 2, &c)") and "things, &C.”" ->
    "et cetera" (the generic fix only catches "&c."); "Marke 13..26." -> "13.26."; spacing in
    "Species(in", "lose( for", "1,2,3,4,5 )", "onely )"; "Josh. 8. 29. 13. 13. 14. 14. 15. 63." ->
    "Josh. 8.29, 13.13, 14.14, 15.63."; "Henry 8." -> "Henry the 8th"; "Qu. Elizabeth" -> "Queen
    Elizabeth"; "Marcus Brutes" -> "Brutus"; the Virgil
    quotation (Chapter XXXVIII) "tantem" -> "tantum" and its ligatures/accents written plainly.
  * "St. Paul", "S. Peter" etc. (195) -> "Saint Paul", "Saint Peter": the player ended the sentence
    at the abbreviation's full stop, and a voice may read "St." as "street".
  * Chapter titles: Dedication, Introduction, Chapter I: Of Sense ... Chapter XLVII, A Review, and
    Conclusion. The four Part headings stay in the text at the start of Chapters I, XVII, XXXII and
    XLIV. Titles longer than the player's 110 characters are shortened in the TOC only.
  Kept on purpose: Hobbes's spelling and capitalisation; his Latin phrases and the Virgil couplet;
  the Greek words the transcriber already wrote in Latin letters; the Scripture and other
  references in parentheses ("(Exod. 20. 19)"); the transcriber moved Hobbes's marginal references
  next to the quotations and also left Hobbes's own in-text references, and the two cannot be told
  apart in this e-text, so all are kept; Hobbes's own numbering in the text ("First,", "1. The
  Legislator ...").
"""
import re
from lxml import etree
from epubtools import XHTML, local, remove, set_text, sub, text, titlecase

OPENING = "Leviathan, or the Matter, Forme and Power of a Common-wealth Ecclesiasticall and Civill. By Thomas Hobbes."
PAGE = "3207-h-{}.htm"
BODY = list(range(3, 51))          # Introduction (h-3) ... Review and Conclusion (h-50)

# Headings printed as paragraphs, from the margin of the 1651 edition.
P_NOTES = [
    (19, "A Person What"),
    (27, "The Nourishment Of A Common-wealth Consisteth In The Commodities"),
    (27, "Of Sea And Land"),
    (30, "Sinne What"),
    (32, "Dissolution Of Common-wealths Proceedeth From Imperfect Institution"),
    (33, "Nor To Dispute The Soveraign Power"),
    (35, "The Word Of God Delivered By Prophets Is The Main Principle"),
    (35, "Of Christian Politiques"),
    (49, "No More Is Revelation Supernaturall"),
]

# Margin notes printed at the start of a paragraph of the text: (page, note). The note and the
# space after it are cut; the paragraph then starts with Hobbes's own sentence.
GLUED = [
    (14, "Confidence In Others From Ignorance Of The Marks Of Wisdome and Kindnesse"),
    (14, "Adhaerence To Custome, From Ignorance Of The Nature Of Right And Wrong"),
    (14, "Adhaerence To Private Men, From Ignorance Of The Causes Of Peace"),
    (15, "The Naturall Cause Of Religion, The Anxiety Of The Time To Come"),
    (15, "The Designes Of The Authors Of The Religion Of The Heathen"),
    (15, "The True Religion, And The Lawes Of Gods Kingdome The Same"),
    (17, "Signes Of Contract Are Words Both Of The Past, Present, and Future"),
    (18, "Justice And Propriety Begin With The Constitution of Common-wealth"),
    (18, "But In Effect Then Onely When There Is Security"),
    (22, "The Present Monarch Hath Right To Dispose Of The Succession"),
    (25, "When The Representative Is One Man, If He Borrow Mony, Or Owe It, By Contract; He Is Lyable Onely, The Members Not"),
    (25, "Sometimes Lawful; But Against Soveraign Power Never"),
    (34, "A Twofold Kingdome Of God, Naturall And Prophetique"),
    (34, "The Right Of Gods Soveraignty Is Derived From His Omnipotence"),
    (39, "To Prophets Of Perpetuall Calling, And Supreme, God Spake In The Old Testament From The Mercy Seat, In A Manner Not Expressed In The Scripture."),
    (39, "To Prophets Of Perpetuall Calling, But Subordinate, God Spake By The Spirit."),
    (45, "The New Testament Began To Be Canonicall Under Christian Soveraigns"),
    (45, "The Ministers Of The Gospel Lived On The Benevolence Of Their Flocks"),
    (45, "The Question Of Superiority Between The Pope And Other Bishops"),
    (46, "The Onely Necessary Article Of Christian Faith,"),
    (46, "Whether Christian,"),
    (47, "That The Kingdome Of Christ Began At The Resurrection"),
]

# Paragraphs split mid-sentence (where a margin note stood): (page, end of first paragraph,
# start of the next one). The next paragraph is appended, its first word in lower case.
JOINS = [
    (8, "into assertions. And therefore", "The second cause of Absurd assertions"),
    (21, "for the recovery of the same. And therefore,", "Sixtly, it is annexed"),
    (24, "a mans own body, are voyd. Therefore,", "If the Soveraign command a man"),
    (24, "It followeth therefore, that", "No man is bound by the words"),
    (25, "the Letters themselves are silent. And therefore", "In a Body Politique, if the"),
    (30, "is most sensible. And therefore", "To kill against the Law, is a greater"),
]
KEEP_CAPITAL = {"Sixtly"}

# Paragraphs that lost their final full stop.
STOPS = [
    (9, "Magnanimity in the use of Riches, LIBERALITY"),
    (14, "for Eloquence seemeth wisdome, both to themselves and others"),
    (15, "they are thought to do for their own sakes, and not for love of others"),
    (39, "them that celebrated the honour of God in Verse"),
]

# "the 14. Chapter" -> "the 14th Chapter": (page, regex, replacement), each matching once.
ORDINALS = [
    (11, r"to the 70\. Elders", "to the 70 Elders"),
    (24, r"in the 14\. Chapter", "in the 14th Chapter"),
    (25, r"in the 5\. last preceding", "in the 5 last preceding"),
    (34, r"in the 14\. and 15\. Chapters", "in the 14th and 15th Chapters"),
    (36, r"in the 364\. yeer", "in the 364th yeer"),
    (39, r"in the 12\. chapter of this", "in the 12th chapter of this"),
    (41, r"in his 2\. Epistle, 3\. Chapter, and 7\. verse", "in his 2nd Epistle, 3rd Chapter, and 7th verse"),
    (41, r"in the 35\. chapter of this", "in the 35th chapter of this"),
    (41, r"in the 20\. Chapter, at the 14\. verse", "in the 20th Chapter, at the 14th verse"),
    (43, r"in the 27\. and 28\. verses", "in the 27th and 28th verses"),
    (45, r"in the 5\. ver\.\)", "in the 5th verse)"),
    (45, r"at the 12\. Cha\. and", "at the 12th Chapter and"),
    (47, r"before, in the 35\. Chapter\.", "before, in the 35th Chapter."),
    (47, r"at large in the 35\. Chapter;", "at large in the 35th Chapter;"),
    (47, r"in the 38\. Chapter\.", "in the 38th Chapter."),
    (47, r"the words of the 91\. Psalm", "the words of the 91st Psalm"),
    (48, r"in the 12\. Chapter of this", "in the 12th Chapter of this"),
    (50, r"in the 15\. Chapter, I would", "in the 15th Chapter, I would"),
    (50, r"in the end of the 21\. Chapter;", "in the end of the 21st Chapter;"),
    (41, r"The whole 14\. Chapter of Job", "The whole 14th Chapter of Job"),
]

# Typing errors and stray characters: (page, regex, replacement), each matching once.
FIXES = [
    (4, r"Species\(in English\)", "Species (in English)"),
    (5, r"wee lose\( for example\)", "wee lose (for example)"),
    (5, r"Marcus Brutes,", "Marcus Brutus,"),
    (35, r"1,2,3,4,5 \)", "1,2,3,4,5)"),
    (39, r"\(1 John 4\.1\.&C\)", "(1 John 4.1. et cetera)"),
    (39, r"\(Deut\. 13\. 1,et cetera\)", "(Deut. 13. 1, et cetera)"),     # after the generic "&c." fix
    (41, r"Bis patet in præceps, tantem tendítque", "Bis patet in praeceps, tantum tenditque"),
    (41, r"ad æthereum", "ad aethereum"),
    (44, r"Marke 13\.\.26\.", "Marke 13.26."),
    (45, r"\(as I have shewn before, \[chapt\.\s+16\.\]\.\)", "(as I have shewn before, chapter 16.)"),
    (45, r"to God onely \)", "to God onely)"),
    (50, r"safety\s+\[of\] a Common-wealth", "safety of a Common-wealth"),
    (36, r"as Josh\. 8\. 29\. 13\. 13\. 14\. 14\. 15\. 63\.", "as Josh. 8.29, 13.13, 14.14, 15.63."),
    (49, r"for Henry 8\. by his", "for Henry the 8th by his"),
    (49, r"nor for Qu\. Elizabeth", "nor for Queen Elizabeth"),
    # "&c" without its full stop, and "&C.", which the generic "&c." fix does not catch
    (3, r"Hope, Feare, &c, and upon", "Hope, Feare, et cetera, and upon"),
    (3, r"Desire, Feare, Hope, &c; not", "Desire, Feare, Hope, et cetera; not"),
    (3, r"Desired, Feared, Hoped, &c: for", "Desired, Feared, Hoped, et cetera: for"),
    (7, r"for Being Hot, &c; and", "for Being Hot, et cetera; and"),
    (9, r"Nutrition, Excretion, &c; to", "Nutrition, Excretion, et cetera; to"),
    (9, r"to the Nostrill, Odour, &c: so", "to the Nostrill, Odour, et cetera: so"),
    (39, r"\(1 Epist, 4\. 2, &c\)", "(1 Epist, 4. 2, et cetera)"),
    (45, r"these necessary things, &C\.”", "these necessary things, et cetera.”"),
]

DEDICATION = [
    ("TO MY MOST HONOR’D FRIEND Mr. FRANCIS GODOLPHIN of GODOLPHIN",
     "To my most honor’d friend, Mr. Francis Godolphin of Godolphin."),
    ("HONOR’D SIR.", "Honor’d Sir."),
    ("Paris APRILL 15/25 1651.", "Paris, Aprill 15/25, 1651."),
]

# Maniac cuts TOC titles at 110 characters; these get a shorter TOC title (the text keeps the heading).
XLVII = "CHAPTER XLVII. OF THE BENEFIT THAT PROCEEDETH FROM SUCH DARKNESSE, AND TO WHOM IT ACCREWETH"
SHORT_TOC = {
    "VI": "Chapter VI: Of the Interiour Beginnings of Voluntary Motions, Commonly Called the Passions",
    "XIX": "Chapter XIX: Of the Severall Kinds of Common-wealth by Institution, and of Succession",
    "XXXIII": "Chapter XXXIII: Of the Number, Antiquity, Scope, Authority, and Interpreters of the Books of Holy Scripture",
    "XXXVIII": "Chapter XXXVIII: Of the Signification in Scripture of Eternall Life, Hell, Salvation, the World to Come",
    "XL": "Chapter XL: Of the Rights of the Kingdome of God, in Abraham, Moses, High Priests, and the Kings of Judah",
}

CAPS = re.compile(r"\b[A-Z][A-Z’'-]*[A-Z]\b")
SMALL = {"of", "the", "to", "is", "and", "or", "a", "an", "in", "by", "for"}


def tc(s):
    """'OF THE CAUSES, GENERATION ... OF A COMMON-WEALTH' -> 'Of the Causes, Generation ... of a Common-wealth'."""
    s = titlecase(re.sub(r"\s+", " ", s).strip().lower())
    return s.replace("Common-Wealth", "Common-wealth")


def chapter_title(raw):
    m = re.fullmatch(r"CHAPTER ([IVXL]+)\.\s+(.+?)\.?", raw.strip())
    assert m, raw
    return m.group(1), f"Chapter {m.group(1)}: {tc(m.group(2))}"


def decap(s):
    """Write every all-caps word with a capital initial only; small words inside a run go lower case."""
    def word(m):
        w = m.group(0)
        before = s[:m.start()]
        start = not before.strip() or re.search(r"[.?!:“\"]\s*$", before)
        if w.lower() in SMALL and not start:
            return w.lower()
        return w[0] + w[1:].lower()
    return CAPS.sub(word, s)


def P(s, id=None):
    el = etree.Element(f"{{{XHTML}}}p")
    el.text = s
    if id:
        el.set("id", id)
    el.tail = "\n"
    return el


def rep(page, pattern, repl, count=1):
    """Regex-replace in the page text; a space in the pattern matches any run of whitespace."""
    k = sub(page.body(), pattern.replace(" ", r"\s+"), repl)
    assert k == count, (page.name, pattern, k)


def paras(page):
    return [p for p in page.all("p")]


def one_para(page, pred, what):
    hits = [p for p in paras(page) if pred(text(p))]
    assert len(hits) == 1, (page.name, what, len(hits))
    return hits[0]


def fix(book):
    pg = {i: book.page(PAGE.format(i)) for i in range(0, 52)}

    # ---- title page, contents, licence ----------------------------------------------------
    h0 = pg[0]
    assert h0.xpath("//*[@id='pg-header']") and h0.all("div", cls="mynote"), "h-0 is not the PG title page"
    h1 = h0.xpath("//h:h1[@id='pgepubid00000']")
    assert len(h1) == 1 and text(h1[0]) == "LEVIATHAN"
    body0 = h0.body()
    for el in list(body0):
        body0.remove(el)
    body0.text = "\n"
    body0.append(P(OPENING, id="pgepubid00000"))
    assert [text(h) for h in pg[2].all("h2")] == ["Contents"]
    book.drop_page(PAGE.format(2))
    assert pg[51].xpath("//*[@id='pg-footer-heading']")
    book.drop_page(PAGE.format(51))

    # ---- dedication -------------------------------------------------------------------------
    for old, new in DEDICATION:
        set_text(one_para(pg[1], lambda t, o=old: t == o, old), new)

    # ---- margin notes -----------------------------------------------------------------------
    xlvii = None
    removed = 0
    for i in BODY:
        for h in pg[i].all("h3"):
            t = text(h)
            if t.startswith("CHAPTER XLVII."):
                assert i == 49 and xlvii is None
                xlvii = h
                continue
            if t == "False Teachers Mis-interpreting The Law Of Nature Secondly, by false":
                nxt = h.getnext()
                assert local(nxt) == "p" and len(nxt) == 0 and nxt.text.strip().startswith("Teachers, that either")
                nxt.text = "Secondly, by false " + nxt.text.strip()
            remove(h)
            removed += 1
    assert removed == 671, removed
    for i, t in P_NOTES:
        remove(one_para(pg[i], lambda x, t=t: x == t, t))
    for i, note in GLUED:
        pat = re.compile(r"^\s*" + r"\s+".join(map(re.escape, note.split())) + r"\s+")
        hits = [p for p in paras(pg[i]) if p.text and pat.search(p.text)]
        assert len(hits) == 1 and len(hits[0]) == 0, (i, note, len(hits))
        hits[0].text = pat.sub("", hits[0].text, count=1)
    # Chapter VI: "Anger— Sudden Courage, ANGER." -> "Sudden Courage, ANGER."
    k = 0
    for p in paras(pg[9]):
        if "—" in (p.text or ""):
            assert len(p) == 0
            new, n = re.subn(r"^\s*[^—]{1,60}—\s*", "", p.text)
            assert n == 1, p.text
            p.text = new
            k += 1
    assert k == 35, k

    # ---- Chapter XLVII heading ----------------------------------------------------------------
    assert xlvii is not None
    xlvii.tag = f"{{{XHTML}}}h2"

    # ---- Chapter IX table of the sciences -----------------------------------------------------
    pre = pg[12].all("pre")
    assert len(pre) == 1 and text(pre[0]).startswith("I. Science, that is, Knowledge of Consequences")
    remove(pre[0])

    # ---- split paragraphs and lost full stops -------------------------------------------------
    for i, end, start in JOINS:
        a = one_para(pg[i], lambda t, e=end: t.endswith(e), end)
        b = a.getnext()
        assert local(b) == "p" and len(a) == 0 and len(b) == 0 and text(b).startswith(start), (i, end, text(b)[:40])
        first, rest = b.text.strip().split(" ", 1)
        if first.rstrip(",") not in KEEP_CAPITAL:
            first = first[0].lower() + first[1:]
        a.text = a.text.rstrip() + " " + first + " " + rest
        remove(b)
    for i, end in STOPS:
        p = one_para(pg[i], lambda t, e=end: t.endswith(e), end)
        assert len(p) == 0
        p.text = p.text.rstrip() + "."

    # ---- text fixes ---------------------------------------------------------------------------
    for i, pat, new in ORDINALS + FIXES:
        rep(pg[i], pat, new)

    # ---- "St. Paul", "S. Peter" -> "Saint Paul", "Saint Peter" (the player otherwise ends the
    # sentence at the abbreviation's full stop, and voices may read "St." as "street")
    k = sum(sub(pg[i].body(), r"\bSt?\.\s+(?=[A-Z][a-z])", "Saint ") for i in BODY)
    assert k == 195, k

    # ---- all-caps words in the text -----------------------------------------------------------
    k = 0
    for i in [1] + BODY:
        for p in paras(pg[i]):
            assert all(local(c) == "br" for c in p), (i, text(p)[:60])
            if p.text and CAPS.search(p.text):
                k += len(CAPS.findall(p.text))
                p.text = decap(p.text)
            for c in p:
                if c.tail and CAPS.search(c.tail):
                    k += len(CAPS.findall(c.tail))
                    c.tail = decap(c.tail)
    assert k == 248, k

    # ---- headings and TOC ---------------------------------------------------------------------
    toc = {}
    for i in BODY:
        for h in pg[i].all("h2"):
            t = text(h)
            if t == "THE INTRODUCTION":
                set_text(h, "The Introduction")
            elif t == "A REVIEW, AND CONCLUSION":
                set_text(h, "A Review, and Conclusion")
            elif t.startswith("PART"):
                m = re.fullmatch(r"PART ([IV]+)\. (.+)", t)
                assert m, t
                set_text(h, f"Part {m.group(1)}: {tc(m.group(2).replace('KINDOME', 'KINGDOME'))}")
            else:
                num, title = chapter_title(t)
                set_text(h, title)
                toc[t] = SHORT_TOC.get(num, title)
                assert len(toc[t]) <= 110, toc[t]
    assert len(toc) == 47 and XLVII in toc, len(toc)

    parts = {"PART I. OF MAN": "CHAPTER I. OF SENSE",
             "PART II. OF COMMON-WEALTH": "CHAPTER XVII. OF THE CAUSES, GENERATION, AND DEFINITION OF A COMMON-WEALTH",
             "PART III. OF A CHRISTIAN COMMON-WEALTH": "CHAPTER XXXII. OF THE PRINCIPLES OF CHRISTIAN POLITIQUES",
             "PART IV. OF THE KINDOME OF DARKNESSE": "CHAPTER XLIV. OF SPIRITUALL DARKNESSE FROM MISINTERPRETATION OF SCRIPTURE"}
    first_of_part = set(parts.values())
    seen = {"kept": 0, "dropped": 0}

    def retitle(t):
        t = re.sub(r"\s+", " ", t or "").strip()
        if t == "LEVIATHAN":
            new = "Dedication"
        elif t == "THE INTRODUCTION":
            new = "Introduction"
        elif t == "A REVIEW, AND CONCLUSION":
            new = "A Review, and Conclusion"
        elif t.startswith("CHAPTER XLVII. OF THE BENEFIT THAT PROCEEDETH FROM SUCH DARKNESSE"):
            new = toc[XLVII]             # the TOC entry also holds the margin note after the heading
        elif t in parts:
            new = toc[parts[t]]          # the Part entry opens the file; it carries the chapter
        elif t in toc and t not in first_of_part:
            new = toc[t]
        else:
            seen["dropped"] += 1
            return None
        seen["kept"] += 1
        return new
    book.retitle(retitle)
    assert seen["kept"] == 2 * 50, seen        # nav and NCX: Dedication, Introduction, 47 chapters, Review

    # ---- dedication joins the opening page ----------------------------------------------------
    # h-0 (now just the opening line) has the "Dedication" TOC entry; h-1 has none. Maniac folds a
    # chapter this short into the next one, so the letter is moved into h-0 and h-1 dropped.
    div = pg[1].body().xpath("./h:div", namespaces={"h": XHTML})
    assert len(div) == 1 and text(div[0]).startswith("To my most honor’d friend")
    body0.append(div[0])
    book.drop_page(PAGE.format(1))

    book.set_meta(title="Leviathan", author="Thomas Hobbes")
