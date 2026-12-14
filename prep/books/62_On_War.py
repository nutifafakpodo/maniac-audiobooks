"""On War — Carl von Clausewitz, tr. J. J. Graham (1874), new and revised edition with an
introduction and notes by F. N. Maude (London, 1909; Project Gutenberg #1946) — cleaning rules.

Spine: wrap0000 (cover), h-0 (PG header, title page, CONTENTS table), h-1 (Maude's Introduction),
h-2 (Marie von Clausewitz's Preface to the First Edition), h-3 (Clausewitz's Notice and the
unfinished memorandum), h-4 (The Introduction of the Author), h-5 (Graham's Brief Memoir),
h-6 .. h-133 (Books I-VIII, one chapter per file; the A/B halves of VI.XX, VIII.III and VIII.VI
are separate files), h-134 (PG licence). The OEBPS folder also holds 19 stray files of another
book (65903) that are not in the spine; they are left alone.

What this does (see POLICY.md):
  * Opening: h-0 is dropped (the title page, read before as a chapter of seven fragments "On War /
    by General Carl von Clausewitz / TRANSLATED BY COLONEL J.J. GRAHAM / 1874 was 1st edition of
    this translation. 1909 was the London reprinting. / NEW AND REVISED EDITION ... / COLONEL F.N.
    MAUDE C.B. (LATE R.E.) / EIGHTH IMPRESSION IN THREE VOLUMES", plus the CONTENTS table, which
    Maniac did not read). One paragraph "On War. By Carl von Clausewitz. Translated by J. J.
    Graham." now opens the first chapter (Maude's Introduction). h-134 (PG licence) is dropped.
  * Front matter kept: Maude's Introduction (readable prose about Clausewitz's influence, ending with
    a verse passage from the Bhagavad Gita, about 2,500 words), Marie von Clausewitz's Preface,
    Clausewitz's Notice and memorandum, The Introduction of the Author, and Graham's Brief Memoir.
    Fixes there: "conduct of crowds I do not wish" -> "conduct of crowds. I do not wish" (lost full
    stop); the signatures "COL. F. N. MAUDE, C.B., late R.E." -> "Colonel F. N. Maude, C.B., late
    R.E.", "MARIE VON CLAUSEWITZ, / Born Countess Brühl, / Oberhofmeisterinn to H.R.H. the Princess
    William." -> one line in normal case, "J. J. GRAHAM (Col.)" -> "Colonel J. J. Graham.".
  * Footnotes. The 62 note paragraphs "(*) ..." (one holding two notes, "(*)" and "(**)"; three
    numbered "(*1.)".."(*3.)") stand right after the paragraph carrying the marker and were all read.
    Most are Maude's ("—EDITOR", "—ED.", or unsigned glosses about 1870, Moltke, long-range
    weapons, Liao-Yang 1904), Graham's ("—TR.": the German mile, the transposed "ebenen" /
    "gebirgigen", "8th Chapter"), the German editor's ("A. d. H.", "Compare Hinterlassene Werke ...")
    or bare dates, identifications, citations and cross-references. These 59 are deleted (listed in
    DROP_NOTES). Following the Mill/Russell/James modules, Clausewitz's own three explanatory notes
    are kept as plain paragraphs where they stand (KEEP_NOTES): the "two lions" note in The
    Introduction of the Author, "Philippsburg was the pattern of a badly-placed fortress ..." (VI.XI)
    and the long note on Frederick the Great at Kollin (VIII.III A; its "Battle of Kollen" ->
    "Kollin", the spelling used everywhere else). All 64 in-text markers "(*)", "(**)", "(*1)" ..
    "(*3)" go, including those in the headings "The Battle(*)" and "On the Culminating Point of
    Victory(*)". The one paragraph a note split mid-sentence (IV.VII: "... in every combat a point
    of time" / "when it may be regarded as decided ...") is joined again.
  * Headings. Every TOC entry for a numbered section ("1. INTRODUCTION." .. "28. RESULT FOR THEORY."
    in I.I, the 46 sections of II.II, the four of II.III, "OBSERVATION." and its four sections in
    III.I, "The Dynamic Law of War", "ITS DECISION", and the numbered sections of V.II, V.V, V.XIV,
    VI.I, VI.VI and VI.XVI) is deleted, so each chapter is one chapter (before: 233 chapters, many of
    them one paragraph long). The sections themselves stay in the text: the ALL-CAPS ones are put in
    sentence case ("13. There is only one cause which can suspend the action, and this seems to be
    only possible on one side in any case.", "17. First speciality.—Moral forces and their effects.
    (Hostile feeling.)"); "18 A SECOND GROUND" gets its missing full stop. The in-text h3 headings in
    capitals are title-cased ("Book I. / On the Nature of War", "Chapter I. / What is War?",
    "Sketches for Book VII / The Attack", "Brief Memoir of General Clausewitz / (By Translator)").
    The source misnumbers VI.XXII as "CHAPTER XX. The Cordon"; heading and title now say XXII.
  * Chapter titles (133: five front-matter pieces and 128 chapters): "Editor's Introduction", "Preface to the First Edition", "Notice", "The
    Author's Introduction", "Brief Memoir of General Clausewitz", then "Book I, Chapter I: What Is
    War?" ... "Book VIII, Chapter IX: Plan of War When the Destruction of the Enemy Is the Object".
    A book's own entry (which opens the same file as its first chapter) takes the first chapter's
    title so the "Book I. On the Nature of War" heading is read at the start of that chapter. The
    A/B halves that are separate files become "Book VI, Chapter XX A: Defence of Swamps" / "... XX B:
    Inundations", "Book VIII, Chapter III A/B", "Book VIII, Chapter VI A/B". "(continued)" is written
    "(Continued)" throughout and run-together subtitles get a dash ("Tension and Rest — The Dynamic
    Law of War", "Defence of a Theatre of War (Continued) — Successive Resistance").
  * ALL-CAPS emphasis in the text (the e-text's way of rendering italics) put in lower case, e.g.
    "by the LAWS OF PROBABILITY", "THAT HE WAITS FOR A MORE FAVOURABLE MOMENT FOR ACTION", "the
    ESSENCE OF MILITARY GENIUS", "—OBSTINACY.", "the REAL CRITICAL INQUIRY", "JUDGMENT ACCORDING TO
    THE RESULT", "the SUPREME DECISION", "(METHODISMUS)" -> "(Methodismus)" (see CAPS).
  * Three preformatted tables read as run-on dots and rules are written as sentences: the
    offensive/defensive scheme in IV.V; the allied strengths in VIII.IX ("Austria .............250,000
    ... ————— Total: ......725,000"); and the Netherlands army in VIII.IX, joined to its continuation
    "of whom about 50,000 should be set aside ...".
  * generic() writes "&c. &c." as "et cetera. et cetera." (12x) and "&c.?" as "et cetera.?"; these
    become "et cetera, et cetera" and "et cetera?".
  * Typing errors (each asserted once): comspelled -> compelled, "an dcovered" -> "and covered",
    detatchment, enchanced, facilility, peculiarties, preperly, stragetic, underdertake,
    "realeaux of gold" -> "rouleaux", conterminious, appearence, "four milesis" -> "four miles is",
    "respect and and caution", "acquires a a means", "for a a few days", "that’s, in all
    campaigns" -> "that is,", "German Con-federation" -> "Confederation".
  Kept on purpose: the e-text's lettered and numbered lists (a., b., aa., 1, 2, 3), which are
  Clausewitz's own; the German editor's short note introducing the passages at the end of III.I
  ("In an earlier manuscript of the second book ..."); the French line "Tel brille au second qui
  s’éclipse au premier."; Maude's German motto; the lines-of-communication figure in VI.XXIV (an
  image Maniac does not read; the prose names its points a b, c d, e).
"""
import re
from lxml import etree
from epubtools import XHTML, local, remove, set_text, sub, text, titlecase

