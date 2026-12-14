"""The Expression of the Emotions in Man and Animals — Charles Darwin
(D. Appleton and Company, New York, 1899 reprint; Project Gutenberg #1227) — cleaning rules.

Spine: h-0 (PG header, title page, CONTENTS, list of ILLUSTRATIONS, Darwin's N.B. on the heliotype
plates, DETAILED CONTENTS with every chapter synopsis), h-1 (half-title "ON THE EXPRESSION OF THE
EMOTIONS IN MAN AND ANIMALS." and the INTRODUCTION), h-2 ... h-15 (Chapters I-XIV), h-16 (all
the footnotes), h-17 (PG licence).

What this does (see POLICY.md):
  * Opening: drops page h-0 (PG header; title page "THE EXPRESSION OF THE EMOTIONS IN MAN AND
    ANIMALS / By Charles Darwin / With Photographic And Other Illustrations / New York / D.
    Appleton And Company / 1899"; the CONTENTS and the list of ILLUSTRATIONS with page numbers;
    Darwin's note "N.B.—Several of the figures in these seven Heliotype Plates have been
    reproduced from photographs..." about how the plates were made; the DETAILED CONTENTS, which
    only repeats the chapter synopses that stand at the head of each chapter). The half-title
    "ON THE EXPRESSION OF THE EMOTIONS IN MAN AND ANIMALS." at the top of h-1 is removed with its
    TOC entry. One clean opening paragraph, "The Expression of the Emotions in Man and Animals.
    By Charles Darwin.", now opens the Introduction chapter (inserted at the start of the
    Introduction's TOC target, div pgepubid00004).
  * Drops page h-16 (FOOTNOTES: 303 notes, about 9,900 words, almost all references to
    Duchenne, Gratiolet, Bell, Piderit and travellers, with some short anecdotes) and h-17 (PG
    licence). Maniac never read the notes, but they go from the spine and the TOC. All 303 note
    markers "[n]" (links to h-16) are removed from the text; 129 of them were being read aloud:
    108 inline ("Indians of South America,[1002]") and 21 where Maniac split a paragraph after
    the full stop before the marker ("¶ 1201] On the other hand...").
  * Four transcriber captions "{illust. caption = FIG. 4.—Small dog watching a cat on a
    table...}" (ch. I), "FIG. 12—Hen driving away a dog..." and "FIG. 13.—Swan driving away an
    intruder..." (ch. IV), "FIG. 14.—Head of snarling Dog..." (ch. V) are deleted (only the last,
    which lacks its closing brace, was being read); the images themselves have only alt text,
    which is not read.
  * Two section labels end "&c" inside the italics, with the full stop outside, so the generic
    rule missed them: "Love, tender feelings, &c.—" (ch. VIII) and "...Pride, Humility, &c.—"
    (ch. XI) -> "et cetera.—".
  * Page and section citations in the running text are cut: Introduction "(p. 65)", "(p. 37)",
    "(p. 212)", "(s. 25)", "(s. 26.)", "(s. 101)", "(s. 103)"; ch. IV "fig. 9 (p. 58)" -> "fig.
    9"; ch. VI "ought to refer to p. 24, and look at the woodcuts" -> "ought to look at the
    woodcuts"; act-and-scene and book-and-stanza references after quotations: "—Hen. VIII., act
    iii, sc. 2." -> "—Henry VIII." (ch. I), "The Chase, book i." -> "The Chase." (ch. V),
    "Worsley’s Translation of the Odyssey, Book xvi. st. 27." -> "Worsley’s translation of the
    Odyssey, Book XVI." and "—Book xxiii. st. 27." -> "—Book XXIII." (ch. VIII), "Henry V., act
    iii. sc. 1." -> "Henry V." (ch. X), "Merchant of Venice, act i. sc. 3." -> "Merchant of
    Venice." (ch. XI), "(‘King John,’ act iv. scene ii.)" -> "(‘King John.’)", "(‘Winter’s
    Tale,’ act v. scene ii.)" -> "(‘Winter’s Tale.’)", " (Job iv. 13)" (ch. XII), "(chap. vi.
    15)" after Jeremiah, "(ch. ix. 6)" after Ezra, "(ch. I. 6)" after Isaiah, "(Epist. xi. 5)"
    after Seneca, "(‘Saturnalia,’ B. vii. C. 11)" -> "(‘Saturnalia’)", "(‘Titus Andronicus,’ act
    ii, sc. 5)" -> "(‘Titus Andronicus’)", "Romeo (act ii. sc. 2):—" -> "Romeo:—" (ch. XIII),
    "Hamlet, act ii. sc. 2." -> "Hamlet." (ch. XIV).
  * Ch. XIII: two paragraphs that are really Darwin's footnote (PG set notes 1335-1339 into the
    body) are kept, as they are his own prose, but their references are cut: the opening "See
    Gratiolet on this subject, De la Phys. p. 287." and ", 1852, p. 95" after Braid's ‘Magic,
    Hypnotism,’ et cetera (with a comma added before "analogous cases").
  * Greek: "the Greek mh" (ch. XI, the transliterated μή printed in Latin letters) -> "the Greek me".
  * All-caps emphasis in sentence case: "INVENTED", "GENTLY, GENTLY" (ch. II), "MUST ... MUST"
    (ch. III), "NOT run down" (ch. VI), "GENERAL PARALYSIS OF THE INSANE" (ch. VIII), "MUDDLED",
    "SPECIALLY" (ch. XIII).
  * Abbreviations: "(i.e. to compress" -> "(that is, to compress" (ch. I); "“My mouth cleaves to
    me,” i. e. to my hands" -> "that is, to my hands" (ch. XII); "(Pl. VII. fig. 2)" -> "(Plate
    VII. fig. 2)" (ch. XII).
  * Ligatures æ -> ae (7: mammæ; Cebus azaræ x3; Machetes pugnæ; fasciæ x2).
  * OCR and typesetting fixes (each listed in TEXT below), for example: "Professors Donders" ->
    "Professor Donders"; "soucilier (corrigator supercilii)" -> "sourcilier (corrugator
    supercilii)"; "comme polir couvrir" -> "comme pour couvrir"; "ever published it is difficult"
    -> "ever published—it is difficult"; "des organs extérieurs" -> "des organes extérieurs";
    "cliez" -> "chez"; "appeirs" -> "appears"; "to that side when forwards" -> "to that side;
    when forwards"; "subject.’" (stray quote) -> "subject."; "surrounding in muscles" ->
    "surrounding muscles"; "sendments" -> "sentiments"; queries "(4)", "(8)", "(10)", "(14)" ->
    "(4.)" ... like the other fifteen; "travels.——" -> "travels."; "Herde’s" -> "Henle’s"
    (Introduction); "habit?" -> "habit."; "bead" -> "head"; "Reflex actions—Reflex" -> "Reflex
    actions.—Reflex" (ch. I); "be walks" -> "he walks"; "the deal and dumb" -> "the deaf and dumb"
    (ch. II); "mammæ are affected" -> "mammae—are affected"; "nervous system of the body" ->
    "nervous system on the body"; "maybe affected" -> "may be affected"; "the hear," -> "the
    heart," (ch. III); "Laughter maybe" -> "Laughter may be"; "Rengger, states" -> "Rengger
    states"; "Cereopithecus" -> "Cercopithecus" (x3, chs. IV-V); "Otariapusilla" -> "Otaria
    pusilla"; "Trovidonotus" -> "Tropidonotus"; "when“two" -> "when “two" (ch. IV); "howling
    writhing" -> "howling, writhing"; "turning, his head" -> "turning his head"; "the fail" ->
    "the tail"; "fox, When" -> "fox, when"; "the face of main" -> "the face of man"; "affection—It"
    and "Terror—A" -> ".—"; "abetter" -> "a better"; "Alacacus" -> "Macacus"; "Brehin" -> "Brehm"
    (ch. V); "elves" -> "eyes"; "muscles. which" -> "muscles, which"; "these which he saw" ->
    "those which he saw"; "serving relief" -> "serving as a relief" (ch. VI); "Bunnet" ->
    "Bunnett"; "comers" -> "corners" (x8); "cheeked"/"cheek" -> "checked"/"check"; "depressores
    anguili oris" -> "depressores anguli oris"; "eyes at contract" -> "eyes to contract" (ch.
    VII); "farrow" -> "furrow"; "load reiterated" -> "loud reiterated"; "good spirit appears" ->
    "good spirits appears"; "Telemachus Rose" -> "Telemachus rose"; "Rensleigh" -> "Hensleigh";
    "with the hat is by" -> "with the hat, is by" (ch. VIII); "Obstinacy Sulkiness" ->
    "Obstinacy—Sulkiness"; "incessantly: directed" -> "incessantly directed"; "surely reserve" ->
    "surly reserve"; "the month" -> "the mouth"; "disturb, those" -> "disturb those"; "Piderit
    who" -> "Piderit, who" (ch. IX); "save if" -> "save it"; "paces tip and down" -> "paces up and
    down"; "he answered" -> "be answered"; "Kafirs of South America" -> "Kafirs of South Africa"
    (ch. X); "the month" -> "the mouth"; "Colony of Victory" -> "Colony of Victoria"; "Mr. Bridges
    “to spit" -> "Mr. Bridges, “to spit" (ch. XI); "each rocket, was" -> "each rocket was"; "R.
    Brough Smith" -> "R. Brough Smyth" (as later in the chapter); "the checks" -> "the cheeks";
    "in some, cases" -> "in some cases" (ch. XII); "filth century" -> "fifth century";
    "seraolio" -> "seraglio"; "that, others" -> "that others" (ch. XIII); "cheek" -> "check" (x2),
    "compassionate, expression" -> "compassionate expression" (ch. XIV).
  * Chapter titles: "Introduction", "Chapter I: General Principles of Expression", "Chapter II:
    General Principles of Expression (Continued)", ... "Chapter XIV: Concluding Remarks and
    Summary" (the book's own headings, title-cased; the dashes between topics become commas, and
    "Pride, etc." in ch. XI becomes "Pride"). The in-text h2 headings (read as "CHAPTER I." and
    "GENERAL PRINCIPLES OF EXPRESSION." before) are set to the same wording.
  Kept on purpose: Darwin's chapter synopses (the dash-separated topic lists under each heading);
  his references to the woodcuts and plates in the running text ("see fig. 14", "Plate II. fig.
  2", "letter K in figs. 1 and 2"), which are his own words; his numbered queries (1.)-(16.); his
  section labels ("Admiration.—", "Fear, Terror.—"); French, German and Latin quotations; and
  "Shakspeare"/"Shakespeare" as printed.
"""
import re
from lxml import etree
from epubtools import XHTML, local, remove, set_text, sub, text

