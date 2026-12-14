"""The Anatomy of Melancholy — Robert Burton (1621; 6th ed. 1652). Project Gutenberg #10800,
ed. Karl Hagen et al., from a nineteenth-century London edition ("by Democritus Minor") that
modernised the spelling and added English translations of the Latin quotations.

What this does (see POLICY.md):
  * Opening (h-0): the PG header, the PG editor's "Introduction to the Project Gutenberg
    Edition" (notes on how the e-text was edited, signed KTH), the frontispiece and its numbered
    legend with the 1652 title page, the nineteenth-century title page ("A New Edition, corrected
    ... by Democritus Minor"), and Burton's dedication to Lord Berkeley (a Latin inscription in
    capitals: names and titles, not prose) are removed and replaced by one opening paragraph.
  * Kept front matter: the Advertisement to the last London edition and the Account of the
    Author (readable prose about Burton and the book, with Wood's anecdotes, his epitaph and his
    will, which is Burton's own text). From the Account, the paragraphs of textual history are
    dropped: the list of editions (1621-1676) and the copy reprinted, the printer Cripps's 1651
    notice "To the Reader" and his initials. The horoscope figure is removed and "the following
    calculation of his nativity:" becomes "the calculation of his nativity;". The testimonies
    about the book (Fuller, Wood, Johnson, Warton, Ferriar...) are kept, without their volume and
    page references ("vol. i. p. 580. 8vo. edit."), with "Ibid" written as the source's name and
    "[See p. 154, of the present edition.]" removed. "Wadlake [Wadley]" (editor's correction in
    the will) -> "Wadlake"; "11° 1640" -> "11th 1640". Burton's Latin and English verses to his
    book (with the editor's paraphrastic translation), the Argument of the Frontispiece and the
    Author's Abstract of Melancholy are kept.
  * Footnote markers: 6,816 links "[1]"..."[6817]" ([4865] is missing) to the notes (h-28..h-37)
    are removed. The e-text has no space between many markers and the next word, so a space is put back where
    the marker sat between two words ("same[3706]dishes" -> "same dishes", "usury.[677]If").
  * Dropped pages: the three Synopses (h-4, h-11, h-18; Burton's bracketed outline tables of each
    Partition, unreadable aloud), the Index (h-27), the Notes (h-28..h-37), the PG licence (h-38).
  * Side notes: Burton's marginal notes, printed by the edition at the head of 91 paragraphs as
    "Man's Excellency.]", "Beef.]", "Sorrow. Insanus dolor.]", are removed (exact list in
    SIDENOTES).
  * Greek: five quotations in Greek verse (each followed by the English translation) are removed;
    Greek phrases that only gloss the English next to them are removed; Greek words that are part
    of the sentence are transliterated (Phrenitis ... from the word "phren"; "Melancholia quasi
    Melaina chole"; "Eureka"; "kat exochen"; the heading "Philargyria, Covetousness"); the Greek
    word "Dialogos" after "The Author's Abstract of Melancholy" is dropped. Full list in GREEK.
  * Symbols: planetary signs are written as names (Saturn, Jupiter, Mars, Venus, Mercury, the Sun,
    the Moon; Latin forms inside Latin). The e-text prints Venus's sign as Mars's in three places
    (the tale "of Mars and Venus ... in whose genitures Mars and Mars"; "above Mars and Mercury,
    beneath Saturn, Jupiter, Mars"; "Mars and Mercury about the sun"); these are read as Venus.
    Apothecary signs in the prescriptions are written out: the recipe sign -> "Recipe",
    ounce/drachm/scruple signs with their numerals -> "two ounces", "half a drachm", "three and a
    half ounces"; the two "Jupiter" signs before "sulphuris" in Wecker's recipes (Partition III)
    are the recipe sign misprinted -> "Recipe".
  * Headings: "SECT. II. MEMB. I." -> "Section II. Member I.", "MEMB. III." -> "Member III.",
    "SUBSECT. IV.—" -> "Subsection IV.—", partition headings and the preface headings in normal
    case ("Democritus Junior to the Reader.", "Lectori male feriato.", "To the Reader at
    Leisure."). In the text: "CHRIST", "GOD" (x2) -> "Christ", "God"; the closing "SPERATE
    MISERI—UNHAPPY HOPE." / "CAVETE FELICES—HAPPY BE CAUTIOUS." in sentence case; capitals in the
    Advertisement and testimonies ("WOOD", "DR. FERRIAR", "BURTON'S ANATOMY OF MELANCHOLY") and
    the will ("ROBERT BURTON", "ROB. BURTON" -> "Robert Burton") in normal case.
  * Typing errors: "(ad assiduationem coitus invitat]" -> "invitat)"; "their hearts? ]f we may
    guess" -> "If we may guess".
  * "St. Austin", "S. Hierom" etc. -> "Saint Austin", "Saint Hierom": the player otherwise ends
    the sentence at the abbreviation's full stop.
  * Chapter titles: Advertisement to the Last London Edition, Account of the Author, Democritus
    Junior ad Librum Suum, Democritus Junior to His Book, The Argument of the Frontispiece, The
    Author's Abstract of Melancholy, Democritus Junior to the Reader, then one chapter per
    subsection (or member, where a member has no subsections), titled
    "Partition I, Section II, Member I, Subsection I: Causes of Melancholy. God a Cause". The TOC
    entries for bare division headings ("MEMB. III.", "SECT. II. MEMB. I.", "THE FIRST PARTITION.")
    are merged into the chapter they open. Subjects longer than the player's 110 characters are cut
    at a comma, semicolon or full stop in the TOC only (five shortened by hand, SHORT); the full
    heading stays in the text. "&c." in titles -> "et cetera".
  Kept on purpose: Burton's Latin (it is his text) and the nineteenth-century editor's English
  translations that follow it (they cannot be told apart from Burton's own translations in this
  e-text); Burton's references in the text ("lib. 3. cap. 4", "Psal. cvii. 17"); his bracketed
  terms in the definition of melancholy ("[without a cause]"); the inscription and arms on his
  monument.
"""
import re
from lxml import etree
from epubtools import XHTML, local, remove, set_text, sub, text, titlecase

