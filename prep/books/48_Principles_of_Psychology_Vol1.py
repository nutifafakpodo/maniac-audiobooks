"""The Principles of Psychology, Volume One — William James (Henry Holt, 1890; 1918 printing;
Project Gutenberg #57628) — cleaning rules. Volume Two (48_Principles_of_Psychology_Vol2.py) loads this
module and runs the same steps with its own tables of data.

Spine: h-0 (PG header, title page and imprint, dedication, Preface, CONTENTS, half-title, Chapters I-II),
h-1 ... h-12 (Chapters III-XVI, "END OF VOL. I."), h-13 (INDEX), h-14 (PG licence).

What this does (see POLICY.md):
  * Opening: the PG header, the title page ("THE PRINCIPLES OF PSYCHOLOGY / BY / WILLIAM JAMES /
    PROFESSOR OF PSYCHOLOGY IN HARVARD UNIVERSITY / IN TWO VOLUMES / VOL. I", the imprint and "1918")
    are cut, and one paragraph "The Principles of Psychology, Volume One. By William James." opens the
    book; it takes over the Preface's TOC anchor, so the first chapter is "Preface". James's short
    all-caps dedication to François Pillon is kept, in sentence case. James's Preface is kept whole.
  * CONTENTS (chapter-by-chapter synopses with page numbers, about 2,000 words, read before as its
    own chapter) and the half-title "PSYCHOLOGY." are cut; at the end "END OF VOL. I.", the INDEX
    (to the end of h-13) and the PG licence page (h-14) go. The closing reading list of Chapter XVI
    ("For a history of opinion about Memory ... Burnham ... Kay ... Fauth") is deleted.
  * Footnotes (617, numbered [1]...[617], printed as div.footnote blocks after the paragraphs and
    read as stray paragraphs such as "¶  Pflüger's Archiv, vol. 44, p. 176."): every marker goes.
    The 378 notes in VOL1["drop"] are source references, cross-references, reading lists or
    bibliographies and are deleted. The other 239 are James's own discussion (often long quotations
    and arguments that the text depends on) and are kept as plain paragraphs placed right after the
    paragraph that cites them, following the practice of the Mill/Freud/Talks to Teachers modules;
    16 of them lose a leading bare reference (VOL1["trim"]: "Physiol. Psych., ii, 221-2. Cf. also the first
    edition, 728-9.", "Mind, xi, 377 ff.", "F Brentano, Psychologie, i, 9, 88 ff.—", "Analysis, i, 330-1.", ...).
    Notes 355 (Cattell's and Bartels's attention experiments), 375 (Ferrier and Obersteiner; James on
    G. E. Müller's monograph, its "See also" reading list cut) and 397 (Reid on whiteness, opened as
    "Compare Reid:") are kept, their references cut by edits.
  * Citations inside the kept text and notes: 85 exact edits (VOL1["edits"]) delete or shorten
    sentences that are only references ("Philosophical Transactions, vol. 179, pp. 6, 10 (1888).",
    "(as Helmholtz admits, Physiol. Optik, p. 445)" -> "(as Helmholtz admits)", note 337's opening
    "Physiol. Psych., 2d ed. ii, 273-4; ... 621 ff.—", note 509's "Steinthal's, in his Einleitung ...
    Glogau ... (1886)." -> "Steinthal's.") and 225 parenthesised
    references (VOL1["cites"]: "(see Fig. 4)", "(p. 39)", "(Pflüger's Archiv, vol. 35, p. 137)", ...)
    are deleted with the space before them; each must be found. What is left is put in spoken form:
    "p. 64" -> "page 64", "pp." -> "pages", "ff." -> "and following" (with its full stop kept when it
    ends a sentence), "Cf."/"cf." -> "Compare"/"compare".
  * Figures: all figure blocks (images and legends such as "Fig. 5.—Left Hemisphere of Dog's Brain,
    after Ferrier. ...", and the long legend of the Hipp chronoscope in Chapter III) are deleted.
    James's own sentences that mention a figure ("along the line 1—1—1—1 of Fig. 3") are kept.
  * Tables (VOL1["tables"], 14): numerical tables of reaction-times, discrimination-times and the
    like are deleted (they cannot be read aloud and the text gives their sense); six short ones that
    the sentence needs are rewritten as one paragraph in reading order (James's table of the
    self-seeking and self-estimation of the material, social and spiritual selves; the factors of
    retardation; Weber's fractions; time-sense errors between senses; Wundt and others' indifference
    points; the mnemonic digit-consonant code).
  * Greek and symbols: "γνῶναι, εἰδέναι" -> "gnonai, eidenai"; "δ", "Δs = const.", "Δs/s = const."
    in the Weber's-law passage -> "delta", "delta s equals a constant", "delta s over s equals a
    constant"; "Xα, Xβ, Xγ" / "α β γ" / "image α" -> alpha, beta, gamma; "1°, ... 2°," -> "first, ...
    second,"; "º" after a number -> " degrees". The ligatures æ/Æ/œ/Œ become ae/Ae/oe/Oe. A check
    asserts no Greek is left.
  * Typing errors: doubled commas left in the source ("in Chapter VII,, of", "as we have already
    seen,, similar", "laboratory, apparently,)", "bring up the others,."), and " Consult Ferrier as
    below." which points to a deleted note.
  * Run-in headings: ten section titles that the printed book set inside a sentence (the paragraph
    before ends "And first of", the heading "THE SUMMATION OF STIMULI" follows, the paragraph after
    goes on "in the same nerve-tract") keep their heading; the dangling words leave the paragraph
    before and the paragraph after gets the whole opening ("And first of the summation of stimuli
    in the same nerve-tract"). Likewise "Of taste", "In discussing the question, do unconscious
    mental states exist,", "So the question, are we ever wholly unconscious,", "Turn we now to what
    we may call the transcendentalist theory,", "It is in the theoretic interpretation of Weber's
    law", and four headings that open their paragraph. Six headings instead end the sentence before them
    (VOL1["runin_end"]; the paragraph after starts a new sentence): that paragraph is completed with the
    heading's words and the heading stays: "First of all, to its time-relations.", "Let us turn now to
    consider the relations of consciousness to space.", "... of its stream is that it is always interested
    more in one part of its object than in another, ... all the while it thinks.", "... without some
    account of the rivalry and conflict of the different selves.", "The next theory of the pure Self to
    which we pass is the associationist theory.", "... let us turn to the effects of attention."
  * Chapter titles: the 16 chapter headings ("CHAPTER IV." + "HABIT.") become one heading "Chapter
    IV: Habit" (the "CHAPTER N." line goes); the 105 section headings inside chapters, which the
    source's TOC also lists, are put in title case without the trailing full stop ("THE FROG'S
    NERVE-CENTRES." -> "The Frog's Nerve-Centres", "1) Thought tends to Personal Form." -> "1.
    Thought Tends to Personal Form"). The TOC is retitled to match; its entries for the title page,
    CONTENTS, half-title, INDEX and licence go.
  * Book metadata: title "The Principles of Psychology, Volume One", author William James.
"""
import re
from lxml import etree
from epubtools import XHTML, remove, set_text, sub, text, local

H = {"h": XHTML}
GREEK = re.compile("[Ͱ-Ͽἀ-῿]")


def P(s, **attrs):
    el = etree.Element(f"{{{XHTML}}}p", **attrs)
    el.text = s
    el.tail = "\n"
    return el


def top(el):
    """The ancestor of el that is a direct child of <body>."""
    while local(el.getparent()) != "body":
        el = el.getparent()
    return el


def norm(s):
    return re.sub(r"\s+", " ", s).strip()


# ----------------------------------------------------------------------------------------------
# Volume One configuration
# ----------------------------------------------------------------------------------------------

