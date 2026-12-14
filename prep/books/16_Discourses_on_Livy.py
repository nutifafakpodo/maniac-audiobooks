"""Discourses on Livy — Niccolò Machiavelli, tr. Ninian Hill Thomson, 1883 (Project Gutenberg #10827).

What this does (see POLICY.md):
  * Opening (h-0): deletes the PG header block, the title page (title, "by Niccolo Machiavelli",
    "Citizen and Secretary of Florence", "Translated from the Italian by Ninian Hill Thomson, M.A.")
    and the Kegan Paul imprint line, and puts one clean opening paragraph in their place.
    Thomson's short dedication to Pasquale Villari (real prose by the translator) is kept, with its
    all-caps lines put in normal case. The table of contents that follows it (the full list of
    chapter headings of all three Books, about 6,000 words read as text) is deleted.
  * Machiavelli's own dedication (h-1) is kept; its four all-caps heading lines become one line,
    "Niccolò Machiavelli to Zanobi Buondelmonti and Cosimo Rucellai: Health."
  * The half-title "Discourses on the First Decade of Titus Livius" before Book I (h-2) is deleted.
    Machiavelli's Prefaces to Books I and II are kept; "BOOK I." / "PREFACE." headings in normal case.
    "BOOK III." is deleted: there is no Book III preface, and "Book III, Chapter I: ..." names the Book.
  * Footnotes: all 17 are Thomson's (the Latin/Italian originals of quotations he translates in the
    text, their sources, one gloss "The heraldic Lion of Florence"). Bodies (p.footnote) and the
    [n] markers are deleted.
  * Translator's Italian/Latin glosses in parentheses are deleted: (grandi), (gentiluomini) x2,
    (popolani) x2, (alæ).
  * "æ"/"Æ" are written "ae"/"Ae" (Cæsar, Cannæ, prætor, Æneas ...), as in the Thucydides module.
  * Text fixes. The PG transcription of Book I, chapters I-IV (and the Preface) drops and changes
    words; it was collated against the 1883 Kegan Paul printing (Internet Archive scan
    cu31924030435659) and every difference found there is restored (FIXES below: e.g. "the demands
    of a free people are rarely hurtful to freedom", "the commons rose against them", "banishing
    from it the regal name"). Spot collations of 15 other passages across Books I-III found only
    the isolated slips also listed in FIXES (a lost "made", "to", "with" ...); a second review
    checked 4 more suspect readings against the scan and restored "the prudence which age is
    supposed to bring" (PG "which are is"), "wrongly applied", "right discipline" (PG "tight"),
    "Praeneste" (PG "Praneste"). Other fixes are clear typing errors: 22 full stops lost between
    sentences, "citizens’ This" -> "citizens. This", "they an be" -> "they can be", a comma lost
    after "Treatise of the Prince”", stray capitals ("possession Of Pisa", "the Samnites Were"), "Signer" -> "Signor", "trangressed", "desirious", stray "_" and "‘",
    "Videat CONSUL" and "T.Q. CINCINNATUS" in normal case.
  * Chapter headings (in text and TOC): "CHAPTER I.—Of the Beginnings ... Rome." becomes
    "Book I, Chapter I: Of the Beginnings ... Rome" (Thomson's own capitalisation of the heading is
    kept). Heading slips fixed: "ally yourself [with] a Prince" (as in the 1883 contents list),
    "theft-Victory" -> "their Victory", "Princes and, Commonwealths", "and-whether", "_Of".
    Maniac cuts TOC titles at 110 characters, so for the 83 longer headings the TOC gets the short
    form in SHORT (mostly a leading part of the heading); the in-text heading keeps the full title.
  * Chapter list: Translator's Dedication, Dedication, Book I: Preface, Book I, Chapter I ... LX,
    Book II: Preface, Book II, Chapter I ... XXXIII, Book III, Chapter I ... XLIX.
  * Kept: Machiavelli's Latin quotations and Italian terms in his own sentences (Videat consul ne quid
    ..., spoliatis arma supersunt, Frateschi, Marzocco ...), "(scaramouches, as they are fitly
    named)" (part of the sentence), the verse renderings of Dante, Virgil, Juvenal in the text, and
    "The End."
"""
import re
from lxml import etree
from epubtools import XHTML, remove, set_text, sub, text

OPENING = "Discourses on Livy. By Niccolò Machiavelli. Translated by Ninian Hill Thomson."
PAGE = "1213216652383185001_10827-h-{}.htm"