PAGE = "10800-h-{}.htm.xhtml"
OPENING = "The Anatomy of Melancholy. By Robert Burton."
BODY = [i for i in range(0, 27) if i not in (4, 11, 18)]

# Burton's marginal notes printed at the head of a paragraph: (page, note without the "]").
SIDENOTES = [
    (5, "Man's Excellency."), (5, "Man's Fall and Misery."), (5, "A Description of Melancholy."),
    (5, "Impulsive Cause of Man's Misery and Infirmities."), (5, "Instrumental Causes of our Infirmities."),
    (5, "Number of Diseases."), (5, "No man free from some Disease or other."), (5, "Division of Diseases."),
    (5, "Delirium, Dotage."), (5, "Frenzy."), (5, "Madness."), (5, "Lycanthropia."), (5, "Humours."),
    (5, "Blood."), (5, "Melancholy."), (5, "Serum, Sweat, Tears."), (5, "Spirits."), (5, "Similar Parts"),
    (5, "Bones."), (5, "Arteries."), (5, "Veins."), (5, "Fibrae, Fat, Flesh."),
    (5, "De Anima.—The Lower Region, Natural Organs."), (5, "Middle Region."), (5, "Vegetal Soul."),
    (5, "Attraction."), (5, "Retention."), (5, "Digestion."), (5, "Maturation."), (5, "Elixation."),
    (5, "Assation."), (5, "Order of Concoction fourfold."), (5, "Expulsion."), (5, "Augmentation."),
    (5, "Generation."), (5, "Life and Death concomitants of the Vegetal Faculties."), (5, "Sight."),
    (5, "Hearing."), (5, "Smelling."), (5, "Taste."), (5, "Touching."), (5, "Common Sense."),
    (5, "Phantasy."), (5, "Memory."), (5, "Affections of the Senses, sleep and waking."), (5, "Appetite"),
    (5, "Parties affected."),
    (6, "Nature of Devils."), (6, "Orders."), (6, "Sublunary devils, and their kinds."),
    (6, "Their Offices, Operations, Study."), (6, "Beef."), (6, "Pork."), (6, "Goat."), (6, "Hart."),
    (6, "Venison, Fallow Deer."), (6, "Hare."), (6, "Conies."), (6, "Milk."), (6, "Fowl."), (6, "Fishes."),
    (6, "Herbs."), (6, "Roots."), (6, "Fruits."), (6, "Pulse."), (6, "Spices."), (6, "Bread."), (6, "Wine."),
    (6, "Cider, Perry."), (6, "Beer."), (6, "Waters"), (6, "Costiveness."), (6, "Phlebotomy."),
    (7, "Sorrow. Insanus dolor."),
    (8, "Death of Friends."), (8, "Unfortunate marriage."),
    (9, "Fear."), (9, "Taedium vitae."), (9, "Suspicion, Jealousy."), (9, "Inconstancy."), (9, "Passionate."),
    (9, "Amorous."), (9, "Humorous."), (9, "Bashfulness."), (9, "Solitariness."),
    (13, "Water."), (15, "Repulse."), (16, "Borage."), (16, "Balm."), (16, "Hop."), (16, "Minerals."),
]

