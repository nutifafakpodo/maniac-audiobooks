"""Twilight of the Idols — Friedrich Nietzsche, tr. Anthony M. Ludovici (Project Gutenberg #52263;
Complete Works ed. Oscar Levy, vol. 16, Foulis 1911). The volume also holds Ludovici's translations
of The Antichrist and of two sets of Nietzsche's posthumous notes, "The Eternal Recurrence" and
"Explanatory Notes to Thus Spake Zarathustra"; all of them are Nietzsche's own words and are kept.

Spine: h-0 (PG header, title page, imprint, CONTENTS, Translator's Preface, Preface and Twilight up
to part of "Skirmishes"), h-1 (footnotes 8-16, rest of Twilight, The Hammer Speaketh, The
Antichrist), h-2 (footnotes of h-1, Eternal Recurrence, Explanatory Notes), h-3 (PG licence).

What this does (see POLICY.md):
  * Opening: deletes everything in h-0 before the Translator's Preface: the PG header, the title page
    ("THE TWILIGHT OF THE IDOLS / BY / FRIEDRICH NIETZSCHE / Or, How to Philosophise with the Hammer /
    THE ANTICHRIST / NOTES TO ZARATHUSTRA, AND ETERNAL RECURRENCE / TRANSLATED BY / ANTHONY M.
    LUDOVICI", the portrait), the series page and imprint ("The Complete Works ... Edited by Dr Oscar
    Levy / Volume Sixteen / T.N. FOULIS / 13 & 15 FREDERICK STREET / EDINBURGH: AND LONDON / 1911") and
    the CONTENTS list; their five TOC entries go. One clean opening paragraph (OPENING) is put before
    the Translator's Preface heading and takes over its TOC anchor, so it starts that chapter.
    The PG licence page h-3 is dropped.
  * Keeps Ludovici's Translator's Preface (readable prose about the Twilight and the Antichrist) and
    his short preface to the notes (prose about the Eternal Recurrence notes and the Zarathustra
    notes), but takes out their page/volume locators: "(p. 118)" x2, "(p. 119)" after Ecce Homo;
    "in volume ii. (p. 26) of the Will to Power" -> "in the second volume of the Will to Power";
    "(see, for instance Aph. 6(Antichrist) where" -> "(see, for instance, aphorism 6 of the
    Antichrist, where" (this and three "aphorism 56/57" links are unwrapped); "(Beyond Good and Evil, pp. 8, 9)" -> "(Beyond Good
    and Evil)"; "(Will to Power, vol. ii., Translator's Preface)" deleted; "at the end of vol. ii. of
    the Will to Power" -> "at the end of the second volume of the Will to Power". Typos in the
    Translator's Preface: "Book II./III./IV." -> "Book Two:/Three:/Four:", "emains" -> "remains", "standpoint He" -> "standpoint. He", "truth?—I If"
    -> "truth?—If". Signatures "ANTHONY M. LUDOVICI." (x2) -> "Anthony M. Ludovici.".
  * Footnotes: all 27 are Ludovici's notes (glosses of German words, sources of quotations, Seume's
    poem in German with a prose rendering, "See my note on p. 96, vol. i., The Will to Power", the
    Greek "ephexis" gloss, Multatuli's dialogue, Bible references, a note on Kant's Scotch ancestry).
    The 27 markers (a.fnanchor), their 27 empty FNanchor targets and the 27 div.footnote bodies are
    deleted. Two markers ("Russian soil.[7]", "burn.[11]") also split a paragraph in Maniac's dump.
  * Nietzsche's own citations keep the work's title but lose the locators (as in The Birth of
    Tragedy): "(“The World as Will and Idea,” vol. 2, p. 666)" -> "(“The World as Will and Idea”)",
    "(Aglaophamus, I. p. 672)" -> "(Aglaophamus)"; "Part I., Aph. 472" -> "Part I, Aphorism 472",
    "Part I, Aphs. 54 and 483" -> "Part I, Aphorisms 54 and 483". The Antichrist's Bible citations
    "(Mark vi. 11.)" etc. are kept, with "I Corinthians" (x3) read as "First Corinthians" and the
    OCR "Matthew vii. I, 2." -> "vii. 1, 2.". The Hammer Speaketh's "—“Thus Spake Zarathustra,”" /
    "III., 29." becomes one line "—“Thus Spake Zarathustra,” Third Part, 29.".
    In the Notes, "Zarathustra, Part III.:" -> "Zarathustra, Third Part:". "(Aglaophamus,)" keeps no comma.
  * Headings in normal case: Translator's Preface, Preface, Maxims and Missiles ... The Hammer
    Speaketh, The Antichrist, Preface, How the “True World” Ultimately Became a Fable, The History of
    an Error. In h-2 the three headings "THE ETERNAL RECURRENCE / AND / EXPLANATORY NOTES TO “THUS
    SPAKE ZARATHUSTRA.”" become one, "The Eternal Recurrence and Explanatory Notes to “Thus Spake
    Zarathustra”", over "Translator's Preface"; "I. ETERNAL RECURRENCE" -> "The Eternal Recurrence";
    its sub-headings lose the editor's "1."/"2." (they were read as "1. ... 1." before section 1):
    "The Doctrine Expounded and Substantiated", "The Effects of the Doctrine upon Mankind";
    "EXPLANATORY NOTES TO “THUS SPAKE ZARATHUSTRA”" -> "Explanatory Notes to “Thus Spake
    Zarathustra”". Signatures: "FRIEDRICH NIETZSCHE." (x2) -> "Friedrich Nietzsche.", "TURIN, the
    30th September 1888." -> "Turin, ..."; the three lines "on the day when the first / book of the
    Transvaluation / of all Values was finished." (one <p> with <br/>s, read as three paragraphs)
    become one sentence "On the day when the first book of the Transvaluation of all Values was
    finished.". The printer's "THE END." between Things I Owe to the Ancients and The Hammer Speaketh
    (the volume goes on for two more works) is deleted. "“YE must rejoice" -> "“Ye must rejoice".
  * The bracket table in Explanatory Notes 73 ("16. The good, } and their mad fancy: / 17. The pious,
    }“For God” that / 18. The self-centred and } means “For me.” / and saints,") becomes "16. The
    good," / "17. The pious," / "18. The self-centred and saints, and their mad fancy: “For God”
    that means “For me.”"; "13. The youth from the mount" gets its full stop.
  * Greek: "Ἀγών as a principle" (Notes 55) -> "Agon as a principle" (the other Greek word, in a
    footnote, goes with the footnotes).
  * Typography for the voice: "æ"/"Æ" -> "ae"/"Ae" (Caesar, anaemia, aesthetic, aere perennius, sub
    specie aeterni, formulae ...); "St Paul", "St Peter", "St Augustine", "St Petersburg" -> "Saint
    ..."; "M. Renan" -> "Monsieur Renan"; "sleeping, &)" -> "sleeping, et cetera)".
  * OCR and printing errors, each listed in TYPOS below: lost full stops that run two sentences
    together ("lived it These", "meagre diet He", "guilt Christianity is", "moment We", "light On",
    "contempt After", "night That", "attacked it The", "moment If", "enjoyment He" ... 60 places),
    "I" read for "!" ("body I which", "Church I What", "bitterness I Let", "moments I And", "them I",
    "obstacle I", "pastl If"), wrong words ("a He" -> "a lie", "actually ties" -> "lies", "docs" ->
    "does" x2, "has how been" -> "now", "put of proportion" -> "out of", "bad to invent" -> "had",
    "the live at" -> "they live", "this it you will" -> "if", "AH the methods" -> "All", "it fa
    better" -> "it is", "altar ol" -> "of", "the Polls" -> "the Polis", "the of “a moral order" ->
    "the lie of"), split or joined words ("inconvincing", "onlyunder", "wehave", "extra ordinary",
    "purpose less", "in ability", "revere nee", "the German, mind"), misspellings ("apparling",
    "undersood", "strengh", "absotutum", "killtth", "Law-Rook" x2, "peceatum originate", "specie
    aterni", "unto mystica", "nervus sympathies", "Sankhyara"), stray capitals ("highest Of all",
    "state Of", "the Only", "be Imagined") and stray marks ("—-" x4, "costly:;", "good-,",
    "facts,-a", "of t dominion", "I the typical criminal").
  * Chapter titles: Translator's Preface, Preface, Maxims and Missiles, The Problem of Socrates,
    “Reason” in Philosophy, Morality as the Enemy of Nature, The Four Great Errors, The “Improvers”
    of Mankind, Things the Germans Lack, Skirmishes in a War with the Age, Things I Owe to the
    Ancients, The Hammer Speaketh, The Antichrist, Translator's Preface to the Notes, The Eternal
    Recurrence, Explanatory Notes to Thus Spake Zarathustra.
Kept on purpose: Nietzsche's section numbers (Twilight, Antichrist 1-62, the numbered notes, which
Ludovici's preface refers to: "paragraph 73"); his Latin, French, Italian and German phrases; the
Antichrist's subtitle "An Attempted Criticism of Christianity"; "Reason = Virtue = Happiness".
"""
import re
from lxml import etree
from epubtools import XHTML, local, remove, set_text, sub, text, unwrap