VOL1 = {
    "pfx": "1495604367989897429_57628-h-",
    "pages": range(0, 14),           # h-0 .. h-13 (h-14 is the PG licence)
    "licence": 14,
    "title": "The Principles of Psychology, Volume One",
    "opening": "The Principles of Psychology, Volume One. By William James.",
    "notes": 617,
    # Footnotes that are deleted (everything else is kept as plain paragraphs after its paragraph)
    "drop": {
        1, 2, 8, 9, 11, 12, 15, 16, 17, 19, 20, 21, 23, 24, 25, 27, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41,
        42, 43, 44, 45, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 60, 61, 62, 64, 65, 67, 68, 69, 70,
        71, 72, 73, 74, 75, 76, 77, 78, 80, 81, 82, 84, 85, 86, 88, 89, 90, 91, 95, 98, 100, 101, 103, 104,
        107, 109, 110, 113, 114, 116, 117, 118, 119, 120, 121, 122, 124, 125, 126, 127, 129, 130, 131, 132,
        133, 134, 135, 136, 138, 142, 143, 144, 145, 146, 147, 148, 149, 150, 151, 152, 153, 154, 155, 157,
        158, 159, 160, 161, 162, 164, 165, 168, 171, 173, 174, 177, 178, 179, 180, 181, 182, 183, 184, 185,
        187, 188, 189, 190, 191, 192, 195, 197, 200, 201, 202, 204, 205, 208, 209, 210, 213, 214, 215, 216,
        217, 218, 219, 220, 221, 222, 223, 226, 228, 235, 236, 241, 243, 244, 247, 250, 252, 253, 256, 257,
        258, 260, 263, 265, 269, 270, 276, 277, 279, 280, 283, 284, 286, 291, 292, 293, 298, 300, 303, 304,
        305, 308, 309, 310, 311, 312, 313, 314, 316, 319, 321, 322, 324, 325, 326, 329, 330, 331, 332, 333,
        334, 336, 339, 340, 343, 345, 346, 347, 348, 349, 350, 352, 354, 356, 357, 359, 361, 362, 363,
        364, 365, 366, 367, 370, 371, 372, 373, 376, 377, 380, 381, 382, 384, 388, 392, 393, 394,
        399, 400, 401, 403, 404, 405, 406, 407, 408, 409, 410, 414, 418, 421, 422, 423, 425, 426, 428, 429,
        432, 433, 434, 436, 437, 441, 444, 445, 447, 450, 451, 453, 455, 456, 457, 458, 463, 464, 467, 468,
        469, 471, 473, 474, 477, 478, 479, 481, 483, 486, 487, 490, 492, 493, 494, 495, 496, 497, 499, 500,
        501, 502, 504, 505, 506, 507, 508, 510, 512, 513, 515, 517, 518, 519, 524, 526, 528, 532, 533, 534,
        535, 538, 539, 540, 542, 546, 547, 551, 553, 559, 561, 563, 564, 567, 570, 571, 573, 577, 579, 581,
        582, 584, 587, 588, 589, 591, 592, 593, 594, 595, 598, 599, 600, 601, 603, 604, 605, 607, 608, 609,
        610, 611, 613, 614, 615, 616,
    },
    # Kept short notes that open (or end) with a bare reference: (leading text, trailing text) removed.
    "trim": {
        18: ("Pflüger's Archiv, vol. 44, p. 176. ", ""),
        26: ("Die Seelenblindheit, etc., p. 51 ff. ", ""),
        79: ("François-Franck: op. cit. p. 382. ", ""),
        87: ("Loc. cit. pp. 80, 82-3. ", ""),
        92: ("Goltz: Pflüger's Archiv, vol. 42, p. 447; Schrader: ibid. vol. 44, p. 219 ff. ", ""),
        282: ("Analysis, etc., J. S. Mill's Edition, vol. i, p. 331. ", ""),
        341: ("Mental Physiol., § 124. ", ""),
        452: ("Berlin Acad. Sitzungsberichte, 1888, p. 917. ", ""),
        454: ("American Journal of Psychology, i, 125. ", ""),
        462: ("Elsas: Ueber die Psychophysik (1856), p. 41. ", ""),
        536: ("Op. cit. p. 376. ", ""),
        586: ("Cf. Ebbinghaus: Ueber das Gedächtniss (1885), pp. 67, 45. ", ""),
        108: ("Physiol. Psych., ii, 221-2. Cf. also the first edition, 728-9. ", ""),
        435: ("Mind, xi, 377 ff. ", ""),
        460: ("F Brentano, Psychologie, i, 9, 88 ff.—", ""),
        578: ("Analysis, i, 330-1. ", ""),
    },
    "drop_paras": {},
}