# (page, PG text, corrected text). Spaces match any whitespace (the XHTML is hard-wrapped).
FIXES = [
    # --- collated against the 1883 printing ---
    (1, "Macedonian when a King affirming", "Macedonian when a King; affirming"),
    (2, "reduced to a system", "reduced to system"),
    (2, "marvel and grieve; at this", "marvel and grieve at this"),
    (3, "Cities have their origins in", "Cities have their origin in"),
    (3, "Roman Empire daily renewed", "Roman Empire were daily renewed"),
    (3, "Adriatic Sea, gave beginning to Venice", "Adriatic Sea, gave its beginning to Venice"),
    (3, "compelled avoid", "compelled to avoid"),
    (3, "the restraint of the laws", "the restraints of the laws"),
    (3, "but could be handled that", "but could be so handled that"),
    (3, "present a semblance of the human form", "present the semblance of the human form"),
    (4, "they tendered obedience", "they rendered obedience"),
    (4, "and still together.", "and still hold together."),
    (4, "in some sea of disaster", "in some season of disaster"),
    (4, "must always be wanting prudent counsels", "must always be wanting in prudent counsels"),
    (4, "the same form government", "the same form of government"),
    (4, "from it the regal throne,", "from it the regal name;"),
    (4, "two of the elements above", "two of the three elements above"),
    (4, "the commons against them,", "the commons rose against them,"),
    (4, "since each the three forms", "since each of the three forms"),
    (4, "commons; but three, blending", "commons; but all three, blending"),
    (5, "assume that ‘all men are bad", "assume that all men are bad"),
    (5, "of their fears, when they began", "of their fears, than they began"),
    (6, "had fallen into utter disorder", "had fallen into such utter disorder"),
    (6, "city of Rome had the custom", "city of Rome had this custom"),
    (6, "free people are hurtful to freedom", "free people are rarely hurtful to freedom"),
    (6, "originate either in being oppressed", "originate either in their being oppressed"),
    (6, "tumults led the creation", "tumults led to the creation"),
    (10, "Messer Giovanni to very verge", "Messer Giovanni to the very verge"),
    (12, "praise was earned those emperors", "praise was earned by those emperors"),
    (63, "but since they alter, the times", "but since these alter, the times"),
    (78, "taking a latter course", "taking the latter course"),
    (81, "a troop of horse a sally", "a troop of horse made a sally"),
    (83, "the Samnites Were waging", "the Samnites were waging"),
    (107, "bribed Signer Lodovico", "bribed Signor Lodovico"),
    (113, "that city and On those", "that city and on those"),
    (62, "the prudence which are is supposed", "the prudence which age is supposed"),
    (63, "it is wrong applied", "it is wrongly applied"),
    (129, "The men of Praneste", "The men of Praeneste"),            # "Præneste" in 1883
    (129, "true valour, tight discipline", "true valour, right discipline"),
    # --- clear typing errors ---
    # Italian "perché l'oro non è sufficiente...": "for", not "or"
    (73, "good soldiers; or while gold", "good soldiers; for while gold"),
    (129, "fall upon then centre", "fall upon their centre"),
    (83, "being desirious to return", "being desirous to return"),   # so printed in 1883 too
    (40, "possession Of Pisa", "possession of Pisa"),
    (102, "golden sentence Of Cornelius", "golden sentence of Cornelius"),
    (118, "who trangressed", "who transgressed"),
    (132, "“_Let neither", "“Let neither"),
    (36, "CONSUL", "consul"),                                        # Videat CONSUL ne quid ...
    (52, "T.Q. CINCINNATUS and", "T. Q. Cincinnatus and"),
    # full stops lost between sentences
    (82, "their neighbours These are", "their neighbours. These are"),
    (87, "who builds them In the first", "who builds them. In the first"),
    (87, "against subjects In the former", "against subjects. In the former"),
    (87, "on their backs So that", "on their backs. So that"),
    (87, "hurtful than useful First,", "hurtful than useful. First,"),
    (87, "believes them to give For all", "believes them to give. For all"),
    (87, "to injure you For should", "to injure you. For should"),
    (87, "held by fortresses Doubtless,", "held by fortresses. Doubtless,"),
    (92, "cannot break it But, for all", "cannot break it. But, for all"),
    (93, "with gold But at the very", "with gold. But at the very"),
    (93, "of its weakness In the course", "of its weakness. In the course"),
    (93, "of all this happening And, to", "of all this happening. And, to"),
    (93, "her other neighbours But had", "her other neighbours. But had"),
    (93, "dishonourable footing The Venetians", "dishonourable footing. The Venetians"),
    (94, "feelings and wishes Wherefore,", "feelings and wishes. Wherefore,"),
    (111, "of their soldiers But the senate", "of their soldiers. But the senate"),
    (117, "a great name For when", "a great name. For when"),
    (121, "running to waste Further,", "running to waste. Further,"),
    (122, "to their governments And this", "to their governments. And this"),
    (129, "which it recalled But although", "which it recalled. But although"),
    (129, "at the same moment For from", "at the same moment. For from"),
    (126, "by any benefit Wherefore,", "by any benefit. Wherefore,"),     # "benefit." in 1883
    # lost comma after the book title: "my “Treatise of the Prince” wherefore I say no more"
    (138, "” wherefore I say no more", ",” wherefore I say no more"),
    (51, "over its citizens’ This", "over its citizens. This"),
    (80, "since they an be reached", "since they can be reached"),
]