PFX = "4938563310681378953_1946-h-"
OPENING = "On War. By Carl von Clausewitz. Translated by J. J. Graham."

KEEP_NOTES = {   # file -> first words of Clausewitz's own notes (kept, "(*) " removed)
    4: "(*) That this is not the case in the works of many military writers",
    80: "(*) Philippsburg was the pattern of a badly-placed fortress",
    125: "(*) Had Frederick the Great gained the Battle of Kollen",
}
DROP_NOTES = [
    (3, "(*) Herr Clausewitz evidently had before his min"),
    (5, "(*) “Campaign in Russia in 1812”; translated fro"),
    (6, "(*) Clausewitz alludes here to the “Wars of Libe"),
    (6, "(*) It must be remembered that all this antedate"),
    (13, "(*) The War of 1870 furnishes a marked illustrat"),
    (16, "(*) The analogy has become much closer since Cla"),
    (18, "(*) Compare Hinterlassene Werke, 2nd edition, vo"),
    (18, "(*) Compare Hinterlassene Werke, 2nd edition, vo"),
    (18, "(*) Compare Hinterlassene Werke, 2nd edition. vo"),
    (18, "(*) “Frage an der Schicksal,” a familiar quotati"),
    (19, "(*) General Scharnhorst died in 1813, of a wound"),
    (19, "(*) Frederick the Great’s celebrated entrenched "),
    (20, "(*) This paragraph refers to the works of Lloyd,"),
    (20, "(*) The whole of this chapter is directed agains"),
    (23, "(*) Written shortly after the Great Napoleonic c"),
    (24, "(*) Clausewitz is, of course, thinking of the lo"),
    (25, "(*) Beaulieu, Benedek, Bazaine, Buller, Melas, M"),
    (27, "(*) Tempelhof and Montalembert are the first we "),
    (27, "(*) The Prussians at Jena, 1806. Wellington at W"),
    (27, "(*) Owing to our freedom from invasion, and to t"),
    (28, "(*) Railways, steamships, and telegraphs have, h"),
    (28, "(*) Tempelhof, The Veteran, Frederick the Great."),
    (28, "(*) Blücher believed his march to be covered by "),
    (31, "(*) See chaps. xiii., and xiv., Book III and cha"),
    (31, "(*) Compare Book VII., second edition, p. 56."),
    (32, "(*) Refers to the destruction of Vandamme’s colu"),
    (39, "(*) The relief of the fighting line played a gre"),
    (41, "(*) Soor, or Sohr, Sept. 30, 1745; Hennersdorf, "),
    (43, "(*) The increase in the relative range of artill"),
    (44, "(*) Under the then existing conditions of armame"),
    (44, "(*) October 14, 1806."),
    (44, "(*) The celebrated charge at night upon Marmont’"),
    (44, "(*) August 12, 1759."),
    (44, "(*) This, however, was not Napoleon’s view. A vi"),
    (45, "(*) Note the custom of sending formal challenges"),
    (45, "(*) November 5, 1757."),
    (45, "(*) Or Sohr, September 30, 1745."),
    (46, "(*) Clausewitz still uses the word “die Hauptsch"),
    (46, "(*) Relatively, that is say to the shock of form"),
    (48, "(*) “Schlacht”, from schlachten = to slaughter."),
    (48, "(*) On the Continent only, it still preserves fu"),
    (48, "(*) This was Moltke’s essential idea in his prep"),
    (49, "(*) Waterloo."),
    (49, "(*) Gorschen or Lutzen, May 2, 1813; Gross Beere"),
    (49, "(*) This point is exceptionally well treated by "),
    (49, "(*) At Hanau (October 30, 1813), the Bavarians s"),
    (50, "(*) Allusion is here made to the works of Lloyd "),
    (50, "(*) June 19, 1757. (**) January 30, 1814."),
    (51, "(*) All these difficulties obviously become incr"),
    (51, "(*) October 14, 1758."),
    (59, "(*) Here, as well as elsewhere, by the word mile"),
    (63, "(*) All these figures are taken from Chambray. V"),
    (64, "(*) 8th Chapter.—Tr."),
    (85, "(*) As it is conceived that the words “ebenen” a"),
    (122, "(*) See Chapters IV. and V."),
    (125, "(*1.) Book I., Chapter I."),
    (125, "(*2.) Book I., Chapter I."),
    (125, "(*3.) Book VII., Chapters IV. and V. (Culminatin"),
    (133, "(*) This chapter was probably written in 1828, s"),
]