# Greek: (page, Greek text of a span, replacement; "" deletes it). Applied to span[@data-invalid-lang='gr'].
GREEK = [
    (1, "Μανία γαρ πᾶσιν ὁμοια", ""),                       # glossed by "not in the same kind"
    (2, "κακοζηλίαν", "kakozelia"),
    (2, "δίς τὸ καλὸν ρηθέν ὀυδέν βλάπτει", ""),
    (2, "ἡ πενια στάσιν ἐμποιει καὶ κακουργίαν", ""),       # glossed by "for poverty begets sedition"
    (3, "οὕτις ἕλεγεν", "Outis elegen"),
    (5, "φρην", "phren"),
    (5, "γλυκύπικρον", "glykypikron"),
    (5, "ἐντελέχεια", "entelecheia"),
    (5, "ἐπικαιρεκακία", "epichairekakia"),
    (5, "ἀταξία", "ataxia"),
    (5, "Μελανχολία", "Melancholia"),
    (5, "Μελαιναχόλη", "Melaina chole"),
    (6, "Διαβολος", "Diabolos"),
    (6, "ὑδρομαντέια", "hydromanteia"),
    (7, "ἀπαθής", "apathes"),
    (7, "Φιλαργυρία", "Philargyria"),
    (7, "ἕυρηκα", "Eureka"),
    (7, "παν τῶν ἐνδεῖς πλὴν λιμοὺ καὶ φόβου", ""),         # glossed by "needy of all things ..."
    (8, "μορμολύχεια", "mormolykeia"),
    (8, "ἀβλάβεια", "ablabeia"),
    (8, "φρένας", "phrenas"),
    (12, "Διαιτητικὴ", "Diaitetike"),
    (13, "Διαιτητικὴ", "diaitetike"),
    (14, "Ἀγαθὴ δε παραίφασις ἐστὶν ἐταίρου", ""),
    (15, "κατ' ἐξοχήν", "kat exochen"),
    (15, "οὐδὲν πενίας βαρύτερον ἐστὶ φορτίον", ""),        # glossed by "no burden ... as poverty"
    (16, "ὀ ζεὺς", "ho Zeus"),
    (19, "Φιλεῖν", "philein"),
    (19, "ἐρᾶν", "eran"),
    (19, "κατ' ἐξοχὴν", "kat exochen"),
    (19, "κατ' ἐξοχὴν", "kat exochen"),
    (20, "φιλεῖν", "philein"),
    (20, "ἐρᾶν", "eran"),
    (20, "κατ' ἐξοχὴν", "kat exochen"),
    (21, "ἐί φύλλα, πάντα", "ei phylla panta"),
    (21, "ἔρος", "eros"),
    (21, "ὅρασις", "horasis"),
    (21, "Μονὸν ἄργυρον βλέπουσιν", ""),
    (23, "παίδας ἐγὸ λόγους ἐγενσάμην", ""),
    (23, "ᾑρώων τέκνα πήματα", ""),                        # glossed by Latin and English after it
    (23, "συζυγία", "syzygia"),
    (25, "λόιμιος", "Loimios"),
    (25, "χαίρε", "chaire"),
]
# Greek verse quotations (div.poem), each followed by an English translation: (page, first words).
GREEK_POEMS = [(5, "Πλείη μὲν"), (7, "Καὶ κεραμεὺς"), (16, "Νοῦσοι δ'"), (17, "Μεθύοντα"), (21, "Νικᾶ δε")]
# Punctuation left behind by deleted Greek: (page, regex, replacement), each matching once.
GREEK_TIDY = [
    (1, r"not alike,\s*,\s*not in the same kind", "not alike, not in the same kind"),
    (2, r"I may do it,\s*\)", "I may do it)"),
    (2, r"poor and needy \(,\s*for poverty", "poor and needy (for poverty"),
    (7, r"Leontines,\s*,\s*needy of all things", "Leontines, needy of all things"),
    (14, r"relate it,”\s*\.\s*Friends'", "relate it.” Friends'"),
    (15, r"causeth death itself\.\s*,\s*no burden", "causeth death itself. No burden"),
    (21, r"money makes the match;\s*:\s*'tis like", "money makes the match; 'tis like"),
    (23, r"for I have none;\s*,\s*", "for I have none; "),
    (23, r"that old proverb,\s*,\s*", "that old proverb, "),
]