# In-text headings (h4, note markers removed) -> new heading, also used for the table of contents.
# A chapter's h4 (the one after the h5 "CHAPTER N.") becomes "Chapter N: Title" and the h5 goes.
VOL1["chapters"] = {
    "THE SCOPE OF PSYCHOLOGY.": "Chapter I: The Scope of Psychology",
    "THE FUNCTIONS OF THE BRAIN.": "Chapter II: The Functions of the Brain",
    "ON SOME GENERAL CONDITIONS OF BRAIN-ACTIVITY.": "Chapter III: On Some General Conditions of Brain-Activity",
    "HABIT.": "Chapter IV: Habit",
    "THE AUTOMATON-THEORY.": "Chapter V: The Automaton-Theory",
    "THE MIND-STUFF THEORY.": "Chapter VI: The Mind-Stuff Theory",
    "THE METHODS AND SNARES OF PSYCHOLOGY": "Chapter VII: The Methods and Snares of Psychology",
    "THE RELATIONS OF MINDS TO OTHER THINGS.": "Chapter VIII: The Relations of Minds to Other Things",
    "THE STREAM OF THOUGHT.": "Chapter IX: The Stream of Thought",
    "THE CONSCIOUSNESS OF SELF.": "Chapter X: The Consciousness of Self",
    "ATTENTION.": "Chapter XI: Attention",
    "CONCEPTION.": "Chapter XII: Conception",
    "DISCRIMINATION AND COMPARISON.": "Chapter XIII: Discrimination and Comparison",
    "ASSOCIATION.": "Chapter XIV: Association",
    "THE PERCEPTION OF TIME.": "Chapter XV: The Perception of Time",
    "MEMORY.": "Chapter XVI: Memory",
}
VOL1["sections"] = {
    "PREFACE.": "Preface",
    "THE FROG'S NERVE-CENTRES.": "The Frog's Nerve-Centres",
    "GENERAL NOTION OF HEMISPHERES.": "General Notion of Hemispheres",
    "THE EDUCATION OF THE HEMISPHERES.": "The Education of the Hemispheres",
    "THE PHRENOLOGICAL CONCEPTION.": "The Phrenological Conception",
    "THE LOCALIZATION OF FUNCTIONS IN THE HEMISPHERES.": "The Localization of Functions in the Hemispheres",
    "Sight.": "Sight",
    "Hearing.": "Hearing",
    "Smell.": "Smell",
    "Taste": "Taste",
    "Touch.": "Touch",
    "MAN'S CONSCIOUSNESS LIMITED TO THE HEMISPHERES.": "Man's Consciousness Limited to the Hemispheres",
    "THE RESTITUTION OF FUNCTION.": "The Restitution of Function",
    "FINAL CORRECTION OF THE MEYNERT SCHEME.": "Final Correction of the Meynert Scheme",
    "CONCLUSION.": "Conclusion",
    "THE SUMMATION OF STIMULI": "The Summation of Stimuli",
    "REACTION-TIME.": "Reaction-Time",
    "CEREBRAL BLOOD-SUPPLY.": "Cerebral Blood-Supply",
    "CEREBRAL THERMOMETRY.": "Cerebral Thermometry",
    "Phosphorus and Thought.": "Phosphorus and Thought",
    "REASONS FOR THE THEORY.": "Reasons for the Theory",
    "REASONS AGAINST THE THEORY.": "Reasons Against the Theory",
    "EVOLUTIONARY PSYCHOLOGY DEMANDS A MIND-DUST.": "Evolutionary Psychology Demands a Mind-Dust",
    "SOME ALLEGED PROOFS THAT MIND-DUST EXISTS.": "Some Alleged Proofs That Mind-Dust Exists",
    "INSUFFICIENCY OF THESE PROOFS.": "Insufficiency of These Proofs",
    "SELF-COMPOUNDING OF MENTAL FACTS IS INADMISSIBLE.": "Self-Compounding of Mental Facts Is Inadmissible",
    "CAN STATES OF MIND BE UNCONSCIOUS?": "Can States of Mind Be Unconscious?",
    "DO UNCONSCIOUS MENTAL STATES EXIST?": "Do Unconscious Mental States Exist?",
    "DIFFICULTY OF STATING THE CONNECTION BETWEEN MIND AND BRAIN.":
        "Difficulty of Stating the Connection Between Mind and Brain",
    "THE MATERIAL-MONAD THEORY.": "The Material-Monad Theory",
    "THE SOUL-THEORY.": "The Soul-Theory",
    "PSYCHOLOGY IS A NATURAL SCIENCE.": "Psychology Is a Natural Science",
    "THE METHODS OF INVESTIGATION.": "The Methods of Investigation",
    "THE SOURCES OF ERROR IN PSYCHOLOGY.": "The Sources of Error in Psychology",
    "TIME-RELATIONS.": "Time-Relations",
    "Are we ever wholly unconscious?": "Are We Ever Wholly Unconscious?",
    "'Unconsciousness' in Hysterics.": "'Unconsciousness' in Hysterics",
    "RELATIONS OF CONSCIOUSNESS TO SPACE.": "Relations of Consciousness to Space",
    "THE RELATIONS OF MINDS TO OTHER OBJECTS": "The Relations of Minds to Other Objects",
    "FIVE CHARACTERS IN THOUGHT.": "Five Characters in Thought",
    "1) Thought tends to Personal Form.": "1. Thought Tends to Personal Form",
    "2) Thought is in Constant Change.": "2. Thought Is in Constant Change",
    "3) Within each personal consciousness, thought is sensibly continuous.":
        "3. Within Each Personal Consciousness, Thought Is Sensibly Continuous",
    "Feelings of Tendency.": "Feelings of Tendency",
    "4. Human thought appears to deal with objects independent of itself; that is, it is cognitive, "
    "or possesses the function of knowing.":
        "4. Human Thought Appears to Deal with Objects Independent of Itself; That Is, It Is Cognitive, "
        "or Possesses the Function of Knowing",
    "5) It is always interested more in one part of its object than in another, and welcomes and "
    "rejects, or chooses, all the while it thinks.":
        "5. It Is Always Interested More in One Part of Its Object Than in Another, and Welcomes and "
        "Rejects, or Chooses, All the While It Thinks",
    "THE EMPIRICAL SELF OR ME.": "The Empirical Self or Me",
    "2. SELF-FEELING.": "2. Self-Feeling",
    "3. SELF-SEEKING AND SELF-PRESERVATION.": "3. Self-Seeking and Self-Preservation",
    "RIVALRY AND CONFLICT OF THE DIFFERENT SELVES.": "Rivalry and Conflict of the Different Selves",
    "WHAT SELF IS LOVED IN 'SELF-LOVE'?": "What Self Is Loved in 'Self-Love'?",
    "THE PURE EGO.": "The Pure Ego",
    "The Sense of Personal Identity.": "The Sense of Personal Identity",
    "THE PURE SELF OR INNER PRINCIPLE OF PERSONAL UNITY.": "The Pure Self or Inner Principle of Personal Unity",
    "The Theory of the Soul.": "The Theory of the Soul",
    "The Associationist Theory.": "The Associationist Theory",
    "THE TRANSCENDENTALIST THEORY.": "The Transcendentalist Theory",
    "Certain vicissitudes in the me demand our notice.": "Certain Vicissitudes in the Me Demand Our Notice",
    "THE MUTATIONS OF THE SELF": "The Mutations of the Self",
    "SUMMARY.": "Summary",
    "TO HOW MANY THINGS CAN WE ATTEND AT ONCE?": "To How Many Things Can We Attend at Once?",
    "THE VARIETIES OF ATTENTION.": "The Varieties of Attention",
    "THE EFFECTS OF ATTENTION.": "The Effects of Attention",
    "THE INTIMATE NATURE OF THE ATTENTIVE PROCESS.": "The Intimate Nature of the Attentive Process",
    "IS VOLUNTARY ATTENTION A RESULTANT OR A FORCE?": "Is Voluntary Attention a Resultant or a Force?",
    "INATTENTION.": "Inattention",
    "THE SENSE OF SAMENESS.": "The Sense of Sameness",
    "CONCEPTION DEFINED.": "Conception Defined",
    "CONCEPTIONS ARE UNCHANGEABLE.": "Conceptions Are Unchangeable",
    "'ABSTRACT' IDEAS.": "'Abstract' Ideas",
    "UNIVERSALS.": "Universals",
    "THE PRINCIPLE OF MEDIATE COMPARISON.": "The Principle of Mediate Comparison",
    "ARE ALL DIFFERENCES DIFFERENCES OF COMPOSITION?": "Are All Differences Differences of Composition?",
    "THE CONDITIONS OF DISCRIMINATION.": "The Conditions of Discrimination",
    "THE PROCESS OF ANALYSIS.": "The Process of Analysis",
    "THE PROCESS OF ABSTRACTION.": "The Process of Abstraction",
    "THE IMPROVEMENT OF DISCRIMINATION BY PRACTICE.": "The Improvement of Discrimination by Practice",
    "PRACTICAL INTERESTS LIMIT DISCRIMINATION.": "Practical Interests Limit Discrimination",
    "REACTION-TIME AFTER DISCRIMINATION.": "Reaction-Time After Discrimination",
    "THE PERCEPTION OF LIKENESS.": "The Perception of Likeness",
    "THE MAGNITUDE OF DIFFERENCES.": "The Magnitude of Differences",
    "THE MEASURE OF DISCRIMINATIVE SENSIBILITY.": "The Measure of Discriminative Sensibility",
    "Theoretic Interpretation of Weber's Law": "Theoretic Interpretation of Weber's Law",
    "Weber's law is probably purely physiological.": "Weber's Law Is Probably Purely Physiological",
    "THE RAPIDITY OF ASSOCIATION.": "The Rapidity of Association",
    "THE LAW OF CONTIGUITY.": "The Law of Contiguity",
    "THE ELEMENTARY LAW OF ASSOCIATION.": "The Elementary Law of Association",
    "Impartial Redintegration.": "Impartial Redintegration",
    "ORDINARY OR MIXED ASSOCIATION.": "Ordinary or Mixed Association",
    "ASSOCIATION BY SIMILARITY.": "Association by Similarity",
    "ASSOCIATION IN VOLUNTARY THOUGHT.": "Association in Voluntary Thought",
    "SIMILARITY NO ELEMENTARY LAW.": "Similarity No Elementary Law",
    "THE HISTORY OF OPINION CONCERNING ASSOCIATION": "The History of Opinion Concerning Association",
    "THE SENSIBLE PRESENT HAS DURATION.": "The Sensible Present Has Duration",
    "ACCURACY OF OUR ESTIMATE OF SHORT DURATIONS.": "Accuracy of Our Estimate of Short Durations",
    "WE HAVE NO SENSE FOR EMPTY TIME.": "We Have No Sense for Empty Time",
    "THE FEELING OF PAST TIME IS A PRESENT FEELING.": "The Feeling of Past Time Is a Present Feeling",
    "TO WHAT CEREBRAL PROCESS IS THE SENSE OF TIME DUE?": "To What Cerebral Process Is the Sense of Time Due?",
    "PRIMARY MEMORY.": "Primary Memory",
    "ANALYSIS OF THE PHENOMENON OF MEMORY.": "Analysis of the Phenomenon of Memory",
    "MEMORY'S CAUSES.": "Memory's Causes",
    "THE CONDITIONS OF GOODNESS IN MEMORY.": "The Conditions of Goodness in Memory",
    "ONE'S NATIVE RETENTIVENESS IS UNCHANGEABLE.": "One's Native Retentiveness Is Unchangeable",
    "EXACT MEASUREMENTS OF MEMORY": "Exact Measurements of Memory",
    "FORGETTING.": "Forgetting",
}
# TOC entries that Maniac built from two headings, and entries that go.
VOL1["toc_extra"] = {"CONCEPTION. THE SENSE OF SAMENESS.": "Chapter XII: Conception"}
VOL1["toc_drop"] = {"THE PRINCIPLES OF PSYCHOLOGY", "WILLIAM JAMES", "PROFESSOR OF PSYCHOLOGY IN HARVARD UNIVERSITY",
                    "IN TWO VOLUMES VOL. I", "CONTENTS.", "PSYCHOLOGY.", "INDEX."}

