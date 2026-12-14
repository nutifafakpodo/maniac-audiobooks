"""Talks to Teachers on Psychology, and to Students on Some of Life's Ideals — William James
(Henry Holt, New York, 1899; 1925 printing; Project Gutenberg #16287) — cleaning rules.

Spine: wrap0000 (cover), h-0 (PG header, title page, Preface, CONTENTS, Talks to Teachers I-XI),
h-1 (Talks to Teachers XII-XV, Talks to Students I), h-2 (Talks to Students II-III, "THE END."),
h-3 (PG licence).

What this does (see POLICY.md):
  * Opening: the PG header box (Maniac did not read it) is removed from h-0, and the title page,
    read before as a chapter "TALKS TO TEACHERS — ON PSYCHOLOGY: AND TO STUDENTS ON SOME OF LIFE'S
    IDEALS, By WILLIAM JAMES" (4 fragments) plus the imprint read at the head of the Preface chapter
    ("NEW YORK / HENRY HOLT AND COMPANY / 1925 / COPYRIGHT, 1899, 1900 / BY WILLIAM JAMES / PRESS OF
    GEO. H. ELLIS CO. (INC.) BOSTON"), is replaced by one paragraph, "Talks to Teachers on
    Psychology, and to Students on Some of Life's Ideals. By William James.", which opens the
    Preface chapter (it takes over the Preface's TOC anchor).
  * James's own Preface is kept; its heading "PREFACE." becomes "Preface" and the dateline
    "CAMBRIDGE, MASS., March, 1899." becomes "Cambridge, Massachusetts, March, 1899.".
  * CONTENTS dropped (read before as its own chapter: the fifteen lecture titles in capitals, each
    with James's run-on synopsis "The American educational organization,—What teachers may expect
    from psychology,— ...", and the three addresses).
  * Footnotes. The e-text places each note (labels [A]/[B]) in a div right after the paragraph or
    verse line that carries its marker; all 20 were read as separate paragraphs ("¶  Essays by a
    Barrister, London, 1862, p. 318."), and two markers broke a paragraph so that Maniac read
    "¶ A] I extract a few passages..." (Gospel of Relaxation) and a lone "¶ A]" (Whitman's letter).
    All 20 markers go. Following the Mill/Russell/Freud modules, James's two explanatory notes are
    kept as plain paragraphs where they stand:
      - A_1 (Stream of Consciousness): Wundt's "candid confession" about the experimental method
        (three paragraphs; the CONTENTS synopsis itself lists "Wundt's conclusions, note"). Its
        citation "—Philosophische Studien, x. 121-124." is cut, leaving '...the important thing."
        The whole passage should be read.'
      - A_16 (What Makes a Life Significant): "This address was composed before the Cuban and
        Philippine wars. ..."
    The other 18 are deleted: the cross-reference A_2 ("See the Address on the Gospel of Relaxation,
    later in this volume.") and the bare source citations A_3-A_15, A_17, B_18, A_19, A_20 (see
    DROP below).
  * Chapter titles: the TOC had the title page as two entries (plus the imprint as a sub-entry),
    CONTENTS, and the part headings "TALKS TO TEACHERS" / "TALKS TO STUDENTS" as entries separate
    from lectures I (Maniac merged them as "TALKS TO TEACHERS — I. PSYCHOLOGY AND THE TEACHING ART").
    Now: "Preface", "Talks to Teachers I: Psychology and the Teaching Art" ... "Talks to Teachers XV:
    The Will", "Talks to Students I: The Gospel of Relaxation" ... "Talks to Students III: What
    Makes a Life Significant". The part entries take the place of the lecture I entries (so each
    part heading is read at the start of its first chapter). In the text the ALL-CAPS headings are
    title-cased ("Talks to Teachers", "I. Psychology and the Teaching Art", ...).
  * Whitman's 'Crossing Brooklyn Ferry' (On a Certain Blindness): the e-text breaks 22 long lines
    into a line plus indented turn-overs ("Clouds of the west! sun there half an hour high! I
    see" / "you also face to face."), which Maniac read as separate paragraphs. The 23 turn-over
    spans (margin-left: 2em; "are more to me, ... than you" / "might suppose." are two) are joined
    back onto their lines.
  * ALL CAPS in the text, put in normal case:
      - the mock advertisement James quotes in Apperception: heading "WHAT IS APPERCEPTION?" ->
        "What Is Apperception?"; "Blank's PSYCHOLOGY" -> "Blank's Psychology" (6x).
      - Gospel of Relaxation: '"Good! GOOD! GOOD!"' -> '"Good! Good! Good!"'.
      - Whitman's letter dateline '"NEW YORK, Oct. 9, 1868.' -> '"New York, Oct. 9, 1868.'.
      - "THE END." -> "The End.".
  * Text fixes:
      - What Makes a Life Significant: "striven for tinder the name of civilization" -> "under".
      - Child as a Behaving Organism: "the sine qua non</i>of all the rest" -> "non of" (space).
      - What Makes a Life Significant: "sub specie æternatis" -> "sub specie aeternitatis" (the
        Latin phrase is misspelled in the e-text).
      - ligature æ -> ae: æsthetic x2, cyclopædia, pædagogic, Cæsar, anæsthetic, pæan,
        anæsthesia x2 (9).
  * Drops h-3 (PG licence) from the spine and the TOC.
  Kept on purpose: James's square-bracket insertions inside quotations ("[the experimental
  method]", "[reproducirten Vorstellungen]" in the Wundt note, "[my life]", "[of him]", "[I
  abridge here Tolstoï's description]", "[Yet]", "[if]", "[again]", "[mere sensory perceptions]",
  "[in such a realistic romance]"); his numbered alternatives "(1)", "(2)" (The Will) and the
  mnemonic digit table (Memory); "Vol. —— of the —— Education Series" in the quoted advertisement;
  the Schiller line in German; Tolstoï, Karataïeff as spelt. The two brain-path figures in ch. VI
  are images whose alt text Maniac does not read; James's prose describes them.
"""
import re
from lxml import etree
from epubtools import XHTML, local, remove, set_text, sub, text, titlecase