# Planetary and apothecary signs: (page, regex, replacement, count).
SIGNS = [
    (6, r"terms of &♄ and ♂ especially", "terms of Saturn and Mars especially", 1),
    (6, r"or if &♄ by his revolution", "or if Saturn by his revolution", 1),
    (13, r"as ♂ amongst the rest", "as Mars amongst the rest", 1),
    (13, r"than the ☉ and is again", "than the Sun and is again", 1),
    (13, r"above ♂ and ☿, beneath ♄, ♃, ♂ \(", "above Venus and Mercury, beneath Saturn, Jupiter, Mars (", 1),
    (13, r"two planets, ☉ and ☾, no four", "two planets, the Sun and the Moon, no four", 1),
    (21, r"genitures ♂ and ♂ are in conjunction", "genitures Mars and Venus are in conjunction", 1),
    (21, r"of himself, ♂ ♂ and ☿ in ☿ ", "of himself, Venus, Mars and Mercury in Mercury's ", 1),
    (21, r"ob ☾ et ☿ dominium", "ob Lunae et Mercurii dominium", 1),
    (21, r"trace, ♂ and ☿ about the", "trace, Venus and Mercury about the", 1),
    (23, r"a ☉d et ☾a", "a Sole et Luna", 1),
    (26, r"♃ sulphuris", "Recipe sulphuris", 2),
]
UNITS = {"℥": ("ounce", "ounces", "an"), "ℨ": ("drachm", "drachms", "a"), "℈": ("scruple", "scruples", "a")}
NUMS = {"j": 1, "i": 1, "jj": 2, "ij": 2, "jjj": 3, "iij": 3, "iiij": 4}
WORDS = {1: "one", 2: "two", 3: "three", 4: "four"}
DOSE = re.compile(r"([℥ℨ℈]) ?(iiij|iij|ij|jjj|jj|j|ß)(ß?)(?![a-z])")

# Account of the Author: paragraphs of textual history (dropped), by their opening words.
HISTORY = ["The only work our author executed", "The copy from which the present is reprinted",
           "\"TO THE READER.", "“Be pleased to know (Courteous Reader)", "H. C. (i.e. HEN. CRIPPS.)"]
