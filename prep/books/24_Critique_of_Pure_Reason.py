"""The Critique of Pure Reason, Immanuel Kant, tr. J. M. D. Meiklejohn (Project Gutenberg #4280).

What this does (see POLICY.md):
  * Front and back matter: the page with the Gutenberg header, the title page ("The Critique
    of Pure Reason", "By Immanuel Kant", "Translated by ...") and the linked CONTENTS table
    (h-0) is dropped, and so is the licence page (h-10). One opening paragraph is put at the
    top of the Preface to the First Edition.
  * Notes: the 81 footnotes are printed as paragraphs after the paragraph that cites them.
    73 are Kant's own (e.g. the "age of criticism" note in the first Preface, the long note
    on the refutation of idealism in the second); they are the author's prose, so, as with
    Russell's note in The Problems of Philosophy, they stay where they are as plain paragraphs
    and only lose their "[n]" labels and back-links. The other 8 are deleted: Meiklejohn's
    notes 28 and 29 (signed "—Tr"), 30 ("Kant's meaning is: ..."), 33 ("German"), 70 ("From
    the Greek, eurhioko."), 2 ("... This work was never published."), and the bare
    references 14 (In the "Metaphysical Principles of Natural Science") and 31 ("Persius,
    Satirae, iii.83-84."). All 81 "[n]" reference links in the text go too.
  * Tables: Kant's seven tables (judgements, categories, principles, the four kinds of
    Nothing, the topic of rational psychology, the "I think" table, the cosmological ideas)
    are <pre> blocks that the narrator read as a jumble ("1 2 Of Quantity Of Quality Unity
    Reality Plurality ..."). Each is rewritten as one paragraph in reading order, with
    Kant's own numbering: "1. Of Quantity: Unity, Plurality, Totality. 2. Of Quality: ...".
    Words in capitals inside them (SUBSTANCE, COMPOSITION ...) are lower-cased.
  * Headings: put in normal case ("I. TRANSCENDENTAL DOCTRINE OF ELEMENTS." -> "I.
    Transcendental Doctrine of Elements."); missing stops added ("Section II Transcendental",
    "Chapter III Of", "§ 6 Transcendental"); "§ I." -> "§ 1."; the stray "at" in "Chapter I.
    Of the Schematism at of the Pure Conceptions" and the misspelt "(Prototypon
    Trancendentale)" fixed. The sub-headings and verses in the body that are in capitals
    (PROOF., ANTITHESIS., 1. AXIOMS OF INTUITION., FIRST CONFLICT OF THE TRANSCENDENTAL IDEAS.,
    the names BACON, GALILEI, TORRICELLI, STAHL, COPERNICUS, WOLF, KÖNIGSBERG, PERSIUS,
    GOD, FREEDOM, IMMORTALITY, UNUM, VERUM, BONUM ...) are put in title case; Kant's three
    questions "WHAT CAN I KNOW?" etc. in sentence case.
  * The "§" paragraph numbers are Kant's, as numbered in Meiklejohn's translation (Kant calls
    them "paragraphs" at the end of the Deduction; the text cross-refers to them), and are kept, spoken as "Paragraph 4" ("Section I. Of the Logical Use of the
    Understanding in General. Paragraph 4."), so they do not clash with the "Section I"
    headings; cross-references read "(see Paragraph 3)".
  * Citations under Kant's verse quotations: Kant names the poet only, so the editor's book
    and line numbers go ("—Ovid, Metamorphoses. xiii" -> "—Ovid, Metamorphoses.",
    "—Persius. Satirae iv. 52." -> "—Persius.", "PERSIUS / —Satirae, iii. 78-79." ->
    "Persius."); the Persius couplet in the History of Pure Reason is broken at the
    right place ("... non ego curo / Esse quod Arcesilas aerumnosique Solones.").
  * Typography for the voice: "à priori"/"à posteriori" -> "a priori"/"a posteriori";
    "æ"/"Æ" -> "ae"/"Ae" (aesthetic, propaedeutic); "(Introd. V.)" -> "(Introduction, V.)";
    "b -a", "3 -3", "A -B" spaced as minus signs; "(a+b) —> a" -> "(a + b) > a".
  * Transliterated Greek garbled in the e-text: "aiotheta kai noeta" -> "aistheta kai noeta",
    "metabasis eis allo gonos" -> "genos", "usteron roteron" -> "hysteron proteron",
    "kat authrhopon ... kat aletheian" -> "kat' anthropon ... kat' aletheian",
    "prholepsis" -> "prolepsis".
  * OCR / typing errors, each listed in TYPOS below and checked against the proofread 1855
    Meiklejohn text on Wikisource (e.g. "requisite PURE site in a synthetical proposition"
    -> "requisite in", "for or the of presenting" -> "for the purpose of presenting",
    "a model for or the formation" -> "for the", "for or logic which" -> "for that logic",
    "the faculty Of cognitions", "either () doubtful", "this “i” has"), and commas or a
    semicolon standing for a full stop ("empirical consciousness, All sensations", "the fire,
    Now the fire", "might be deduced, On the other hand", "divisibility of space, But in",
    "experience, Consequently of", "If, accordingly; we look back"); the one heading "PROOF"
    (Refutation of Idealism) without a stop gets one, like the other fourteen.
  * Chapter titles: the nav entries that Maniac merged ("Introduction — I. Of the
    difference ...", "I. TRANSCENDENTAL DOCTRINE OF ELEMENTS. — FIRST PART ...") are folded
    into one; all titles are rewritten in one style: "Preface to the First Edition (1781)",
    "Introduction I: ...", "Of Space: ...", "Transcendental Logic, Introduction I: ...",
    "Analytic of Conceptions, Chapter I: ...", "Section II: ...", "Transcendental Dialectic,
    Chapter II: The Antinomy of Pure Reason", "Doctrine of Method, Chapter IV: The History
    of Pure Reason". No "§" numbers in titles.
Kant's own numbering ((1), (a), 1st, Remark I, the four conflicts), his Latin terms and
quotations, the Thesis/Antithesis layout and the "Königsberg, April 1787" dateline are kept.
"""
import re
from lxml import etree
from epubtools import XHTML, remove, set_text, sub, text, local, titlecase

