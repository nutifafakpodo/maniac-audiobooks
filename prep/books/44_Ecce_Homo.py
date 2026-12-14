"""Ecce Homo, Friedrich Nietzsche, tr. Anthony M. Ludovici; poetry tr. Paul V. Cohn, Herman
Scheffauer, Francis Bickley and G. T. Wrench (Levy edition, Complete Works vol. 17, T. N. Foulis
1911; Project Gutenberg #52190).

Spine: h-0 (PG header, title page, CONTENTS, Translator's Introduction, Preface, "Why I Am So
Wise", "Why I Am So Clever", "Why I Write Such Excellent Books" up to The Birth of Tragedy),
h-1 (Thoughts out of Season ... Why I Am a Fatality, Editorial Note to Poetry, Songs), h-2
(Epigrams, Dionysus-Dithyrambs, Fragments, the "Hymn to Life" score), h-3 (PG licence).

What this does (see POLICY.md):
  * Opening: the PG header, the title page ("ECCE HOMO (NIETZSCHE'S AUTOBIOGRAPHY) BY FRIEDRICH
    NIETZSCHE TRANSLATED BY ANTHONY M. LUDOVICI POETRY RENDERED BY ..."), the frontispiece
    caption "HYMN TO LIFE (composed by F. NIETZSCHE)", the series page and T. N. Foulis imprint
    (Edinburgh and London, 1911) and the CONTENTS list are deleted (everything in h-0 before the
    Translator's Introduction except its empty page-number paragraph). One opening paragraph is
    put before the Introduction heading and takes over its TOC anchor, so it opens that chapter.
  * Keeps Ludovici's Translator's Introduction (about 2,200 words of readable prose about the
    book and Nietzsche's last year), minus his references to page numbers of the printed volume
    "(p. 122)", "(see p. 141)", "(pp. 75-76, 80, 81, 82)" and his two citations
    "(Aph. 36, Part ix.)" and "(Part iv. chap. v.)". Fixes "av-ails" -> "avails", "who Has lost"
    -> "has", "Rhode" -> "Rohde" (Erwin Rohde). Heading and signature in normal case.
  * Keeps Nietzsche's Preface (with his signature and the untitled "On this perfect day" page)
    and Oscar Levy's short Editorial Note to Poetry (prose about which verses are included).
  * Footnotes: deletes all 46 footnote markers ([1]...), their 46 empty FNanchor targets and the
    46 footnote bodies: Ludovici's "—TR." glosses (liberum veto, Dühring, Kreuz-Zeitung, Purists,
    Nohl/Pohl/Kohl, Goethe's Faust couplet ...), references ("Aristotle's Poetics, c. vi.",
    "See note on page 37.", "Human, all-too-Human, vol. i. Aph. 37.") and the poem credits
    ("Translated by Herman Scheffauer/Francis Bickley/Dr. G. T. Wrench", "Translated for Joyful
    Wisdom by Paul V. Cohn"). Where a footnote div wrongly also holds the following chapter rule
    and empty page-number paragraph, those are kept and only the note itself is deleted. Marker
    [5] in "Why I Am So Clever" 10 and [6] in "The Case of Wagner" 3 had split their paragraphs
    in two ('"multitude."[' / '5] At an absurdly ...'); they are whole again. A literal "[6]"
    typed after the poem title THE HALCYONIAN (no link; the linked [6] is after FINALE) is deleted.
  * Translator's gloss "(listige)" after "artful" (Case of Wagner 1) is deleted.
  * Headings in normal case. The two-line headings are joined into one: "The Dawn of Day:
    Thoughts about Morality as a Prejudice", "Beyond Good and Evil: The Prelude to a Philosophy
    of the Future", "The Twilight of the Idols: How to Philosophise with the Hammer"; the quotes
    around book titles in headings are dropped. "Ecce Homo" / "How One Becomes What One Is"
    (the half-title before chapter one) open the chapter "Why I Am So Wise" (its TOC anchor
    moves to that heading). Section number "2." in Why I Am So Clever loses its stop. The 43
    ALL-CAPS poem titles (TO MELANCHOLY, "PIA, CARITATEVOLE, AMOROSISSIMA", To HAFIZ, ...) and
    "SPEECHES, PARABLES, AND SIMILES" are put in title case; the part numbers "I" of The Sun
    Sinks and Fame and Eternity become "1" like their "2", "3"; "(1882-88)" -> "(1882 to 1888)".
  * The numbers of the Fragments of Dionysus-Dithyrambs (3, 11, 13 ...; the German edition's
    numbering) are KEPT as spoken separators between the 80-odd fragments (without them the
    fragments would run into one another); Ludovici's bracketed note on that numbering is
    deleted (Levy's Editorial Note already says over half the fragments are given).
  * In "In Lonesomeness" the last stanza of "The New Columbus" ("Firmly let us plant our feet,
    ... One death, one happiness, one fame.") is printed a second time between the sixth and the
    last stanza; it is not in Nietzsche's poem (Vereinsamt) and is deleted there.
  * Lines of verse that the print wrapped onto a second line are joined ("clove me every" /
    "darkness!", "than ever" / "a seer did:", "had ever" / "journeyed.", "crush" / "you!",
    "for your" / "friend.", "on the mount he" / "became flame,"), and a word that slid onto the
    previous line goes back ("bless,—All" / "blessers", "throng—In" / "the throng",
    "constraint—She" / "is a woman").
  * OCR / typesetting errors fixed, each listed in TYPOS below (e.g. "worth-1 lessness",
    "Dübringism" -> "Dühringism", "inmost nacres" -> "natures", "feed from oil" -> "freed",
    "litres penseurs" -> "libres", "folie circulate" -> "circulaire", "all false too the actual
    Circe" -> "all falsehood, the actual Circe", "6111 Via Carlo Alberto" -> "6 III", "a
    countenance 90 dark" -> "so dark" (the "1" and "90" were OCR'd as italics and are replaced in
    code), "So be it I" -> "So be it!"), plus missing full stops: "liberum veto." (where the
    footnote mark was), "The Dawn of Day." (the comma sits inside the <i>) and the ones in TYPOS.
  * For the voice: "æ" -> "ae" (Cæsar, æsthetic, formulæ ...), "St." / "St" -> "Saint" (St.
    Moritz, St Petersburg), Nietzsche's "(Aph. 5, part 10)" -> "Aphorism" and "vol. ii. pp. 164,
    165" -> "volume II, pages 164, 165".
  * End: the "Hymn to Life" pages (heading, credit line and six pages of printed score) are
    deleted with their TOC entry; the licence page h-3 is dropped.
  * Chapter titles: Translator's Introduction, Preface, Why I Am So Wise, Why I Am So Clever,
    Why I Write Such Excellent Books, The Birth of Tragedy, Thoughts out of Season, Human,
    All-Too-Human, The Dawn of Day, Joyful Wisdom, Thus Spake Zarathustra, Beyond Good and Evil,
    The Genealogy of Morals, The Twilight of the Idols, The Case of Wagner, Why I Am a Fatality,
    Editorial Note to Poetry, Songs, Epigrams, Dionysus-Dithyrambs, Fragments of
    Dionysus-Dithyrambs.
Nietzsche's own section numbers, his page references to his earlier books (pages 105, 180,
174-175, 144-147, 183), "(see Beyond Good and Evil, Aphorism 269)", "(No. 382)" and "(iii. 48)"
are kept.
"""
import re
from lxml import etree
from epubtools import XHTML, local, remove, set_text, sub, text