# Testimonies: (end of the paragraph, new end).
CITES = [
    ("—Fuller's Worthies, fol. 16.", "—Fuller's Worthies."),
    ("—Wood's Athenae Oxoniensis, vol. i. p. 628. 2d edit.", "—Wood's Athenae Oxonienses."),
    ("—Archbishop Herring's Letters, 12mo. 1777. p. 149.", "—Archbishop Herring's Letters."),
    ("—Boswell's Life of Johnson, vol. i. p. 580. 8vo. edit.", "—Boswell's Life of Johnson."),
    ("from his own mind.”—Ibid, vol. ii. p. 325.", "from his own mind.”—Boswell's Life of Johnson."),
    ("—Warton's Milton, 2d edit. p. 94.", "—Warton's Milton."),
    ("—Ferriar's Illustrations of Sterne, p. 58.", "—Ferriar's Illustrations of Sterne."),
    ("turn for raillery.”—Ibid. p. 58.", "turn for raillery.”—Ferriar's Illustrations of Sterne."),
    ("own experience.” [See p. 154, of the present edition.]—Ibid. p. 60.",
     "own experience.”—Ferriar's Illustrations of Sterne."),
    ("in his copy of THE ANATOMY OF MELANCHOLY.", "in his copy of The Anatomy of Melancholy."),
]
# Capitals in the front matter and text: (page, regex, replacement, count).
CAPS = [
    (0, r"\bas WOOD records", "as Wood records", 1),
    (0, r"The grave JOHNSON", "The grave Johnson", 1),
    (0, r"the ludicrous STERNE", "the ludicrous Sterne", 1),
    (0, r"MILTON did not disdain", "Milton did not disdain", 1),
    (0, r"by DR\. FERRIAR", "by Dr. Ferriar", 1),
    (0, r"facetious YORICK\. WOOD observed", "facetious Yorick. Wood observed", 1),
    (0, r"matter from BURTON without", "matter from Burton without", 1),
    (0, r"Servant —ROBERT BURTON—", "Servant—Robert Burton—", 1),
    (0, r"Forty Shillings ROB\. BURTON—", "Forty Shillings Robert Burton—", 1),
    (0, r"Purfey of Wadlake \[Wadley\] my", "Purfey of Wadlake my", 1),
    (0, r"\b11° 1640", "11th 1640", 1),
    (0, r"“The ANATOMY OF MELANCHOLY, wherein", "“The Anatomy of Melancholy, wherein", 1),
    (0, r"never saw BURTON UPON MELANCHOLY", "never saw Burton upon Melancholy", 1),
    (0, r"BURTON'S ANATOMY OF MELANCHOLY", "Burton's Anatomy of Melancholy", 4),
    (0, r"“THE ANATOMY OF MELANCHOLY is a book", "“The Anatomy of Melancholy is a book", 1),
    (0, r"archness which BURTON displays", "archness which Burton displays", 1),
    (0, r"in which BURTON'S production", "in which Burton's production", 1),
    (0, r"is the following calculation of his nativity:", "is the calculation of his nativity;", 1),
    (25, r"now professeth CHRIST,", "now professeth Christ,", 1),
    (25, r"elect people of GOD\.", "elect people of God.", 1),
    (26, r"sometimes GOD himself", "sometimes God himself", 1),
]
# Typing errors: (page, regex, replacement, count).
FIXES = [
    (23, r"^\] and Guianerius", ") and Guianerius", 1),          # "(ad assiduationem coitus invitat]"
    (26, r"their hearts\? \]f we may guess", "their hearts? If we may guess", 1),
]
# Whole paragraphs in capitals: (page, old, new).
CAP_PARAS = [
    (3, "LECTORI MALE FERIATO.", "Lectori male feriato."),
    (3, "TO THE READER AT LEISURE.", "To the Reader at Leisure."),
    (26, "SPERATE MISERI—UNHAPPY HOPE.", "Sperate miseri—unhappy, hope."),
    (26, "CAVETE FELICES—HAPPY BE CAUTIOUS.", "Cavete felices—happy, be cautious."),
]
# Front-matter headings kept, in normal case: (page, old, new).
FRONT_HEADS = [
    (0, "ADVERTISEMENT TO THE LAST LONDON EDITION.", "Advertisement to the Last London Edition."),
    (0, "ACCOUNT OF THE AUTHOR.", "Account of the Author."),
    (0, "EXTRACTED FROM THE REGISTRY OF THE PREROGATIVE COURT OF CANTERBURY.",
     "Extracted from the Registry of the Prerogative Court of Canterbury."),
    (0, "DEMOCRITUS JUNIOR AD LIBRUM SUUM.", "Democritus Junior ad Librum Suum."),
    (0, "DEMOCRITUS JUNIOR TO HIS BOOK", "Democritus Junior to His Book."),
    (0, "PARAPHRASTIC METRICAL TRANSLATION.", "Paraphrastic Metrical Translation."),
    (0, "THE ARGUMENT OF THE FRONTISPIECE.", "The Argument of the Frontispiece."),
    (0, "THE AUTHOR'S ABSTRACT OF MELANCHOLY,", "The Author's Abstract of Melancholy."),
    (1, "DEMOCRITUS JUNIOR TO THE READER.", "Democritus Junior to the Reader."),
]
PARTITION_HEADS = {
    "THE FIRST PARTITION.": "The First Partition.", "THE SECOND PARTITION.": "The Second Partition.",
    "THE CURE OF MELANCHOLY.": "The Cure of Melancholy.", "THE THIRD PARTITION,": "The Third Partition,",
    "LOVE-MELANCHOLY.": "Love-Melancholy.",
    "THE FIRST SECTION, MEMBER, SUBSECTION.": "The First Section, Member, Subsection.",
}
SAINTS_S = ["Hierom", "Austin", "Thomas", "John", "Iago", "Hierome", "Dionysius", "Bridget"]

# Front TOC entries: anchor id -> title (None drops the entry; the text runs on in the chapter before).
FRONT_TOC = {
    "pgepubid00001": "Advertisement to the Last London Edition",
    "pgepubid00002": None, "pgepubid00003": None, "pgepubid00004": None, "pgepubid00005": None,
    "pgepubid00006": None, "pgepubid00007": None, "pgepubid00008": None,
    "pgepubid00009": "Account of the Author",
    "pgepubid00010": None,
    "pgepubid00011": "Democritus Junior ad Librum Suum",
    "pgepubid00012": "Democritus Junior to His Book",
    "pgepubid00013": None,
    "pgepubid00014": "The Argument of the Frontispiece",
    "pgepubid00015": "The Author's Abstract of Melancholy",
    "toreader": "Democritus Junior to the Reader",
}
# TOC subjects too long for the player, shortened by hand where cutting at a comma reads badly.
SHORT = {
    "Partition I, Section II, Member IV, Subsection I": "Non-Necessary or Accidental Causes, as First from the Nurse",
    "Partition I, Section II, Member V, Subsection I": "Continent, Inward, Antecedent, Next Causes",
    "Partition III, Section II, Member I, Subsection II": "How Love Tyranniseth over Men",
    "Partition III, Section II, Member V, Subsection III": "By Counsel and Persuasion, Foulness of the Fact",
    "Partition III, Section III, Member I, Subsection II": "Causes of Jealousy. Who Are Most Apt",
}
ORD = {"FIRST": "I", "SECOND": "II", "THIRD": "III"}
MAXLEN = 110