# Run-in headings: the printed book set some section titles inside a sentence (the paragraph before
# ends "And first of", the heading follows, the paragraph after goes on "in the same nerve-tract").
# The heading stays; the dangling words leave the paragraph before, and the paragraph after gets the
# whole sentence opening: (heading as printed, words cut from the end of the paragraph before [or (words,
# replacement)], new opening).
VOL1["runin"] = [
    ("Taste", " Of", "Of taste"),
    ("THE SUMMATION OF STIMULI", " And first of", "And first of the summation of stimuli"),
    ("DO UNCONSCIOUS MENTAL STATES EXIST?", " In discussing the question:",
     "In discussing the question, do unconscious mental states exist,"),
    ("Are we ever wholly unconscious?", (", so that the question:", "."),      # "individual" is in italics
     "So the question, are we ever wholly unconscious,"),
    ("THE RELATIONS OF MINDS TO OTHER OBJECTS", "", "The relations of minds to other objects"),
    ("THE TRANSCENDENTALIST THEORY.", "Turn we now to what we may call",
     "Turn we now to what we may call the transcendentalist theory,"),
    ("THE MUTATIONS OF THE SELF", "", "The mutations of the self"),
    ("Theoretic Interpretation of Weber's Law", " It is in the",
     "It is in the theoretic interpretation of Weber's law"),
    ("THE HISTORY OF OPINION CONCERNING ASSOCIATION", "", "The history of opinion concerning association"),
    ("EXACT MEASUREMENTS OF MEMORY", "", "Exact measurements of memory"),
]

# Run-in headings that end a sentence: the paragraph before ends "Let us turn now to consider the" and
# the heading "RELATIONS OF CONSCIOUSNESS TO SPACE." completes it; the paragraph after starts a new
# sentence. The heading stays and the paragraph before is completed: (heading as printed, words the
# paragraph before ends with, words added).
VOL1["runin_end"] = [
    ("TIME-RELATIONS.", "First of all, to its", "time-relations."),
    ("RELATIONS OF CONSCIOUSNESS TO SPACE.", "Let us turn now to consider the",
     "relations of consciousness to space."),
    ("5) It is always interested more in one part of its object than in another, and welcomes and rejects, or "
     "chooses, all the while it thinks.", "in this first rough description of its stream is that",
     "it is always interested more in one part of its object than in another, and welcomes and rejects, or "
     "chooses, all the while it thinks."),
    ("RIVALRY AND CONFLICT OF THE DIFFERENT SELVES.", "will be incomplete without some account of the",
     "rivalry and conflict of the different selves."),
    ("The Associationist Theory.", "The next theory of the pure Self to which we pass is",
     "the associationist theory."),
    ("THE EFFECTS OF ATTENTION.", "let us turn to", "the effects of attention."),
]


# Tables: (page, words found in the table, replacement). None deletes the table (numerical data that
# cannot be read aloud); a string replaces it by one paragraph in reading order; ("append", s) adds
# s to the end of the paragraph before the table.
VOL1["tables"] = [
    (1, "Average. Average Variation Sound", None),               # Wundt's reaction-times by sense
    (1, "Hirsch. Hankel. Exner.", None),                         # same, three observers (note 124)
    (3, "1. The Psychologist 2. The Thought Studied",
     "1. The Psychologist. 2. The Thought Studied. 3. The Thought's Object. 4. The Psychologist's Reality."),
    (6, "MATERIAL. SOCIAL. SPIRITUAL. SELF-SEEKING.",
     "Self-seeking: material, bodily appetites and instincts, love of adornment, foppery, acquisitiveness, "
     "constructiveness, love of home, etc.; social, desire to please, be noticed, admired, etc., sociability, "
     "emulation, envy, love, pursuit of honor, ambition, etc.; spiritual, intellectual, moral and religious "
     "aspiration, conscientiousness. Self-estimation: material, personal vanity, modesty, etc., pride of "
     "wealth, fear of poverty; social, social and family pride, vainglory, snobbery, humility, shame, etc.; "
     "spiritual, sense of moral or mental superiority, purity, etc., sense of inferiority or of guilt."),
    (7, "Height of Fall.", None),
    (7, "I. Regular Alternation.", None),
    (7, "Mean. Maximum. Minimum. No. of Experiments. A Without noise", None),
    (7, "Spark.", None),
    (7, "Retardation. 1. Unexpected strength",
     "1. Unexpected strength of impression: a) unexpectedly strong sound, 0.073; b) unexpectedly weak "
     "sound, 0.171. 2. Interference by like stimulus (sound by sound), 0.045. 3. Interference by unlike "
     "stimulus (light by sound), 0.078."),
    (9, "2 6 8.5 10.75", None),                                  # Merkel's discrimination times (note 433)
    (9, "Sensation of light,",
     "Sensation of light, one hundredth; muscular sensation, one seventeenth; feeling of pressure, one "
     "third; feeling of warmth, one third; feeling of sound, one third."),
    (11, "From sight to touch",
     "From sight to touch, 0.071; from touch to sight, 0.053; from sight to hearing, 0.16; from hearing to "
     "sight, 0.06; from one ear to another, 0.064."),
    (11, "Wundt0.72 Kollert",
     "Wundt, 0.72; Kollert, 0.75; Estel (probably), 0.75; Mehner, 0.71; Stevens, 0.71; Mach, 0.35; "
     "Buccola (about), 0.40."),
    (12, "1, 2, 3, 4, 5, 6, 7, 8, 9, 0. t, n, m",
     "1, t, d; 2, n; 3, m; 4, r; 5, l; 6, sh, j, ch, g; 7, g, k, c, qu; 8, f, v; 9, b, p; 0, s, c, z."),
]