# Translator's glosses: (page, italic word) printed as "(<i>word</i>)"
GLOSSES = [(10, "grandi"), (8, "gentiluomini"), (8, "popolani"), (57, "gentiluomini"), (57, "popolani"),
           (79, "alæ")]

# Slips inside chapter headings (each must occur once among the 142 headings)
HEADFIX = {
    "ally yourself a Prince": "ally yourself with a Prince",
    "theft-Victory": "their Victory",
    "Princes and, Commonwealths": "Princes and Commonwealths",
    "and-whether": "and whether",
}

# TOC titles for headings longer than Maniac's 110-character limit (body keeps the full heading)
SHORT = {
    ("I", "III"): "Of the Accidents which led in Rome to the creation of Tribunes of the People",
    ("I", "V"): "Whether the Guardianship of Freedom is safer in the hands of the Commons or of the Nobles",
    ("I", "VI"): "Whether it was possible to have composed the Differences between Commons and Senate",
    ("I", "IX"): "That to give new Institutions to a Commonwealth must be the work of one Man",
    ("I", "X"): "That the Founder of a Kingdom or Commonwealth merits Praise, he who founds a Tyranny Blame",
    ("I", "XII"): "That it is of much moment to make account of Religion",
    ("I", "XIII"): "Of the use the Romans made of Religion",
    ("I", "XIV"): "That the Romans interpreted the Auspices to meet the occasion",
    ("I", "XVI"): "That a People accustomed to a Prince, if it become free, can hardly preserve that Freedom",
    ("I", "XVIII"): "How a Free Government existing in a corrupt City may be preserved, or may be created",
    ("I", "XIX"): "After a strong Prince a weak Prince may maintain himself",
    ("I", "XX"): "That the consecutive Reigns of two valiant Princes produce great results",
    ("I", "XXI"): "That it is a great reproach to a Prince or Commonwealth to be without a national Army",
    ("I", "XXII"): "What is to be noted in the combat of the Roman Horatii and the Alban Curiatii",
    ("I", "XXIII"): "That we should never hazard our whole Fortunes where we put not forth our Strength",
    ("I", "XXIV"): "That well-ordered States always provide Rewards and Punishments for their Citizens",
    ("I", "XXV"): "That he who would reform a free State must retain at least the semblance of old Ways",
    ("I", "XXVI"): "A new Prince in a City or Province he has taken ought to make Everything new",
    ("I", "XXVIII"): "Whence it came that the Romans were less ungrateful than the Athenians",
    ("I", "XXX"): "How Princes and Commonwealths may avoid the vice of Ingratitude",
    ("I", "XXXI"): "That the Roman Captains were never punished with extreme severity for Misconduct",
    ("I", "XXXII"): "That a Prince or Commonwealth should not delay conferring Benefits",
    ("I", "XXXIII"): "When a Mischief has grown up in a State, it is safer to temporize with than to meet it",
    ("I", "XXXIV"): "That the authority of the Dictator did good and not harm to the Roman Republic",
    ("I", "XXXV"): "Why the Decemvirate in Rome was hurtful to the Liberties of that Republic",
    ("I", "XXXVI"): "That Citizens who have held the higher Offices should not disdain the lower",
    ("I", "XXXVII"): "Of the Mischief bred in Rome by the Agrarian Law",
    ("I", "XXXVIII"): "That weak Republics are irresolute and undecided",
    ("I", "XL"): "Of the creation of the Decemvirate in Rome, and what therein is to be noted",
    ("I", "XLI"): "That it is unwise to pass at a bound from leniency to severity",
    ("I", "XLIV"): "That the Multitude is helpless without a Head",
    ("I", "XLV"): "That it is of evil example in the Maker of a Law not to observe the Law when made",
    ("I", "XLVI"): "That Men climb from one step of Ambition to another",
    ("I", "XLVIII"): "He who would not have an Office bestowed on some worthless or wicked Person",
    ("I", "XLIX"): "That Cities at first in Subjection can hardly frame Laws that preserve Freedom",
    ("I", "L"): "That neither Council nor Magistrate should have power to bring a City to a stay",
    ("I", "LII"): "To check a Citizen growing too powerful, there is no safer Method than to forestall him",
    ("I", "LIII"): "That the People, deceived by a false show of Advantage, often desire their Ruin",
    ("I", "LV"): "That Government is easily carried on in a City wherein the People is not corrupted",
    ("I", "LVI"): "That when great Calamities are about to befall a City, Signs are seen to presage them",
    ("I", "LIX"): "To what Leagues or Alliances we may most trust",
    ("I", "LX"): "That the Magistracies in Rome were given without respect to Age",
    ("II", "II"): "With what Nations the Romans had to contend, and how stubborn these were",
    ("II", "III"): "That Rome became great by destroying the Cities which lay round about her",
    ("II", "V"): "That changes in Sects and Tongues, and Floods and Pestilences, obliterate the Past",
    ("II", "XI"): "That it were unwise to ally with a Prince who has Reputation rather than Strength",
    ("II", "XV"): "That weak States are always dubious in their Resolves",
    ("II", "XVII"): "What importance the Armies of the present day should allow to Artillery",
    ("II", "XVIII"): "That ancient Warfare should make us hold Foot Soldiers of more account than Horse",
    ("II", "XIX"): "That Acquisitions made by ill-governed States tend rather to their Ruin",
    ("II", "XXI"): "That Capua was the first City to which the Romans sent a Praetor",
    ("II", "XXIII"): "That in chastising their Subjects the Romans always avoided half-measures",
    ("II", "XXV"): "That he who attacks a City divided, must not think to get it through its Divisions",
    ("II", "XXVI"): "That Taunts and Abuse breed Hatred against him who uses them",
    ("II", "XXVII"): "That prudent Princes and Republics should be content to have obtained a Victory",
    ("II", "XXVIII"): "That to neglect the redress of Grievances is dangerous for a Prince or Commonwealth",
    ("II", "XXX"): "That really powerful Princes and Commonwealths do not buy Friendships with Money",
    ("III", "IV"): "That an Usurper is never safe while those live whom he has deprived of it",
    ("III", "VII"): "Why changes from Freedom to Servitude are sometimes made without Bloodshed",
    ("III", "VIII"): "That he who would effect Changes in a Commonwealth must give heed to its Character",
    ("III", "XI"): "That one who has to contend with many will prevail if he can withstand their first onset",
    ("III", "XII"): "A prudent Captain will make it necessary for his own Soldiers to fight",
    ("III", "XIII"): "Whether we may trust more to a valiant Captain or to a valiant Army",
    ("III", "XV"): "That one and not many should head an Army",
    ("III", "XVI"): "That in Times of Difficulty true Worth is sought after",
    ("III", "XVII"): "That we are not to offend a Man, and then send him to fill an important Office",
    ("III", "XVIII"): "That it is the highest Quality of a Captain to forestall the designs of his Adversary",
    ("III", "XX"): "How one humane act availed more with the men of Falerii, than all the Roman Arms",
    ("III", "XXI"): "How Hannibal, pursuing a course contrary to Scipio, wrought the same results",
    ("III", "XXII"): "That the severity of Manlius and the gentleness of Corvinus won the same Glory",
    ("III", "XXVII"): "How a divided City may be reunited",
    ("III", "XXVIII"): "That a Republic must keep an eye on what its Citizens are about",
    ("III", "XXX"): "That a Citizen who seeks to render service to his Country must stand clear of Envy",
    ("III", "XXXI"): "That strong Republics and valiant Men preserve through every change the same Spirit",
    ("III", "XXXIII"): "That to insure victory you must inspire your Men with confidence",
    ("III", "XXXIV"): "By what reports the Citizens of a Republic are led to favour a Fellow-citizen",
    ("III", "XXXV"): "Of the Danger incurred in being the first to recommend new Measures",
    ("III", "XXXVI"): "Of the Gauls, that they are more than Men, but afterwards less than Women",
    ("III", "XXXVII"): "Whether a general engagement should be preceded by skirmishes",
    ("III", "XLI"): "That our Country is to be defended by Honour or by Dishonour",
    ("III", "XLV"): "Whether in battle it is better to await the Enemy’s attack, or to anticipate it",
    ("III", "XLVIII"): "That on finding an Enemy make what seems a grave blunder, we should suspect fraud",
    ("III", "XLIX"): "That a Commonwealth to preserve its Freedom has constant need of new Ordinances",
}