OPENING = "The Expression of the Emotions in Man and Animals. By Charles Darwin."
PFX = "8774514907906023728_1227-h-"

CHAPTERS = [   # (page, numeral, heading as printed (= TOC entry), title)
    (2, "I", "CHAPTER I. GENERAL PRINCIPLES OF EXPRESSION.", "General Principles of Expression"),
    (3, "II", "CHAPTER II. GENERAL PRINCIPLES OF EXPRESSION—continued.",
     "General Principles of Expression (Continued)"),
    (4, "III", "CHAPTER III. GENERAL PRINCIPLES OF EXPRESSION—concluded.",
     "General Principles of Expression (Concluded)"),
    (5, "IV", "CHAPTER IV. MEANS OF EXPRESSION IN ANIMALS.", "Means of Expression in Animals"),
    (6, "V", "CHAPTER V. SPECIAL EXPRESSIONS OF ANIMALS.", "Special Expressions of Animals"),
    (7, "VI", "CHAPTER VI. SPECIAL EXPRESSIONS OF MAN: SUFFERING AND WEEPING.",
     "Special Expressions of Man: Suffering and Weeping"),
    (8, "VII", "CHAPTER VII. LOW SPIRITS, ANXIETY, GRIEF, DEJECTION, DESPAIR.",
     "Low Spirits, Anxiety, Grief, Dejection, Despair"),
    (9, "VIII", "CHAPTER VIII. JOY, HIGH SPIRITS, LOVE, TENDER FEELINGS, DEVOTION.",
     "Joy, High Spirits, Love, Tender Feelings, Devotion"),
    (10, "IX", "CHAPTER IX. REFLECTION—MEDITATION-ILL-TEMPER—SULKINESS—DETERMINATION.",
     "Reflection, Meditation, Ill-temper, Sulkiness, Determination"),
    (11, "X", "CHAPTER X. HATRED AND ANGER.", "Hatred and Anger"),
    (12, "XI", "CHAPTER XI. DISDAIN—CONTEMPT—DISGUST-GUILT—PRIDE, ETC.—HELPLESSNESS—PATIENCE—"
               "AFFIRMATION AND NEGATION.",
     "Disdain, Contempt, Disgust, Guilt, Pride, Helplessness, Patience, Affirmation and Negation"),
    (13, "XII", "CHAPTER XII. SURPRISE—ASTONISHMENT—FEAR—HORROR.", "Surprise, Astonishment, Fear, Horror"),
    (14, "XIII", "CHAPTER XIII. SELF-ATTENTION—SHAME—SHYNESS—MODESTY: BLUSHING.",
     "Self-attention, Shame, Shyness, Modesty: Blushing"),
    (15, "XIV", "CHAPTER XIV. CONCLUDING REMARKS AND SUMMARY.", "Concluding Remarks and Summary"),
]
HALF_TITLE = "ON THE EXPRESSION OF THE EMOTIONS IN MAN AND ANIMALS."