PFX = "2654878676626400185_52190-h-"
OPENING = ("Ecce Homo. By Friedrich Nietzsche. Translated by Anthony M. Ludovici. "
           "Poetry translated by Paul V. Cohn, Herman Scheffauer, Francis Bickley and G. T. Wrench.")

# (page, regex, replacement, expected count)
TYPOS = [
    # Translator's Introduction
    (0, r" \(Aph\. 36, Part ix\.\)", "", 1),
    (0, r" \(p\. 122\)", "", 1),
    (0, r" \(see\s+p\. 141\)", "", 1),
    (0, r" \(pp\.\s+75-76, 80, 81, 82\)", "", 1),
    (0, r" \(Part\s+iv\.\s+chap\.\s+v\.\)", "", 1),
    (0, r"\bav-ails\b", "avails", 1),
    (0, r"\bwho Has\s+lost", "who has lost", 1),
    (0, r"\bincluding Rhode,", "including Rohde,", 1),
    # Preface
    (0, r"But of; what account", "But of what account", 1),
    # Why I Am So Wise
    (0, r"\bDübringism\b", "Dühringism", 1),
    (0, r"\b15 th of October", "15th of October", 1),
    (0, r"mischief in f\s+my life", "mischief in my life", 1),
    (0, r"Those—who keep", "Those who keep", 1),
    (0, r"his weakness, If illness", "his weakness. If illness", 1),
    (0, r"earnestness-with", "earnestness with", 1),
    (0, r"four principles A First", "four principles: First", 1),
    # Why I Am So Clever
    (0, r"cocoa, feed from oil", "cocoa, freed from oil", 1),
    (0, r"fruit-fulness", "fruitfulness", 1),
    (0, r"love Pascal\? as", "love Pascal, as", 1),
    (0, r"inmost nacres", "inmost natures", 1),
    (0, r"casuistry of; self-love", "casuistry of self-love", 1),
    (0, r"more important than, all", "more important than all", 1),
    (0, r"greatness in man is! ", "greatness in man is ", 1),
    # Why I Write Such Excellent Books
    (0, r"\bOne s day\b", "One day", 1),
    (0, r"would do better I to seek", "would do better to seek", 1),
    (0, r"habitual > reading", "habitual reading", 1),
    (0, r"\"egoistic\"; are", "\"egoistic\" are", 1),
    (0, r"where-withal", "wherewithal", 1),
    (0, r"every kind of! opposition", "every kind of opposition", 1),
    # The Birth of Tragedy
    (0, r"became prevalent I have", "became prevalent. I have", 1),
    (0, r"disposing: of pessimism", "disposing of pessimism", 1),
    (0, r"—a I yea-saying", "—a yea-saying", 1),
    (0, r"\bhither to\.", "hitherto.", 1),
    (0, r"crowned with success That", "crowned with success. That", 1),
    # Thoughts out of Season
    (1, r"unmitigated contempt Without", "unmitigated contempt. Without", 1),
    (1, r"this culture; over", "this culture over", 1),
    (1, r"the workman, 1 and", "the workman, and", 1),
    (1, r"\blitres penseurs\b", "libres penseurs", 1),
    (1, r"^ I made I What I am", " I made! What I am", 1),          # <i>vow</i> I made I What
    # Human, All-Too-Human
    (1, r"intelligent word I—In", "intelligent word!—In", 1),
    (1, r"^ Never have I rejoiced", ". Never have I rejoiced", 1),  # <i>spoke again</i> Never
    # Thus Spake Zarathustra
    (1, r"female\s+elephant The", "female elephant. The", 1),
    (1, r"recognised in the affords,", "recognised in the words,", 1),
    (1, r"\bover-taketh\b", "overtaketh", 1),
    # Beyond Good and Evil, Genealogy, Twilight
    (1, r"was at fault $", "was at fault. ", 1),                   # at fault <i>There were
    (1, r"the first essays the\s+psychology", "the first essay is the psychology", 1),
    (1, r"\b21 st\.", "21st.", 1),
    (1, r"\b6111 Via Carlo Alberto", "6 III Via Carlo Alberto", 1),
    # The Case of Wagner
    (1, r"\bridendodicere severum", "ridendo dicere severum", 1),
    (1, r"^ who, with an appetite", ", who, with an appetite", 1),  # more <i>honest</i> who
    (1, r"^ The observation was this", ". The observation was this", 1),  # <i>must assent</i> The
    (1, r"scarcely ever I fathom", "scarcely ever fathom", 1),
    (1, r"\bwhich; has no idea", "which has no idea", 1),
    # Why I Am a Fatality
    (1, r"form of all false too the actual", "form of all falsehood, the actual", 1),
    (1, r"imperative,\" Ye shall", "imperative, \"Ye shall", 1),
    (1, r"teachers and I leaders", "teachers and leaders", 1),
    (1, r"hence their\) transvaluation", "hence their transvaluation", 1),
    (1, r"hostility towards; life", "hostility towards life", 1),
    (1, r"^The definition of morality;$", "The definition of morality:", 1),  # in <i>
    (1, r"an event which unequalled", "an event which is unequalled", 1),
    (1, r"\bwad bound\b", "was bound", 1),
    (1, r"\bfolie circulate\b", "folie circulaire", 1),
    # Songs
    (1, r"^or reached those", "Or reached those", 1),
    (1, r"vulture's airy are$", "vulture's airy arc", 1),
    (1, r"^Twas at the noon", "'Twas at the noon", 1),
    (1, r"^ON the bridge I stood", "On the bridge I stood", 1),
    # Epigrams
    (2, r"\bdes meillures Tartuffes", "des meilleurs Tartuffes", 1),
    (2, r"is your, guest\.", "is your guest.", 1),
    (2, r"all strange/in terror", "all strange, in terror", 1),
    # Dithyrambs and Fragments
    (2, r"So be it I to my hell", "So be it! to my hell", 1),
    (2, r"\(Choose now I\)", "(Choose now!)", 1),
    (2, r"Of thy destiny I$", "Of thy destiny!", 1),
    (2, r"One that must bless,—All$", "One that must bless,—", 1),
    (2, r"^blessers look downward\.", "All blessers look downward.", 1),
    (2, r"plunge in the throng—In$", "plunge in the throng—", 1),
    (2, r"^the throng ye grow hard", "In the throng ye grow hard", 1),
    (2, r"She needs constraint—She$", "She needs constraint—", 1),
    (2, r"^is a woman, no better\.", "She is a woman, no better.", 1),
    (2, r"^\(1882-88\)$", "(1882 to 1888)", 1),
]