AE_COUNT = 75

HEADING = re.compile(r"(?i)chapter ([IVXLC]+)\.?—_?(.+?)\.?")


def pg(book, n):
    return book.page(PAGE.format(n) + ".")


def flex(s):
    """Literal text -> regex in which each space matches any run of whitespace."""
    return r"\s+".join(re.escape(w) for w in s.split(" "))


def book_of(n):
    return "I" if n <= 62 else "II" if n <= 96 else "III"


def new_p(s, id_=None):
    p = etree.Element(f"{{{XHTML}}}p")
    p.text = s
    p.tail = "\n"
    if id_:
        p.set("id", id_)
    return p


def drop_gloss(page, word):
    """Delete ' (<i>word</i>)' and keep the rest of the sentence."""
    hits = [i for i in page.all("i") if i.text == word and (i.tail or "").startswith(")")]
    assert len(hits) == 1, f"gloss ({word}) on {page.name}: {len(hits)} hits"
    i = hits[0]
    prev, parent = i.getprevious(), i.getparent()
    before = prev.tail if prev is not None else parent.text
    assert before and before.endswith(" ("), (word, before[-20:])
    if prev is not None:
        prev.tail = before[:-2]
    else:
        parent.text = before[:-2]
    i.tail = i.tail[1:]
    remove(i)