# TOC entry (pgepubid number) -> new title; None deletes the entry (the text continues the chapter).
# Entries not listed (front matter of h-0, licence) go with their dropped pages.
SECTION_ENTRIES = (list(range(11, 39)) + list(range(49, 95)) + list(range(96, 100)) + list(range(105, 110))
                   + [127, 138, 147, 148, 149, 153, 154, 155, 165, 166, 167, 168, 175, 176,
                      182, 183, 184, 185, 186, 197, 198, 199, 200])
FIRST_CHAPTER_OF_BOOK = {10: 9, 47: 46, 104: 103, 129: 128, 145: 144, 174: 173, 217: 216, 240: 239}
TOC = {
    4: "Editor's Introduction",
    5: "Preface to the First Edition",
    6: "Notice",
    7: "The Author's Introduction",
    8: "Brief Memoir of General Clausewitz",
    10: "Book I, Chapter I: What Is War?",
    39: "Book I, Chapter II: Ends and Means in War",
    40: "Book I, Chapter III: The Genius for War",
    41: "Book I, Chapter IV: Of Danger in War",
    42: "Book I, Chapter V: Of Bodily Exertion in War",
    43: "Book I, Chapter VI: Information in War",
    44: "Book I, Chapter VII: Friction in War",
    45: "Book I, Chapter VIII: Concluding Remarks",
    47: "Book II, Chapter I: Branches of the Art of War",
    48: "Book II, Chapter II: On the Theory of War",
    95: "Book II, Chapter III: Art or Science of War",
    100: "Book II, Chapter IV: Methodicism",
    101: "Book II, Chapter V: Criticism",
    102: "Book II, Chapter VI: On Examples",
    104: "Book III, Chapter I: Strategy",
    110: "Book III, Chapter II: Elements of Strategy",
    111: "Book III, Chapter III: Moral Forces",
    112: "Book III, Chapter IV: The Chief Moral Powers",
    113: "Book III, Chapter V: Military Virtue of an Army",
    114: "Book III, Chapter VI: Boldness",
    115: "Book III, Chapter VII: Perseverance",
    116: "Book III, Chapter VIII: Superiority of Numbers",
    117: "Book III, Chapter IX: The Surprise",
    118: "Book III, Chapter X: Stratagem",
    119: "Book III, Chapter XI: Assembly of Forces in Space",
    120: "Book III, Chapter XII: Assembly of Forces in Time",
    121: "Book III, Chapter XIII: Strategic Reserve",
    122: "Book III, Chapter XIV: Economy of Forces",
    123: "Book III, Chapter XV: Geometrical Element",
    124: "Book III, Chapter XVI: On the Suspension of the Act in War",
    125: "Book III, Chapter XVII: On the Character of Modern War",
    126: "Book III, Chapter XVIII: Tension and Rest — The Dynamic Law of War",
    129: "Book IV, Chapter I: Introductory",
    130: "Book IV, Chapter II: Character of a Modern Battle",
    131: "Book IV, Chapter III: The Combat in General",
    132: "Book IV, Chapter IV: The Combat in General (Continuation)",
    133: "Book IV, Chapter V: On the Signification of the Combat",
    134: "Book IV, Chapter VI: Duration of Combat",
    135: "Book IV, Chapter VII: Decision of the Combat",
    136: "Book IV, Chapter VIII: Mutual Understanding as to a Battle",
    137: "Book IV, Chapter IX: The Battle — Its Decision",
    139: "Book IV, Chapter X: Effects of Victory",
    140: "Book IV, Chapter XI: The Use of the Battle",
    141: "Book IV, Chapter XII: Strategic Means of Utilising Victory",
    142: "Book IV, Chapter XIII: Retreat After a Lost Battle",
    143: "Book IV, Chapter XIV: Night Fighting",
    145: "Book V, Chapter I: General Scheme",
    146: "Book V, Chapter II: Theatre of War, Army, Campaign",
    150: "Book V, Chapter III: Relation of Power",
    151: "Book V, Chapter IV: Relation of the Three Arms",
    152: "Book V, Chapter V: Order of Battle of an Army",
    156: "Book V, Chapter VI: General Disposition of an Army",
    157: "Book V, Chapter VII: Advanced Guard and Out-Posts",
    158: "Book V, Chapter VIII: Mode of Action of Advanced Corps",
    159: "Book V, Chapter IX: Camps",
    160: "Book V, Chapter X: Marches",
    161: "Book V, Chapter XI: Marches (Continued)",
    162: "Book V, Chapter XII: Marches (Continued)",
    163: "Book V, Chapter XIII: Cantonments",
    164: "Book V, Chapter XIV: Subsistence",
    169: "Book V, Chapter XV: Base of Operations",
    170: "Book V, Chapter XVI: Lines of Communication",
    171: "Book V, Chapter XVII: On Country and Ground",
    172: "Book V, Chapter XVIII: Command of Ground",
    174: "Book VI, Chapter I: Offence and Defence",
    177: "Book VI, Chapter II: The Relations of the Offensive and Defensive to Each Other in Tactics",
    178: "Book VI, Chapter III: The Relations of the Offensive and Defensive to Each Other in Strategy",
    179: "Book VI, Chapter IV: Convergence of Attack and Divergence of Defence",
    180: "Book VI, Chapter V: Character of the Strategic Defensive",
    181: "Book VI, Chapter VI: Extent of the Means of Defence",
    187: "Book VI, Chapter VII: Mutual Action and Reaction of Attack and Defence",
    188: "Book VI, Chapter VIII: Methods of Resistance",
    189: "Book VI, Chapter IX: Defensive Battle",
    190: "Book VI, Chapter X: Fortresses",
    191: "Book VI, Chapter XI: Fortresses (Continued)",
    192: "Book VI, Chapter XII: Defensive Position",
    193: "Book VI, Chapter XIII: Strong Positions and Entrenched Camps",
    194: "Book VI, Chapter XIV: Flank Positions",
    195: "Book VI, Chapter XV: Defence of Mountains",
    196: "Book VI, Chapter XVI: Defence of Mountains (Continued)",
    201: "Book VI, Chapter XVII: Defence of Mountains (Continued)",
    202: "Book VI, Chapter XVIII: Defence of Streams and Rivers",
    203: "Book VI, Chapter XIX: Defence of Streams and Rivers (Continued)",
    204: "Book VI, Chapter XX A: Defence of Swamps",
    205: "Book VI, Chapter XX B: Inundations",
    206: "Book VI, Chapter XXI: Defence of Forests",
    207: "Book VI, Chapter XXII: The Cordon",
    208: "Book VI, Chapter XXIII: Key to the Country",
    209: "Book VI, Chapter XXIV: Operating Against a Flank",
    210: "Book VI, Chapter XXV: Retreat into the Interior of the Country",
    211: "Book VI, Chapter XXVI: Arming the Nation",
    212: "Book VI, Chapter XXVII: Defence of a Theatre of War",
    213: "Book VI, Chapter XXVIII: Defence of a Theatre of War (Continued)",
    214: "Book VI, Chapter XXIX: Defence of a Theatre of War (Continued) — Successive Resistance",
    215: "Book VI, Chapter XXX: Defence of a Theatre of War (Continued) — When No Decision Is Sought For",
    217: "Book VII, Chapter I: The Attack in Relation to the Defence",
    218: "Book VII, Chapter II: Nature of the Strategical Attack",
    219: "Book VII, Chapter III: Of the Objects of Strategical Attack",
    220: "Book VII, Chapter IV: Decreasing Force of the Attack",
    221: "Book VII, Chapter V: Culminating Point of the Attack",
    222: "Book VII, Chapter VI: Destruction of the Enemy’s Armies",
    223: "Book VII, Chapter VII: The Offensive Battle",
    224: "Book VII, Chapter VIII: Passage of Rivers",
    225: "Book VII, Chapter IX: Attack on Defensive Positions",
    226: "Book VII, Chapter X: Attack on an Entrenched Camp",
    227: "Book VII, Chapter XI: Attack on a Mountain",
    228: "Book VII, Chapter XII: Attack on Cordon Lines",
    229: "Book VII, Chapter XIII: Manoeuvring",
    230: "Book VII, Chapter XIV: Attack on Morasses, Inundations, Woods",
    231: "Book VII, Chapter XV: Attack on a Theatre of War with the View to a Decision",
    232: "Book VII, Chapter XVI: Attack on a Theatre of War without the View to a Great Decision",
    233: "Book VII, Chapter XVII: Attack on Fortresses",
    234: "Book VII, Chapter XVIII: Attack on Convoys",
    235: "Book VII, Chapter XIX: Attack on the Enemy’s Army in Its Cantonments",
    236: "Book VII, Chapter XX: Diversion",
    237: "Book VII, Chapter XXI: Invasion",
    238: "Book VII, Chapter XXII: On the Culminating Point of Victory",
    240: "Book VIII, Chapter I: Introduction",
    241: "Book VIII, Chapter II: Absolute and Real War",
    242: "Book VIII, Chapter III A: Interdependence of the Parts in War",
    243: "Book VIII, Chapter III B: On the Magnitude of the Object of the War, and the Efforts to Be Made",
    244: "Book VIII, Chapter IV: Ends in War More Precisely Defined — Overthrow of the Enemy",
    245: "Book VIII, Chapter V: Ends in War More Precisely Defined (Continued) — Limited Object",
    246: "Book VIII, Chapter VI A: Influence of the Political Object on the Military Object",
    247: "Book VIII, Chapter VI B: War as an Instrument of Policy",
    248: "Book VIII, Chapter VII: Limited Object — Offensive War",
    249: "Book VIII, Chapter VIII: Limited Object — Defence",
    250: "Book VIII, Chapter IX: Plan of War When the Destruction of the Enemy Is the Object",
}