# Spoken forms.
SPEECH = [
    (0, r"\(Aph\. 5, part 10\)", "(Aphorism 5, part 10)", 1),
    (1, r"vol\. ii\. pp\. 164, 165", "volume II, pages 164, 165", 1),
    (0, r"\bSt\. Moritz\b", "Saint Moritz", 1),
    (0, r"\bSt Petersburg\b", "Saint Petersburg", 1),
]

# (page, old, new): headings and paragraphs whose whole text is replaced.
HEADINGS = [
    (0, "TRANSLATOR'S INTRODUCTION", "Translator's Introduction"),
    (0, "ANTHONY M. LUDOVICI.", "Anthony M. Ludovici."),
    (0, "PREFACE", "Preface"),
    (0, "FRIEDRICH NIETZSCHE.", "Friedrich Nietzsche."),
    (0, "ECCE HOMO", "Ecce Homo"),
    (0, "HOW ONE BECOMES WHAT ONE IS", "How One Becomes What One Is"),
    (0, "WHY I AM SO WISE", "Why I Am So Wise"),
    (0, "WHY I AM SO CLEVER", "Why I Am So Clever"),
    (0, "WHY I WRITE SUCH EXCELLENT BOOKS", "Why I Write Such Excellent Books"),
    (0, '"THE BIRTH Of TRAGEDY"', "The Birth of Tragedy"),
    (1, '"THOUGHTS OUT OF SEASON"', "Thoughts out of Season"),
    (1, '"HUMAN, ALL-TOO-HUMAN"', "Human, All-Too-Human"),
    (1, '"THE DAWN OF DAY:', "The Dawn of Day: Thoughts about Morality as a Prejudice"),
    (1, '"JOYFUL WISDOM: LA GAYA SCIENZA"', "Joyful Wisdom: La Gaya Scienza"),
    (1, '"THUS SPAKE ZARATHUSTRA: A BOOK FOR ALL AND NONE"',
        "Thus Spake Zarathustra: A Book for All and None"),
    (1, "BEYOND GOOD AND EVIL:", "Beyond Good and Evil: The Prelude to a Philosophy of the Future"),
    (1, '"THE GENEALOGY OF MORALS: A POLEMIC"', "The Genealogy of Morals: A Polemic"),
    (1, '"THE TWILIGHT OF THE IDOLS:', "The Twilight of the Idols: How to Philosophise with the Hammer"),
    (1, '"THE CASE OF WAGNER: A MUSICIAN\'S PROBLEM"', "The Case of Wagner: A Musician's Problem"),
    (1, "WHY I AM A FATALITY", "Why I Am a Fatality"),
    (1, "EDITORIAL NOTE TO POETRY", "Editorial Note to Poetry"),
    (1, "SONGS, EPIGRAMS, ETC.", "Songs, Epigrams, etc."),
    (1, "SONGS", "Songs"),
    (2, "EPIGRAMS", "Epigrams"),
    (2, "DIONYSUS-DITHYRAMBS", "Dionysus-Dithyrambs"),
    (2, "FRAGMENTS OF DIONYSUS-DITHYRAMBS", "Fragments of Dionysus-Dithyrambs"),
    (2, "SPEECHES, PARABLES, AND SIMILES", "Speeches, Parables, and Similes"),
]
# Second lines of the two-line headings (merged into the heading above them).
SUBHEADS = [(1, "THOUGHTS ABOUT MORALITY AS A PREJUDICE\""),
            (1, "\"THE PRELUDE TO A PHILOSOPHY OF THE FUTURE\""),
            (1, "HOW TO PHILOSOPHISE WITH THE HAMMER\"")]