PFX = "8396031750626955236_16287-h-"
OPENING = "Talks to Teachers on Psychology, and to Students on Some of Life's Ideals. By William James."

# (pgepubid, in-text heading, new in-text heading, TOC title)
HEADINGS = [
    ("00005", "TALKS TO TEACHERS", "Talks to Teachers", "Talks to Teachers I: Psychology and the Teaching Art"),
    ("00006", "I. PSYCHOLOGY AND THE TEACHING ART", "I. Psychology and the Teaching Art", None),
    ("00007", "II. THE STREAM OF CONSCIOUSNESS", "II. The Stream of Consciousness", "Talks to Teachers II: The Stream of Consciousness"),
    ("00008", "III. THE CHILD AS A BEHAVING ORGANISM", "III. The Child as a Behaving Organism", "Talks to Teachers III: The Child as a Behaving Organism"),
    ("00009", "IV. EDUCATION AND BEHAVIOR", "IV. Education and Behavior", "Talks to Teachers IV: Education and Behavior"),
    ("00010", "V. THE NECESSITY OF REACTIONS", "V. The Necessity of Reactions", "Talks to Teachers V: The Necessity of Reactions"),
    ("00011", "VI. NATIVE REACTIONS AND ACQUIRED REACTIONS", "VI. Native Reactions and Acquired Reactions", "Talks to Teachers VI: Native Reactions and Acquired Reactions"),
    ("00012", "VII. WHAT THE NATIVE REACTIONS ARE", "VII. What the Native Reactions Are", "Talks to Teachers VII: What the Native Reactions Are"),
    ("00013", "VIII. THE LAWS OF HABIT", "VIII. The Laws of Habit", "Talks to Teachers VIII: The Laws of Habit"),
    ("00014", "IX. THE ASSOCIATION OF IDEAS", "IX. The Association of Ideas", "Talks to Teachers IX: The Association of Ideas"),
    ("00015", "X. INTEREST", "X. Interest", "Talks to Teachers X: Interest"),
    ("00016", "XI. ATTENTION", "XI. Attention", "Talks to Teachers XI: Attention"),
    ("00017", "XII. MEMORY", "XII. Memory", "Talks to Teachers XII: Memory"),
    ("00018", "XIII. THE ACQUISITION OF IDEAS", "XIII. The Acquisition of Ideas", "Talks to Teachers XIII: The Acquisition of Ideas"),
    ("00019", "XIV. APPERCEPTION", "XIV. Apperception", "Talks to Teachers XIV: Apperception"),
    ("00020", "XV. THE WILL", "XV. The Will", "Talks to Teachers XV: The Will"),
    ("00021", "TALKS TO STUDENTS", "Talks to Students", "Talks to Students I: The Gospel of Relaxation"),
    ("00022", "I. THE GOSPEL OF RELAXATION", "I. The Gospel of Relaxation", None),
    ("00023", "II. ON A CERTAIN BLINDNESS IN HUMAN BEINGS", "II. On a Certain Blindness in Human Beings", "Talks to Students II: On a Certain Blindness in Human Beings"),
    ("00024", "III. WHAT MAKES A LIFE SIGNIFICANT", "III. What Makes a Life Significant", "Talks to Students III: What Makes a Life Significant"),
]