# ALL-CAPS emphasis: (file, exact source text, replacement)
CAPS = [
    (6, "by the LAWS OF PROBABILITY", "by the laws of probability"),
    (6, "THAT HE WAITS FOR A MORE FAVOURABLE MOMENT FOR ACTION", "that he waits for a more favourable moment for action"),
    (6, "EXPECTATION OF A MORE FAVOURABLE MOMENT", "expectation of a more favourable moment"),
    (6, "party THE DESIRED time", "party the desired time"),
    (8, "is termed GENIUS.", "is termed genius."),
    (8, "the ESSENCE OF MILITARY GENIUS", "the essence of military genius"),
    (8, "AN HARMONIOUS ASSOCIATION OF POWERS", "an harmonious association of powers"),
    (8, "of it—OBSTINACY.", "of it—obstinacy."),
    (8, "A FAULT OF THE FEELINGS", "a fault of the feelings"),
    (15, "that of a BASE,", "that of a base,"),
    (15, "RAISES ITSELF ABOVE RULES", "raises itself above rules"),
    (16, "idea of a THEORY.", "idea of a theory."),
    (17, "(METHODISMUS)", "(Methodismus)"),
    (18, "we separate the CRITICAL.", "we separate the critical."),
    (18, "In this CRITICAL three", "In this critical three"),
    (18, "the REAL CRITICAL INQUIRY", "the real critical inquiry"),
    (18, "The critical CONSIDERATION", "The critical consideration"),
    (18, "through the RESULT. But", "through the result. But"),
    (18, "JUDGMENT ACCORDING TO THE RESULT", "judgment according to the result"),
    (24, "confusing the SPIRIT of", "confusing the spirit of"),
    (32, "the SUPREME DECISION", "the supreme decision"),
]

