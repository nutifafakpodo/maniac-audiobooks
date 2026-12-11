"""The Art of Worldly Wisdom (Gracián, tr. Joseph Jacobs).

Source: uncorrected OCR of the Jacobs translation in a very plain EPUB
(c0-c12.xhtml, only <h2> and plain-text <p>, no classes, ids or footnote markup).
So every fix here is a targeted, counted text edit or a <p> deletion/merge.
Each edit asserts how many times it applied, so another edition fails loudly.

What is done:
  * c0: title page -> one opening paragraph; "To the Reader" becomes the heading;
    chapter 1 is retitled "To the Reader" (the book title is no longer read 3x).
  * maxim headings the OCR garbled (36, 52, 68, 110, 183) are restored, the fake
    heading "Maxim 56. CJfarles V." (a side-note attribution) is deleted and the
    shifted labels 57-68 -> 56-67, 183 -> 184 are corrected.
  * running heads "<page> ART OF WORLDLY WISDOM" are removed (5).
  * paragraphs split mid-sentence by page breaks are rejoined (7).
  * explicit OCR corrections (no fuzzy correction).
  * maxim titles whose closing full stop was read as a comma get the stop back.
"""
import re
from epubtools import remove, set_text, text

# --------------------------------------------------------------------------- helpers

def _paras(book, page=None):
    pages = [book.page(page)] if page else book.pages()
    out = []
    for pg in pages:
        out += pg.all("p")
    return out


def _check_plain(el):
    assert len(el) == 0, f"unexpected markup inside <p>: {text(el)[:60]!r}"


def R(book, old, new, n=1, page=None, regex=False):
    """Replace inside <p> texts; assert the total number of replacements is n."""
    total = 0
    for p in _paras(book, page):
        s = p.text or ""
        if regex:
            s2, k = re.subn(old, new, s)
        else:
            k = s.count(old)
            s2 = s.replace(old, new)
        if k:
            _check_plain(p)
            p.text = s2
            total += k
    assert total == n, f"{old!r}: expected {n}, replaced {total}"


def P(book, prefix, page=None, exact=False):
    """The one <p> whose text starts with (or equals) prefix."""
    hits = [p for p in _paras(book, page)
            if ((p.text or "") == prefix if exact else (p.text or "").startswith(prefix))]
    assert len(hits) == 1, f"{prefix!r}: expected 1 paragraph, found {len(hits)}"
    _check_plain(hits[0])
    return hits[0]


def merge_into_previous(p, prefix_drop="", joiner=" "):
    """Append p's text (minus prefix_drop) to the preceding <p>, then delete p."""
    prev = p.getprevious()
    assert prev is not None and prev.tag == p.tag, "no previous <p> to merge into"
    _check_plain(prev)
    s = p.text
    assert s.startswith(prefix_drop), (s[:40], prefix_drop)
    s = s[len(prefix_drop):]
    prev.text = prev.text.rstrip() + joiner + s.lstrip()
    remove(p)


# --------------------------------------------------------------------------- opening

def opening(book):
    pg = book.page("c0.xhtml")
    h2 = pg.all("h2")
    assert len(h2) == 1 and text(h2[0]) == "The Art of Worldly Wisdom"
    ps = pg.all("p")
    assert [text(p) for p in ps[:4]] == [
        "The Art of Worldly Wisdom.", "By Balthasar Gracián.",
        "Translated from the Spanish by Joseph Jacobs.", "To the Reader."], [text(p) for p in ps[:4]]
    # one clean opening paragraph in place of h2 + 3 title-page lines
    set_text(ps[0], "The Art of Worldly Wisdom. By Balthasar Gracián. "
                    "Translated from the Spanish by Joseph Jacobs.")
    remove(ps[1]); remove(ps[2])
    remove(h2[0])
    # "To the Reader." becomes the section heading
    ps[3].tag = h2[0].tag
    set_text(ps[3], "To the Reader")
    # Lastanosa's preface: OCR fixes and the all-caps signature
    R(book, "May this he Wisdom s hill of fare", "May this be Wisdom's bill of fare", page="c0.xhtml")
    R(book, "Gracian s other works, DON VINCENCIO JUAN DE LASTANOSA.",
         "Gracian's other works. Don Vincencio Juan de Lastanosa.", page="c0.xhtml")  # sign-off (own line in print)
    book.retitle({"The Art of Worldly Wisdom": "To the Reader"})
    assert book.toc_titles()[0][1] == "To the Reader"