def rep(page, pattern, repl, count=1):
    k = sub(page.body(), pattern, repl)
    assert k == count, (page.name, pattern, k)


def P(s, id=None):
    el = etree.Element(f"{{{XHTML}}}p")
    el.text = s
    if id:
        el.set("id", id)
    el.tail = "\n"
    return el


def one(els, pred, what):
    hits = [e for e in els if pred(text(e))]
    assert len(hits) == 1, (what, len(hits))
    return hits[0]


def drop_marker(a):
    """Remove a footnote link, keeping one space between the words on either side of it."""
    prev = a.getprevious()
    before = (prev.tail if prev is not None else a.getparent().text) or ""
    if not before and prev is not None:
        before = text(prev)[-1:]
    tail = a.tail or ""
    after = tail[:1]
    if not after and a.getnext() is not None:
        after = ("".join(a.getnext().itertext()) or " ")[:1]
    if (before and not before[-1].isspace() and before[-1] not in "(“‘—-[" and
            after and (after.isalnum() or after in "“‘(")):
        a.tail = " " + tail
    remove(a)


def drop_sidenote(p, note):
    """Delete 'note]' (Burton's margin note) from the start of paragraph p."""
    full = text(p)
    assert full.startswith(note) and full[len(note):].lstrip(".").startswith("]"), (note, full[:80])
    if p.text and "]" in p.text:
        p.text = p.text.split("]", 1)[1].lstrip()
    else:
        assert not (p.text or "").strip(), full[:80]
        for c in list(p):
            if local(c) == "a" and not text(c) and "]" not in (c.tail or ""):
                continue                              # index anchor: keep
            assert local(c) in ("i", "em"), (local(c), full[:80])
            tail = c.tail or ""
            assert "]" in tail, full[:80]
            c.tail = tail.split("]", 1)[1].lstrip()
            remove(c)
            break
    rest = text(p)
    assert full.endswith(rest) and full[:len(full) - len(rest)].strip().rstrip("]").rstrip(".") == note.rstrip("."), (note, rest[:60])


def dose(m):
    unit, num, half = m.group(1), m.group(2), m.group(3)
    one_, many, art = UNITS[unit]
    if num == "ß":
        return f"half {art} {one_}"
    n = NUMS[num]
    if half:
        return f"{WORDS[n]} and a half {many}"
    return f"{WORDS[n]} {one_ if n == 1 else many}"


def subject_title(s):
    s = s.replace("Φιλαργυρία", "Philargyria")
    s = re.sub(r"&c\.(?= \w)", "etc,", s).replace("&c.", "etc")
    s = re.sub(r"\s+", " ", s).strip().rstrip(".").strip()
    t = titlecase(s).replace("Etc", "et cetera")
    t = re.sub(r"\bOf the Love\b", "of the Love", t)
    return t


def body_toc(entries):
    """Plan titles for the TOC entries after the front matter. entries: [(href, title)]."""
    plan, group = [], []
    part = sect = memb = None
    first_sub = False
    i = 0
    while i < len(entries):
        href, t = entries[i]
        t = re.sub(r"\s+", " ", t).strip()
        m_part = re.match(r"THE (FIRST|SECOND|THIRD) PARTITION", t)
        m_first = t == "THE FIRST SECTION, MEMBER, SUBSECTION."
        m_mem = re.fullmatch(r"(?:SECT\. ([IVX]+)\. )?MEMB\. ([IVX]+)\.", t)
        if m_part:
            part, sect, memb = ORD[m_part.group(1)], None, None
            group.append(href)
        elif m_first:
            sect, memb, first_sub = "I", "I", True
            group.append(href)
        elif m_mem:
            if m_mem.group(1):
                sect = m_mem.group(1)
            memb = m_mem.group(2)
            first_sub = False
            group.append(href)
        else:
            m_sub = re.fullmatch(r"SUBSECT\.? ?([IVX]+|1)\.?—(.+)", t)
            if m_sub:
                n = "I" if m_sub.group(1) == "1" else m_sub.group(1)
                subj = m_sub.group(2)
            else:
                subj = t
                n = None
                if first_sub:
                    nxt = entries[i + 1][1] if i + 1 < len(entries) else ""
                    if nxt.startswith("SUBSECT"):
                        n = "I"
            first_sub = False
            label = f"Partition {part}, Section {sect}, Member {memb}" + (f", Subsection {n}" if n else "")
            subj = SHORT.get(label) or subject_title(subj)
            title = f"{label}: {subj}"
            while len(title) > MAXLEN:
                cut = max(subj.rfind(", "), subj.rfind("; "), subj.rfind(". "), subj.rfind(": "))
                assert cut > 0, title
                subj = subj[:cut]
                title = f"{label}: {subj}"
            group.append(href)
            plan.append((group[0], title))
            plan.extend((h, None) for h in group[1:])
            group = []
        i += 1
    assert not group, group
    return plan