# (page, pattern, replacement, expected count) on text nodes, after the note markers are gone;
# spaces in patterns match any whitespace; re.M, so ^ also matches at a line start in a node
TEXT = [
    # ---- Introduction
    (1, r"Professors Donders of Utrecht", "Professor Donders of Utrecht", 1),
    (1, r"^soucilier$", "sourcilier", 1),                       # <i>soucilier</i>
    (1, r"^corrigator supercilii$", "corrugator supercilii", 1),
    (1, r"comme polir couvrir", "comme pour couvrir", 1),
    (1, r"the best I believe ever published it is difficult", "the best I believe ever published—it is difficult", 1),
    (1, r"des organs extérieurs", "des organes extérieurs", 1),
    (1, r"Et cliez les joueurs", "Et chez les joueurs", 1),
    (1, r"as it appeirs to me", "as it appears to me", 1),
    (1, r"pushed it to that side when forwards", "pushed it to that side; when forwards", 1),
    (1, r"in a single sentence \(p\. 65\), is as follows", "in a single sentence, is as follows", 1),
    (1, r"his remarks \(p\. 37\), taken", "his remarks, taken", 1),
    (1, r"Gratiolet gives \(p\. 212\) the following", "Gratiolet gives the following", 1),
    (1, r"movements\.” \(s\. 25\) Again,", "movements.” Again,", 1),
    (1, r"organs of sense\.” \(s\. 26\.\) If", "organs of sense.” If", 1),
    (1, r"have said \(s\. 101\) that", "have said that", 1),
    (1, r"with infants \(s\. 103\) the tears", "with infants the tears", 1),
    (1, r"the surrounding in muscles", "the surrounding muscles", 1),
    (1, r"throwing light on our subject\.’", "throwing light on our subject.", 1),
    (1, r"dilated eyes and nostrils in growls", "dilated eyes and nostrils, in growls", 1),
    (1, r"ses sendments", "ses sentiments", 1),
    (1, r"Thirdly Dr\. Duchenne", "Thirdly, Dr. Duchenne", 1),
    (1, r"^\((4|8|10|14)\) ", r"(\1.) ", 4),
    (1, r"all the races, of mankind", "all the races of mankind", 1),
    (1, r"books of travels\.——", "books of travels.", 1),
    (1, r"Mr\. Washington Matthews Assistant-Surgeon", "Mr. Washington Matthews, Assistant-Surgeon", 1),
    (1, r"from Herde’s well-known", "from Henle’s well-known", 1),
    # ---- Chapter I
    (2, r"^Hen\. VIII$", "Henry VIII", 1),                      # <i>Hen. VIII</i>., act iii, sc. 2.
    (2, r"^\., act iii, sc\. 2\.", ".", 1),
    (2, r"^—Reflex actions, in the strict", ".—Reflex actions, in the strict", 1),
    (2, r"actions which have arisen through habit\?", "actions which have arisen through habit.", 1),
    (2, r"always lowers its bead", "always lowers its head", 1),
    (2, r"^i\.e\.$", "that is,", 1),                            # (<i>i.e.</i> to compress
    # ---- Chapter II
    (3, r"hostile frame of mind be walks upright", "hostile frame of mind he walks upright", 1),
    (3, r"the word INVENTED can", "the word invented can", 1),
    (3, r"I say GENTLY, GENTLY,", "I say gently, gently,", 1),
    (3, r"used by the deal and dumb", "used by the deaf and dumb", 1),
    # ---- Chapter III
    (4, r"kidneys, or mammæ are affected", "kidneys, or mammae—are affected", 1),
    (4, r"excited nervous system of the body, is combined", "excited nervous system on the body, is combined", 1),
    (4, r"nervous system maybe affected", "nervous system may be affected", 1),
    (4, r"MUST expend itself in some direction—MUST generate", "must expend itself in some direction—must generate", 1),
    (4, r"Exertion stimulates the hear, and", "Exertion stimulates the heart, and", 1),
    # ---- Chapter IV
    (5, r"Laughter maybe either", "Laughter may be either", 1),
    (5, r"what it means! Rengger, states", "what it means! Rengger states", 1),
    (5, r"Cereopithecus", "Cercopithecus", 2),
    (5, r"Otariapusilla", "Otaria pusilla", 1),
    (5, r"Trovidonotus", "Tropidonotus", 1),
    (5, r"as before illustrated in fig\. 9 \(p\. 58\)\.", "as before illustrated in fig. 9.", 1),
    (5, r"He says, when“two", "He says, when “two", 1),
    # ---- Chapter V
    (6, r"^, book i\.", ".", 1),                                # <i>The Chase</i>, book i.
    (6, r"by howling writhing,", "by howling, writhing,", 1),
    (6, r"turning, his head to one side", "turning his head to one side", 1),
    (6, r"tucking in of the fail", "tucking in of the tail", 1),
    (6, r"English fox, When caressed", "English fox, when caressed", 1),
    (6, r"the face of main,", "the face of man,", 1),
    (6, r"^—It is not possible", ".—It is not possible", 1),    # <i>Pleasure, joy, affection</i>—It
    (6, r"^—A living fresh-water", ".—A living fresh-water", 1),  # <i>Astonishment, Terror</i>—A
    (6, r"to get abetter view", "to get a better view", 1),
    (6, r"Alacacus", "Macacus", 1),
    (6, r"Cereopithecus", "Cercopithecus", 1),
    (6, r"observed by Brehin", "observed by Brehm", 1),
    # ---- Chapter VI
    (7, r"the muscles round the elves", "the muscles round the eyes", 1),
    (7, r"ought to refer to p\. 24, and look at the woodcuts", "ought to look at the woodcuts", 1),
    (7, r"the various muscles\. which with young children", "the various muscles, which with young children", 1),
    (7, r"the tears did NOT run down", "the tears did not run down", 1),
    (7, r"in describing these which he saw", "in describing those which he saw", 1),
    (7, r"any great exertion serving relief", "any great exertion serving as a relief", 1),
    # ---- Chapter VII
    (8, r"Mr\. Bunnet informs", "Mr. Bunnett informs", 1),
    (8, r"\bcomers\b", "corners", 8),
    (8, r"being partially cheeked by", "being partially checked by", 1),
    (8, r"they would cheek the contraction", "they would check the contraction", 1),
    (8, r"^depressores anguili oris$", "depressores anguli oris", 1),
    (8, r"muscles round the eyes at contract", "muscles round the eyes to contract", 1),
    # ---- Chapter VIII
    (9, r"the naso-labial farrow", "the naso-labial furrow", 1),
    (9, r"GENERAL PARALYSIS OF THE INSANE", "general paralysis of the insane", 1),
    (9, r"uttering load reiterated sounds", "uttering loud reiterated sounds", 1),
    (9, r"the expression of good spirit appears", "the expression of good spirits appears", 1),
    (9, r"“Telemachus Rose, and clung", "“Telemachus rose, and clung", 1),
    (9, r"^Worsley’s Translation of the Odyssey$", "Worsley’s translation of the Odyssey", 1),
    (9, r"^, Book xvi\. st\. 27\.", ", Book XVI.", 1),
    (9, r"—Book xxiii\. st\. 27\.", "—Book XXIII.", 1),
    (9, r"^Love, tender feelings, &c$", "Love, tender feelings, et cetera", 1),   # <i>...&c</i>.—
    (9, r"Mr\. Rensleigh Wedgwood", "Mr. Hensleigh Wedgwood", 1),
    (9, r"the little girl, with the hat is by", "the little girl, with the hat, is by", 1),
    # ---- Chapter IX
    (10, r"Obstinacy Sulkiness and pouting", "Obstinacy—Sulkiness and pouting", 1),
    (10, r"incessantly: directed", "incessantly directed", 1),
    (10, r"“surely reserve\.”", "“surly reserve.”", 1),
    (10, r"the shape of the month wholly changes", "the shape of the mouth wholly changes", 1),
    (10, r"may not disturb, those of his arms", "may not disturb those of his arms", 1),
    (10, r"Dr\. Piderit who has published", "Dr. Piderit, who has published", 1),
    # ---- Chapter X
    (11, r"desire to save if; yet", "desire to save it; yet", 1),
    (11, r"paces tip and down", "paces up and down", 1),
    (11, r"he answered in the affirmative", "be answered in the affirmative", 1),
    (11, r"Kafirs of South America", "Kafirs of South Africa", 1),
    (11, r"^\., act iii\. sc\. 1\.", ".", 1),                  # <i>Henry V</i>., act iii. sc. 1.
    # ---- Chapter XI
    (12, r"^, act i\. sc\. 3\.", ".", 1),                      # <i>Merchant of Venice</i>, act i. sc. 3.
    (12, r"Pride, Humility, &c$", "Pride, Humility, et cetera", 1),        # <i>Jealousy, ... &c</i>.—
    (12, r"the Greek mh in the same sense", "the Greek me in the same sense", 1),
    (12, r"movements round the month identical", "movements round the mouth identical", 1),
    (12, r"Colony of Victory", "Colony of Victoria", 1),
    (12, r"according to Mr\. Bridges “to spit", "according to Mr. Bridges, “to spit", 1),
    # ---- Chapter XII
    (13, r"\(‘King John,’ act iv\. scene ii\.\)", "(‘King John.’)", 1),
    (13, r"\(‘Winter’s Tale,’ act v\. scene ii\.\)", "(‘Winter’s Tale.’)", 1),
    (13, r"more pure than his Maker\?” \(Job iv\. 13\)", "more pure than his Maker?”", 1),
    (13, r"as each rocket, was let off", "as each rocket was let off", 1),
    (13, r"Mr\. R\. Brough Smith informs", "Mr. R. Brough Smyth informs", 1),
    (13, r"cleaves to me,” i\. e\. to my hands", "cleaves to me,” that is, to my hands", 1),
    (13, r"the lower parts of the checks", "the lower parts of the cheeks", 1),
    (13, r"is in some, cases almost", "is in some cases almost", 1),
    (13, r"\(Pl\. VII\. fig\. 2\)", "(Plate VII. fig. 2)", 1),
    # ---- Chapter XIII
    (14, r"Book of Jeremiah \(chap\. vi\. 15\),", "Book of Jeremiah,", 1),
    (14, r"Ezra cries out \(ch\. ix\. 6\),", "Ezra cries out,", 1),
    (14, r"In Isaiah \(ch\. I\. 6\) we", "In Isaiah we", 1),
    (14, r"Seneca remarks \(Epist\. xi\. 5\) “that", "Seneca remarks “that", 1),
    (14, r"lived in the filth century \(‘Saturnalia,’ B\. vii\. C\. 11\),",
         "lived in the fifth century (‘Saturnalia’),", 1),
    (14, r"Marcus \(‘Titus Andronicus,’ act ii, sc\. 5\) say", "Marcus (‘Titus Andronicus’) say", 1),
    (14, r"say to Romeo \(act ii\. sc\. 2\):—", "say to Romeo:—", 1),
    (14, r"she grew MUDDLED\.", "she grew muddled.", 1),
    (14, r"blushing was SPECIALLY designed", "blushing was specially designed", 1),
    (14, r"in the seraolio of the Sultan", "in the seraglio of the Sultan", 1),
    (14, r"^See Gratiolet on this subject, De la Phys\. p\. 287\. Dr\. J\. Crichton Browne,",
         "Dr. J. Crichton Browne,", 1),
    (14, r"Hypnotism,’ et cetera, 1852, p\. 95, and in his other works analogous cases",
         "Hypnotism,’ et cetera, and in his other works, analogous cases", 1),
    (14, r"believe that, others are blaming", "believe that others are blaming", 1),
    # ---- Chapter XIV
    (15, r"the endeavour to cheek or prevent", "the endeavour to check or prevent", 1),
    (15, r"or to cheek it after it has come", "or to check it after it has come", 1),
    (15, r"a compassionate, expression and tone", "a compassionate expression and tone", 1),
    (15, r"^, act ii\. sc\. 2\.", ".", 1),                     # <i>Hamlet</i>, act ii. sc. 2.
]
LIGATURES = {"æ": "ae", "Æ": "Ae"}
TOTAL_LIGATURES = 6       # mammæ is handled in TEXT; Cebus azaræ x3, Machetes pugnæ, fasciæ x2
NOTE_MARKERS = 303
CAPTIONS = 4