OPENING = ("Twilight of the Idols. By Friedrich Nietzsche. Translated by Anthony M. Ludovici. "
           "With The Antichrist, The Eternal Recurrence, and Explanatory Notes to Thus Spake Zarathustra.")
PFX = "52263-h-"

# (literal old, literal new, page index 0/1/2, count). A space in old matches any whitespace.
TYPOS = [
    # Translator's Preface (Ludovici)
    (" (p. 118)", "", 0, 2),
    (" (p. 119)", "", 0, 1),
    ("in volume ii. (p. 26) of the ", "in the second volume of the ", 0, 1),
    ("(see, for instance Aph. 6(Antichrist) where", "(see, for instance, aphorism 6 of the Antichrist, where", 0, 1),
    ("he emains throughout", "he remains throughout", 0, 1),
    ("another standpoint He could", "another standpoint. He could", 0, 1),
    ("truth?—I If we say", "truth?—If we say", 0, 1),
    ("titles are:—Book II. The Free", "titles are:—Book Two: The Free", 0, 1),
    ("Movement. Book III. The Immoralist.", "Movement. Book Three: The Immoralist.", 0, 1),
    ("Morality. Book IV. Dionysus.", "Morality. Book Four: Dionysus.", 0, 1),
    # Twilight of the Idols
    ("a man always docs too much", "a man always does too much", 0, 1),
    ("declare that I the typical", "declare that the typical", 0, 1),
    ("“poor in spirit” In these", "“poor in spirit.” In these", 0, 1),
    ("who have lived it These", "who have lived it. These", 0, 1),
    ("the cause of it I say:", "the cause of it. I say:", 0, 1),
    ("definition of evil, Everything", "definition of evil. Everything", 0, 1),
    ("to be a fact We believed", "to be a fact. We believed", 0, 1),
    ("nervus sympathies", "nervus sympathicus", 0, 1),
    ("Idea,” vol. 2, p. 666)", "Idea”)", 0, 1),
    ("consciousness(—in", "consciousness (—in", 0, 1),
    ("punishment and guilt Christianity is", "punishment and guilt. Christianity is", 0, 1),
    ("apparling", "appalling", 0, 1),
    ("undersood", "understood", 0, 1),
    ("other things To express", "other things. To express", 0, 1),
    ("human culture What the higher", "human culture. What the higher", 0, 1),
    ("toreador of virtue—-Rousseau", "toreador of virtue.—Rousseau", 0, 1),
    ("state is indispensable ", "state is indispensable: ", 0, 1),
    ("closely related the latter", "closely related to the latter", 0, 1),
    ("strengh", "strength", 0, 1),
    ("with extra ordinary", "with extraordinary", 0, 1),
    ("as purpose less,", "as purposeless,", 0, 1),
    ("has once, experienced", "has once experienced", 0, 1),
    ("wehave", "we have", 0, 1),
    ("makes us cut But what", "makes us cut. But what", 0, 1),
    ("this it you will", "this if you will", 0, 1),
    ("the live at top speed", "they live at top speed", 0, 1),
    ("Part I., Aph. 472,", "Part I, Aphorism 472,", 0, 1),
    ("altar ol good", "altar of good", 0, 1),
    ("costly:;", "costly;", 0, 1),
    ("follows from it “Never", "follows from it: “Never", 0, 1),
    ("the highest Of all faiths", "the highest of all faiths", 0, 1),
    ("noble taste(—against", "noble taste (—against", 1, 1),
    ("succeeded inconvincing", "succeeded in convincing", 1, 1),
    (" I. p. 672)", ")", 1, 1),
    ("for a moment We are", "for a moment. We are", 1, 1),
    ("once set out—-the", "once set out—the", 1, 1),
    # The Antichrist
    ("absurdly put of proportion", "absurdly out of proportion", 1, 1),
    ("telling light On the whole", "telling light. On the whole", 1, 1),
    ("the value life:", "the value of life:", 1, 1),
    ("has how been reared", "has now been reared", 1, 1),
    ("AH the methods", "All the methods", 1, 1),
    ("beneath contempt After all", "beneath contempt. After all", 1, 1),
    ("more modest We no longer", "more modest. We no longer", 1, 1),
    ("our standpoint Consciousness", "our standpoint. Consciousness", 1, 1),
    ("that it is all!", "that is all!", 1, 1),
    ("and denies it Once", "and denies it. Once", 1, 1),
    ("absotutum", "absolutum", 1, 1),
    ("godlike type God degenerated", "godlike type. God degenerated", 1, 1),
    ("their taste They ought", "their taste. They ought", 1, 1),
    ("people’s account He recommends", "people’s account. He recommends", 1, 1),
    ("may be lost He understands", "may be lost. He understands", 1, 1),
    ("dietetic object The mental", "dietetic object. The mental", 1, 1),
    ("three Christian virtues Faith, Hope,", "three Christian virtues: Faith, Hope,", 1, 1),
    ("the individual In Buddha’s", "the individual. In Buddha’s", 1, 1),
    ("of “grace” Here", "of “grace.” Here", 1, 1),
    ("will to persecute Sombre", "will to persecute. Sombre", 1, 1),
    ("of the cult Buddhism is", "of the cult. Buddhism is", 1, 1),
    ("belong to the Orient In the first", "belong to the Orient. In the first", 1, 1),
    ("absolutely apart To be", "absolutely apart. To be", 1, 1),
    ("voices heard God must", "voices heard, God must", 1, 1),
    ("become genius, bad to invent", "become genius, had to invent", 1, 1),
    ("from without But the people", "from without. But the people", 1, 1),
    ("did not yet exist Out of", "did not yet exist. Out of", 1, 1),
    ("long state Of “sin.”", "long state of “sin.”", 1, 1),
    ("says, Nay to nature", "says Nay to nature", 1, 1),
    ("the German, mind", "the German mind", 1, 1),
    ("M. Renan,", "Monsieur Renan,", 1, 1),
    ("as the Only ultimate", "as the only ultimate", 1, 1),
    ("of propaganda That strange", "of propaganda. That strange", 1, 1),
    ("Sankhyara", "Sankhya", 1, 1),
    ("killtth", "killeth", 1, 1),
    ("in his heart He draws", "in his heart. He draws", 1, 1),
    ("irony—-", "irony—", 1, 1),
    ("positively indecent It is", "positively indecent. It is", 1, 1),
    ("facts,-a religion", "facts,—a religion", 1, 1),
    ("vestige of alt this", "vestige of all this", 1, 1),
    ("sufficient contempt And yet", "sufficient contempt. And yet", 1, 1),
    ("rights of t dominion", "rights of dominion", 1, 1),
    ("it fa better", "it is better", 1, 1),
    ("(Matthew vii. I, 2.)", "(Matthew vii. 1, 2.)", 1, 1),
    ("(St Paul, I Corinthians", "(St Paul, First Corinthians", 1, 3),
    ("New Testament The proximity", "New Testament. The proximity", 1, 1),
    ("the man he, hates", "the man he hates", 1, 1),
    ("understood it This essentially", "understood it. This essentially", 1, 1),
    ("the old God Man himself", "the old God. Man himself", 1, 1),
    ("understood me The beginning", "understood me. The beginning", 1, 1),
    ("cause and effect But, on the whole", "cause and effect. But, on the whole", 1, 1),
    ("onlyunder", "only under", 1, 1),
    ("sacrificed for it Greatness", "sacrificed for it. Greatness", 1, 1),
    ("Nay!—-Faith", "Nay!—Faith", 1, 1),
    ("the body I which", "the body! which", 1, 1),
    ("the in ability", "the inability", 1, 1),
    ("could be Imagined", "could be imagined", 1, 1),
    ("in the least What?", "in the least. What?", 1, 1),
    ("Luther Rousseau,", "Luther, Rousseau,", 1, 1),
    ("his own heart The “believer”", "his own heart. The “believer”", 1, 1),
    ("Part I, Aphs. 54 and 483", "Part I, Aphorisms 54 and 483", 1, 1),
    ("revere nee", "reverence", 1, 1),
    ("Law-Rook", "Law-Book", 1, 1),
    ("strong light The critic", "strong light. The critic", 1, 1),
    ("without a history, gift, a miracle", "without a history, a gift, a miracle", 1, 1),
    ("single night That which", "single night. That which", 1, 1),
    ("master of it The Christian", "master of it. The Christian", 1, 1),
    ("specie aterni", "specie aeterni", 1, 1),
    ("unto mystica", "unio mystica", 1, 1),
    ("the Church I What", "the Church! What", 1, 1),
    ("on this point German nobility", "on this point. German nobility", 1, 1),
    ("peceatum originate", "peccatum originale", 1, 1),
    ("he attacked it The Renaissance", "he attacked it. The Renaissance", 1, 1),
    ("every truth into a He,", "every truth into a lie,", 1, 1),
    # Ludovici's preface to the notes
    ("at the end of vol. ii. of the ", "at the end of the second volume of the ", 2, 1),
    # The Eternal Recurrence
    ("remains constant and docs not", "remains constant and does not", 2, 1),
    ("a negative state Space", "a negative state. Space", 2, 1),
    ("backwards a moment If the world", "backwards a moment. If the world", 2, 1),
    ("its attributes were But a sum", "its attributes were. But a sum", 2, 1),
    ("quite unthinkable Let us", "quite unthinkable. Let us", 2, 1),
    ("without a pastl If", "without a past! If", 2, 1),
    ("this very moment It has", "this very moment. It has", 2, 1),
    ("momentary enjoyment He would", "momentary enjoyment. He would", 2, 1),
    ("wilt live again He unto", "wilt live again. He unto", 2, 1),
    ("waking and sleeping, &)", "waking and sleeping, et cetera)", 2, 1),
    ("without bitterness I Let", "without bitterness! Let", 2, 1),
    ("believe in it It speaks", "believe in it. It speaks", 2, 1),
    # Explanatory Notes to Thus Spake Zarathustra
    ("friend of truth good-,", "friend of truth good,", 2, 1),
    ("will not be realised To be", "will not be realised. To be", 2, 1),
    ("must evolve Zarathustra defines", "must evolve. Zarathustra defines", 2, 1),
    ("Laws as the backbone They", "Laws as the backbone. They", 2, 1),
    ("in regard to it But this", "in regard to it. But this", 2, 1),
    ("Blessed moments I And", "Blessed moments! And", 2, 1),
    ("who support them I", "who support them!", 2, 1),
    ("Ἀγών", "Agon", 2, 1),
    ("ideal of the future And for it", "ideal of the future. And for it", 2, 1),
    ("its greatest obstacle I", "its greatest obstacle!", 2, 1),
    ("“YE must", "“Ye must", 2, 1),
    ("Zarathustra, Part III.: “I myself", "Zarathustra, Third Part: “I myself", 2, 1),
    ("to appease his love,", "to appease his love.", 2, 1),
    ("13. The youth from the mount", "13. The youth from the mount.", 2, 1),
]