# Citations in the running text and in the kept notes. EDITS are applied first: (old, new), where new ""
# deletes old with the space before it. CITES are parenthesised references deleted with the space before
# them (bare page references, "(see Fig. 4)", "(Pflüger's Archiv, vol. 35, p. 137)", ...).
VOL1["edits"] = [
    ('Philosophical Transactions, vol. 179, pp. 6, 10 (1888).', ''),
    ('H. Munk: Functionen der Grosshirnrinde (Berlin, 1881), pp. 36-40.', ''),
    ('Ferrier: Functions, etc., 2d ed., chap, ix, pt. i.', ''),
    ('Brown and Schaefer, Philos. Transactions, vol. 179, p. 321.', ''),
    ('Luciani u. Seppili, op. cit. pp. 131-138.', ''),
    ('Cf. pp. 291-5.', ''),
    ('Trans. of Congress of Am. Phys. and Surg. 1888, vol. i, p. 343.', ''),
    ('See Phil. Trans., vol. 179, p. 205, especially the plates.', ''),
    ('Archiv f. d. ges. Physiol., Bd. 26, p. 176 (1881).', ''),
    ("Belfast Address, 'Nature,' August 20, 1874, p. 318.", ''),
    ("Quoted by Samuel Porter: 'Is Thought possible without Language?' in Princeton Review, 57th year, pp. 108-12 (Jan. 1881?).", ''),
    ('Cf. also W. W. Ireland: The Blot upon the Brain (1886), Paper x, part ii; G. J. Romanes: Mental Evolution in Man, pp. 81-83, and references therein made.', ''),
    ('Cf. also S. Stricker: Vorlesungen über allg. u. exp. Pathologie (1879), pp. 462-3, 501, 547; Romanes: Origin of Human Faculty, p. 82.', ''),
    ('Maladies de la Mémoire, p. 85.', ''),
    ('See above, p. 281.', ''),
    ("See Mach's Beiträge zur Analyse der Empfindungen (1886), pp. 55 ff.", ''),
    ('Cf. Donders, Archiv f. Ophthalmologie, Bd. 13 (1867).', ''),
    ('Tonempfindungen, Dritte Auflage, pp. 102-107.—', ''),
    ("Compare Lipps's excellent passage to the same critical effect in his Grundtatsachen des Seelenlebens, pp. 390-393.—", ''),
    ('J. Delboeuf: Éléments de Psychophysique (Paris, 1883), p. 64. Plateau in Stumpf, Tonpsych., i, 125.', ''),
    ('Cf. also Mind, vii, 200.', ''),
    ('Stumpf, pp. 116-7.', ''),
    ("Compare also J. Tannery in Delboeuf's Éléments de Psychophysique (1883), p. 134 ff.; J. Ward in Mind, i, 464: Lotze, Metaphysik, § 258.", ''),
    ('Essay, bk. ii, chap. xxxiii, § 6.', ''),
    ('Time and Space, p. 266.', ''),
    ('See his highly interesting account of experiments in his Inquiries into Human Faculty, pp. 191-203.', ''),
    ('Ibid. p. 400.', ''),
    ('On the Associability of Relations between Feelings, in Principles of Psychology, vol. i, p. 259.', ''),
    ("Estel in Wundt's Philosophische Studien, ii, 50. Mehner, ibid. ii, 571.", ''),
    ("See Pflüger's Archiv, Bd. xi.", ''),
    ('Ibid. p. 407.', ''),
    ("Pflüger's Archiv, vii, 639.", ''),
    ('Mach, Wiener Sitzungsb., li, 2. 133 (1865); Estel, loc. cit. p. 65; Mehner, loc. cit. p. 586; Buccola, op. cit. p. 378.', ''),
    ('Cf. Phil. Studien, ii, pp. 57, 562-5.', ''),
    ('E.g. Spencer, Psychology, i, p. 448.', ''),
    ('Cf. supra, p. 646.', ''),
    ('Duality of the Mind, p. 84.', ''),
    ('See also Ribot, Maladies de la Mémoire, p. 149 ff.', ''),
    ('For a careful study of the errors in narratives, see E. Gurney: Phantasms of the Living, vol. i, pp. 126-158.', ''),
    ("The reader will also do well to read Bernard: De l'Aphasie (1885) chap. v; Ballet: Le Langage Intérieur (1886), chap. viii; and Jas. Boss's little book on Aphasia (1887), p. 74.", ''),
    ("may consult J. Fiske's 'Cosmic Philosophy,' vol. ii, pp. 142-146 and Spencer's", "may consult Spencer's"),
    ("'Principles of Biology,' sections 302 and 303, and the part", "'Principles of Biology,' and the part"),
    ('—For these obscure matters consult C. Du Prel: The Philosophy of Mysticism, chap. iii, § 1.', ''),
    ("On these variations of time-estimate, cf. Romanes, Consciousness of Time, in Mind, vol. iii, p. 297; J. Sully, Illusions, pp. 245-261, 302-305; W. Wundt. Physiol. Psych., ii, 287, 288; besides the essays quoted from Lazarus and Janet. In German, the successors of Herbart have treated of this subject: compare Volkmann's Lehrbuch d. Psych., § 89, and for references to other authors his note 3 to this section.", ''),
    ('(Lbh. d. empir. Psych.)', ''),
    ('—Compare also Münsterberg, Beiträge, Heft 2, p. 41.', ''),
    ("Biographia Literaria, ed. 1847, i, 117 (quoted in Carpenter's Mental Physiology, chapter x, which see for a number of other cases, all unfortunately deficient, like this one, in the evidence of exact verification which 'psychical research 'demands). Compare also Th. Ribot, Diseases of Memory, chap. iv.", ''),
    ('The figures will all be found in G. E. Müller, op. cit. part ii, chap. x, to which the reader is referred.', ''),
    ('The reader will find a great deal about chronographic apparatus in J. Marey: La Méthode Graphique, pt. ii, chap. ii.', ''),
    ('the similarity of the ideas Cf. Grundtatsachen, etc., pp. 232-3; also pp. 118, 492, 526-7.', 'the similarity of the ideas.'),
    ('published by C. S. Freund: Archiv f. Psychiatrie, vol. xx, the', 'published by C. S. Freund, the'),
    ("those of Paneth, in Pflüger's Archiv, vol 37, p. 528.—Recently", 'those of Paneth. Recently'),
    ("For a thorough discussion of the various objections, see Ferrier's 'Functions of the Brain,' 2d ed., pp. 227-234, and François-Franck's 'Leçons sur les Fonctions Motrices du Cerveau' (1887), Leçon 31.", ''),
    ('See, for the view favorable to the text: G. H. Lewes, The Physiology of Common Life (1860), chap. ix.', ''),
    ('See a similar instance in Mach: Beiträge zur Analyse der Empfindungen, p. 36, a sparrow being the animal.', ''),
    ('in Microcosmus, book v, chap. v, § 5.', 'in Microcosmus.'),
    ("Rosmini's Philosophical System, Introduction by Thomas Davidson, p. 43 (London, 1882).", "Rosmini's Philosophical System."),
    ('(as Helmholtz admits, Physiol. Optik, p. 445)', '(as Helmholtz admits)'),
    ('—see above, p. 207)', ')'),
    ("(Hering's reasons, pp. 535-6, also 544-6, seem to me ambiguous)", "(Hering's reasons seem to me ambiguous)"),
    ('reaction-time—see p. 85 ff.—had', 'reaction-time had'),
    ("(nearly a second, in an old pauper observed by Exner, Pflüger's Archiv, vii, 612-4)", '(nearly a second, in an old pauper observed by Exner)'),
    ('(Psychology, § 195.)', ''),
    (' (e.g. §§ 43, 110, 244)', ''),
    (' (e.g. First Principles, § 71)', ''),
    (' (Principles of Psychology, § 65)', ''),
    (' (§ 16)', ''),
    (' (§ 25)', ''),
    ('(Metaphysic, § 260, English translation.)', ''),
    ('(H. Spencer: Psychology, § 336.)', ''),
    (' (e.g. Spencer, Psychology, §§ 420-7)', ''),
    ('Mental Physiology, § 236.', ''),
    ('Metaphysik, § 245 fin.', ''),
    ('Medizinische Psychologie, § 431, although', 'Medizinische Psychologie, although'),
    ('has written in §§ 243-5 of his Metaphysik', 'has written in his Metaphysik'),
    (" [I copy here the abstract in Ladd's Physiological Psychology, p. 480]", ''),
    ("['primary memory,' vide supra, p. 643]", "('primary memory')"),
    ('The schema below [Fig. 15], copied', 'The schema below, copied'),
    ('Physiol. Psych., 2d ed. ii, 273-4; 3d ed. ii, 339; Philosophische Studien, ii, 621 ff.—', ''),   # note 337
    # note 355 (Cattell's and Bartels's results), kept: its references go
    ('For other, less careful, observations, compare Obersteiner, in Brain, i, 439.', ''),
    # note 375, kept: James's remarks stay, the reading list goes
    ('Drs. Ferrier (Functions of the Brain, §§ 102-3) and Obersteiner (Brain, i, 439 ff.) treat',
     'Drs. Ferrier and Obersteiner treat'),
    ('Aufmerksamkeit, Inauguraldissertation, Leipzig, Edelmann (1874?), is for learning',
     'Aufmerksamkeit is for learning'),
    ("See also G. H. Lewes: Problems of Life and Mind, 3d Series, Prob. 2, chap. 10; G. H. Schneider: Der "
     "menschliche Wille, 294 ff., 309 ff.; C. Stumpf: Tonpsychologie, i, 67-75; W. B. Carpenter: Mental "
     "Physiology, chap. 3; Cappie in 'Brain,' July 1886 (hyperæmia-theory); J. Sully in 'Brain,' Oct. 1890.", ''),
    # note 397, kept: Reid's sentence on whiteness
    ("C. F. Reid's Intellectual Powers, Essay v, chap. iii.—Whiteness", "Compare Reid: Whiteness"),
    # note 509: James's verdict is kept, the two book titles go
    ("Steinthal's, in his Einleitung in die Psychologie, 2te Aufl. (1881). Cf. also G. Glogau: Steinthal's "
     "Psychologische Formeln (1886).", "Steinthal's."),
]
VOL1["cites"] = [
    '(see Fig. 4)',
    '(see spot 5 in Fig. 5)',
    '(see Fig. 7)',
    '(ibid. p. 205)',
    '(Fig. 10)',
    '(see Fig. 11)',
    '(cf. Fig. 6)',
    '(loc. cit. p. 22)',
    "('Ein Fall von Alexie,' etc., in the Neurologisches Centralblatt for 1888, pp. 581, 509)",
    '(cf. pp. 84, 93)',
    "('Gehirn u. Auge' (1881), p. 487 ff.)",
    '(see Fig. 17)',
    '(see Fig. 18)',
    "(Pflüger's Archiv, vol. 35, p. 137)",
    '(Luciani u. Seppili, op. cit. p. 234)',
    "(Pflüger's Archiv, vol. 34, p. 471)",
    '(see Fig. 20)',
    '(upper parietal and supra-marginal gyri—see Fig. 17)',
    '(Grundzüge d. Physiologischen Psychologie, 3d ed., vol. i, p. 233 ff.)',
    '(Fonctions Motrices, p. 370)',
    '(supra, p. 46)',
    '(Cf. pp. 25-6, supra.)',
    "(Pflüger's Archiv, vol. 37, p. 202)",
    '(Die Willenshandlung, 1888, p. 134)',
    '(Lehrb. d. Muskel-u. Nervenphysiologie, 1859, p. 213 ff.)',
    '(Nervencentren des Frosches 1869, pp. 102-130)',
    '(Biologisches Centralblatt, vol. iv, p. 247)',
    '(Berlin Akad. Sitzungsberichte, 1885, p. 107)',
    '(ibid. Bd. 28, p. 497 (1882))',
    '(R. Fowler; Some Observations on the Mental State of the Blind, and Deaf, and Dumb (Salisbury, 1843), p. 14.)',
    '(Exner, loc. cit. vii, 618.)',
    "(in Pflüger's Archiv f. d. gesammt. Physiol., Bd. viii, p. 526, 1874)",
    '(ibid. 531)',
    '(ibid. vii, 637)',
    '(see above, pp. 88-9)',
    '(Buccola, p. 147)',
    '(half a second, Herzen in Buccola, p. 152)',
    '(loc. cit. p. 626)',
    '(Archiv f. (Anat. u.) Physiol., 1889, p. 187)',
    "(cf. Beaunis, Recherches exp. sur l'Activité Cérébrale, 1884, p. 49 ff.)",
    '(Vintschgau, quoted by Buccola, p. 103)',
    '(Grundlinien einer allgem. Psychophysiologie, p. 101)',
    "(Vintschgau apud Exner, Hermann's Hdbh., p. 270)",
    '(for authorities, etc., see Buccola, p. 189)',
    '(Gad, Archiv f. (Anat. u.) Physiol., 1887, 468; Orchansky, ibid.1889, 1885)',
    '(see Fig. 23)',
    '(Archives de Physiologie, 1881, p. 742)',
    '(Autobiography, p. 26.)',
    '(Ibid. § 179.)',
    '(vol. xiv, p. 716)',
    '(Lehrb. d. Anat. u. Physiol. d. Sinnesorgane (1862), p. 29.)',
    '(Brentano: Psychologie, p. 209.)',
    '(p. 39)',
    '(p. 23)',
    '(pp. 158-9)',
    '(p. 183)',
    '(p. 207 above)',
    '(p. 233)',
    '(Bain: E. and W., p. 29.)',
    '(see p. 195)',
    "('Mind,' vol. vii, p. 28)",
    "(Éléments d'Idéologie, T. Ier, chap. iv)",
    '(Études Élémentaires de Philosophie, Section i, chap. vii)',
    '(p. 211)',
    '(see p. 221)',
    '(in Delboeuf, Le Sommeil et les Rêves (1885), p. 226)',
    '(vol iii, p. 556)',
    '(see p. 197)',
    "(Jas. Mill's Analysis of the Human Mind (J. S. Mill's Edition), vol. i, p. 264.)",
    '(see p. 196 ff.)',
    '(see p. 253)',
    "(Locke's Essay, book ii, ch. xxviii, § 12.)",
    '(Physiologische Psychologie, 2te Aufl. Bd. ii, pp. 217-19.)',
    '(p. 472)',
    '(p. 284 ff.)',
    '(Bain: Emotion and Will, p. 209.)',
    '(above, p. 304)',
    '(above, p. 239 ff.)',
    '(p. 196 ff.)',
    '(loc. cit. p. 247)',
    '(p. 561)',
    "(ibid. 'Paralogisms')",
    "(G. S. Morris, Kant's Critique, etc. (Chicago, 1882), p. 224.)",
    "(Kant's Theorie d. Erfahrung (1871), p. 138.)",
    '(bk. ii, ch. i, p. 32)',
    '(pp. 299-305)',
    "(Pope's Martinus Scriblerus, quoted by Brown, ibid.)",
    "(H. Taine: de l'Intelligence, 3me édition (1878), p. 462)",
    '(p. 203)',
    '(Loc. cit. p. 619.)',
    '(op. cit. pp. 71, 96)',
    '(Revue Scientifique, vol. xviii, p. 69)',
    '(Waitz, Lehrb. d. Psychol., p. 632.)',
    '(p. 276 ff.)',
    '(Op. cit. p. 270.)',
    '(see above, p. 411)',
    '(p. 622)',
    '(p. 275)',
    '(see pp. 163 ff.)',
    '(see above, p. 114 ff.)',
    '(p. 411)',
    '(p. 93)',
    '(p. 300)',
    '(Ibid. pp. 490-491.)',
    '(Footnote 273; pp. 373, 377)',
    "(Remarques sur le Mécanisme de l'Attention, in Revue Philosophique, vol. xxvii, p. 566)",
    "(Hermann's Handbuch, p. 534.)",
    "(Locke's Essay bk. ii, chap. xi, § 3. Read the whole section!)",
    '(E. Caird, Philosophy of Kant, first edition, p. 553.)',
    '(cf. pp. 275 ff.)',
    '(Mind, ix, pp. 18-19.)',
    '(p. 196)',
    '(pp. 245 ff.)',
    '(Sully: Outlines of Psychology, p. 142. Cf. also G. H. Schneider: Die Unterscheidung, pp. 9-10.)',
    '(cf. pp. 232-236)',
    '(p. 28)',
    '(supra, pp. 439-40)',
    '(see especially pp. 170-176)',
    '(supra, p. 90 ff.)',
    '(p. 492)',
    '(p. 493)',
    '(cf. p. 508)',
    '(Inquiries, etc., p. 190.)',
    "(Mendel's Neurologisches Centralblatt, 15 Mai, 1885, 3 Jhrg., p. 217)",
    '(Senses and Intellect, p. 327)',
    '(Observations on Man, part i, chap. i, § 2, Prop. x.)',
    '(cf. above, p. 109)',
    '(Beiträge zur exp. Psychologie, Heft i, p. 132)',
    '(loc. cit.)',
    '(p. 82 ff.)',
    '(Leviathan, 165, p. 10.)',
    '(Psychology, the Cognitive Powers, p. 130)',
    '(see p. 50 ff.)',
    '(p. 257)',
    '(S. H. Hodgson: Philosophy of Reflection, vol. i, pp. 248-254.)',
    '(Wundt: Physiol. Psych., 1st ed. pp. 681-2.)',
    '(Essay, book ii, chap. xiv, § 3; chap. xv, § 12)',
    '(Intellectual Powers, essay iii, chap. v.)',
    '(ibid. ii, 329)',
    '(Die Grenzen des Empfindungsvermögens, etc., 1868, p. 15)',
    '(Comptes Rendus, i/xxxii, p. 1314)',
    '(Helmholtz, Tonempfindungen, 3d ed. p. 270)',
    '(Bihang till Kongl. Svenska Vetenskaps Akad, Handl., Bd. 8, Häfte 2, Stockholm, 1884)',
    '(La Legge del Tempo nei Fenomeni dei Pensiero, Milano, 1883, p. 371)',
    '(cf. Der Zeitsinn, 1868, p. 112)',
    '(Der Zeitsinn, p. 137)',
    '(p. 29)',
    '(op. cit. p. 202)',
    '(Grundtatsachen des Seelenlebens, p. 588.)',
    '(p. 591)',
    '(Psychology, p. 65, col. 1)',
    '(Beiträge zur Analyse der Empfindungen, p. 103 foll.)',
    '(See above, pp. 82-85.)',
    '(Grashey, in Archiv für Psychiatrie, Bd. xvi, pp. 672-673.)',
    '(Ibid. 583.)',
    '(see p. 635)',
    '(Psychologische Studien, iii, p. 93 ff.)',
    '(cf. pp. 471 ff.)',
    '(as set forth on pp. 276 ff.)',
    '(vol. i, p. 123)',
    '(Empirische Psychol., p. 95)',
    '(Psychologie, p. 188; Vierteljsch. f. wiss. Phil., xiii, 432 [1889])',
    '(supra, p. 592)',
    '(loc. cit. p. 114)',
    '(see Proc., etc., p. 553)',
    '(see above, pp. 385 ff.)',
    '(A. Maury, Le Sommeil et les Rêves, p. 443.)',
    '(Berlin Academy Sitzsungberichte, 1889, xxxi)',
    "(in the article cited above 'Ueber optische Aphasie und Seelenblindheit')",
    '(vii, 531)',
    '(Physiol. Psych., ii, 226)',
    '(Mind, xi, 232-3.)',
    "(Pflüger's Archiv, xiv, 529)",
    '(Physiol. Psych., 2d ed., ii, 224)',
    '(Archiv f. Anat. u. Physiol., 1879)',
    '(Journal of Physiology, viii, 311)',
    '(Hall, Mind, viii, 170; James, Proc. Am. Soc. for Psych. Research, 246)',
    "('Mind,' xi, 459)",
    '(Logik, ii, 432.)',
    '(Journal of Spec. Phil., x, 338, xiv, 286)',
    '(Amer. Jour. of Science, 3d series, xx, 189)',
    '(Revue Philosophique, xx, 455-6)',
    '(Lectures on Philosophy, 1885)',
    '(Kritik der reinen Vernunft, 2te Aufl. § 16)',
    "(T. Brown: Lectures on the Philosophy of the Human Mind, 'on Mental Identity.')",
    '(in the Deutsches Archiv f. klin. Med., xxii, 847, 1878)',
    "(cf. Adrian Leonard, Essai sur l'Education des Animaux, Lille, 1842)",
    '(Philosophische Studien, iii, 121 ff.)',
    '(Phys. Psych., ii, 215)',
    '(Philosophische Studien, ii, 362.)',
    '(Neurologisches Centralblatt, 1889, 272.)',
    '(Vorlesungen üb. Menschen und Thierseele, i, 37-42, 365-371)',
    '(Mind, xi, 240)',
    '(Wien. Sitzungsberichte, Math. Naturw., xlviii, 2, 297. 1863.)',
    '(Tonpsychologie, i, 116 ff.)',
    '(Die Unterscheidung, 1877)',
    '(Tonpsychologie, i, 107.)',
    '(Psychol. Studien, i, 527.)',
    '(Tonpsychologie, i, 131)',
    '(Amsterdam, N. Y., 1874)',
    "(Pflüger's Archiv, 45, 113.)",
    '(Physiol. Psych., ii, 286)',
    '(Revue Philosophique, xxviii, 583)',
    '(Herbart: Psychol. als W., § 115.)',
    '(cf. Wundt, Physiol. Psych., ii, 214)',
    "(Pflüger's Archiv, vi, 175)",
    '(Wiener Sitzgsb., li, 2, 142)',
    "(See Wundt's Philosphische Studien iii, 1.)",
    '(Philos. Studien, iv, 423)',
    '(Physiol. Psych., ii, 289, 290)',
    "(for 'Oct. 1886')",
    '(Heft 2, 1889)',
    '(Psychol., § 87)',
    '(Psychol. als Wiss., § 115; Lehrb. zur Psychol., §§ 171, 172, 175)',
    '(Empirische Psychol., § 59)',
    '(Lehrb. d. Psychol., § 52)',
    '(Revue Philosophique, xix, 353)',
    '(Revue Philosophique, xxi, 570)',
    '(Psychophysik, ii, 492)',
    "(Pflüger's Archiv, iv, 325 ff.)",
    '(vi, 6)',
    '(Philosophische Studien, v, 96)',
    '(Mind, xi, 33)',                                                        # note 355
    '(p. 240)',
    '(Versuche über die Ablenkung d. Aufmerksamkeit, Dorpat, 1889)',
]