def fix(book):
    # ---------- Opening (h-0): header + title page + imprint -> one paragraph ----------
    h0 = pg(book, 0)
    body = h0.body()
    kids = list(body)
    tags = [etree.QName(k).localname for k in kids[:17]]
    assert tags == ["header", "div", "h1", "h2", "h5", "h4", "h5", "p", "hr", "h5", "h5", "p", "h5", "p",
                    "h4", "h5", "h5"], tags
    assert text(kids[2]) == "Discourses on the First Decade of Titus Livius" and kids[2].get("id") == "pgepubid00000"
    assert text(kids[7]).startswith("LONDON KEGAN PAUL")
    for el in kids[:9]:
        remove(el)
    body.insert(0, new_p(OPENING, "pgepubid00000"))
    # Thomson's dedication: kept, in normal case
    for el, old, new in ((kids[9], "TO PROFESSOR PASQUALE VILLARI.", "To Professor Pasquale Villari."),
                         (kids[10], "DEAR PROFESSOR VILLARI,", "Dear Professor Villari,"),
                         (kids[12], "NINIAN HILL THOMSON.", "Ninian Hill Thomson."),
                         (kids[13], "FLORENCE, May 17, 1883.", "Florence, May 17, 1883.")):
        assert text(el) == old, text(el)
        set_text(el, new)
    assert text(kids[11]).startswith("Permit me to inscribe your name")
    # the contents list (BOOK I. / PREFACE / CHAPTER / I. Of the beginnings ... XLIX. ...) goes
    toc = kids[14:]
    assert kids[14].get("id") == "pgepubid00002" and text(kids[14]) == "BOOK I."
    assert text(toc[-1]).startswith("XLIX. That a Commonwealth to preserve its Freedom"), text(toc[-1])
    assert len(toc) == 148 and all(etree.QName(k).localname in ("h4", "h5", "p") for k in toc), len(toc)
    for el in toc:
        remove(el)

    # ---------- Machiavelli's dedication (h-1) ----------
    h1 = pg(book, 1)
    heads = h1.xpath("//h:div[@id='pgepubid00003']/*[self::h:h4 or self::h:h5]")
    assert [text(h) for h in heads] == ["NICCOLÒ MACHIAVELLI", "TO", "ZANOBI BUONDELMONTI AND COSIMO RUCELLAI",
                                        "HEALTH."], [text(h) for h in heads]
    set_text(heads[0], "Niccolò Machiavelli to Zanobi Buondelmonti and Cosimo Rucellai: Health.")
    for h in heads[1:]:
        remove(h)

    # ---------- Half-title and Book headings ----------
    h2 = pg(book, 2)
    half = h2.xpath("//h:div[@id='pgepubid00004']")
    assert len(half) == 1 and text(half[0]) == "DISCOURSES ON THE FIRST DECADE OF TITUS LIVIUS.", text(half[0])
    remove(half[0])
    for n, did, word in ((2, "pgepubid00005", "I"), (63, "pgepubid00066", "II")):
        div = pg(book, n).xpath(f"//h:div[@id='{did}']")[0]
        bh = div.xpath("./h:h2", namespaces={"h": XHTML})
        ph = div.xpath("./h:h5", namespaces={"h": XHTML})
        assert text(bh[0]) == f"BOOK {word}." and text(ph[0]) == "PREFACE.", (text(bh[0]), text(ph[0]))
        set_text(bh[0], f"Book {word}")
        set_text(ph[0], "Preface")
    h97 = pg(book, 97)
    b3 = h97.xpath("//h:div[@id='pgepubid00100']")
    c1 = h97.xpath("//h:div[@id='pgepubid00101']")
    assert len(b3) == 1 and len(c1) == 1 and text(b3[0]) == "BOOK III.", "Book III heading"
    remove(b3[0])           # "Book III, Chapter I: ..." already names the Book
    end = [h for h in pg(book, 145).all("h5") if text(h) == "THE END."]
    assert len(end) == 1
    set_text(end[0], "The End.")

    # ---------- Footnotes: 17 bodies + 17 markers ----------
    notes, refs = [], []
    for page in book.pages():
        notes += page.all("p", cls="footnote")
        refs += page.all("a", id_prefix="fnref")
    assert len(notes) == 17 and len(refs) == 17, (len(notes), len(refs))
    for el in notes + refs:
        remove(el)

    # ---------- Translator's glosses ----------
    for n, word in GLOSSES:
        drop_gloss(pg(book, n), word)

    # ---------- Text fixes ----------
    for n, old, new in FIXES:
        k = sub(pg(book, n).body(), flex(old), lambda m, new=new: new)
        assert k == 1, f"h-{n}: {old!r} found {k} times"

    # ---------- æ -> ae ----------
    k = 0
    for n in range(1, 146):
        body = pg(book, n).body()
        k += sub(body, "æ", "ae") + sub(body, "Æ", "Ae")
    assert k == AE_COUNT, f"æ/Æ: {k}"

    # ---------- Chapter headings ----------
    toc_titles = {"pgepubid00000": "Translator's Dedication",
                  "pgepubid00001": None, "pgepubid00002": None,
                  "pgepubid00003": "Dedication",
                  "pgepubid00004": None,
                  "pgepubid00005": "Book I: Preface",
                  "pgepubid00066": "Book II: Preface",
                  "pgepubid00100": None}
    used, short_used = set(), set()
    for n in range(3, 146):
        page = pg(book, n)
        for h in page.all("h2"):
            raw = text(h)
            if n == 63:
                continue
            m = HEADING.fullmatch(raw)
            assert m, raw
            num, title = m.group(1), m.group(2)
            for old, new in HEADFIX.items():
                if old in title:
                    title = title.replace(old, new)
                    used.add(old)
            b = book_of(n)
            full = f"Book {b}, Chapter {num}: {title}"
            set_text(h, full)
            div = h.getparent()
            assert div.get("id", "").startswith("pgepubid"), raw
            if (b, num) in SHORT:
                short_used.add((b, num))
                toc = f"Book {b}, Chapter {num}: {SHORT[(b, num)]}"
            else:
                toc = full
            assert len(toc) <= 110, toc
            toc_titles[div.get("id")] = toc
    assert used == set(HEADFIX), set(HEADFIX) - used
    assert short_used == set(SHORT), set(SHORT) - short_used
    assert len(toc_titles) == 8 + 142, len(toc_titles)

    def fn(src, t):
        frag = src.split("#")[-1]
        if frag == "pg-footer-heading":
            return t                                   # PG licence; Maniac already skips it
        assert frag in toc_titles, (src, t)
        return toc_titles[frag]
    book._edit_toc(fn)
    book.set_meta(title="Discourses on Livy", author="Niccolò Machiavelli")