PFX = "3721260033096419921_4280-h-"
OPENING = "The Critique of Pure Reason. By Immanuel Kant. Translated by J. M. D. Meiklejohn."

DROP_NOTES = {2, 14, 28, 29, 30, 31, 33, 70}
NOTE_STARTS = {2: "In contradistinction to the Metaphysic of Ethics.", 14: "In the “Metaphysical Principles",
               28: "They can be perceived only as phenomena", 29: "Apprehension is the Kantian word",
               30: "Kant’s meaning is:", 31: "Persius, Satirae", 33: "German", 70: "From the Greek, eurhioko."}

# (page, text of the <pre> after whitespace collapse (start), new paragraph)
TABLES = [
    (4, "1 Quantity of judgements Universal",
     "1. Quantity of judgements: Universal, Particular, Singular. 2. Quality: Affirmative, Negative, "
     "Infinite. 3. Relation: Categorical, Hypothetical, Disjunctive. 4. Modality: Problematical, "
     "Assertorical, Apodeictical."),
    (4, "TABLE OF THE CATEGORIES 1 2 Of Quantity",
     "Table of the Categories. 1. Of Quantity: Unity, Plurality, Totality. 2. Of Quality: Reality, "
     "Negation, Limitation. 3. Of Relation: Of Inherence and Subsistence (substantia et accidens); "
     "Of Causality and Dependence (cause and effect); Of Community (reciprocity between the agent "
     "and patient). 4. Of Modality: Possibility—Impossibility; Existence—Non-existence; "
     "Necessity—Contingence."),
    (5, "1 Axioms of Intuition 2 3 Anticipations",
     "1. Axioms of Intuition. 2. Anticipations of Perception. 3. Analogies of Experience. "
     "4. Postulates of Empirical Thought in general."),
    (6, "NOTHING AS 1 As Empty Conception",
     "Nothing, as: 1. Empty conception without object, ens rationis. 2. Empty object of a "
     "conception, nihil privativum. 3. Empty intuition without object, ens imaginarium. "
     "4. Empty object without conception, nihil negativum."),
    (6, "1 2 The Soul is SUBSTANCE",
     "1. The Soul is substance. 2. As regards its quality it is simple. 3. As regards the "
     "different times in which it exists, it is numerically identical, that is unity, not "
     "Plurality. 4. It is in relation to possible objects in space."),
    (6, "1 I think, 2 3 as Subject",
     "1. I think, 2. as Subject, 3. as simple Subject, 4. as identical Subject, in every state "
     "of my thought."),
    (6, "1 The absolute Completeness of the COMPOSITION",
     "1. The absolute Completeness of the composition of the given totality of all phenomena. "
     "2. The absolute Completeness of the division of given totality in a phenomenon. 3. The "
     "absolute Completeness of the origination of a phenomenon. 4. The absolute Completeness of "
     "the dependence of the existence of what is changeable in a phenomenon."),
]