# Footnotes deleted: id -> text of the note without its label
DROP = {
    "A_2": "See the Address on the Gospel of Relaxation, later in this volume.",
    "A_3": "Fleming H. Revell Company, New York.",
    "A_4": "'The Lantern-bearers,' in the volume entitled 'Across the Plains.' Abridged in the quotation.",
    "A_5": "The Religious Aspect of Philosophy, pp. 157-162 (abridged).",
    "A_6": "De Sénancour: Obermann, Lettre XXX.",
    "A_7": "The Prelude, Book III.",
    "A_8": "The Prelude, Book IV.",
    "A_9": "Op. cit., Boston, Roberts, 1883, pp. 5, 6.",
    "A_10": "'Crossing Brooklyn Ferry' (abridged).",
    "A_11": "Calamus, Boston, 1897, pp. 41, 42.",
    "A_12": "Vita, lib. 2, chap. iv.",
    "A_13": "La Guerre et la Paix, Paris, 1884, vol. iii. pp. 268, 275, 316.",
    "A_14": "Quoted by Lotze, Microcosmus, English translation, vol. ii. p. 240.",
    "A_15": "Op. cit., pp. 210-222 (abridged).",
    "A_17": "My Confession, X. (condensed).",
    "B_18": "Across the Plains: \"Pulvis et Umbra\" (abridged).",
    "A_19": "Sermons. 5th Series, New York, 1893, pp. 166, 167.",
    "A_20": "Essays by a Barrister, London, 1862, p. 318.",
}
KEEP = {   # id -> (number of <p>, start of the first <p>)
    "A_1": (3, "In the light of some of the expectations that are abroad concerning the 'new psychology,'"),
    "A_16": (1, "This address was composed before the Cuban and Philippine wars."),
}

# (page, pattern, replacement, expected count) on text nodes; spaces in patterns match any whitespace
TEXT = [
    (2, r"striven for tinder the name of civilization", "striven for under the name of civilization", 1),
    (2, r"^sub specie æternatis$", "sub specie aeternitatis", 1),
    (1, r"Blank's PSYCHOLOGY", "Blank's Psychology", 6),
    (1, r"^! GOOD! GOOD!\" is all", "! Good! Good!\" is all", 1),
    (2, r"^\"NEW YORK, Oct\. 9,", "\"New York, Oct. 9,", 1),
]
LIGATURES = 9


def ws(pattern):
    return pattern.replace(" ", r"\s+")


def one(page, q):
    r = page.xpath(q)
    assert len(r) == 1, f"{q}: found {len(r)}"
    return r[0]


