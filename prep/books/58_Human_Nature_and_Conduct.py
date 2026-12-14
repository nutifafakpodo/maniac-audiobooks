"""Human Nature and Conduct: An Introduction to Social Psychology -- John Dewey (Henry Holt, New
York, 1922; 1923 printing; Project Gutenberg #41386) -- cleaning rules.

Spine: wrap0000 (cover), h-0 (PG header, transcriber's note, title page, imprint, Preface, CONTENTS,
Introduction, Part One, Part Two I-IV), h-1 (Part Two V-VII, Part Three), h-2 (Part Four, INDEX,
the heading "FOOTNOTES:"), h-3 (the nine footnotes and the transcriber's list of CORRECTIONS),
h-4 (PG licence).

What this does (see POLICY.md):
  * Opening: deletes the PG header box and everything before the Preface: the transcriber's note
    ("All corrections are underlined with a dotted line ..."), the title page "HUMAN NATURE / AND
    CONDUCT / An Introduction to Social Psychology / BY / JOHN DEWEY / NEW YORK / HENRY HOLT AND
    COMPANY / 1922", the copyright line, the six "First Printing, Jan., 1922" ... "Sixth Printing,
    April, 1923" lines and the printer's imprint "PRINTED IN THE U. S. A. BY The Quinn & Boden
    Company BOOK MANUFACTURERS RAHWAY NEW JERSEY" (all read before as chapter 1). One opening
    paragraph takes their place and the title page's TOC anchor (Pgi):
    "Human Nature and Conduct: An Introduction to Social Psychology. By John Dewey."
  * Dewey's own Preface is kept; its heading "PREFACE" becomes "Preface". His signature "J. D.",
    set in a span at the end of the last paragraph (read "a social environment.J. D."), becomes
    its own paragraph before the dateline "February, 1921".
  * CONTENTS dropped: the section titles with their page numbers ("Section IV: Impulse and Conflict
    of Habits 125") and the synopses ("Habits the inert factor; modification of impulses; ..."),
    read before at the end of chapter 1. The section titles are used for the chapter titles and
    headings (below).
  * Headings: the part headings "PART ONE / THE PLACE OF HABIT IN CONDUCT" ... "PART FOUR /
    CONCLUSION" become "Part One: The Place of Habit in Conduct" ... "Part Four: Conclusion";
    "INTRODUCTION" becomes "Introduction". The section headings were bare numerals "I", "II", ...
    (a lone "I" is read as the pronoun); each becomes "Section I: Habits as Social Functions" etc.,
    with the title Dewey gives the section in his Contents (asserted against the Contents).
  * Footnotes: Dewey's nine notes sat in h-3 (not read before), and their markers "[1]" ... "[9]"
    made the narrator read a stray "[" at the end of two paragraphs ("a law unto itself.[",
    "at the point of consumption.["). All nine markers (a.fnanchor) are deleted. The notes are
    Dewey's own and mostly explain or credit what the text says, so (as in the Talks to Teachers,
    Group Psychology and On Liberty modules) each kept note becomes a plain paragraph straight after
    the paragraph that carries its marker:
      1  "I refer to Alexander, 'Man's Supreme Inheritance.'" (names the "friend" of Part One II)
      2  "The technique of this process is stated in the book of Mr. Alexander ..."
      3  "Mob psychology comes under the same principles, ..." (long explanatory note)
      5  "The use of the words instinct and impulse as practical equivalents is intentional, ..."
      6  "I owe the suggestion of this mode of interpreting the hedonistic calculus of
         utilitarianism to Dr. Wesley Mitchell." -- its citations "See his articles in Journal of
         Political Economy, vol. 18. Compare also his article in Political Science Quarterly,
         vol. 33." are cut.
      7  "So far as I am aware Dr. H. W. Stuart was the first to point out ..."
      8  "Among contemporary moralists, Mr. G. E. Moore may be cited as almost alone ..."
      9  "Acknowledgment is due 'The Social Interpretation of History' by Maurice Williams."
    Dropped: note 4, the bare title '"The Origin and Development of Moral Ideas."' of the
    Westermarck book the sentence already describes.
  * End: the INDEX (h-2, from its heading to the end, with the empty "FOOTNOTES:" heading) is
    deleted; page h-3 (footnotes, now used above, and the transcriber's CORRECTIONS table) and
    h-4 (PG licence) are dropped.
  * Text fixes: "A similar devision in activities" -> "division" (Part Three IV); "idlers or
    gamblers or rouès" -> "roués" (Part One II); 'These "infantalisms"' -> '"infantilisms"'
    (Part Two II); ligature "formulæ" -> "formulae" (Part One IV).
  * Chapter titles: Preface; Introduction; "Part One, Section I: Habits as Social Functions" ...
    "Part Four, Section IV: Morality Is Social" (26 sections). Each part's TOC entry takes the place
    of its Section I entry, so the part heading (and Part Four's short opening paragraph) is read at
    the start of that chapter; Dewey's "Morals are Human" and "What is Freedom?" are written "Morals
    Are Human" and "What Is Freedom?" in the titles to match "Morality Is Social". The TOC entries
    for the Index and the licence are removed.
Kept on purpose: Dewey's own enumeration "(i)", "(ii)", "(iii)" in Part Four III; Latin and French
tags ("ad lib.", "ipse dixitism", "laissez faire", "cherchez la femme", "élan vital", "rôle");
"Jack Horner, Esq."; period spellings ("Hindoos", "Tolstoi", "practising"); the transcriber's
corrections already made in the text (they are underlined in the e-text but read as plain words).
"""
import re
from lxml import etree
from epubtools import XHTML, local, remove, set_text, sub, text