def kept_titles(plan):
    return [t for _, t in plan if t]


def fix(book):
    pg = {i: book.page(PAGE.format(i)) for i in range(0, 39)}

    # ---- footnote markers ------------------------------------------------------------------
    k = 0
    for i in BODY:
        for a in pg[i].all("a", cls="pginternal"):
            if re.fullmatch(r"\[\d+\]", text(a)):
                drop_marker(a)
                k += 1
    assert k == 6816, k          # [4865] is missing from the e-text

    # ---- pages: synopses, index, notes, licence ---------------------------------------------
    for i in (4, 11, 18):
        assert pg[i].all("div", cls="synopsis"), i
    assert [text(h) for h in pg[27].all("h2")] == ["INDEX."]
    assert pg[38].xpath("//*[@id='pg-footer-heading']") or "LICENSE" in text(pg[38].body())
    for i in (4, 11, 18) + tuple(range(27, 39)):
        book.drop_page(PAGE.format(i))

    # ---- h-0: opening, title pages, dedication -----------------------------------------------
    h0 = pg[0]
    body0 = h0.body()
    hdr = h0.xpath("//h:header[@id='pg-header']")
    assert len(hdr) == 1
    adv = h0.xpath("//h:h2[@id='pgepubid00008']")
    assert len(adv) == 1 and text(adv[0]) == "ADVERTISEMENT TO THE LAST LONDON EDITION."
    adv = adv[0]
    front = adv.getparent()
    assert front.get("id") == "front" and front.getparent() is body0
    for el in list(body0):
        if el is front:
            break
        body0.remove(el)                       # PG header and the empty div after it
    gone = []
    for el in list(front):
        if el is adv:
            break
        if text(el):
            gone.append(text(el))
        front.remove(el)                       # also drops the frontispiece legend (tail text)
    assert gone[0] == "Introduction to the Project Gutenberg Edition." and gone[-1] == "DEMOCRITUS JUNIOR.", gone[-1]
    front.text = "\n"
    adv.addprevious(P(OPENING, id="pgepubid00001"))
    fig = h0.all("div", cls="fig")
    assert len(fig) == 1 and fig[0].xpath(".//h:img", namespaces={"h": XHTML})
    remove(fig[0])
    for start in HISTORY:
        remove(one(h0.all("p"), lambda t, s=start: t.startswith(s), start))
    for end, new in CITES:
        p = one(h0.all("p"), lambda t, e=end: t.endswith(e), end)
        set_text(p, text(p)[:-len(end)] + new)

    # ---- headings ----------------------------------------------------------------------------
    heads = lambda i: pg[i].xpath("//h:h1|//h:h2|//h:h3|//h:h4|//h:h5|//h:h6")
    for i, old, new in FRONT_HEADS:
        h = one(heads(i), lambda t, o=old: t.startswith(o), old)
        for c in list(h):
            if local(c) == "span":             # the Greek "Dialogos"
                remove(c)
        assert all(local(c) == "a" for c in h)
        anchors = list(h)
        set_text(h, new)
        for a in anchors:
            a.tail = None                      # the heading text was the anchor's tail
            h.insert(0, a)
    k = 0
    for i in BODY:
        if i < 5:
            continue
        for h in heads(i):
            t = text(h)
            if t in PARTITION_HEADS:
                n = sub(h, re.escape(t), PARTITION_HEADS[t])
            elif re.fullmatch(r"(SECT\. [IVX]+\. )?MEMB\. [IVX]+\.", t):
                n = sub(h, r"SECT\. ([IVX]+)\. ", r"Section \1. ") + sub(h, r"MEMB\. ([IVX]+)\.", r"Member \1.")
                assert n == len(re.findall(r"SECT|MEMB", t)), t
                n = 1
            elif t.startswith("SUBSECT"):
                n = sub(h, r"^SUBSECT\.? ?([IVX]+|1)\.?—", lambda m: f"Subsection {'I' if m.group(1) == '1' else m.group(1)}.—")
            else:
                assert local(h) == "h4" and not re.search(r"[A-Z]{3}", t), t
                continue
            assert n == 1 and not re.search(r"\b(?![IVXL]+\b)[A-Z]{4,}", text(h)), (t, text(h))
            k += 1
    assert k == 178, k

    # ---- side notes, Greek, signs, capitals --------------------------------------------------
    for i, note in SIDENOTES:
        p = one(pg[i].all("p"), lambda t, n=note: t.startswith(n) and t[len(n):].lstrip(".").startswith("]"), note)
        drop_sidenote(p, note)
    for i, poem in GREEK_POEMS:
        d = one(pg[i].all("div", cls="poem"), lambda t, s=poem: t.startswith(s), poem)
        assert d.get("data-invalid-lang") == "gr"
        remove(d)
    spans = {i: pg[i].xpath("//h:span[@data-invalid-lang='gr']") for i in BODY}
    for i, gr, new in GREEK:
        hit = [s for s in spans[i] if text(s) == gr and s.getparent() is not None]
        assert hit, (i, gr)
        s = hit[0]
        spans[i].remove(s)
        if new:
            set_text(s, new)
            del s.attrib["data-invalid-lang"]
        else:
            remove(s)
    assert not any(spans.values()), {i: [text(s) for s in v] for i, v in spans.items() if v}
    for i, pat, new in GREEK_TIDY:
        rep(pg[i], pat.replace(" ", r"\s+"), new)
    for i, pat, new, n in SIGNS:
        rep(pg[i], pat.replace(" ", r"\s+"), new, n)
    k = sum(sub(pg[i].body(), r"℞\.?", "Recipe") for i in (17, 23))
    assert k == 10, k
    k = sum(sub(pg[i].body(), DOSE, dose) for i in (17, 23))
    assert k == 20, k
    for i, pat, new, n in CAPS:
        rep(pg[i], pat.replace(" ", r"\s+"), new, n)
    for i, pat, new, n in FIXES:
        rep(pg[i], pat.replace(" ", r"\s+"), new, n)
    for i, old, new in CAP_PARAS:
        set_text(one(pg[i].all("p"), lambda t, o=old: t == o, old), new)
    leftover = [(i, m.group(0)) for i in BODY
                for m in re.finditer(r"[Ͱ-Ͽἀ-῿♂♀℞℥℈ℨ☿♄♃☾☉°]", text(pg[i].body()))]
    assert not leftover, leftover

    # ---- "St. Austin" -> "Saint Austin" ------------------------------------------------------
    k = sum(sub(pg[i].body(), r"\bSt\.\s+(?=[A-Z][a-z])", "Saint ") for i in BODY)
    assert k == 115, k
    k = sum(sub(pg[i].body(), r"\bS\.\s+(?=(?:%s)\b)" % "|".join(SAINTS_S), "Saint ") for i in BODY)
    assert k == 12, k

    # ---- TOC ---------------------------------------------------------------------------------
    entries = book.toc_titles()
    front, rest = [], []
    for href, t in entries:
        (front if href.split("#")[-1] in FRONT_TOC else rest).append((href, t))
    assert [h.split("#")[-1] for h, _ in front] == list(FRONT_TOC), front
    plan = [(h, FRONT_TOC[h.split("#")[-1]]) for h, _ in front] + body_toc(rest)
    assert [h for h, _ in plan] == [h for h, _ in entries]
    titles = dict(plan)
    assert len(titles) == len(plan)
    assert all(any(t.startswith(k + ":") for t in kept_titles(plan)) for k in SHORT)
    kept = [t for _, t in plan if t]
    assert len(kept) == 7 + 149, len(kept)
    assert all(len(t) <= MAXLEN for t in kept)
    # nav and NCX list the same entries in the same order; retitle walks the nav, then the NCX.
    seq = [(re.sub(r"\s+", " ", t).strip(), titles[h]) for h, t in entries]
    pos = {"i": 0}

    def retitle(t):
        old, new = seq[pos["i"] % len(seq)]
        assert re.sub(r"\s+", " ", t or "").strip() == old, (t, old)
        pos["i"] += 1
        return new
    book.retitle(retitle)
    assert pos["i"] == 2 * len(seq), pos

    book.set_meta(title="The Anatomy of Melancholy", author="Robert Burton")