# Poem titles: lines inside the verse paragraphs (page, old line, new line, count).
POEM_TITLES = [
    (1, "TO MELANCHOLY", "To Melancholy"), (1, "AFTER A NIGHT STORM", "After a Night Storm"),
    (1, "HYMNS TO FRIENDSHIP", "Hymns to Friendship"), (1, "THE WANDERER", "The Wanderer"),
    (1, "TO THE GLACIER", "To the Glacier"), (1, "AUTUMN", "Autumn"),
    (1, "CAMPO SANTO DI STAGLIENO", "Campo Santo di Staglieno"),
    (1, 'THE LITTLE BRIG NAMED "LITTLE ANGEL"', 'The Little Brig Named "Little Angel"'),
    (1, "MAIDEN'S SONG", "Maiden's Song"),
    (1, '"PIA, CARITATEVOLE, AMOROSISSIMA"', '"Pia, Caritatevole, Amorosissima"'),
    (1, "TO FRIENDSHIP", "To Friendship"), (1, "PINE TREE AND LIGHTNING", "Pine Tree and Lightning"),
    (1, "TREE IN AUTUMN", "Tree in Autumn"),
    (1, "AMONG FOES (OR AGAINST CRITICS)", "Among Foes (or Against Critics)"),
    (1, "THE NEW COLUMBUS", "The New Columbus"), (1, "IN LONESOMENESS", "In Lonesomeness"),
    (1, "VENICE", "Venice"),
    (2, "CAUTION: POISON!", "Caution: Poison!"),
    (2, "HOW TO FIND ONE'S COMPANY", "How to Find One's Company"), (2, "THE WORD", "The Word"),
    (2, "THE WANDERER AND HIS SHADOW", "The Wanderer and His Shadow"),
    (2, "JOYFUL WISDOM", "Joyful Wisdom"), (2, "DEDICATION", "Dedication"),
    (2, "THE NEW TESTAMENT", "The New Testament"), (2, 'THE "TRUE GERMAN"', 'The "True German"'),
    (2, "TO THE DARWINIANS", "To the Darwinians"), (2, "To HAFIZ", "To Hafiz"),
    (2, "TO SPINOZA", "To Spinoza"), (2, "ARTHUR SCHOPENHAUER", "Arthur Schopenhauer"),
    (2, "TO RICHARD WAGNER", "To Richard Wagner"), (2, "MUSIC OF THE SOUTH", "Music of the South"),
    (2, "A RIDDLE", "A Riddle"), (2, "TO FALSE FRIENDS", "To False Friends"),
    (2, "FRIEND YORICK", "Friend Yorick"), (2, "RESOLUTION", "Resolution"),
    (2, "THE HALCYONIAN", "The Halcyonian"), (2, "FINALE", "Finale"),
    (2, "OF THE POVERTY OF THE RICHEST", "Of the Poverty of the Richest"),
    (2, "BETWEEN BIRDS OF PREY", "Between Birds of Prey"), (2, "THE SUN SINKS", "The Sun Sinks"),
    (2, "THE LAST DESIRE", "The Last Desire"), (2, "THE BEACON", "The Beacon"),
    (2, "FAME AND ETERNITY", "Fame and Eternity"),
]