# Fixes whose text is split by inline tags (<i>, page-number spans): (regex on one text node, repl,
# page index, count).
SPLIT = [
    (r"^Beyond Good and Evil,$", "Beyond Good and Evil", 0, 1),     # (<i>Beyond Good and Evil,</i> pp. 8, 9)
    (r"^ pp\. 8, 9\)", ")", 0, 1),
    (r"^Aglaophamus,$", "Aglaophamus", 1, 1),                       # (<i>Aglaophamus,</i> I. p. 672)
    (r"^\s+diet He was", " diet. He was", 0, 1),                    # meagre{page} diet He was
    (r"could be cheerful\s+$", "could be cheerful.", 0, 1),         # cheerful <i>—The Twilight
    (r"^ For art to be possible", ".—For art to be possible", 0, 1),  # <i>...of the artist</i> For art
    (r"^” Nothing seems", ".”—Nothing seems", 0, 1),                # “<i>the Conscience of the Intellect</i>” Nothing
    (r"^—Even the beauty", ".—Even the beauty", 0, 1),              # <i>Beauty no accident</i>—Even
    (r"justifies and,\s+affirms\s+itself—$", "justifies and affirms itself.—", 0, 1),
    (r"^Polls,$", "Polis,", 1, 1),
    (r"^ of “a moral order", " lie of “a moral order", 1, 1),     # philosophers: <i>the</i> of
    (r"^\(—that is to", " (—that is to", 1, 1),                    # <i>anguish</i>(—that
    (r"^ties,$", "lies,", 1, 1),                                    # actually <i>ties,</i>
    (r"^ It is false to the point", ". It is false to the point", 1, 1),   # <i>dysangel</i> It
    (r"^priests$", "priest’s", 1, 1),                               # A <i>priests</i> attack
    (r"^ The moment of time at which", ". The moment of time at which", 1, 1),  # <i>decadent</i> The
    (r"this point To\s+$", "this point. To ", 1, 1),                # this point To <i>know</i>
    (r"cross\s+for\s+it\s+$", "cross for it. ", 1, 1),          # for it <i>Is the cross
    (r"^\s+instinct They regard", " instinct. They regard", 1, 1),  # an{page} instinct They
    (r"^\(—I do not say", " (—I do not say", 1, 1),                # <i>trampled to death</i>(—I
    (r"pointed out elsewhere \($", "pointed out elsewhere", 2, 1),  # (<i>Will to Power,</i> vol. ii.,
    (r"^ vol\. ii\.,\s+Translator’s Preface\) how", " how", 2, 1),  #   Translator's Preface) how
]