# Typing errors: (file, exact source text, replacement)
TYPOS = [
    (1, "conduct of crowds I do not wish", "conduct of crowds. I do not wish"),
    (64, "In modern wars, that’s, in all", "In modern wars, that is, in all"),
    (94, "comspelled", "compelled"),
    (96, "intersected an dcovered", "intersected and covered"),
    (84, "A small detatchment", "A small detachment"),
    (49, "very much enchanced", "very much enhanced"),
    (62, "greater facilility of", "greater facility of"),
    (89, "some peculiarties to", "some peculiarities to"),
    (79, "not preperly belonging", "not properly belonging"),
    (69, "that the stragetic attack", "that the strategic attack"),
    (79, "to underdertake something", "to undertake something"),
    (35, "played with realeaux of gold", "played with rouleaux of gold"),
    (97, "boundaries conterminious with", "boundaries conterminous with"),
    (124, "make its appearence in", "make its appearance in"),
    (79, "three or four milesis a simple", "three or four miles is a simple"),
    (64, "respect and and caution", "respect and caution"),
    (78, "acquires a a means", "acquires a means"),
    (79, "for a a few days", "for a few days"),
    (125, "the Battle of Kollen,", "the Battle of Kollin,"),
]

TABLE_SCHEME = ("Offensive: 1. Destruction of enemy’s force. 2. Conquest of a place. 3. Conquest of some object. "
                "Defensive: 1. Destruction of enemy’s force. 2. Defence of a place. 3. Defence of some object.")