# Clear OCR / typing errors (page, pattern, replacement, expected count); checked against the
# proofread 1855 edition on Wikisource where the reading was not obvious. A space in a pattern
# matches any run of whitespace (the source breaks lines anywhere).
TYPOS = [
    (1, r"illusory knowledge, It is, in fact", "illusory knowledge. It is, in fact", 1),
    (2, r"pure reason and, and then", "pure reason, and then", 1),
    (2, r"in years this month I reach", "in years—this month I reach", 1),
    (2, r"objects, external me, really", "objects, external to me, really", 1),
    (3, r"to compare to connect, or", "to compare, to connect, or", 1),
    (4, r"for or sake of brevity", "for the sake of brevity", 1),
    (4, r"for or logic which", "for that logic which", 1),
    (4, r"which Of these two conceptions belongs the function Of subject",
        "which of these two conceptions belongs the function of subject", 1),
    (4, r"the act Of the apperception", "the act of the apperception", 1),
    (4, r"the faculty Of cognitions", "the faculty of cognitions", 1),
    (4, r"\(§ 16 and 17\)\.At present", "(§§ 16 and 17). At present", 1),
    (4, r"Schematism at of the", "Schematism of the", 1),
    (4, r"always comformable", "always conformable", 1),
    (4, r"from the “i” which intuites", "from the “I” which intuites", 1),
    (5, r"requisite PURE site in a", "requisite in a", 1),
    (5, r"either \(\) doubtful", "either (1) doubtful", 1),
    (5, r"principium identatis", "principium identitatis", 1),
    (5, r"expression prholepsis", "expression prolepsis", 1),
    (5, r"that this “i” has not", "that this “I” has not", 1),
    (5, r"empirical consciousness, All sensations", "empirical consciousness. All sensations", 1),
    (5, r"to be the fire, Now the fire", "to be the fire. Now the fire", 1),
    (5, r"of experience, Consequently of the cognition", "of experience, consequently of the cognition", 1),
    (5, r"If, accordingly; we look back", "If, accordingly, we look back", 1),
    (5, r"^(\s*)PROOF(\s*)$", r"\1PROOF.\2", 1),       # the one "PROOF" (Refutation of Idealism) without a stop
    (6, r"might be deduced, On the other hand", "might be deduced. On the other hand", 1),
    (7, r"divisibility of space, But in a quantum", "divisibility of space. But in a quantum", 1),
    (6, r"representation “i” which", "representation “I” which", 1),
    (6, r"but which Is not itself", "but which is not itself", 1),
    (6, r"by which at the a thing in itself is represented and proceeds backwards",
        "by which a thing in itself is represented, and proceed backwards", 1),
    (6, r"a model for or the formation", "a model for the formation", 1),
    (7, r"for or the of presenting", "for the purpose of presenting", 1),
    (7, r"complete determination, The ideal", "complete determination. The ideal", 1),
    (7, r"Trancendental", "Transcendental", 2),        # "Trancendental Æsthetic"; "(Prototypon Trancendentale)"
    (8, r"ens summun", "ens summum", 1),
    (8, r"this part Of our labours", "this part of our labours", 1),
]

# Transliterated Greek that the e-text garbled (Kant prints these words in Greek letters).
GREEK = [
    (4, r"aiotheta kai noeta", "aistheta kai noeta", 1),
    (6, r"metabasis eis allo gonos", "metabasis eis allo genos", 1),
    (8, r"usteron roteron", "hysteron proteron", 1),
    (9, r"kat authrhopon", "kat' anthropon", 1),
    (9, r"kat aletheian", "kat' aletheian", 1),
]

# Spoken forms and editors' citations.
SPEECH = [
    (3, r"\(a\+b\) —> a", "(a + b) > a", 1),
    (4, r"\(Introd\. (V|II)\.\)", r"(Introduction, \1.)", 2),
    (5, r"of b -a, which", "of b - a, which", 1),
    (5, r"formula 3 -3 = 0", "formula 3 - 3 = 0", 1),
    (5, r"in which A -B is = 0", "in which A - B is = 0", 1),
    (1, r"—Ovid, Metamorphoses\. xiii", "—Ovid, Metamorphoses.", 1),
    (1, r"—Persius\. Satirae iv\. 52\.", "—Persius.", 1),
    (9, r"^\s*1\. WHAT CAN I KNOW\?", "1. What can I know?", 1),
    (9, r"^\s*2\. WHAT OUGHT I TO DO\?", "2. What ought I to do?", 1),
    (9, r"^\s*3\. WHAT MAY I HOPE\?", "3. What may I hope?", 1),
    (4, r"UNUM, VERUM, BONUM", "unum, verum, bonum", 1),
]