# --------------------------------------------------------------------------- maxim headings

def headings(book):
    # 36: "XXX vi In Acting..." (c2)
    R(book, "XXX vi In Acting", "Maxim 36. In Acting", page="c2.xhtml")
    # 47: title spilled its last words into the next paragraph (c2)
    R(book, 'Maxim 47. Avoid Jffairs of Honour"', "Maxim 47. Avoid Affairs of Honour", page="c2.xhtml")
    merge_into_previous(P(book, "— one of the chiefest aims of prudence.", "c2.xhtml"))

    # c3: 52, the fake 56, renumbering 57-68, real 68
    R(book, "Hi \"Never be put out, 'Tis", "Maxim 52. Never be put out. 'Tis", page="c3.xhtml")
    remove(P(book, "Maxim 56. CJfarles V.", "c3.xhtml", exact=True))  # side-note: source of the quote
    merge_into_previous(P(book, "I Fortune herself rewards waiting", "c3.xhtml"), prefix_drop="I ")
    for n in range(57, 69):            # ascending, so each label is free when we reach it
        R(book, f"^Maxim {n}\\. ", f"Maxim {n - 1}. ", page="c3.xhtml", regex=True)
    R(book, "Ixviii // // better to help", "Maxim 68. It is better to help", page="c3.xhtml")

    # 110 (c5)
    R(book, "ex Do fiot wait", "Maxim 110. Do not wait", page="c5.xhtml")
    # 183/184 (c8)
    R(book, "^Maxim 183\\. Do not be Ceremonious", "Maxim 184. Do not be Ceremonious",
      page="c8.xhtml", regex=True)
    R(book, "clxxziii Do not hold", "Maxim 183. Do not hold", page="c8.xhtml")

    # check the numbering is now complete: 1..300, once each, in order
    nums = [int(m.group(1)) for p in _paras(book)
            for m in [re.match(r"Maxim (\d+)\. ", p.text or "")] if m]
    assert nums == list(range(1, 301)), [n for n in range(1, 301) if n not in nums]

    # titles whose closing stop was OCR'd as a comma: {maxim: first word of the body}
    comma = {32: "'Tis", 55: "It's", 61: "A", 62: "Some", 84: "You", 98: "The", 114: "Every",
             127: "'Tis", 128: "One", 130: "Things", 140: "'Tis", 141: "It", 146: "Things",
             147: "None", 148: "That", 149: "To", 163: "One", 187: "By", 188: "This",
             189: "The", 190: "Even", 192: "To", 205: "It", 207: "One", 208: "The",
             221: "There", 239: "It", 243: "Alternate", 244: "Some", 258: "You", 264: "Fate",
             266: "That", 274: "It", 277: "'Tis", 283: "It", 288: "Our", 290: "Generally",
             294: "Every", 299: "One"}
    # the title fixes that must precede the comma pass
    R(book, "Maxim 290. Tis apiece of good Fortune to combine Mens Love",
         "Maxim 290. 'Tis a piece of good Fortune to combine Men's Love")
    for n, w in comma.items():
        R(book, f"^(Maxim {n}\\. [^.]*?), ({re.escape(w)} )", r"\1. \2", regex=True)
    R(book, "Maxim 45. Use, but do not abuse. Cunning, One ought",
         "Maxim 45. Use, but do not abuse, Cunning. One ought")
    R(book, "Self-sufficing He that", "Self-sufficing. He that")
    R(book, "The Secret of Long Life Lead a good life.", "The Secret of Long Life. Lead a good life.")
    R(book, "your Life wisely y not as chance", "your Life wisely, not as chance")
    R(book, "Do not be Importunate y and so", "Do not be Importunate, and so")

    # OCR in titles
    for old, new in [
        ("Maxim 6. J Man at", "Maxim 6. A Man at"),
        ("Maxim 29. J Maji of", "Maxim 29. A Man of"),
        ("Maxim 17. Var; the Mode", "Maxim 17. Vary the Mode"),
        ("Application and jibility.", "Application and Ability."),
        ("The Jrt of being Lucky", "The Art of being Lucky"),
        ("each Mans Thumbscrew", "each Man's Thumbscrew"),
        ("The Art of undertaking 1 kings.", "The Art of undertaking Things."),
        ("neither Good nor III.", "neither Good nor Ill."),
        ("Maxim 113. /;/ Prosperity", "Maxim 113. In Prosperity"),
        ("Try;our hand at Office", "Try your hand at Office"),
        ("Know how to take 'four own Part", "Know how to take your own Part"),
        ("Leave our Luck while Winning", "Leave your Luck while Winning"),
        ("Renew our Brilliance", "Renew your Brilliance"),
        ("Double our Resources", "Double your Resources"),
        ("Secrets of our Superiors", "Secrets of your Superiors"),
        ("Do pleasant Things Tour self", "Do pleasant Things Yourself"),
        ("The are all Fools who see?n so", "They are all Fools who seem so"),
        ("as if they were difficulty and difficult as if", "as if they were difficult, and difficult as if"),
        ("Yourself in Lions kin use Foxpelt.", "Yourself in Lion's skin use Fox-pelt."),
        ("to share •our Troubles", "to share your Troubles"),
        ("Never die of another s Ill-luck", "Never die of another's Ill-luck"),
        ("Let your personal alkies surpass", "Let your personal Qualities surpass"),
        ("Maxim 296. Noble alities.", "Maxim 296. Noble Qualities."),
        ('Prefer Callings " en Evidence. \' Most', 'Prefer Callings "en Evidence." Most'),
    ]:
        R(book, old, new)