# Verse lines the print wrapped: (page, end of first line, the continuation line).
JOINS = [
    (2, "on the mount he", "became flame,"),
    (2, "clove me every", "darkness!"),
    (2, "didst thou see than ever", "a seer did:"),
    (2, "no sage had ever", "journeyed."),
    (2, "tread on you, crush", "you!"),
    (2, "the sun for your", "friend."),
]

TOC = {
    "ECCE HOMO": None,                       # title page (h1) and the half-title (moved below)
    "HOW ONE BECOMES WHAT ONE IS": None,
    "TRANSLATOR'S INTRODUCTION": "Translator's Introduction",
    "PREFACE": "Preface",
    "WHY I AM SO WISE": "Why I Am So Wise",
    "WHY I AM SO CLEVER": "Why I Am So Clever",
    "WHY I WRITE SUCH EXCELLENT BOOKS": "Why I Write Such Excellent Books",
    '"THE BIRTH Of TRAGEDY"': "The Birth of Tragedy",
    '"THOUGHTS OUT OF SEASON"': "Thoughts out of Season",
    '"HUMAN, ALL-TOO-HUMAN"': "Human, All-Too-Human",
    '"THE DAWN OF DAY:': "The Dawn of Day",
    '"JOYFUL WISDOM: LA GAYA SCIENZA"': "Joyful Wisdom",
    '"THUS SPAKE ZARATHUSTRA: A BOOK FOR ALL AND NONE"': "Thus Spake Zarathustra",
    "BEYOND GOOD AND EVIL:": "Beyond Good and Evil",
    '"THE GENEALOGY OF MORALS: A POLEMIC"': "The Genealogy of Morals",
    '"THE TWILIGHT OF THE IDOLS:': "The Twilight of the Idols",
    '"THE CASE OF WAGNER: A MUSICIAN\'S PROBLEM"': "The Case of Wagner",
    "WHY I AM A FATALITY": "Why I Am a Fatality",
    "EDITORIAL NOTE TO POETRY": "Editorial Note to Poetry",
    "SONGS, EPIGRAMS, ETC.": "Songs",       # its only child "SONGS" is dropped (same place)
    "SONGS": None,
    "EPIGRAMS": "Epigrams",
    "DIONYSUS-DITHYRAMBS": "Dionysus-Dithyrambs",
    "FRAGMENTS OF DIONYSUS-DITHYRAMBS": "Fragments of Dionysus-Dithyrambs",
    "HYMN TO LIFE.": None,
}