def fix(book):
    pg = {n: book.page(f"{PFX}{n}.htm") for n in range(4)}

    # ---------- Footnotes ----------
    ids = sorted(list(DROP) + list(KEEP), key=lambda s: int(s.split("_")[1]))
    assert len(ids) == 20
    for fid in ids:
        refs = [(p, a) for p in pg.values() for a in p.xpath("//h:a[@href]")
                if a.get("href").endswith(f"#Footnote_{fid}")]
        assert len(refs) == 1 and text(refs[0][1]) == f"[{fid[0]}]", (fid, len(refs))
        page, a = refs[0]
        remove(one(page, f"//h:a[@id='FNanchor_{fid}']"))
        remove(a)
        labs = [(p, x) for p in pg.values() for x in p.xpath(f"//h:a[@id='Footnote_{fid}']")]
        assert len(labs) == 1, fid
        npage, lab = labs[0]
        first = lab.getparent()
        div = first.getparent()
        assert local(first) == "p" and local(div) == "div" and "footnote" in (div.get("class") or ""), fid
        assert local(div.getparent()) == "body", fid
        label = lab.getnext()
        assert local(label) == "a" and text(label) == f"[{fid[0]}]", fid
        remove(lab)
        remove(label)
        first.text = (first.text or "").lstrip()
        if fid in DROP:
            assert len(div) == 1 and text(div) == DROP[fid], (fid, text(div))
            remove(div)
            continue
        count, start = KEEP[fid]
        assert len(div) == count and all(local(k) == "p" for k in div) and text(first).startswith(start), fid
        if fid == "A_1":                       # '...the important thing."—<i>Philosophische Studien</i>, x. 121-124. The whole'
            last = div[-1]
            cite = [i for i in last.iter(f"{{{XHTML}}}i") if text(i) == "Philosophische Studien"]
            assert len(cite) == 1
            cite = cite[0]
            prev = cite.getprevious()
            holder = prev.tail if prev is not None else last.text
            assert holder.endswith('the important thing."—'), holder[-40:]
            holder = holder[:-1] + " "
            if prev is not None:
                prev.tail = holder
            else:
                last.text = holder
            m = re.match(r",\s+x\. 121-124\. ", cite.tail)
            assert m, cite.tail[:40]
            cite.tail = cite.tail[m.end():]
            remove(cite)
            assert 'the important thing." The whole passage should be read.' in text(last), text(last)[-300:]
        for k in list(div):                    # the note's paragraphs stay where they are, as plain text
            div.addprevious(k)
        remove(div)
    for p in pg.values():
        assert not p.xpath("//*[contains(@class,'fnanchor') or contains(@class,'footnote')]"), p.name
        assert not re.search(r"\[[A-B]\]", text(p.body())), p.name

    # ---------- Text fixes ----------
    for n, pat, rep, cnt in TEXT:
        got = sub(pg[n].body(), ws(pat), rep, re.M)
        assert got == cnt, f"{pat!r}: expected {cnt}, found {got}"
    sqn = [i for i in pg[0].all("i") if text(i) == "sine qua non"]
    assert len(sqn) == 1 and sqn[0].tail.startswith("of all the rest."), sqn
    sqn[0].tail = " " + sqn[0].tail
    lig = sum(sub(pg[n].body(), "æ", "ae") + sub(pg[n].body(), "Æ", "Ae") for n in range(3))
    assert lig == LIGATURES, lig
    set_text(one(pg[1], "//h:div[@class='xhtml_center']/h:b[normalize-space()='WHAT IS APPERCEPTION?']"),
             "What Is Apperception?")
    end = [p for p in pg[2].all("p") if text(p) == "THE END."]
    assert len(end) == 1
    set_text(end[0], "The End.")

    # ---------- Whitman: join turn-over lines ----------
    lines = [s for s in pg[2].xpath("//h:div[@class='pg_body_wrapper']/h:span[@style]")]
    target, joined = None, 0
    for s in lines:
        style = s.get("style").replace(" ", "")
        if style == "margin-left:2em;":
            assert target is not None and len(s) == 0 and len(target) == 0, text(s)
            set_text(target, text(target) + " " + text(s))
            div = s.getparent()
            assert text(div) == text(s)
            nxt = div.getnext()
            if nxt is not None and local(nxt) == "div" and not text(nxt) and len(nxt) == 1 and local(nxt[0]) == "br":
                remove(nxt)
            remove(div)
            joined += 1
        else:
            target = s
    assert joined == 23, joined
    whit = [text(s) for s in pg[2].xpath("//h:span[@style]")]
    assert "Clouds of the west! sun there half an hour high! I see you also face to face." in whit
    assert ("And you that shall cross from shore to shore years hence, are more to me, and more in my "
            "meditations, than you might suppose.") in whit

    # ---------- Opening: PG header, title page, Preface ----------
    p0 = pg[0]
    body = p0.body()
    hdr = one(p0, "//*[@id='pg-header']")
    assert text(hdr).startswith("The Project Gutenberg eBook of")
    nxt = hdr.getnext()
    remove(hdr)
    if nxt is not None and local(nxt) == "pre" and not text(nxt):
        remove(nxt)
    title = [one(p0, "//h:h1[@id='pgepubid00000']")]
    el = title[0].getnext()
    while local(el) in ("h2", "h4", "h5") and el.get("id") != "pgepubid00003":
        title.append(el)
        el = el.getnext()
    assert [text(e) for e in title] == [
        "TALKS TO TEACHERS", "ON PSYCHOLOGY:", "AND TO STUDENTS ON SOME OF LIFE'S IDEALS,", "By WILLIAM JAMES",
        "NEW YORK HENRY HOLT AND COMPANY 1925", "COPYRIGHT, 1899, 1900", "BY WILLIAM JAMES",
        "PRESS OF GEO. H. ELLIS CO. (INC.) BOSTON"], [text(e) for e in title]
    for e in title:
        remove(e)
    pref = one(p0, "//h:h2[@id='pgepubid00003']")
    assert text(pref) == "PREFACE."
    del pref.attrib["id"]
    set_text(pref, "Preface")
    op = etree.Element(f"{{{XHTML}}}p")
    op.text = OPENING
    op.set("id", "pgepubid00003")              # the Preface's TOC entry now starts here
    op.tail = "\n"
    pref.addprevious(op)
    date = [s for s in p0.all("small") if text(s) == "CAMBRIDGE, MASS., March, 1899."]
    assert len(date) == 1
    set_text(date[0], "Cambridge, Massachusetts, March, 1899.")

    # ---------- Contents ----------
    c = one(p0, "//h:h2[@id='pgepubid00004']")
    stop = one(p0, "//h:h2[@id='pgepubid00005']")
    assert text(c) == "CONTENTS." and c.getparent() is stop.getparent()
    gone = []
    el = c
    while el is not stop:
        nxt = el.getnext()
        gone.append(text(el))
        remove(el)
        el = nxt
    gone = " ".join(t for t in gone if t)
    assert gone.startswith("CONTENTS. TALKS TO TEACHERS. I. PSYCHOLOGY AND THE TEACHING ART The American educational"), gone[:120]
    assert gone.endswith("TALKS TO STUDENTS I. THE GOSPEL OF RELAXATION II. ON A CERTAIN BLINDNESS IN HUMAN BEINGS "
                         "III. WHAT MAKES A LIFE SIGNIFICANT"), gone[-150:]

    # ---------- Headings in the text ----------
    for pid, old, new, _ in HEADINGS:
        h = [x for p in pg.values() for x in p.xpath(f"//h:h2[@id='pgepubid{pid}']")]
        assert len(h) == 1 and text(h[0]) == old, (pid, [text(x) for x in h])
        assert titlecase(old) == new, (old, titlecase(old), new)
        set_text(h[0], new)

    # ---------- Licence page, TOC ----------
    assert "END OF THE PROJECT GUTENBERG EBOOK" in text(pg[3].body()) or "FULL PROJECT GUTENBERG" in text(pg[3].body())
    book.drop_page(f"{PFX}3.htm")

    toc = {old: t for _, old, _, t in HEADINGS}
    seen = {"n": 0}

    def new_title(t):
        t = re.sub(r"\s+", " ", t or "").strip()
        if t == "TALKS TO TEACHERS":           # first: the title page; second: the part heading
            seen["n"] += 1
            return None if seen["n"] % 2 else toc[t]
        if t in ("ON PSYCHOLOGY: AND TO STUDENTS ON SOME OF LIFE'S IDEALS, By WILLIAM JAMES",
                 "NEW YORK HENRY HOLT AND COMPANY 1925", "CONTENTS."):
            return None
        if t == "PREFACE.":
            return "Preface"
        if t in toc:
            return toc[t]
        raise AssertionError(f"unexpected TOC entry {t!r}")
    book.retitle(new_title)
    want = ["Preface"] + [t for *_, t in HEADINGS if t]
    got = [t for _, t in book.toc_titles()]
    assert got == want, got
    book.set_meta(title="Talks to Teachers on Psychology, and to Students on Some of Life's Ideals", author="William James")