# --------------------------------------------------------------------------- running heads, page splits

def page_breaks(book):
    # running heads "<garbled page no.> ART OF WORLDLY WISDOM"
    R(book, "politeness, which lOO ART OF WORLDLY WISDOM is but", "politeness, which is but", page="c7.xhtml")
    merge_into_previous(P(book, "no ART OF WORLDLY WISDOM And if self-reliance", "c8.xhtml"),
                        prefix_drop="no ART OF WORLDLY WISDOM ")
    R(book, "witty at 13 ART OF WORLDLY WISDOM the cost", "witty at the cost", page="c10.xhtml")
    R(book, "able at once l6o ART OF WORLDLY WISDOM.", "able at once", page="c11.xhtml")
    merge_into_previous(P(book, "when they had to deal with a difficulty", "c11.xhtml"))
    remove(P(book, "ryS ART OF WORLDLY WISDOM", "c12.xhtml", exact=True))

    # paragraphs split mid-sentence
    merge_into_previous(P(book, "is also required, as the scholastics say.", "c1.xhtml"))
    R(book, "We are always attracted to others by our own interest.",
         "We are always attracted to others by our own interest,", page="c1.xhtml")
    merge_into_previous(P(book, "I but in this case", "c1.xhtml"), prefix_drop="I ")
    merge_into_previous(P(book, "I is tarnished by an intolerable", "c4.xhtml"), prefix_drop="I ")
    R(book, "even their very excellences. is tarnished", "even their very excellences, is tarnished",
      page="c4.xhtml")
    merge_into_previous(P(book, "except that good luck itself", "c8.xhtml"))
    R(book, "without knowing why or wherefore. except that good luck",
         "without knowing why or wherefore, except that good luck", page="c8.xhtml")

    # paragraphs that end on a dangling comma/hyphen (words lost at a page break)
    R(book, "needs some polish,$", "needs some polish.", regex=True, page="c1.xhtml")
    R(book, "is a royal motto,$", "is a royal motto.", regex=True, page="c3.xhtml")
    R(book, "you must show esteem,$", "you must show esteem.", regex=True, page="c5.xhtml")
    R(book, "she made great men,$", "she made great men.", regex=True, page="c11.xhtml")
    R(book, "gives double joy-$", "gives double joy.", regex=True, page="c12.xhtml")