# Greek letters and symbols, spelled out where the sentence needs them: (old, new), each found once.
VOL1["fixes"] = [
    ("γνῶναι, εὶδέναι;", "gnonai, eidenai;"),
    (" Consult Ferrier as below.", ""),                 # points to a deleted note
    # commas doubled in the source or left beside a deleted reference
    ("in Chapter VII,, of", "in Chapter VII, of"),
    ("as we have already seen,, similar", "as we have already seen, similar"),
    ("laboratory, apparently,)", "laboratory, apparently)"),
    ("bring up the others,.", "bring up the others."),
    ("δ for example", "delta for example"),
    ("expressed, Δs= const.)", "expressed, delta s equals a constant)"),
    ("the formula Δs = const., which is Fechner's, the formula Δs/s = const., a formula",
     "the formula delta s equals a constant, which is Fechner's, the formula delta s over s equals a constant, "
     "a formula"),
    ("Xα, Xβ, Xγ,... etc.", "X alpha, X beta, X gamma, etc."),
    ("How is α β γ known", "How is alpha beta gamma known"),
    ("past image α,", "past image alpha,"),
    ("feelings: 1°, the most varied", "feelings: first, the most varied"),
    ("formation; 2°, the most fertile", "formation; second, the most fertile"),
]


# ----------------------------------------------------------------------------------------------
# The cleaning, shared by both volumes
# ----------------------------------------------------------------------------------------------