# In-text headings: fixes besides case (h2/h3, exact old text -> new text).
HEADINGS = {
    "PREFACE TO THE FIRST EDITION 1781": "Preface to the First Edition, 1781.",
    "PREFACE TO THE SECOND EDITION 1787": "Preface to the Second Edition, 1787.",
    "§ I. Introductory.": "§ 1. Introductory.",
    "§ 6 Transcendental Exposition of the Conception of Time.": "§ 6. Transcendental Exposition of the Conception of Time.",
    "Section II Transcendental Deduction of the pure Conceptions of the Understanding":
        "Section II. Transcendental Deduction of the pure Conceptions of the Understanding",
    "Chapter III Of the Ground of the Division of all Objects into Phenomena and Noumena":
        "Chapter III. Of the Ground of the Division of all Objects into Phenomena and Noumena",
    "TRANSCENDENTAL DOCTRINE OF THE FACULTY OF JUDGEMENT OR, ANALYTIC OF PRINCIPLES":
        "Transcendental Doctrine of the Faculty of Judgement, or Analytic of Principles.",
}

# Runs of capitals in the body ("PROOF.", "FIRST CONFLICT OF THE TRANSCENDENTAL IDEAS.", "BACON").
CAPS = re.compile(r"\b[A-ZÆÖ]{2,}\b(?:[ ,.—]+(?:[A-ZÆÖ]{2,}|I{1,3}|IV|V)\b)*")
ROMAN = re.compile(r"[IVXLC]+")