def ws(pattern):
    return pattern.replace(" ", r"\s+")


def one_id(page, i):
    r = page.xpath(f"//*[@id='{i}']")
    assert len(r) == 1, f"id {i!r}: found {len(r)}"
    return r[0]


def new_title(t):
    t = re.sub(r"\s+", " ", t or "").strip()
    if t == HALF_TITLE:
        return None                                    # half-title: removed from the text too
    if t == "INTRODUCTION.":
        return "Introduction"
    for _, num, printed, title in CHAPTERS:
        if t == printed:
            return f"Chapter {num}: {title}"
    if t == "Introduction" or re.fullmatch(r"Chapter [IVX]+: .+", t):
        return t                                       # already renamed
    raise AssertionError(f"unexpected TOC entry {t!r}")


def fix(book):
    pg = {n: book.page(f"{PFX}{n}.htm.") for n in range(0, 18)}

    # ---------- Footnote markers ----------
    n_markers = 0
    for n in range(1, 16):
        for a in pg[n].xpath("//h:a[contains(@href,'-h-16.htm')]"):
            assert re.fullmatch(r"\[\d+\]", text(a)) and (a.get("id") or "").startswith("linknoteref-"), (n, text(a))
            remove(a)
            n_markers += 1
    assert n_markers == NOTE_MARKERS, n_markers

    # ---------- Transcriber's figure captions ----------
    n_caps = 0
    for n in range(1, 16):
        for p in pg[n].all("p"):
            if text(p).startswith("{illust. caption ="):
                remove(p)
                n_caps += 1
    assert n_caps == CAPTIONS, n_caps

    # ---------- Text fixes and citations ----------
    bad = []
    for n, pat, rep, cnt in TEXT:
        got = sub(pg[n].body(), ws(pat), rep, re.M)
        if got != cnt:
            bad.append(f"h-{n} {pat!r}: expected {cnt}, found {got}")
    assert not bad, "\n".join(bad)
    total = 0
    for lig, rep in LIGATURES.items():
        total += sum(sub(pg[n].body(), lig, rep) for n in range(1, 16))
    assert total == TOTAL_LIGATURES, total

    # ---------- Half-title, opening paragraph, Introduction ----------
    half = one_id(pg[1], "pgepubid00003")
    assert text(half) == HALF_TITLE, text(half)
    half.getparent().remove(half)
    intro = one_id(pg[1], "pgepubid00004")             # the Introduction's TOC target
    h2 = intro.xpath("./h:h2", namespaces={"h": XHTML})
    assert len(h2) == 1 and text(h2[0]) == "INTRODUCTION.", [text(h) for h in h2]
    set_text(h2[0], "Introduction")
    op = etree.Element(f"{{{XHTML}}}p")
    op.text = OPENING
    op.tail = "\n"
    intro.insert(0, op)

    # ---------- Chapter headings in the text ----------
    for n, num, printed, title in CHAPTERS:
        h2 = pg[n].all("h2")
        assert len(h2) == 1 and text(h2[0]) == printed, (n, text(h2[0]) if h2 else None)
        set_text(h2[0], f"Chapter {num}: {title}")

    # ---------- Pages dropped: PG header and front matter, footnotes, licence ----------
    front = text(pg[0].body())
    assert front.startswith("The Project Gutenberg eBook of The Expression of the Emotions"), front[:80]
    assert "DETAILED CONTENTS." in front and "N.B.—Several of the figures" in front
    assert front.endswith("The importance of expression—Conclusion"), front[-80:]
    notes = text(pg[16].body())
    assert notes.startswith("FOOTNOTES: 1 (return) [ J. Parsons"), notes[:80]
    assert notes.endswith("insists on the truth of this conclusion.]"), notes[-80:]
    assert text(pg[17].body()).startswith("*** END OF THE PROJECT GUTENBERG EBOOK THE EXPRESSION OF THE EMOTIONS")
    for n in (0, 16, 17):
        book.drop_page(f"{PFX}{n}.htm.")
    book.retitle(new_title)
    book.set_meta(title="The Expression of the Emotions in Man and Animals", author="Charles Darwin")