TABLE_ALLIES = ("Austria, 250,000; Prussia, 200,000; the rest of Germany, 150,000; Netherlands, 75,000; "
                "England, 50,000; total, 725,000.")
TABLE_NETHERLANDS = ("1. That in the Netherlands: 200,000 Prussians, 75,000 Netherlanders, 25,000 English, 50,000 "
                     "North German Confederation, total, 350,000, be assembled,")

WORDS = {"war": "War", "wars": "Wars"}


def P(s):
    el = etree.Element(f"{{{XHTML}}}p")
    el.text = s
    return el


def sentence_case(s):
    """'13. THERE IS ONLY ONE CAUSE ... IN ANY CASE.' -> '13. There is only one cause ... in any case.'"""
    s = s.lower()
    s = re.sub(r"(^[\s\d.—]*|[.?!;]\s+|—|\(|“)([a-z])", lambda m: m.group(1) + m.group(2).upper(), s)
    s = re.sub(r"\b(war|wars)\b", lambda m: WORDS[m.group(1)], s)
    return s.replace("“art of War”", "“Art of War”").replace("(art of War.)", "(Art of War.)")


def text_nodes(el):
    """(owner, attr) pairs for every text node inside el."""
    out = [(el, "text")] if el.text else []
    for c in el.iterdescendants():
        if not isinstance(c.tag, str):
            continue
        if c.text:
            out.append((c, "text"))
        if c.tail:
            out.append((c, "tail"))
    return out