# Chapter titles (old nav/NCX title -> new; None folds the entry into the one before).
TITLES = {
    "PREFACE TO THE FIRST EDITION 1781": "Preface to the First Edition (1781)",
    "PREFACE TO THE SECOND EDITION 1787": "Preface to the Second Edition (1787)",
    "Introduction": "Introduction I: Of the Difference between Pure and Empirical Knowledge",
    "I. Of the difference between Pure and Empirical Knowledge": None,
    "II. The Human Intellect, even in an Unphilosophical State, is in Possession of Certain Cognitions “à priori”.":
        "Introduction II: The Human Intellect Is in Possession of Certain Cognitions a Priori",
    "III. Philosophy stands in need of a Science which shall Determine the Possibility, Principles, and Extent of Human Knowledge “à priori”":
        "Introduction III: The Need for a Science of the Possibility, Principles, and Extent of Knowledge a Priori",
    "IV. Of the Difference Between Analytical and Synthetical Judgements.":
        "Introduction IV: Of the Difference between Analytical and Synthetical Judgements",
    "V. In all Theoretical Sciences of Reason, Synthetical Judgements “à priori” are contained as Principles.":
        "Introduction V: In All Theoretical Sciences of Reason, Synthetical Judgements a Priori Are Principles",
    "VI. The Universal Problem of Pure Reason.": "Introduction VI: The Universal Problem of Pure Reason",
    "VII. Idea and Division of a Particular Science, under the Name of a Critique of Pure Reason.":
        "Introduction VII: Idea and Division of a Particular Science, under the Name of a Critique of Pure Reason",
    "I. TRANSCENDENTAL DOCTRINE OF ELEMENTS.": "Transcendental Aesthetic: Introductory",
    "FIRST PART. TRANSCENDENTAL ÆSTHETIC. § I. Introductory.": None,
    "SECTION I. Of Space. § 2. Metaphysical Exposition of this Conception.":
        "Of Space: Metaphysical Exposition of This Conception",
    "§ 3. Transcendental Exposition of the Conception of Space.":
        "Of Space: Transcendental Exposition of the Conception of Space",
    "§ 4. Conclusions from the foregoing Conceptions.": "Of Space: Conclusions from the Foregoing Conceptions",
    "SECTION II. Of Time. § 5. Metaphysical Exposition of this Conception.":
        "Of Time: Metaphysical Exposition of This Conception",
    "§ 6 Transcendental Exposition of the Conception of Time.":
        "Of Time: Transcendental Exposition of the Conception of Time",
    "§ 7. Conclusions from the above Conceptions.": "Of Time: Conclusions from the Above Conceptions",
    "§ 8. Elucidation.": "Of Time: Elucidation",
    "§ 9. General Remarks on Transcendental Æsthetic.": "General Remarks on Transcendental Aesthetic",
    "§ 10. Conclusion of the Transcendental Æsthetic.": "Conclusion of the Transcendental Aesthetic",
    "Second Part—TRANSCENDENTAL LOGIC INTRODUCTION. Idea of a Transcendental Logic. I. Of Logic in General.":
        "Transcendental Logic, Introduction I: Of Logic in General",
    "II. Of Transcendental Logic.": "Transcendental Logic, Introduction II: Of Transcendental Logic",
    "III. Of the Division of General Logic into Analytic and Dialectic.":
        "Transcendental Logic, Introduction III: Of the Division of General Logic into Analytic and Dialectic",
    "IV. Of the Division of Transcendental Logic into Transcendental Analytic and Dialectic.":
        "Transcendental Logic, Introduction IV: Of the Division of Transcendental Logic into Analytic and Dialectic",
    "FIRST DIVISION. TRANSCENDENTAL LOGIC. TRANSCENDENTAL ANALYTIC. § 1": "Transcendental Analytic",
    "BOOK I. Analytic of Conceptions. § 2": "Analytic of Conceptions",
    "Chapter I. Of the Transcendental Clue to the Discovery of all Pure Conceptions of the Understanding Introductory § 3":
        "Analytic of Conceptions, Chapter I: The Transcendental Clue to the Discovery of All Pure Conceptions",
    "Section I. Of the Logical Use of the Understanding in General § 4":
        "Section I: Of the Logical Use of the Understanding in General",
    "Section II. Of the Logical Function of the Understanding in Judgements § 5":
        "Section II: Of the Logical Function of the Understanding in Judgements",
    "Section III. Of the Pure Conceptions of the Understanding, or Categories § 6":
        "Section III: Of the Pure Conceptions of the Understanding, or Categories",
    "Chapter II. Of the Deduction of the Pure Conceptions of the Understanding Section I. Of the Principles of a Transcendental Deduction in general § 9":
        "Analytic of Conceptions, Chapter II: Of the Deduction of the Pure Conceptions of the Understanding",
    "Transition to the Transcendental Deduction of the Categories § 10":
        "Transition to the Transcendental Deduction of the Categories",
    "Section II Transcendental Deduction of the pure Conceptions of the Understanding Of the Possibility of a Conjunction of the manifold representations given by Sense § 11.":
        "Section II: Transcendental Deduction of the Pure Conceptions of the Understanding",
    "Of the Originally Synthetical Unity of Apperception § 12": "Of the Originally Synthetical Unity of Apperception",
    "The Principle of the Synthetical Unity of Apperception is the highest Principle of all exercise of the Understanding § 13":
        "The Synthetical Unity of Apperception Is the Highest Principle of the Understanding",
    "What Objective Unity of Self-consciousness is § 14": "What Objective Unity of Self-Consciousness Is",
    "The Logical Form of all Judgements consists in the Objective Unity of Apperception of the Conceptions contained therein § 15":
        "The Logical Form of All Judgements Consists in the Objective Unity of Apperception",
    "All Sensuous Intuitions are subject to the Categories, as Conditions under which alone the manifold Content of them can be united in one Consciousness § 16":
        "All Sensuous Intuitions Are Subject to the Categories",
    "Observation § 17": "Observation",
    "In Cognition, its Application to Objects of Experience is the only legitimate use of the Category § 18":
        "In Cognition, Its Application to Objects of Experience Is the Only Legitimate Use of the Category",
    "Of the Application of the Categories to Objects of the Senses in general § 20":
        "Of the Application of the Categories to Objects of the Senses in General",
    "Transcendental Deduction of the universally possible employment in experience of the Pure Conceptions of the Understanding § 22":
        "Transcendental Deduction of the Universally Possible Employment in Experience of the Pure Conceptions",
    "Result of this Deduction of the Conceptions of the Understanding § 23":
        "Result of This Deduction of the Conceptions of the Understanding",
    "BOOK II. Analytic of Principles": "Analytic of Principles",
    "INTRODUCTION. Of the Transcendental Faculty of judgement in General":
        "Analytic of Principles, Introduction: Of the Transcendental Faculty of Judgement in General",
    "TRANSCENDENTAL DOCTRINE OF THE FACULTY OF JUDGEMENT OR, ANALYTIC OF PRINCIPLES Chapter I. Of the Schematism at of the Pure Conceptions of the Understanding":
        "Analytic of Principles, Chapter I: Of the Schematism of the Pure Conceptions of the Understanding",
    "Chapter II. System of all Principles of the Pure Understanding":
        "Analytic of Principles, Chapter II: System of All Principles of the Pure Understanding",
    "Section I. Of the Supreme Principle of all Analytical Judgements":
        "Section I: Of the Supreme Principle of All Analytical Judgements",
    "Section II. Of the Supreme Principle of all Synthetical Judgements":
        "Section II: Of the Supreme Principle of All Synthetical Judgements",
    "Section III. Systematic Representation of all Synthetical Principles of the Pure Understanding":
        "Section III: Systematic Representation of All Synthetical Principles of the Pure Understanding",
    "Chapter III Of the Ground of the Division of all Objects into Phenomena and Noumena":
        "Analytic of Principles, Chapter III: Of the Ground of the Division of All Objects into Phenomena and Noumena",
    "APPENDIX": "Appendix: Of the Amphiboly of the Conceptions of Reflection",
    "SECOND DIVISION—TRANSCENDENTAL LOGIC TRANSCENDENTAL DIALECTIC. INTRODUCTION. I. Of Transcendental Illusory Appearance":
        "Transcendental Dialectic, Introduction I: Of Transcendental Illusory Appearance",
    "II. Of Pure Reason as the Seat of Transcendental Illusory Appearance":
        "Transcendental Dialectic, Introduction II: Of Pure Reason as the Seat of Transcendental Illusory Appearance",
    "TRANSCENDENTAL DIALECTIC—BOOK I—OF THE CONCEPTIONS OF PURE REASON.":
        "Transcendental Dialectic, Book I: Of the Conceptions of Pure Reason",
    "Section I—Of Ideas in General": "Section I: Of Ideas in General",
    "Section II. Of Transcendental Ideas": "Section II: Of Transcendental Ideas",
    "Section III. System of Transcendental Ideas": "Section III: System of Transcendental Ideas",
    "TRANSCENDENTAL DIALECTIC—BOOK II—OF THE DIALECTICAL PROCEDURE OF PURE REASON":
        "Transcendental Dialectic, Book II: Of the Dialectical Procedure of Pure Reason",
    "Chapter I. Of the Paralogisms of Pure Reason": "Transcendental Dialectic, Chapter I: Of the Paralogisms of Pure Reason",
    "Chapter II. The Antinomy of Pure Reason": "Transcendental Dialectic, Chapter II: The Antinomy of Pure Reason",
    "Section I. System of Cosmological Ideas": "Section I: System of Cosmological Ideas",
    "Section II. Antithetic of Pure Reason": "Section II: Antithetic of Pure Reason",
    "Section III. Of the Interest of Reason in these Self-contradictions":
        "Section III: Of the Interest of Reason in These Self-Contradictions",
    "Section IV. Of the necessity imposed upon Pure Reason of presenting a Solution of its Transcendental Problems":
        "Section IV: Of the Necessity Imposed upon Pure Reason of Presenting a Solution of Its Transcendental Problems",
    "Section V. Sceptical Exposition of the Cosmological Problems presented in the four Transcendental Ideas":
        "Section V: Sceptical Exposition of the Cosmological Problems Presented in the Four Transcendental Ideas",
    "Section VI. Transcendental Idealism as the Key to the Solution of Pure Cosmological Dialectic":
        "Section VI: Transcendental Idealism as the Key to the Solution of Pure Cosmological Dialectic",
    "Section VII. Critical Solution of the Cosmological Problem": "Section VII: Critical Solution of the Cosmological Problem",
    "Section VIII. Regulative Principle of Pure Reason in relation to the Cosmological Ideas":
        "Section VIII: Regulative Principle of Pure Reason in Relation to the Cosmological Ideas",
    "Section IX. Of the Empirical Use of the Regulative Principle of Reason with regard to the Cosmological Ideas":
        "Section IX: Of the Empirical Use of the Regulative Principle of Reason with Regard to the Cosmological Ideas",
    "I. Solution of the Cosmological Idea of the Totality of the Composition of Phenomena in the Universe":
        "Solution I: The Totality of the Composition of Phenomena in the Universe",
    "II. Solution of the Cosmological Idea of the Totality of the Division of a Whole given in Intuition":
        "Solution II: The Totality of the Division of a Whole Given in Intuition",
    "III. Solution of the Cosmological Idea of the Totality of the Deduction of Cosmical Events from their Causes":
        "Solution III: The Totality of the Deduction of Cosmical Events from Their Causes",
    "IV. Solution of the Cosmological Idea of the Totality of the Dependence of Phenomenal Existences":
        "Solution IV: The Totality of the Dependence of Phenomenal Existences",
    "Chapter III. The Ideal of Pure Reason Section I. Of the Ideal in General":
        "Transcendental Dialectic, Chapter III: The Ideal of Pure Reason",
    "Section II. Of the Transcendental Ideal (Prototypon Trancendentale)":
        "Section II: Of the Transcendental Ideal (Prototypon Transcendentale)",
    "Section III. Of the Arguments employed by Speculative Reason in Proof of the Existence of a Supreme Being":
        "Section III: Of the Arguments Employed by Speculative Reason in Proof of the Existence of a Supreme Being",
    "Section IV. Of the Impossibility of an Ontological Proof of the Existence of God":
        "Section IV: Of the Impossibility of an Ontological Proof of the Existence of God",
    "Section V. Of the Impossibility of a Cosmological Proof of the Existence of God":
        "Section V: Of the Impossibility of a Cosmological Proof of the Existence of God",
    "Section VI. Of the Impossibility of a Physico-Theological Proof":
        "Section VI: Of the Impossibility of a Physico-Theological Proof",
    "Section VII. Critique of all Theology based upon Speculative Principles of Reason":
        "Section VII: Critique of All Theology Based upon Speculative Principles of Reason",
    "APPENDIX. Of the Regulative Employment of the Ideas of Pure Reason":
        "Appendix: Of the Regulative Employment of the Ideas of Pure Reason",
    "II. Transcendental Doctrine of Method": "Transcendental Doctrine of Method",
    "Chapter I. The Discipline of Pure Reason": "Doctrine of Method, Chapter I: The Discipline of Pure Reason",
    "Section I. The Discipline of Pure Reason in the Sphere of Dogmatism":
        "Section I: The Discipline of Pure Reason in the Sphere of Dogmatism",
    "Section II. The Discipline of Pure Reason in Polemics": "Section II: The Discipline of Pure Reason in Polemics",
    "Section III. The Discipline of Pure Reason in Hypothesis": "Section III: The Discipline of Pure Reason in Hypothesis",
    "Section IV. The Discipline of Pure Reason in Relation to Proofs":
        "Section IV: The Discipline of Pure Reason in Relation to Proofs",
    "Chapter II. The Canon of Pure Reason": "Doctrine of Method, Chapter II: The Canon of Pure Reason",
    "Section I. Of the Ultimate End of the Pure Use of Reason": "Section I: Of the Ultimate End of the Pure Use of Reason",
    "Section II. Of the Ideal of the Summum Bonum as a Determining Ground of the Ultimate End of Pure Reason":
        "Section II: Of the Ideal of the Summum Bonum as a Determining Ground of the Ultimate End of Pure Reason",
    "Section III. Of Opinion, Knowledge, and Belief": "Section III: Of Opinion, Knowledge, and Belief",
    "Chapter III. The Architectonic of Pure Reason": "Doctrine of Method, Chapter III: The Architectonic of Pure Reason",
    "Chapter IV. The History of Pure Reason": "Doctrine of Method, Chapter IV: The History of Pure Reason",
}