def lit(s):
    """A literal string as a regex in which each space matches any run of whitespace."""
    return r"\s+".join(re.escape(w) for w in s.split(" ")) if s.strip() else re.escape(s)


def rep(page, pattern, repl, n=1, flags=0):
    """Regex replacement inside one page's body that must hit exactly n times."""
    k = sub(page.body(), pattern, repl, flags)
    assert k == n, f"{page.name}: {pattern!r} matched {k} times, expected {n}"


def one(page, q):
    hits = page.xpath(q)
    assert len(hits) == 1, f"{page.name}: {q} matched {len(hits)}"
    return hits[0]


def heading(page, hid, old, new):
    """Rename a heading (by id) whose text is old; the text sits in its inner <a> anchor if any."""
    h = one(page, f"//*[@id='{hid}']")
    assert text(h) == old, (hid, text(h))
    inner = h.xpath("./h:a", namespaces={"h": XHTML})
    target = inner[0] if inner else h
    assert len(target) == 0, hid
    if inner:
        h.text = None
    target.text = new
    return h


def para(page, s, tag="p"):
    """The one element (tag) in the page whose whole text is s."""
    hits = [e for e in page.all(tag) if text(e) == s]
    assert len(hits) == 1, (page.name, s, len(hits))
    return hits[0]