def one(page, old, new):
    """Replace one exact occurrence of old inside a paragraph of page (old may span tags only if the paragraph is plain)."""
    hits = [p for p in page.blocks() if old in text(p)]
    assert len(hits) == 1, (page.name, old, len(hits))
    p = hits[0]
    if sub(p, re.escape(old), new.replace("\\", r"\\")) == 1:
        return
    # the phrase crosses an inline tag or a line break: rewrite the paragraph as plain text
    t = text(p)
    assert t.count(old) == 1, (page.name, old)
    set_text(p, t.replace(old, new))


def fix(book):
    pages = {int(m.group(1)): p for p in book.pages() if (m := re.search(r"_1946-h-(\d+)\.htm", p.name))}
    assert sorted(pages) == list(range(135)), sorted(pages)

    # ---------- Title page / contents and licence ----------
    h0 = pages[0]
    assert [text(e) for e in h0.all("h1")] == ["On War"]
    assert [text(e) for e in h0.all("h2")][-1] == "by General Carl von Clausewitz"
    assert [text(e) for e in h0.all("h3")] == ["TRANSLATED BY COLONEL J.J. GRAHAM", "Contents"]
    book.drop_page(PFX + "0.htm")
    assert pages[134].xpath("//*[@id='pg-footer']"), "licence page not where expected"
    book.drop_page(PFX + "134.htm")

    intro = pages[1].xpath("//*[@id='pgepubid00004']")
    assert len(intro) == 1 and text(intro[0]).startswith("INTRODUCTION The Germans interpret"), "Introduction"
    intro[0].insert(0, P(OPENING))

    # ---------- Footnotes ----------
    body = [pages[i] for i in range(1, 134)]
    dropped, kept = [], []
    for i, pg in zip(range(1, 134), body):
        for p in pg.all("p"):
            t = text(p)
            if not t.startswith("(*"):
                continue
            if i in KEEP_NOTES and t.startswith(KEEP_NOTES[i]):
                assert sub(p, r"^\s*\(\*\)\s*", "") == 1, t
                p.attrib.pop("class", None)
                kept.append(i)
            else:
                dropped.append((i, t[:48]))
                remove(p)
    assert sorted(kept) == sorted(KEEP_NOTES), kept
    assert dropped == DROP_NOTES, [d for d in dropped if d not in DROP_NOTES]

    # The note in IV.VII split a sentence: join the two halves again.
    first = [p for p in pages[44].all("p") if text(p).endswith("there is in every combat a point of time (*)")]
    assert len(first) == 1
    second = first[0].getnext()
    assert local(second) == "p" and text(second).startswith("when it may be regarded as decided"), text(second)
    set_text(first[0], text(first[0])[:-len(" (*)")] + " " + text(second))
    remove(second)

    # In-text markers.
    n = sum(sub(pg.body(), r"\s?\(\*{1,2}\d?\)", "") for pg in body)
    assert n == 63, n          # 64 markers; the one in IV.VII went with the join above
    assert not any("(*" in text(pg.body()) for pg in body)

    # ---------- Headings ----------
    k = 0
    for i, pg in zip(range(1, 134), body):
        for h in pg.all("h3"):
            assert sub(h, r"\bCHAPTER\b", "Chapter") <= 1
            for owner, attr in text_nodes(h):
                s = getattr(owner, attr)
                if re.search(r"[A-Z]{2}", s) and not re.search(r"[a-z]", s):
                    setattr(owner, attr, titlecase(s))
            k += 1
        for h in pg.all("h4"):
            if re.search(r"[a-z]", text(h)):
                continue
            for owner, attr in text_nodes(h):
                if getattr(owner, attr).strip():
                    setattr(owner, attr, sentence_case(getattr(owner, attr)))
            k += 1
    assert k == 225, k                   # 146 h3 + 79 all-caps h4
    assert sub(pages[6].body(), r"18 A second ground", "18. A second ground") == 1
    cordon = pages[92].all("h3")
    assert len(cordon) == 1 and text(cordon[0]) == "Chapter XX. The Cordon", text(cordon[0])
    assert sub(cordon[0], r"Chapter XX\.", "Chapter XXII.") == 1
    for pg in body:
        for h in pg.all("h3") + pg.all("h4"):
            assert not re.search(r"\b[A-Z]{2,}\b", re.sub(r"\b[IVXL]+\b", "", text(h))), (pg.name, text(h))

    # ---------- Signatures ----------
    one(pages[1], "COL. F. N. MAUDE, C.B., late R.E.", "Colonel F. N. Maude, C.B., late R.E.")
    sig = [p for p in pages[2].all("p") if text(p).startswith("MARIE VON CLAUSEWITZ,")]
    assert len(sig) == 1 and text(sig[0]) == ("MARIE VON CLAUSEWITZ, Born Countess Brühl, "
                                             "Oberhofmeisterinn to H.R.H. the Princess William.")
    set_text(sig[0], "Marie von Clausewitz, born Countess Brühl, Oberhofmeisterinn to H.R.H. the Princess William.")
    sig = [p for p in pages[5].all("p") if text(p) == "J. J. GRAHAM (Col.)"]
    assert len(sig) == 1
    set_text(sig[0], "Colonel J. J. Graham.")

    # ---------- ALL-CAPS emphasis and typing errors ----------
    for i, old, new in CAPS + TYPOS:
        one(pages[i], old, new)
    assert sub(pages[133].body(), r"German Con-\s*federation", "German Confederation") == 1
    # generic() turned "&c. &c." into "et cetera. et cetera." and "&c.?" into "et cetera.?"
    n = sum(sub(pg.body(), r"et cetera\.\s+et cetera", "et cetera, et cetera") for pg in body)
    assert n == 12, n
    one(pages[20], "et cetera.?", "et cetera?")

    # ---------- Preformatted tables ----------
    pres = {i: pages[i].all("pre") for i in (42, 133)}
    assert len(pres[42]) == 1 and text(pres[42][0]).startswith("OFFENSIVE. DEFENSIVE."), text(pres[42][0])
    pres[42][0].addprevious(P(TABLE_SCHEME))
    remove(pres[42][0])
    tables = [e for e in pres[133] if text(e)]
    assert len(tables) == 2, [text(e) for e in pres[133]]
    assert text(tables[0]).startswith("Austria .............250,000") and text(tables[0]).endswith("725,000")
    tables[0].addprevious(P(TABLE_ALLIES))
    remove(tables[0])
    assert text(tables[1]).startswith("1. That in the Netherlands:—") and text(tables[1]).endswith("be assembled,")
    nxt = tables[1].getnext()
    assert local(nxt) == "p" and text(nxt).startswith("of whom about 50,000 should be set aside"), text(nxt)
    set_text(nxt, TABLE_NETHERLANDS + " " + text(nxt))
    remove(tables[1])

    # ---------- Table of contents ----------
    titles = dict(TOC)
    for chap, bk in FIRST_CHAPTER_OF_BOOK.items():
        titles[bk] = titles.pop(chap)          # the book entry opens the file; it carries the chapter
        titles[chap] = None
    for s in SECTION_ENTRIES:
        assert s not in titles, s
        titles[s] = None
    seen = []

    def fn(src, t):
        m = re.search(r"#pgepubid(\d{5})$", src)
        assert m, (src, t)
        num = int(m.group(1))
        assert num in titles, (src, t)
        seen.append(num)
        return titles[num]
    book._edit_toc(fn)
    assert sorted(set(seen)) == sorted(titles), set(titles) - set(seen)
    final = [t for _, t in book.toc_titles()]
    assert len(final) == 133 and final[0] == "Editor's Introduction" and final[-1] == TOC[250], (len(final), final[:3])

    book.set_meta(title="On War", author="Carl von Clausewitz")