PFX = "8745709360904037334_41386-h-"
OPENING = "Human Nature and Conduct: An Introduction to Social Psychology. By John Dewey."

PARTS = {   # h2 id -> (old heading, new heading, [section titles from the Contents])
    "pgepubid00001": ("PART ONE THE PLACE OF HABIT IN CONDUCT", "Part One: The Place of Habit in Conduct", [
        "Habits as Social Functions", "Habits and Will", "Character and Conduct", "Custom and Habit",
        "Custom and Morality", "Habit and Social Psychology"]),
    "pgepubid00008": ("PART TWO THE PLACE OF IMPULSE IN CONDUCT", "Part Two: The Place of Impulse in Conduct", [
        "Impulses and Change of Habits", "Plasticity of Impulse", "Changing Human Nature",
        "Impulse and Conflict of Habits", "Classification of Instincts", "No Separate Instincts",
        "Impulse and Thought"]),
    "pgepubid00016": ("PART THREE THE PLACE OF INTELLIGENCE IN CONDUCT", "Part Three: The Place of Intelligence in Conduct", [
        "Habit and Intelligence", "The Psychology of Thinking", "The Nature of Deliberation",
        "Deliberation and Calculation", "The Uniqueness of Good", "The Nature of Aims",
        "The Nature of Principles", "Desire and Intelligence", "The Present and Future"]),
    "pgepubid00026": ("PART FOUR CONCLUSION", "Part Four: Conclusion", [
        "The Good of Activity", "Morals are Human", "What is Freedom?", "Morality Is Social"]),
}
PART_NAMES = ["One", "Two", "Three", "Four"]
ROMAN = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX"]
TITLE_FIX = {"Morals are Human": "Morals Are Human", "What is Freedom?": "What Is Freedom?"}

# Footnotes: number -> start of the note (after its label); None = dropped.
NOTES = {
    1: "I refer to Alexander, \"Man's Supreme Inheritance.\"",
    2: "The technique of this process is stated in the book of Mr. Alexander",
    3: "Mob psychology comes under the same principles, but in a negative aspect.",
    4: None,
    5: "The use of the words instinct and impulse as practical equivalents is intentional,",
    6: "I owe the suggestion of this mode of interpreting the hedonistic calculus",
    7: "So far as I am aware Dr. H. W. Stuart was the first to point out",
    8: "Among contemporary moralists, Mr. G. E. Moore may be cited as almost alone",
    9: "Acknowledgment is due \"The Social Interpretation of History\" by Maurice Williams.",
}
NOTE4 = "\"The Origin and Development of Moral Ideas.\""
NOTE6_KEEP = ("I owe the suggestion of this mode of interpreting the hedonistic calculus of utilitarianism "
              "to Dr. Wesley Mitchell.")
NOTE6 = (NOTE6_KEEP + " See his articles in Journal of Political Economy, vol. 18. Compare also his article "
         "in Political Science Quarterly, vol. 33.")