def notes(book, cfg, pages):
    """Footnotes: delete the markers; keep James's prose notes as plain paragraphs after the
    paragraph (or quotation) that cites them; delete references, cross-references, reading lists."""
    anchors, bodies = {}, {}
    for pg in pages.values():
        for a in pg.all("a", cls="fnanchor"):
            n = int(text(a).strip("[]"))
            assert n not in anchors, n
            anchors[n] = a
        for d in pg.all("div", cls="footnote"):
            ids = d.xpath(".//h:a[starts-with(@id,'Footnote_')]", namespaces=H)
            assert len(ids) == 1, text(d)[:60]
            n = int(ids[0].get("id").split("_")[1])
            assert n not in bodies, n
            bodies[n] = d
    N = cfg["notes"]
    assert sorted(anchors) == list(range(1, N + 1)) and sorted(bodies) == list(range(1, N + 1)), N
    assert cfg["drop"] <= set(anchors)
    last = {}                               # block -> last note inserted after it
    for n in range(1, N + 1):
        a, d = anchors[n], bodies[n]
        target = a.getprevious()
        if target is not None and target.get("id") == f"FNanchor_{n}_{n}":
            remove(target)
        block = top(a)
        remove(a)
        if n in cfg["drop"]:
            remove(d)
            continue
        assert local(block) in ("p", "blockquote", "div"), (n, local(block))
        for lab in d.xpath(".//h:a[starts-with(@id,'Footnote_')]", namespaces=H):
            nxt = lab.getnext()
            assert nxt is not None and nxt.xpath("./h:span[@class='label']", namespaces=H), n
            remove(lab)
            remove(nxt)
        first = d.xpath("./h:*", namespaces=H)[0]
        first.text = (first.text or "").lstrip()
        for i in sorted(cfg["drop_paras"].get(n, []), reverse=True):
            remove(d.xpath("./h:*", namespaces=H)[i])
        if n in cfg["trim"]:
            head, tail = cfg["trim"][n]
            ps = d.xpath("./h:*", namespaces=H)
            assert len(ps) == 1 and local(ps[0]) == "p", n
            t = text(ps[0])
            assert t.startswith(head) and t.endswith(tail), (n, t)
            set_text(ps[0], t[len(head):len(t) - len(tail)])
        d.set("class", "jamesnote")
        after = last.get(block, block)
        after.addnext(d)
        d.tail = "\n"
        last[block] = d
    for pg in pages.values():
        assert not pg.all("a", cls="fnanchor") and not pg.all("div", cls="footnote")
        assert not pg.all("a", id_prefix="FNanchor_")


def tables(cfg, pages):
    for n, words, new in cfg["tables"]:
        hits = [t for pg in pages.values() for t in pg.all("table") if words in text(t)]   # notes may have moved
        assert len(hits) == 1, (n, words, len(hits))
        t = hits[0]
        box = t.getparent() if local(t.getparent()) == "div" and t.getparent().get("class") == "center" else t
        if new is None:
            remove(box)
        elif new in ("columns", "append-columns"):
            rows = t.xpath(".//h:tr", namespaces=H)
            width = max(len(r.xpath("./h:td", namespaces=H)) for r in rows)
            cols = [norm(" ".join(text(r.xpath("./h:td", namespaces=H)[j]) for r in rows
                                  if len(r.xpath("./h:td", namespaces=H)) > j)) for j in range(width)]
            if new == "columns":
                for c in cols:
                    box.addprevious(P(c))
            else:
                prev = box.getprevious()
                assert local(prev) == "p", words
                set_text(prev, text(prev) + " " + " ".join(cols))
            remove(box)
        else:
            box.addprevious(P(new))
            remove(box)
    for pg in pages.values():
        assert not pg.all("table"), pg.name


def figures(pages):
    count = 0
    for pg in pages.values():
        for d in pg.xpath("//h:div[starts-with(@class,'fig')]"):
            remove(d)
            count += 1
        assert not pg.all("img") and not pg.xpath("//h:div[starts-with(@class,'capt')]"), pg.name
    return count