# --------------------------------------------------------------------------- OCR in the prose

OCR = [
    # (old, new, count)
    ("emharrass", "embarrass", 1), ("beforehand rormed", "beforehand formed", 1),
    ("imagined, lor it", "imagined, for it", 1), (" tor ", " for ", 3), ("some weaK point", "some weak point", 1),
    ("behalf of manv,", "behalf of many,", 1), ("Folly hut in", "Folly but in", 1),
    ("a great ivord", "a great word", 1), ("others, diough they", "others, though they", 1),
    ("able to oiFer", "able to offer", 1), ("AfEanced to Fortune", "Affianced to Fortune", 1),
    ("More than any other quality It should be free of any aff'ectatlon. This Is Its rock of ofience, for It then",
     "More than any other quality it should be free of any affectation. This is its rock of offence, for it then", 1),
    ("Ostentation Is out of place when It is", "Ostentation is out of place when it is", 1),
    ("At times It consists In a sort", "At times it consists in a sort", 1),
    ("Skill Is however", "Skill is however", 1), ("concealment Is often", "concealment is often", 1),
    ("conceal Its game", "conceal its game", 1), ("advantages it It did", "advantages if it did", 1),
    ("you obtain It, for", "you obtain it, for", 1), ("personality shows Itself.", "personality shows itself.", 1),
    ("afiect", "affect", 3), ("who aifects folly", "who affects folly", 1), ("who sufi'ers from", "who suffers from", 1),
    ("were aimmg attacks", "were aiming attacks", 1), ("Alwap", "Always", 2), ("the bru.te beast", "the brute beast", 1),
    ("rise afres-h", "rise afresh", 1), ("neighbours cjuld see", "neighbours could see", 1),
    ("by difierent methods", "by different methods", 1), ("most difiicult", "most difficult", 1),
    ("repute, ditficult", "repute, difficult", 1), ("find their feilows", "find their fellows", 1),
    ("vulgar follv", "vulgar folly", 1), ("disguising Ithem", "disguising them", 1),
    ("apply to kindAess", "apply to kindness", 1), ("his mfluence", "his influence", 1),
    ("how mnch more", "how much more", 1), ("their mtourage", "their entourage", 1),
    ("Love mtroduces", "Love introduces", 1), ("one ofiice", "one office", 1), ("his ofisnce", "his offence", 1),
    ("no divine oneSf", "no divine ones", 1), ("a Phcenix of equity", "a Phoenix of equity", 1),
    ("no prefr tence", "no pretence", 1), ("never be psed for", "never be used for", 1),
    ("they renjain with", "they remain with", 1), ("The securit} of", "The security of", 1),
    ("This sympath} is", "This sympathy is", 1), ("Luck shufiles", "Luck shuffles", 1),
    ("seize thmgs", "seize things", 1), ("need not tnvy", "need not envy", 1),
    ("a vsonder", "a wonder", 1), ("liar, vsrho", "liar, who", 1), ("you vsrish", "you wish", 1),
    ("or afFectation", "or affectation", 1), ("Motes ofFend", "Motes offend", 1),
    ("by afFecting", "by affecting", 1), ("opponent ofF his guard", "opponent off his guard", 1),
    ('nor off" politeness', "nor off politeness", 1), ("savoir /aire", "savoir faire", 1),
    ("mistake \\'ice", "mistake vice", 1), ("for 8o doing", "for so doing", 1),
    ("*Tis dangerous", "'Tis dangerous", 1), ("occasion •for", "occasion for", 1),
    ("glass: • but", "glass: but", 1), ("enemies. • They", "enemies. They", 1),
    ("carried ail with", "carried all with", 1), ("Heaven's pro digality", "Heaven's prodigality", 1),
    ("easily put r out", "easily put out", 1), ("They r are torn", "They are torn", 1),
    ("gift j cultivate", "gift; cultivate", 1), ("policy j to grant", "policy: to grant", 1),
    (" ot ", " of ", 8), ("piece oi finesse", "piece of finesse", 1), ("language ol good", "language of good", 1),
    ("and oj your", "and of your", 1), ("anticipated ou in", "anticipated you in", 1),
    ("the I purity", "the purity", 1), ("is I immortal", "is immortal", 1), ("same I thing", "same thing", 1),
    ("The I staleness", "The staleness", 1), ("whom I it is", "whom it is", 1), ("To I give way", "To give way", 1),
    ('the destroy"ing of', "the destroying of", 1), ("their h help", "their help", 1),
    ("path to h eminence", "path to eminence", 1), ("other h temperaments", "other temperaments", 1),
    ("shows bis mastery", "shows his mastery", 1), ("itself m everything", "itself in everything", 1),
    ("Being 'm general", "Being in general", 1), ("Phoenix m the", "Phoenix in the", 1),
    ("extremes, m this", "extremes, in this", 1), ("Even m matters", "Even in matters", 1),
    ("if he is 3. rival", "if he is a rival", 1), ("recognised- Our", "recognised. Our", 1),
    ("interpose a- prudent", "interpose a prudent", 1), ("becomes higher-.", "becomes higher.", 1),
    ("inaccesssible", "inaccessible", 1), ("the middle or their caution", "the middle of their caution", 1),
    # Maxim 68: Jacobs prints Greek "νοῦς" here (OCR "voi;?" / "vovs"); transliterated per POLICY
    ("the former voi;?.", "the former nous.", 1),
    ("may gainsay it.- The prudent", "may gainsay it. The prudent", 1),
    ("arises mostly from, ignorance", "arises mostly from ignorance", 1),
    ("lookerson", "lookers-on", 1), ("mostlyignorant", "mostly ignorant", 1), ("manydays'", "many days'", 1),
    # compounds whose hyphen was lost at a line end (TTS stumbles on them)
    ("selfcontrol", "self-control", 1), ("selfinterest", "self-interest", 1),
    ("Selfknowledge", "Self-knowledge", 1), ("selfsatisfaction", "self-satisfaction", 1),
    ("selfsatisfied", "self-satisfied", 1), ("illluck", "ill-luck", 1), ("illwill", "ill-will", 1),
    ("longburied", "long-buried", 1), ("wideawakeness", "wide-awakeness", 1), ("topsyturvy", "topsy-turvy", 1),
    ("Highmindedness", "High-mindedness", 1), ("highmindedness", "high-mindedness", 1),
    ("pawntickets", "pawn-tickets", 1), ("areagate", "area-gate", 1),
    ("fellowcountrymen", "fellow-countrymen", 1), ("allsufficient", "all-sufficient", 1),
    ("something preeminent", "something pre-eminent", 1),
    # translator's cross-reference (spoken as "x i i i") and the brackets of a translator's supplement
    (" [xiii],", ",", 1), ("[among whom they dwell]", "among whom they dwell", 1),
]


def prose(book):
    for old, new, n in OCR:
        R(book, old, new, n)
    R(book, r"\bIS\b", "is", 5, regex=True)     # 'It IS the shield', 'if he IS unlucky', ...


# --------------------------------------------------------------------------- entry point

def fix(book):
    assert len(book.spine) == 13 and book.spine[0] == "c0.xhtml", book.spine
    opening(book)
    headings(book)
    page_breaks(book)
    prose(book)
    # nothing of the running heads or OCR heading junk may survive
    for p in _paras(book):
        s = p.text or ""
        assert "ART OF WORLDLY WISDOM" not in s, s[:80]
        assert not re.search(r"[•}{]|\s[a-z]\s(?!—)", s.replace(" a ", " ")), s[:80]