def one(page, q):
    hits = page.xpath(q)
    assert len(hits) == 1, f"{page.name}: {q} matched {len(hits)}"
    return hits[0]


def set_heading(el, s):
    """Replace a heading's text; keeps an inner <a id> anchor (TOC/link target) if there is one."""
    kids = list(el)
    if len(kids) == 1 and local(kids[0]) == "a" and not len(kids[0]) and text(kids[0]) == text(el):
        el.text = None
        kids[0].text = s
        kids[0].tail = None
    else:
        set_text(el, s)


def text_nodes(page):
    """(get, set) pairs for every text and tail string in the page body."""
    out = []
    for node in page.body().iter():
        if not isinstance(node.tag, str):
            continue
        if node.text:
            out.append((node, "text"))
        if node is not page.body() and node.tail:
            out.append((node, "tail"))
    return out


def retitle_line(page, old, new):
    """Replace a line (a text node, or one line of one) whose stripped text is exactly old."""
    k = 0
    for node, attr in text_nodes(page):
        s = getattr(node, attr)
        lines = s.split("\n")
        for i, ln in enumerate(lines):
            if ln.strip() == old:
                lines[i] = ln.replace(old, new)
                k += 1
        setattr(node, attr, "\n".join(lines))
    assert k == 1, f"{page.name}: poem title {old!r} found {k} times"


def join_lines(page, end, cont):
    """Remove the <br/> after a verse line ending in `end`, joining the continuation line `cont`."""
    hits = []
    for br in page.all("br"):
        prev = br.getprevious()
        holder, attr = (prev, "tail") if prev is not None else (br.getparent(), "text")
        if not (getattr(holder, attr) or "").rstrip().endswith(end):
            continue
        nxt = br.getnext()
        if not (br.tail or "").strip() and nxt is not None and local(nxt) == "span" and text(nxt) == cont:
            hits.append((br, holder, attr, nxt))
        elif (br.tail or "").strip() == cont:
            hits.append((br, holder, attr, None))
    assert len(hits) == 1, f"{page.name}: line ending {end!r} + {cont!r}: {len(hits)} hits"
    br, holder, attr, span = hits[0]
    parent = br.getparent()
    if span is not None:
        rest = span.tail or ""
        parent.remove(span)
    else:
        rest = br.tail.lstrip()[len(cont):]
    setattr(holder, attr, getattr(holder, attr).rstrip() + " " + cont + rest)
    parent.remove(br)


def drop_footnote(div):
    """Delete a footnote's own paragraphs; keep a chapter rule or empty page-number paragraph
    that the PG markup put inside the footnote div."""
    kept = []
    for c in list(div):
        is_pageno = local(c) == "p" and not text(c) and c.xpath(".//*[contains(@class,'x-ebookmaker-pageno')]")
        if local(c) == "hr" or is_pageno:
            kept.append(c)
        else:
            assert local(c) == "p", local(c)
            c.tail = None
            div.remove(c)
    if kept:
        for c in kept:
            div.addprevious(c)
    div.tail = None
    div.getparent().remove(div)