def P(s):
    el = etree.Element(f"{{{XHTML}}}p")
    el.text = s
    return el


def apply(pages, fixes):
    bad = []
    for n, pat, rep, want in fixes:
        got = sub(pages[n].body(), pat.replace(" ", r"\s+"), rep)
        if got != want:
            bad.append((n, pat, got, want))
    assert not bad, bad


def fix(book):
    pages = {int(m.group(1)): p for p in book.pages() if (m := re.search(r"4280-h-(\d+)\.htm", p.name))}
    assert sorted(pages) == list(range(11)), sorted(pages)

    # --- Licence (h-10) and the title page + CONTENTS table (h-0).
    assert pages[10].xpath("//*[@id='pg-footer']"), "licence page not where expected"
    p0 = pages[0]
    assert p0.xpath("//*[@id='pg-header']") and len(p0.all("table")) == 1
    assert [text(h) for h in p0.xpath("//h:h1|//h:h2|//h:h4")] == [
        "The Project Gutenberg eBook of The Critique of Pure Reason", "The Critique of Pure Reason", "By Immanuel Kant", "Translated by J. M. D. Meiklejohn", "Contents"]
    rest = [e for e in p0.body() if local(e) not in ("header", "h1", "h2", "h4", "table", "hr", "div")]
    assert not rest, [local(e) for e in rest]
    book.drop_page(f"{PFX}10.htm")
    book.drop_page(f"{PFX}0.htm")
    pg = {n: pages[n] for n in range(1, 10)}

    div = pg[1].xpath("//h:div[@id='pgepubid00003']")
    assert len(div) == 1 and text(div[0]).startswith("PREFACE TO THE FIRST EDITION 1781")
    div[0].insert(0, P(OPENING))

    # --- Footnotes.
    refs = [a for n in pg for a in pg[n].all("a", id_prefix="linknoteref-")]
    assert len(refs) == 81 and all(re.fullmatch(r"\[\d+\]", text(a)) for a in refs), len(refs)
    for a in refs:
        remove(a)
    seen = set()
    for n in pg:
        for fn in pg[n].all("p", cls="footnote"):
            m = re.match(r"\[(\d+)\] ", text(fn))
            k = int(m.group(1))
            seen.add(k)
            if k in DROP_NOTES:
                assert text(fn)[len(m.group(0)):].startswith(NOTE_STARTS[k]), (k, text(fn))
                remove(fn)
                continue
            back = [a for a in fn.iter(f"{{{XHTML}}}a")
                    if (a.get("id") or "").startswith("linknote-") or "#linknoteref-" in (a.get("href") or "")]
            assert len(back) == 2 and text(back[1]) == f"[{k}]", (k, [text(a) for a in back])
            for a in back:
                remove(a)
            fn.text = (fn.text or "").lstrip()
            del fn.attrib["class"]
    assert seen == set(range(1, 82)), sorted(set(range(1, 82)) - seen)

    # --- Kant's tables, read as one paragraph each.
    for n, start, new in TABLES:
        hits = [e for e in pg[n].all("pre") if text(e).startswith(start)]
        assert len(hits) == 1, (n, start)
        para = P(new)
        para.tail = hits[0].tail
        hits[0].getparent().replace(hits[0], para)
    assert not [e for n in pg for e in pg[n].all("pre")]

    # --- Persius couplet in the History of Pure Reason: wrong line break and editor's citation.
    poem = [p for p in pg[9].all("p", cls="poem") if text(p).startswith("Quod sapio")]
    assert len(poem) == 1 and text(poem[0]) == ("Quod sapio satis est mihi, non ego curo Esse quod "
                                               "Arcesilas aerumnosique Solones. PERSIUS —Satirae, iii. 78-79.")
    set_text(poem[0], "Quod sapio satis est mihi, non ego curo")
    for line in ("Esse quod Arcesilas aerumnosique Solones.", "—Persius."):
        br = etree.SubElement(poem[0], f"{{{XHTML}}}br")
        br.tail = line

    # --- Text fixes.
    apply(pg, TYPOS + GREEK + SPEECH)

    # --- Headings: missing stops, "§ I.", then normal case for every run of capitals.
    k = 0
    for n in pg:
        for h in pg[n].xpath("//h:h2|//h:h3"):
            new = HEADINGS.get(text(h))
            if new:
                kids = [c for c in h if local(c) == "a" and not text(c)]
                assert len(kids) == len(h), text(h)
                set_text(h, new)
                k += 1
    assert k == len(HEADINGS), k
    # Names set as B<small>ACON</small>, K<small>ÖNIGSBERG</small>.
    smalls = [e for n in pg for e in pg[n].all("small")]
    assert len(smalls) == 7 and all(text(e).isupper() for e in smalls), [text(e) for e in smalls]
    for e in smalls:
        e.text = e.text.lower()
    k = 0
    for n in pg:
        k += sub(pg[n].body(), CAPS, lambda m: m.group(0) if ROMAN.fullmatch(m.group(0)) else titlecase(m.group(0)))
    left = [m.group(0) for n in pg for m in CAPS.finditer(text(pg[n].body())) if not ROMAN.fullmatch(m.group(0))]
    assert not left, left

    # --- Kant's "§" paragraph numbers, spoken "Paragraph".
    k = 0
    for n in pg:
        b = pg[n].body()
        k += sub(b, r"§§\s*(\d+) and (\d+)", r"Paragraphs \1 and \2")
        for h in pg[n].xpath("//h:h2|//h:h3|//h:p[@class='center']"):
            k += sub(h, r"(\S)\.?\s+§\s*(\d+)\.?\s*$", r"\1. Paragraph \2.")  # "... in General § 4"
            k += sub(h, r"^(\s*)§\s*(\d+)\.?(\s*)$", r"\1Paragraph \2.\3")   # "§ 7" on its own
            k += sub(h, r"^(\s*)§\s*(\d+)\. ", r"\1Paragraph \2. ")          # "§ 2. Metaphysical ..."
        k += sub(b, r"§\s*(\d+)", r"Paragraph \1")                           # "(see § 3.)"
        assert "§" not in text(b), (n, re.findall(".{30}§.{30}", text(b)))

    # --- à priori, æ.
    k = 0
    for n in pg:
        b = pg[n].body()
        k += sub(b, r"à(\s+)(priori|posteriori)", r"a\1\2") + sub(b, r"À(\s+)priori", r"A\1priori")
        k += sub(b, "æ", "ae") + sub(b, "Æ", "Ae")
        assert not re.search("[àÀæÆ]", text(b)), (n, re.findall(".{20}[àÀæÆ].{20}", text(b)))

    # --- Chapter titles.
    toc = [t for _, t in book.toc_titles()]
    assert set(toc) == set(TITLES), (set(toc) ^ set(TITLES))
    book.retitle(lambda t: TITLES[t])

    book.set_meta(title="The Critique of Pure Reason", author="Immanuel Kant")