# (page, pattern, replacement, expected count)
TEXT = [
    (1, r"A similar devision in activities", "A similar division in activities", 1),
    (0, r"idlers or gamblers or rouès\.", "idlers or gamblers or roués.", 1),
    (0, r"These \"infantalisms\"", "These \"infantilisms\"", 1),
    (0, r"\bformulæ\b", "formulae", 1),
]


def one(page, q):
    r = page.xpath(q)
    assert len(r) == 1, f"{page.name}: {q} found {len(r)}"
    return r[0]


def para(s, id=None):
    p = etree.Element(f"{{{XHTML}}}p")
    p.text = s
    if id:
        p.set("id", id)
    p.tail = "\n"
    return p


def remove_run(first, stop):
    """Remove first and its following siblings up to (not including) stop; return their text."""
    assert first.getparent() is stop.getparent()
    gone, el = [], first
    while el is not stop:
        nxt = el.getnext()
        gone.append(text(el))
        remove(el)
        el = nxt
    return " ".join(t for t in gone if t)


def fix(book):
    pg = {n: book.page(f"{PFX}{n}.htm") for n in range(5)}
    p0 = pg[0]

    # ---------- Opening: PG header, transcriber's note, title page, imprint ----------
    hdr = one(p0, "//*[@id='pg-header']")
    assert text(hdr).startswith("The Project Gutenberg eBook of Human Nature and Conduct")
    remove(hdr)
    pref_mark = one(p0, "//h:span[@id='Pgiii']")
    pref = pref_mark.getparent()
    assert local(pref) == "p" and text(pref) == "PREFACE"
    body = p0.body()
    assert pref.getparent() is body
    gone = remove_run(body[0], pref)
    assert gone.startswith("TRANSCRIBER'S NOTE: All corrections are underlined with a dotted line."), gone[:100]
    assert ("HUMAN NATURE AND CONDUCT An Introduction to Social Psychology BY JOHN DEWEY NEW YORK HENRY "
            "HOLT AND COMPANY 1922 Copyright, 1922, BY HENRY HOLT AND COMPANY First Printing, Jan., 1922") in gone, gone
    assert gone.endswith("Sixth Printing, April, 1923 PRINTED IN THE U. S. A. BY The Quinn & Boden Company "
                         "BOOK MANUFACTURERS RAHWAY NEW JERSEY"), gone[-150:]
    pref.addprevious(para(OPENING, "Pgi"))     # the title page's TOC entry (now "Preface") starts here
    set_text(one(p0, "//h:p[h:span[@id='Pgiii']]/h:span[@class='xhtml_big']"), "Preface")

    # ---------- Preface signature ----------
    sig = one(p0, "//h:p/h:span[@style='margin-left: 25em;']")
    assert text(sig) == "J. D." and text(sig.getparent()).endswith("with a social environment.J. D.")
    last = sig.getparent()
    remove(sig)
    date = last.getnext()
    assert local(date) == "p" and text(date) == "February, 1921", text(date)
    date.addprevious(para("J. D."))

    # ---------- Contents ----------
    cont = one(p0, "//h:p[h:span[@id='Pgv']]")
    assert text(cont) == "CONTENTS"
    intro = one(p0, "//h:h2[@id='pgepubid00000']")
    toc_sections = [text(s) for s in p0.xpath("//h:ul[@class='TOC']/h:li/h:span[@class='smcap']")]
    gone = remove_run(cont, intro)
    assert gone.startswith("CONTENTS PAGE INTRODUCTION 1 Contempt for human nature;"), gone[:100]
    assert gone.endswith("the community as religious symbol."), gone[-80:]
    want = [f"Section {ROMAN[i]}: {t}" for _, _, ts in PARTS.values() for i, t in enumerate(ts)]
    assert toc_sections == want, toc_sections

    # ---------- Headings ----------
    assert text(intro) == "INTRODUCTION"
    set_text(intro, "Introduction")
    toc = {"Pgi": "Preface", "pgepubid00000": "Introduction", "pgepubid00031": None}
    for k, (pid, (old, new, titles)) in enumerate(PARTS.items()):
        h = [x for n in range(3) for x in pg[n].xpath(f"//h:h2[@id='{pid}']")]
        assert len(h) == 1 and text(h[0]) == old, (pid, [text(x) for x in h])
        set_text(h[0], new)
        num = int(pid[-5:])
        for i, t in enumerate(titles):
            sid = f"pgepubid{num + 1 + i:05d}"
            s = [x for n in range(3) for x in pg[n].xpath(f"//h:h3[@id='{sid}']")]
            assert len(s) == 1 and text(s[0]) == ROMAN[i], (sid, [text(x) for x in s])
            t = TITLE_FIX.get(t, t)
            set_text(s[0], f"Section {ROMAN[i]}: {t}")
            title = f"Part {PART_NAMES[k]}, Section {ROMAN[i]}: {t}"
            if i == 0:
                toc[pid], toc[sid] = title, None
            else:
                toc[sid] = title

    # ---------- Footnotes ----------
    notes = {int(re.search(r"\d+", d.xpath(".//h:a/@id", namespaces={"h": XHTML})[0]).group()): d
             for d in pg[3].xpath("//h:div[@class='footnote']")}
    assert sorted(notes) == list(range(1, 10)), sorted(notes)
    for n, start in NOTES.items():
        hits = [(p, a) for p in (pg[0], pg[1]) for a in p.xpath(f"//h:a[@id='FNanchor_{n}_']")]
        assert len(hits) == 1 and text(hits[0][1]) == f"[{n}]", n
        a = hits[0][1]
        host = a.getparent()
        assert local(host) == "p" and local(host.getparent()) == "body", n
        remove(a)
        div = notes[n]
        assert len(div) == 1 and local(div[0]) == "p", n
        np_ = div[0]
        lab = np_[0]
        assert local(lab) == "a" and text(lab) == f"[{n}]" and lab.get("id") == f"Footnote_{n}_", n
        remove(lab)
        np_.text = (np_.text or "").lstrip()
        if start is None:
            assert n == 4 and text(np_) == NOTE4, text(np_)
            continue
        assert text(np_).startswith(start), (n, text(np_)[:80])
        assert all(local(c) in ("em", "cite") for c in np_), n
        if n == 6:                                   # cut the two journal references
            assert re.sub(r"\s+", " ", text(np_)) == NOTE6, text(np_)
            for c in list(np_):
                np_.remove(c)
            np_.text, k = re.subn(r"\s+See his articles in\s*$", "", np_.text)
            assert k == 1 and text(np_) == NOTE6_KEEP, text(np_)
        np_.tail = "\n"
        host.addnext(np_)                            # the note's <p> moves into the text page
    for n in (0, 1):
        assert not pg[n].xpath("//*[contains(@class,'fnanchor')]"), n
        assert not re.search(r"\[\d+\]", text(pg[n].body())), n

    # ---------- Index ----------
    idx = one(pg[2], "//h:h2[@id='pgepubid00031']")
    assert text(idx) == "INDEX"
    gone = []
    el = idx
    while el is not None:
        nxt = el.getnext()
        gone.append(text(el))
        remove(el)
        el = nxt
    gone = " ".join(t for t in gone if t)
    assert gone.startswith("INDEX Absentmindedness, 173 Accidents, in history, 101;"), gone[:80]
    assert gone.endswith("Williams, M., 273n FOOTNOTES:"), gone[-80:]
    hr = pg[2].body()[-1]
    if local(hr) == "hr":
        remove(hr)

    # ---------- Text fixes ----------
    for n, pat, rep, cnt in TEXT:
        got = sub(pg[n].body(), pat, rep)
        assert got == cnt, f"{pat!r}: expected {cnt}, found {got}"
    for n in range(3):
        assert not re.search("[æÆ]", text(pg[n].body())), n

    # ---------- Drop footnotes/corrections page and licence ----------
    assert text(pg[3].body()).endswith("Fantasies") or "CORRECTIONS:" in text(pg[3].body())
    assert "FULL PROJECT GUTENBERG" in text(pg[4].body())
    book.drop_page(f"{PFX}3.htm")
    book.drop_page(f"{PFX}4.htm")

    # ---------- Table of contents ----------
    done = set()

    def retitle(src, t):
        m = re.search(r"#(Pgi|pgepubid\d{5})$", src)
        if not m:
            assert re.fullmatch(r"\[pg [0-9ivx]+\]", t or ""), (src, t)   # page-list entries
            return t
        done.add(m.group(1))
        assert m.group(1) in toc, (src, t)
        return toc[m.group(1)]
    book._edit_toc(retitle)
    assert done == set(toc), set(toc) - done
    got = [t for _, t in book.toc_titles()]
    assert got[:2] == ["Preface", "Introduction"] and len(got) == 28, got
    book.set_meta(title="Human Nature and Conduct: An Introduction to Social Psychology", author="John Dewey")