def headings(book, cfg, pages):
    chapters, sections = dict(cfg["chapters"]), dict(cfg["sections"])
    for pg in pages.values():
        for h5 in pg.all("h5"):
            t = text(h5)
            m = re.fullmatch(r"CHAPTER ([IVXL]+)\.", t)
            if not m:
                continue
            h4 = h5.getnext()
            assert local(h4) == "h4", t
            old = text(h4)
            new = chapters.pop(old)
            assert new.startswith(f"Chapter {m.group(1)}: "), (t, new)
            set_text(h4, new)
            remove(h5)
        for h4 in pg.all("h4"):
            old = text(h4)
            if old in sections:
                set_text(h4, sections.pop(old))
    assert not chapters and not sections, (chapters, sections)
    allnew = dict(cfg["chapters"]) | dict(cfg["sections"]) | cfg["toc_extra"]

    def toc(t):
        if re.fullmatch(r"(\[Pg [^\]]+\])+", t or ""):
            return t                                   # the page list, not chapters
        t = norm(re.sub(r"\[\d+\]", "", t or ""))
        if t in cfg["toc_drop"]:
            return None
        if t == "THE FULL PROJECT GUTENBERG™ LICENSE":
            return None
        assert t in allnew, f"unexpected TOC entry {t!r}"
        return allnew[t]
    book.retitle(toc)


def slots(el):
    """The text slots under el in reading order: (node, "text" | "tail")."""
    out = [(el, "text")]
    for c in el:
        out += slots(c)
        out.append((c, "tail"))
    return out


def flex(s):
    """Regex for s, any run of whitespace in s matching any run (the source wraps lines)."""
    return r"\s+".join(re.escape(w) for w in s.split(" "))


def replace_span(block, rx, new):
    """Replace every match of rx in block's text, even across inline tags. Returns the count."""
    n = 0
    while True:
        sl = slots(block)
        vals = [getattr(node, attr) or "" for node, attr in sl]
        full = "".join(vals)
        m = rx.search(full)
        if not m:
            return n
        a, b, pos, first = m.start(), m.end(), 0, True
        for (node, attr), v in zip(sl, vals):
            lo, hi = pos, pos + len(v)
            pos = hi
            if hi <= a or lo >= b:
                continue
            i, j = max(a, lo) - lo, min(b, hi) - lo
            setattr(node, attr, v[:i] + (new if first else "") + v[j:])
            first = False
        n += 1


def citations(cfg, pages):
    blocks = [b for pg in pages.values() for b in pg.xpath("//h:p")]
    jobs = [(old, new) for old, new in cfg["edits"]] + [(c, "") for c in cfg["cites"]]
    for old, new in jobs:
        rx = re.compile((r"\s*" if new == "" else "") + flex(old))
        n = sum(replace_span(b, rx, new) for b in blocks)
        assert n >= 1, f"citation not found: {old!r}"
    for b in blocks:                                   # spoken forms of what is left
        sub(b, r"\bpp\.\s*(?=\d)", "pages ")
        sub(b, r"\bp\.\s*(?=\d)", "page ")
        # "ff." that also ends a sentence keeps its full stop: "on page 138 ff. But" -> "... and following. But"
        replace_span(b, re.compile(r"(?<=\d)\s+ff\.(?=\s+[A-Z]|\s*$)"), " and following.")
        replace_span(b, re.compile(r"(?<=\d)\s+ff\."), " and following")
        sub(b, r"\bCf\.\s*", "Compare ")
        sub(b, r"\bcf\.\s*", "compare ")


def fixes(cfg, pages):
    blocks = [b for pg in pages.values() for b in pg.xpath("//h:p")]
    for old, new in cfg["fixes"]:
        n = sum(replace_span(b, re.compile(flex(old)), new) for b in blocks)
        assert n == 1, (old, n)
    for b in blocks:
        for lig, plain in (("æ", "ae"), ("Æ", "Ae"), ("œ", "oe"), ("Œ", "Oe")):
            sub(b, lig, plain)
        sub(b, r"(?<=\d)º", " degrees")
    for pg in pages.values():
        assert not GREEK.search(text(pg.body())), pg.name


def runins(cfg, pages):
    for head, cut_words, lead in cfg.get("runin", []):
        hits = [h for pg in pages.values() for h in pg.all("h4") if text(h) == head]
        assert len(hits) == 1, head
        h = hits[0]
        nxt = h.getnext()
        assert local(nxt) == "p" and text(nxt)[:1].islower(), head
        nxt.text = lead + " " + (nxt.text or "").lstrip()
        if cut_words:
            cut_words, repl = cut_words if isinstance(cut_words, tuple) else (cut_words, "")
            prev = h.getprevious()
            while not text(prev).strip() or prev.get("class") == "jamesnote":   # James's notes sit between
                prev = prev.getprevious()
            assert local(prev) == "p" and text(prev).endswith(cut_words.strip()), (head, text(prev)[-60:])
            if text(prev) == cut_words.strip():
                remove(prev)
            else:
                assert sub(prev, re.escape(cut_words).replace("\\ ", r"\s+") + r"\s*$", repl) == 1, head
                assert text(prev).endswith((".", ":", "?", "!", '"', "'", "]")), (head, text(prev)[-60:])
    for head, ends, more in cfg.get("runin_end", []):
        hits = [h for pg in pages.values() for h in pg.all("h4") if text(h) == head]
        assert len(hits) == 1, head
        nxt = hits[0].getnext()
        assert local(nxt) == "p" and text(nxt)[:1].isupper(), head          # a new sentence follows
        prev = hits[0].getprevious()
        while not text(prev).strip() or prev.get("class") == "jamesnote":
            prev = prev.getprevious()
        assert local(prev) == "p" and text(prev).endswith(ends), (head, text(prev)[-60:])
        node, attr = [(nd, at) for nd, at in slots(prev) if (getattr(nd, at) or "").strip()][-1]
        setattr(node, attr, getattr(node, attr).rstrip() + " " + more)


def run(book, cfg):
    pages = {n: book.page(f"{cfg['pfx']}{n}.htm.") for n in cfg["pages"]}
    book.drop_page(f"{cfg['pfx']}{cfg['licence']}.htm.")
    notes(book, cfg, pages)
    tables(cfg, pages)
    figures(pages)
    runins(cfg, pages)
    citations(cfg, pages)
    fixes(cfg, pages)
    cfg["front"](pages)
    cfg["back"](pages)
    headings(book, cfg, pages)
    book.set_meta(title=cfg["title"], author="William James")


def fix(book):
    run(book, VOL1)


def cut(first, last):
    """Remove first, last and every sibling between them."""
    el = first
    while True:
        nxt = el.getnext()
        remove(el)
        if el is last:
            return
        assert nxt is not None, "cut: end not found"
        el = nxt


def one(page, q):
    hits = page.xpath(q)
    assert len(hits) == 1, (page.name, q, len(hits))
    return hits[0]


def front1(pages):
    h0 = pages[0]
    body = h0.body()
    head = one(h0, "//h:header[@id='pg-header']")
    assert head.getparent() is body
    year = one(h0, "//h:h5[normalize-space()='1918']")
    cut(body[0], year)                      # PG header, title page and imprint, the first rule
    rule = body[0]
    assert local(rule) == "hr" and rule.get("class") == "chap"
    remove(rule)
    ded = body[0]
    assert text(ded) == ("TO MY DEAR FRIEND FRANÇOIS PILLON. AS A TOKEN OF AFFECTION, AND AN ACKNOWLEDGMENT "
                         "OF WHAT I OWE TO THE CRITIQUE PHILOSOPHIQUE."), text(ded)
    set_text(ded, "To my dear friend François Pillon, as a token of affection, and an acknowledgment of "
                  "what I owe to the Critique Philosophique.")
    pref = one(h0, "//h:h4[@id='pgepubid00005']")
    del pref.attrib["id"]
    ded.addprevious(P(VOL1["opening"], id="pgepubid00005"))   # the Preface's TOC entry starts here
    contents = one(h0, "//h:h4[@id='pgepubid00009']")
    half = one(h0, "//h:h3[@id='pgepubid00014']")
    assert text(half) == "PSYCHOLOGY."
    cut(contents, half)                     # CONTENTS (chapter summaries with page numbers), half-title


def back1(pages):
    end = one(pages[12], "//h:h5[normalize-space()='END OF VOL. I.']")
    remove(end)
    biblio = [q for q in pages[12].all("p") if text(q).startswith("For a history of opinion about Memory")]
    assert len(biblio) == 1
    remove(biblio[0])                       # the chapter's closing reading list (Burnham, Kay, Fauth)
    h13 = pages[13]
    idx = one(h13, "//h:h4[@id='pgepubid00817']")
    body = h13.body()
    cut(idx, body[-1])                      # the INDEX, to the end of the page
    assert text(body) == "", text(body)[:80]


VOL1["front"] = front1
VOL1["back"] = back1