def fix(book):
    pages = {int(m.group(1)): p for p in book.pages() if (m := re.search(r"52190-h-(\d+)\.htm", p.name))}
    assert sorted(pages) == [0, 1, 2, 3], sorted(pages)
    p0, p1, p2 = pages[0], pages[1], pages[2]

    # ---- licence page -------------------------------------------------------------------------
    assert pages[3].xpath("//*[@id='pg-footer']"), "licence page not where expected"
    book.drop_page(f"{PFX}3.htm")

    # ---- PG header, title page, CONTENTS (h-0) -----------------------------------------------
    body = p0.body()
    intro = one(p0, "//h:h2[@id='pgepubid00002']")
    assert text(intro) == "TRANSLATOR'S INTRODUCTION" and intro.getparent() is body
    front = []
    for el in body:
        if el is intro:
            break
        front.append(el)
    assert [local(e) for e in front] == (
        ["header", "div", "div", "h1"] + ["div"] * 18 + ["hr", "p", "hr", "p"]), [local(e) for e in front]
    ft = " | ".join(text(e) for e in front)
    for s in ("START OF THE PROJECT GUTENBERG EBOOK", "(NIETZSCHE'S AUTOBIOGRAPHY)", "ANTHONY M. LUDOVICI",
              "PAUL V. COHN — FRANCIS BICKLEY", "HYMN TO LIFE (composed by F. NIETZSCHE)",
              "Edited by Dr Oscar Levy", "Volume Seventeen", "T.N. FOULIS", "1911",
              "CONTENTS TRANSLATOR'S INTRODUCTION PREFACE"):
        assert s in ft, s
    assert front[0].get("id") == "pg-header" and front[-1].get("id") == "pgepubid00001" and not text(front[-1])
    for el in front[:-1]:                  # keep the empty page-number paragraph (NCX page list)
        el.tail = None
        body.remove(el)
    op = etree.Element(f"{{{XHTML}}}p")
    op.text = OPENING
    op.tail = "\n"
    intro.addprevious(op)
    del intro.attrib["id"]                 # the Introduction's TOC anchor now opens with the opening
    op.set("id", "pgepubid00002")

    # ---- footnotes ------------------------------------------------------------------------------
    marks = [a for p in (p0, p1, p2) for a in p.all("a", cls="fnanchor")]
    assert len(marks) == 46 and all(re.fullmatch(r"\[\d\]", text(a)) for a in marks), len(marks)
    targets = [a for p in (p0, p1, p2) for a in p.all("a", id_prefix="FNanchor_")]
    assert len(targets) == 46, len(targets)
    notes = [d for p in (p0, p1, p2) for d in p.all("div", cls="footnote")]
    assert len(notes) == 46, len(notes)
    for d in notes:
        assert re.match(r"\[\d\] ", text(d)), text(d)[:60]
    for a in marks + targets:
        remove(a)
    for d in notes:
        drop_footnote(d)
    # Ludovici's "(listige)" after "artful" (its marker was inside the brackets).
    li = [i for i in p1.all("i") if text(i) == "listige"]
    assert len(li) == 1
    prev = li[0].getprevious()
    holder, attr = (prev, "tail") if prev is not None else (li[0].getparent(), "text")
    assert getattr(holder, attr).endswith("spread artful (") and li[0].tail.startswith(") Church music")
    setattr(holder, attr, getattr(holder, attr)[:-2])
    li[0].tail = li[0].tail[1:]
    remove(li[0])
    # "perhaps even the liberum veto" lost its full stop where the marker was.
    lv = [i for i in p0.all("i") if text(i) == "liberum veto"]
    assert len(lv) == 1 and lv[0].tail.startswith(" When I think"), [i.tail for i in lv]
    lv[0].tail = "." + lv[0].tail
    # "The Dawn of Day, The perfect lucidity" (Why I Am So Wise 1)
    dd = [i for i in p0.all("i") if i.text == "The Dawn of Day," and (i.tail or "").startswith(" The perfect")]
    assert len(dd) == 1 and not len(dd[0])
    dd[0].text = "The Dawn of Day."
    # A literal "[6]" typed after "THE HALCYONIAN" (the linked [6] is after FINALE).
    assert sub(p2.body(), r"^THE HALCYONIAN\[6\]$", "THE HALCYONIAN", re.M) == 1

    # ---- headings -----------------------------------------------------------------------------
    for n, old, new in HEADINGS:
        hits = [e for e in pages[n].body().iter()
                if isinstance(e.tag, str) and local(e) in ("h2", "h3", "h4", "p") and text(e) == old]
        assert len(hits) == 1, (n, old, len(hits))
        set_heading(hits[0], new)
    for n, old in SUBHEADS:
        hits = [d for d in pages[n].all("div") if text(d) == old]
        assert len(hits) == 1 and local(hits[0].getprevious()) == "h3", (old, len(hits))
        remove(hits[0])
    two = [p for p in p0.all("p", cls="parnum") if text(p) == "2."]
    assert len(two) == 1
    set_text(two[0], "2")
    # The half-title "Ecce Homo / How One Becomes What One Is" opens "Why I Am So Wise".
    eh = one(p0, "//h:h3[@id='pgepubid00018']")
    wise = one(p0, "//h:h2[@id='pgepubid00020']")
    assert text(eh) == "Ecce Homo" and text(wise) == "Why I Am So Wise"
    del eh.attrib["id"]
    del wise.attrib["id"]
    eh.set("id", "pgepubid00020")

    # ---- poems ------------------------------------------------------------------------------
    for n, old, new in POEM_TITLES:
        retitle_line(pages[n], old, new)
    k = 0
    for node, attr in text_nodes(p2):
        s = getattr(node, attr)
        s2, m = re.subn(r"(?m)^(\s*)I(\s*)$", r"\g<1>1\g<2>", s)
        if m:
            setattr(node, attr, s2)
            k += m
    assert k == 2, k                       # part "I" of The Sun Sinks and of Fame and Eternity
    for n, end, cont in JOINS:
        join_lines(pages[n], end, cont)

    # The New Columbus' last stanza, printed a second time inside "In Lonesomeness".
    nc = [s for s in p1.all("span") if text(s) == "Ne'er can we give up this game—"]
    assert len(nc) == 2
    s1 = nc[1]
    # ...heart.<br/>(b0)Firmly let us plant our feet,<br/>(b1)<span>Ne'er ...</span><br/>(b2)
    # From the distance what doth greet?<br/>(b3)<span pageno/><span>One death, ...</span><br/>(b4)
    # <br/>The cawing crows
    b1 = s1.getprevious()
    b0 = b1.getprevious()
    assert local(b1) == "br" and not b1.tail.strip()
    assert local(b0) == "br" and b0.tail.strip() == "Firmly let us plant our feet,"
    assert (b0.getprevious().tail or "").strip() == "" and (b0.getprevious().getprevious().tail or "").strip() \
        == "Fool! in grim ice thy bleeding heart."
    b2 = s1.getnext()
    assert local(b2) == "br" and b2.tail.strip() == "From the distance what doth greet?"
    b3 = b2.getnext()
    assert local(b3) == "br" and not b3.tail.strip()
    pg = b3.getnext()
    assert "x-ebookmaker-pageno" in (pg.get("class") or "") and not text(pg)
    s2 = pg.getnext()
    assert text(s2) == "One death, one happiness, one fame."
    b4 = s2.getnext()
    assert local(b4) == "br" and not (b4.tail or "").strip()
    assert (b4.getnext().tail or "").strip() == "The cawing crows"
    for el in (b0, b1, s1, b2, b3, s2, b4):
        el.tail = None
        el.getparent().remove(el)
    pg.tail = None
    assert text(p1.body()).count("Firmly let us plant our feet,") == 1

    # Ludovici's bracketed note on the fragment numbering.
    nb = [p for p in p2.all("p") if text(p).startswith("[The numbering given corresponds")]
    assert len(nb) == 1 and text(nb[0]).endswith("several fragments having been omitted.—TR.]")
    remove(nb[0])
    for p in (p0, p1, p2):
        t = text(p.body())
        assert not re.search(r"\[\d+\]|—TR\.|—Tr\.", t), (p.name, re.findall(r".{30}(?:\[\d+\]|—TR\.).{10}", t))

    # ---- Hymn to Life (score) -------------------------------------------------------------------
    hy = one(p2, "//h:h2[@id='pgepubid00226']")
    assert text(hy) == "HYMN TO LIFE."
    cred = hy.getnext()
    assert local(cred) == "p" and text(cred).startswith("For Chorus and Orchestra. WORDS BY LOU SALOMÉ.")
    figs = [d for d in p2.all("div", cls="figcenter")]
    assert len(figs) == 6 and all(d.xpath(".//h:img[contains(@src,'hymn')]", namespaces={"h": XHTML}) for d in figs)
    for el in [hy, cred] + figs:
        remove(el)
    # nothing readable may follow the last fragment
    tail_text = text(p2.body()).split("It really seems that we have a path.\"")[-1]
    assert not tail_text.strip(), tail_text[:80]

    # ---- typos and spoken forms -------------------------------------------------------------
    # Digits OCR'd in italics: "worth-<i>1</i> lessness", "A countenance <i>90</i> dark".
    for pg, digit, before, after, new_before, new_after in (
            (p0, "1", "the absolute worth-", " lessness of German", "the absolute worth", "lessness of German"),
            (p2, "90", "A countenance ", " dark is brewed", "A countenance so", " dark is brewed")):
        it = [i for i in pg.all("i") if text(i) == digit]
        hits = []
        for i in it:
            prev = i.getprevious()
            holder, attr = (prev, "tail") if prev is not None else (i.getparent(), "text")
            if (getattr(holder, attr) or "").endswith(before) and (i.tail or "").startswith(after):
                hits.append((i, holder, attr))
        assert len(hits) == 1, (digit, len(hits))
        i, holder, attr = hits[0]
        setattr(holder, attr, getattr(holder, attr)[:-len(before)] + new_before + new_after + i.tail[len(after):])
        i.tail = None
        i.getparent().remove(i)
    bad = []
    for n, pat, rep, want in TYPOS + SPEECH:
        # a space in a pattern matches any run of whitespace (the source wraps its lines)
        got = sub(pages[n].body(), pat.replace(" ", r"\s+"), lambda m, r=rep: r, re.M)
        if got != want:
            bad.append((n, pat, got, want))
    assert not bad, bad
    k = sum(sub(p.body(), "æ", "ae") + sub(p.body(), "Æ", "Ae") for p in (p0, p1, p2))
    assert k == 12, k

    # ---- table of contents ---------------------------------------------------------------------
    toc = [t for _, t in book.toc_titles()]
    assert set(toc) == set(TOC), (set(toc) ^ set(TOC))
    book.retitle(lambda t: TOC[t] if t in TOC else t)
    book.set_meta(title="Ecce Homo", author="Friedrich Nietzsche")