def fix(book):
    h0, h1, h2 = (book.page(f"{PFX}{i}.htm") for i in range(3))
    pages = [h0, h1, h2]

    # ---- opening: everything in h-0 before the Translator's Preface ------------------------
    tp = one(h0, "//h:h4[@id='pgepubid00006']")
    body = h0.body()
    front = []
    for el in body:
        if el is tp:
            break
        front.append(el)
    assert [local(e) for e in front] == [
        "header", "div", "div", "h1", "h3", "h2", "h4", "h4", "h4", "h4", "h4", "div", "h4", "h5",
        "h4", "h4", "h5", "h5", "h5", "h5", "hr", "p", "hr", "p"], [local(e) for e in front]
    ft = " | ".join(text(e) for e in front)
    for s in ("THE TWILIGHT OF THE IDOLS", "TRANSLATED BY", "ANTHONY M. LUDOVICI", "Volume Sixteen",
              "T.N. FOULIS", "EDINBURGH: AND LONDON", "1911", "CONTENTS"):
        assert s in ft, s
    assert front[0].get("id") == "pg-header"
    assert not text(front[-1]) and front[-1].xpath(".//*[@id='pgepubid00005']")
    for e in front[:-1]:            # keep the last <p>: the empty page-number target of p. vii
        remove(e)
    heading(h0, "pgepubid00006", "TRANSLATOR’S PREFACE", "Translator’s Preface")
    opening = etree.Element(f"{{{XHTML}}}p")
    opening.text = OPENING
    opening.tail = "\n"
    tp.addprevious(opening)
    del tp.attrib["id"]
    opening.set("id", "pgepubid00006")
    book.drop_page(f"{PFX}3.htm")

    # ---- footnotes (Ludovici's) ----------------------------------------------------------
    marks = [a for p in pages for a in p.all("a", cls="fnanchor")]
    targets = [a for p in pages for a in p.all("a", id_prefix="FNanchor_")]
    notes = [d for p in pages for d in p.all("div", cls="footnote")]
    assert len(marks) == len(targets) == len(notes) == 27, (len(marks), len(targets), len(notes))
    for el in marks + targets + notes:
        remove(el)
    for p in pages:
        t = text(p.body())
        assert "[" not in t and "]" not in t and "—TR." not in t and "—Tr." not in t, p.name

    # ---- internal links left in the text ("Aph. 6", "aphorism 56" x2, "aphorism 57") ----------
    links = [a for p in pages for a in p.all("a", cls="pginternal")]
    assert [text(a) for a in links] == ["Aph. 6", "aphorism 56", "aphorism 56", "aphorism 57"], \
        [text(a) for a in links]
    for a in links:
        unwrap(a)

    # ---- text fixes ----------------------------------------------------------------------
    bad = []
    for old, new, i, n in TYPOS:
        k = sub(pages[i].body(), lit(old), new.replace("\\", r"\\"))
        if k != n:
            bad.append((old, i, k, n))
    for pat, new, i, n in SPLIT:
        k = sub(pages[i].body(), pat, new)
        if k != n:
            bad.append((pat, i, k, n))
    assert not bad, bad
    wtp = [e for e in h2.all("i") if text(e) == "Will to Power," and (e.tail or "").startswith(" how much")]
    assert len(wtp) == 1
    remove(wtp[0])                     # "(Will to Power, vol. ii., Translator's Preface)" gone
    rep(h1, r"\bSt\s+(?=[A-Z])", "Saint ", 28)                # St Paul x25, Peter, Augustine, Petersburg
    for p, n in ((h0, 14), (h1, 14), (h2, 3)):
        k = sub(p.body(), "æ", "ae") + sub(p.body(), "Æ", "Ae")
        assert k == n, (p.name, k)

    # ---- headings and signatures in h-0 / h-1 ----------------------------------------------
    for el in h0.all("p") + h1.all("p") + h2.all("p"):
        if text(el) == "ANTHONY M. LUDOVICI.":
            set_text(el, "Anthony M. Ludovici.")
    for p, hid, old, new in [
        (h0, "pgepubid00016", "PREFACE", "Preface"),
        (h0, "pgepubid00019", "MAXIMS AND MISSILES", "Maxims and Missiles"),
        (h0, "pgepubid00028", "THE PROBLEM OF SOCRATES", "The Problem of Socrates"),
        (h0, "pgepubid00037", "“REASON” IN PHILOSOPHY", "“Reason” in Philosophy"),
        (h0, "pgepubid00047", "MORALITY AS THE ENEMY OF NATURE", "Morality as the Enemy of Nature"),
        (h0, "pgepubid00055", "THE FOUR GREAT ERRORS", "The Four Great Errors"),
        (h0, "pgepubid00067", "THE “IMPROVERS” OF MANKIND", "The “Improvers” of Mankind"),
        (h0, "pgepubid00073", "THINGS THE GERMANS LACK", "Things the Germans Lack"),
        (h0, "pgepubid00084", "SKIRMISHES IN A WAR WITH THE AGE", "Skirmishes in a War with the Age"),
        (h1, "pgepubid00136", "THINGS I OWE TO THE ANCIENTS", "Things I Owe to the Ancients"),
        (h1, "pgepubid00146", "THE HAMMER SPEAKETH", "The Hammer Speaketh"),
        (h1, "pgepubid00148", "THE ANTICHRIST", "The Antichrist"),
        (h1, "pgepubid00149", "PREFACE", "Preface"),
        (h2, "pgepubid00257", "THE ETERNAL RECURRENCE",
         "The Eternal Recurrence and Explanatory Notes to “Thus Spake Zarathustra”"),
        (h2, "pgepubid00260", "TRANSLATOR’S PREFACE", "Translator’s Preface"),
        (h2, "pgepubid00263", "I. ETERNAL RECURRENCE", "The Eternal Recurrence"),
        (h2, "pgepubid00283", "EXPLANATORY NOTES TO “THUS SPAKE ZARATHUSTRA”",
         "Explanatory Notes to “Thus Spake Zarathustra”"),
    ]:
        heading(p, hid, old, new)
    set_text(para(h0, "HOW THE “TRUE WORLD” ULTIMATELY BECAME A FABLE", "h5"),
             "How the “True World” Ultimately Became a Fable")
    set_text(para(h0, "THE HISTORY OF AN ERROR", "h5"), "The History of an Error")
    for p in (h0, h1):
        set_text(para(p, "FRIEDRICH NIETZSCHE."), "Friedrich Nietzsche.")
    turin = para(h0, "TURIN, the 30th September 1888.")
    rep(h0, r"^TURIN, the 30th $", "Turin, the 30th ")
    day = turin.getnext()
    assert text(day) == "on the day when the first book of the Transvaluation of all Values was finished."
    set_text(day, "On the day when the first book of the Transvaluation of all Values was finished.")
    remove(para(h1, "THE END.", "h5"))
    zar = para(h1, "—“Thus Spake Zarathustra,”")
    ref = zar.getnext()
    assert text(ref) == "III., 29."
    set_text(zar, "—“Thus Spake Zarathustra,” Third Part, 29.")
    remove(ref)

    # ---- h-2: headings of the notes, bracket table -------------------------------------------
    and_ = para(h2, "AND", "h5")
    expl = one(h2, "//h:h3[@id='pgepubid00258']")
    assert text(expl) == "EXPLANATORY NOTES TO “THUS SPAKE ZARATHUSTRA.”"
    remove(and_)
    remove(expl)
    set_text(para(h2, "1. THE DOCTRINE EXPOUNDED AND SUBSTANTIATED.", "h5"),
             "The Doctrine Expounded and Substantiated")
    set_text(para(h2, "2. THE EFFECTS OF THE DOCTRINE UPON MANKIND", "h5"),
             "The Effects of the Doctrine upon Mankind")
    p16 = para(h2, "16. The good, } and their mad fancy:")
    p17 = para(h2, "17. The pious, }“For God” that")
    p18 = para(h2, "18. The self-centred and } means “For me.” and saints,")
    set_text(p16, "16. The good,")
    set_text(p17, "17. The pious,")
    set_text(p18, "18. The self-centred and saints, and their mad fancy: “For God” that means “For me.”")

    # ---- checks ---------------------------------------------------------------------------
    for p in pages:
        t = text(p.body())
        assert not re.search(r"[Ͱ-Ͽἀ-῿{}]", t), p.name
        assert "—-" not in t and "-—" not in t, p.name

    # ---- table of contents (keyed on the anchor) ---------------------------------------------
    titles = {
        "pgepubid00000": None, "pgepubid00001": None, "pgepubid00002": None,
        "pgepubid00003": None, "pgepubid00004": None,
        "pgepubid00006": "Translator’s Preface",
        "pgepubid00016": "Preface",
        "pgepubid00019": "Maxims and Missiles",
        "pgepubid00028": "The Problem of Socrates",
        "pgepubid00037": "“Reason” in Philosophy",
        "pgepubid00047": "Morality as the Enemy of Nature",
        "pgepubid00055": "The Four Great Errors",
        "pgepubid00067": "The “Improvers” of Mankind",
        "pgepubid00073": "Things the Germans Lack",
        "pgepubid00084": "Skirmishes in a War with the Age",
        "pgepubid00136": "Things I Owe to the Ancients",
        "pgepubid00146": "The Hammer Speaketh",
        "pgepubid00148": "The Antichrist",
        "pgepubid00149": None,
        "pgepubid00257": "Translator’s Preface to the Notes",
        "pgepubid00258": None,
        "pgepubid00260": None,
        "pgepubid00263": "The Eternal Recurrence",
        "pgepubid00283": "Explanatory Notes to Thus Spake Zarathustra",
    }
    seen = []

    def retitle(src, t):
        frag = src.split("#")[-1]
        if frag in titles:
            seen.append(frag)
            return titles[frag]
        assert re.fullmatch(r"\[Pg [ivxl\d]+\]", t), f"unexpected TOC entry {t!r} ({src})"
        return t
    book._edit_toc(retitle)
    assert set(seen) == set(titles), set(titles) - set(seen)
