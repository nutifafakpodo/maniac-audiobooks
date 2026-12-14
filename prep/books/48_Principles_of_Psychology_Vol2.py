"""The Principles of Psychology, Volume Two — William James (Henry Holt, 1890; 1918 printing;
Project Gutenberg #57634) — cleaning rules.

Spine: h-0 (PG header, title page and imprint, CONTENTS, half-title, Chapter XVII ...), h-1 ... h-11
(to Chapter XXVIII and "THE END."), h-12 (INDEX), h-13 (PG licence).

The steps are those of Volume One: this module loads 48_Principles_of_Psychology_Vol1.py and calls
its run() with the Volume Two tables below. What this does (see POLICY.md and the Volume One
docstring for the shared steps):
  * Opening: the PG header, title page ("... IN TWO VOLUMES VOL II.", imprint, 1918), CONTENTS
    (synopses with page numbers, read before as a chapter) and half-title "PSYCHOLOGY." are cut; one
    paragraph "The Principles of Psychology, Volume Two. By William James." opens Chapter XVII and takes
    its TOC anchor. At the end "THE END.", the INDEX (about 1,500 entries, read before as some 1,600
    paragraphs) and the PG licence page go.
  * Footnotes (576): every marker goes. 300 notes (VOL2["drop"]) that are references, cross-
    references or reading lists are deleted; the other 276, James's own discussion, are kept as
    plain paragraphs after the paragraph that cites them. 15 lose a leading or trailing bare
    reference (VOL2["trim"]; among them note 1's closing "Compare the article by Meinong ... xii. 324.",
    note 301's "Critique of Pure Reason, trans. Müller, ii. 515-17." and note 443's "Cf. Souriau in Rev.
    Philosophique, xxii. 454.—"). Note 318's first paragraph opens with a reading list headed
    "Literature." (Hume ... Pikler, "(London, 1890).—") and ends with "On Belief and Conduct see an
    article by Leslie Stephen, Fortnightly Review, July 1888."; both are cut by edits, and James's
    discussion between them ("Mill says that we believe present sensations ... sensations force
    attention from us.") is kept. The end of Chapter XXVII's text, which only points to the deleted Hypnotism
    bibliography note ("The recent literature of the subject is quite voluminous ... A complete
    bibliography has been published by M. Dessoir."), is deleted.
  * Citations: 61 exact edits (VOL2["edits"]) and 214 parenthesised references (VOL2["cites"]) are
    deleted or shortened, as in Volume One. Among the edits, reading lists that stayed inside kept
    notes: Darwin/Romanes/Lindsay/Semper on instinct, Tuke and Braid on voluntary control of the heart,
    Bain/Mercier/Stanley/Read on classifying the emotions ("In vol. ix. p. 421 there is also an
    article by the lamented Edmund Gurney" -> "In Mind there is also an article ..."), Riehl and
    Uphues on space, the Revue Philosophique reference after Lombroso and Ottolenghi, the publication
    history of Binet's experiments, "J. Le Conte's Sight in the Internat. Scient. Series, p. 198
    ff." -> "J. Le Conte's Sight.", and the T. H. Green quotation's "(Prolegomena to Ethics, §§ 46,
    50.)—I have expressed myself ... in Mind, x. 27 ff." -> "I have expressed myself ... in Mind."
    (the source had no space after the closing quotation mark), note 70's opening references
    ("Studien über Sprachvorstellungen, 28, 31, etc. Cf. pp. 49-50, etc. Against Stricker, see Stumpf
    ... xx. 617."), and "[cf. Cudworth, note 10, as to knowledge being conquering]" -> "[compare
    Cudworth, as to ...]" (James's note 10, quoting Cudworth, is kept but its number is not heard).
    Spoken forms as in Volume One.
  * Run-in headings that end the sentence before them (VOL2["runin_end"], as in Volume One): "... if
    we devote a few pages to the intellectual contrast between brute and man." and "... there is a
    mental structure which expresses itself in aesthetic and moral principles."; the headings stay.
  * Tables: Fechner's two-column comparison of after-images and imagination-images (note 55) is
    read column by column, one paragraph each; Clouston's two-column list of delusions in melancholy
    patients (note 122) is joined onto "There were delusions of". Figures and their legends go.
  * Greek: "a θαῦμα" -> "a thauma". OCR: "Stepano, ff. reports" -> "Stepanoff reports"; doubled
    comma "becomes blurred,, sets". James's cross-references to the first volume, "Vol. I", are
    spelled "Volume One" (six places).
  * Chapter titles: "Chapter XVII: Sensation" ... "Chapter XXVIII: Necessary Truths and the Effects
    of Experience" (12 chapters) and 101 section headings in title case without trailing stops
    ("THE LAW OF CONTRAST." -> "The Law of Contrast", "ÆSTHETIC AND MORAL PRINCIPLES." -> "Aesthetic
    and Moral Principles"). TOC entries the source built from two headings are mapped to the first
    (VOL2["toc_extra"]); title-page, CONTENTS, half-title, "THE END.", INDEX and licence entries go.
  * Book metadata: title "The Principles of Psychology, Volume Two", author William James.
"""
import importlib.util, os

_spec = importlib.util.spec_from_file_location(
    "james_psychology_vol1_rules",
    os.path.join(os.path.dirname(os.path.abspath(__file__)), "48_Principles_of_Psychology_Vol1.py"))
_vol1 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_vol1)
P, cut, one, text, set_text, remove = _vol1.P, _vol1.cut, _vol1.one, _vol1.text, _vol1.set_text, _vol1.remove

VOL2 = {
    "pfx": "3911607612596989095_57634-h-",
    "pages": range(0, 13),           # h-0 .. h-12 (h-13 is the PG licence)
    "licence": 13,
    "title": "The Principles of Psychology, Volume Two",
    "opening": "The Principles of Psychology, Volume Two. By William James.",
    "notes": 576,
    "drop": {
        2, 3, 7, 8, 11, 18, 19, 20, 21, 22, 24, 25, 26, 27, 28, 29, 30, 33, 34, 35, 36, 37, 39, 42,
        43, 45, 51, 52, 53, 54, 57, 59, 61, 64, 65, 66, 68, 69, 72, 73, 74, 76, 77, 80, 81, 82, 84,
        85, 87, 88, 95, 96, 97, 99, 100, 102, 103, 104, 105, 106, 108, 111, 112, 113, 114, 116, 118,
        120, 123, 126, 127, 131, 135, 136, 137, 138, 139, 140, 143, 144, 145, 146, 147, 148, 152, 159,
        160, 162, 166, 170, 173, 174, 175, 178, 182, 184, 185, 190, 191, 192, 193, 197, 198, 199,
        202, 203, 206, 207, 208, 214, 219, 223, 224, 225, 227, 229, 230, 233, 235, 236, 237, 238,
        239, 240, 241, 243, 244, 245, 248, 251, 252, 256, 258, 260, 261, 262, 263, 264, 265, 266,
        267, 269, 270, 271, 272, 273, 274, 275, 276, 277, 278, 280, 281, 282, 283, 284, 286, 287,
        289, 291, 292, 299, 300, 305, 306, 307, 308, 310, 311, 313, 314, 315, 319, 321, 322, 323,
        324, 325, 331, 333, 334, 341, 342, 343, 345, 346, 347, 348, 349, 350, 351, 352, 353, 354,
        356, 358, 359, 360, 361, 363, 365, 366, 367, 368, 370, 371, 372, 373, 378, 379, 383, 385,
        387, 388, 395, 396, 398, 399, 400, 402, 403, 405, 407, 408, 411, 413, 414, 415, 417, 420,
        422, 424, 428, 429, 430, 432, 433, 434, 435, 440, 441, 445, 446, 449, 451, 454, 455, 457,
        458, 465, 466, 472, 473, 474, 475, 476, 477, 478, 481, 482, 483, 484, 485, 486, 487, 489,
        494, 496, 497, 498, 499, 503, 504, 506, 507, 510, 525, 530, 535, 538, 543, 544, 546, 547,
        549, 550, 553, 556, 558, 562, 565, 566, 567, 568, 570, 572, 573, 574, 575, 576,
    },
    "trim": {
        32: ("Physiol. Psych., i. 351, 458-60. ", ""),
        124: ("See Proceedings of Soc. for Psych. Research, Dec. 1889, pp. 7, 183. ", ""),
        200: ("Volkmann, op. cit. p. 189. ", ""),
        204: ("Ibid. p. 497. ", " Ibid. p. 541."),
        212: ("Physiol. Optik, p. 438. ", ""),
        226: ("Physiol. Optik, 649-664. ", " Arch. f. (Anat. u.) Physiol. (1878), p. 322."),
        303: ("Griesinger, Mental Diseases, §§ 50, 98. ", ""),
        384: ("Cf. Flint, Mind, vol. i. pp. 330-383; Sully, ibid. p. 567. ", ""),
        410: ("Op. cit. p. 73.—", ""),
        460: ("", " See Vol. I. p. 65."),
        462: ("Bowditch and Southard in Journal of Physiology, vol. iii. No. 3. ", ""),
        480: ("Emotion and Will, p. 352. ", ""),
        1: ("", " Compare the article by Meinong in the Vierteljahrschrift für wiss. Phil., xii. 324."),
        301: ("Critique of Pure Reason, trans. Müller, ii. 515-17. ", ""),
        443: ("Cf. Souriau in Rev. Philosophique, xxii. 454.—", ""),
    },
    "drop_paras": {},
    # Run-in headings that end the sentence before them (see VOL1["runin_end"])
    "runin_end": [
        ("THE INTELLECTUAL CONTRAST BETWEEN BRUTE AND MAN.", "if we devote a few pages to",
         "the intellectual contrast between brute and man."),
        ("ÆSTHETIC AND MORAL PRINCIPLES.", "there is a mental structure which expresses itself in",
         "aesthetic and moral principles."),
    ],
    "tables": [
        # Note 55: Fechner's two columns, each read as one paragraph
        (1, "After Images.Imagination-images.", "columns"),
        # Note 122: Clouston's list of delusions, two columns, continues "There were delusions of"
        (3, "general persecution;", "append-columns"),
    ],
    "chapters": {
        "SENSATION.": "Chapter XVII: Sensation",
        "IMAGINATION.": "Chapter XVIII: Imagination",
        "THE PERCEPTION OF 'THINGS.'": "Chapter XIX: The Perception of 'Things'",
        "THE PERCEPTION OF SPACE.": "Chapter XX: The Perception of Space",
        "THE PERCEPTION OF REALITY.": "Chapter XXI: The Perception of Reality",
        "REASONING.": "Chapter XXII: Reasoning",
        "THE PRODUCTION OF MOVEMENT.": "Chapter XXIII: The Production of Movement",
        "INSTINCT.": "Chapter XXIV: Instinct",
        "THE EMOTIONS.": "Chapter XXV: The Emotions",
        "WILL.": "Chapter XXVI: Will",
        "HYPNOTISM.": "Chapter XXVII: Hypnotism",
        "NECESSARY TRUTHS AND THE EFFECTS OF EXPERIENCE.":
            "Chapter XXVIII: Necessary Truths and the Effects of Experience",
    },
    "sections": {
        "SENSATION AND PERCEPTION DISTINGUISHED.": "Sensation and Perception Distinguished",
        "THE COGNITIVE FUNCTION OF SENSATION.": "The Cognitive Function of Sensation",
        '"THE RELATIVITY OF KNOWLEDGE."': '"The Relativity of Knowledge"',
        "THE LAW OF CONTRAST.": "The Law of Contrast",
        "THE 'ECCENTRIC PROJECTION' OF SENSATIONS.": "The 'Eccentric Projection' of Sensations",
        "OUR IMAGES ARE USUALLY VAGUE.": "Our Images Are Usually Vague",
        "Are Vague Images 'Abstract Ideas'?": "Are Vague Images 'Abstract Ideas'?",
        "INDIVIDUALS DIFFER IN IMAGINATION.": "Individuals Differ in Imagination",
        "THE NEURAL PROCESS WHICH UNDERLIES IMAGINATION?": "The Neural Process Which Underlies Imagination?",
        "PERCEPTION AND SENSATION COMPARED.": "Perception and Sensation Compared",
        "PERCEPTION IS OF DEFINITE AND PROBABLE THINGS.": "Perception Is of Definite and Probable Things",
        "ILLUSIONS.": "Illusions",
        "Illusions of the First Type.": "Illusions of the First Type",
        "Illusions of the Second Type.": "Illusions of the Second Type",
        "THE PHYSIOLOGICAL PROCESS IN PERCEPTION.": "The Physiological Process in Perception",
        "'APPERCEPTION.'": "'Apperception'",
        "IS PERCEPTION UNCONSCIOUS INFERENCE?": "Is Perception Unconscious Inference?",
        "HALLUCINATIONS.": "Hallucinations",
        "THE NEURAL PROCESS IN HALLUCINATION.": "The Neural Process in Hallucination",
        "'PERCEPTION-TIME.'": "'Perception-Time'",
        "THE FEELING OF CRUDE EXTENSITY.": "The Feeling of Crude Extensity",
        "THE PERCEPTION OF SPATIAL ORDER.": "The Perception of Spatial Order",
        "Space-relations.": "Space-Relations",
        "The Meaning of Localization.": "The Meaning of Localization",
        "'Local Signs.'": "'Local Signs'",
        "THE CONSTRUCTION OF 'REAL' SPACE.": "The Construction of 'Real' Space",
        "1. The Subdivision of the Original Sense-spaces.": "1. The Subdivision of the Original Sense-Spaces",
        "The Sensation of Motion over Surfaces.": "The Sensation of Motion over Surfaces",
        "2. The Measurement of the sense-spaces against each other.":
            "2. The Measurement of the Sense-Spaces Against Each Other",
        "3. The Summation of the Sense-spaces.": "3. The Summation of the Sense-Spaces",
        "FEELINGS IN JOINTS AND FEELINGS IN MUSCLES.": "Feelings in Joints and Feelings in Muscles",
        "1. Feelings of Movement in Joints.": "1. Feelings of Movement in Joints",
        "2. Feelings of Muscular Contraction.": "2. Feelings of Muscular Contraction",
        "HOW THE BLIND PERCEIVE SPACE.": "How the Blind Perceive Space",
        "VISUAL SPACE.": "Visual Space",
        "The Third Dimension.": "The Third Dimension",
        "Helmholtz and Reid on Sensations.": "Helmholtz and Reid on Sensations",
        "The Theory of Identical Points.": "The Theory of Identical Points",
        "The Projection-Theory.": "The Projection-Theory",
        "Ambiguity of Retinal Impressions.": "Ambiguity of Retinal Impressions",
        "Ambiguous Import of Eye-movements.": "Ambiguous Import of Eye-Movements",
        "The Choice of the Visual Reality.": "The Choice of the Visual Reality",
        "Sensations which we Ignore.": "Sensations Which We Ignore",
        "Sensations which seem Suppressed.": "Sensations Which Seem Suppressed",
        "GENERAL SUMMARY.": "General Summary",
        "HISTORICAL.": "Historical",
        "BELIEF.": "Belief",
        "THE VARIOUS ORDERS OF REALITY.": "The Various Orders of Reality",
        "THE MANY WORLDS.": "The Many Worlds",
        "THE WORLD OF 'PRACTICAL REALITIES.'": "The World of 'Practical Realities'",
        "THE PARAMOUNT REALITY OF SENSATIONS.": "The Paramount Reality of Sensations",
        "THE INFLUENCE OF EMOTION AND ACTIVE IMPULSE ON BELIEF.":
            "The Influence of Emotion and Active Impulse on Belief",
        "BELIEF IN OBJECTS OF THEORY.": "Belief in Objects of Theory",
        "DOUBT.": "Doubt",
        "RELATIONS OF BELIEF AND WILL.": "Relations of Belief and Will",
        "'RECEPTS.'": "'Recepts'",
        "IN REASONING, WE PICK OUT ESSENTIAL QUALITIES.": "In Reasoning, We Pick Out Essential Qualities",
        "WHAT IS MEANT BY A MODE OF CONCEIVING.": "What Is Meant by a Mode of Conceiving",
        "WHAT IS INVOLVED IN GENERAL PROPOSITIONS.": "What Is Involved in General Propositions",
        "THUS, THERE ARE TWO GREAT POINTS IN REASONING:": "Thus, There Are Two Great Points in Reasoning",
        "Sagacity; or the Perception of the Essence.": "Sagacity; or the Perception of the Essence",
        "The Help given by Association by Similarity.": "The Help Given by Association by Similarity",
        "THE INTELLECTUAL CONTRAST BETWEEN BRUTE AND MAN.": "The Intellectual Contrast Between Brute and Man",
        "DIFFERENT ORDERS OF HUMAN GENIUS.": "Different Orders of Human Genius",
        "INSTINCTS NOT ALWAYS BLIND OR INVARIABLE.": "Instincts Not Always Blind or Invariable",
        "TWO PRINCIPLES OF NON-UNIFORMITY IN INSTINCTS.": "Two Principles of Non-Uniformity in Instincts",
        "SPECIAL HUMAN INSTINCTS.": "Special Human Instincts",
        "EMOTION FOLLOWS UPON THE BODILY EXPRESSION IN THE COARSER EMOTIONS AT LEAST.":
            "Emotion Follows upon the Bodily Expression in the Coarser Emotions at Least",
        "DIFFICULTY OF TESTING THE THEORY EXPERIMENTALLY.": "Difficulty of Testing the Theory Experimentally",
        "Objections Considered.": "Objections Considered",
        "THE SUBTLER EMOTIONS.": "The Subtler Emotions",
        "NO SPECIAL BRAIN-CENTRES FOR EMOTION.": "No Special Brain-Centres for Emotion",
        "EMOTIONAL DIFFERENCES BETWEEN INDIVIDUALS.": "Emotional Differences Between Individuals",
        "THE GENESIS OF THE VARIOUS EMOTIONS.": "The Genesis of the Various Emotions",
        "IDEO-MOTOR ACTION.": "Ideo-Motor Action",
        "ACTION AFTER DELIBERATION.": "Action After Deliberation",
        "FIVE TYPES OF DECISION.": "Five Types of Decision",
        "THE FEELING OF EFFORT.": "The Feeling of Effort",
        "THE EXPLOSIVE WILL.": "The Explosive Will",
        "THE OBSTRUCTED WILL.": "The Obstructed Will",
        "PLEASURE AND PAIN AS SPRINGS OF ACTION.": "Pleasure and Pain as Springs of Action",
        "WILL IS A RELATION BETWEEN THE MIND AND ITS 'IDEAS.'": "Will Is a Relation Between the Mind and Its 'Ideas'",
        "THE QUESTION OF 'FREE-WILL.'": "The Question of 'Free-Will'",
        "THE EDUCATION OF THE WILL.": "The Education of the Will",
        "MODES OF OPERATING, AND SUSCEPTIBILITY.": "Modes of Operating, and Susceptibility",
        "THEORIES ABOUT THE HYPNOTIC STATE.": "Theories About the Hypnotic State",
        "THE SYMPTOMS OF THE TRANCE.": "The Symptoms of the Trance",
        "WHAT IS MEANT BY EXPERIENCE?": "What Is Meant by Experience?",
        "TWO MODES OF ORIGIN OF BRAIN STRUCTURE.": "Two Modes of Origin of Brain Structure",
        "THE GENESIS OF THE ELEMENTARY MENTAL CATEGORIES.": "The Genesis of the Elementary Mental Categories",
        "THE GENESIS OF THE NATURAL SCIENCES.": "The Genesis of the Natural Sciences",
        "THE GENESIS OF THE PURE SCIENCES.": "The Genesis of the Pure Sciences",
        "SERIES OF EVEN DIFFERENCE AND MEDIATE COMPARISON.": "Series of Even Difference and Mediate Comparison",
        "CLASSIFICATORY SERIES.": "Classificatory Series",
        "THE LOGIC-SERIES.": "The Logic-Series",
        "MATHEMATICAL RELATIONS.": "Mathematical Relations",
        "CONSCIOUSNESS OF SERIES IS THE BASIS OF RATIONALITY.": "Consciousness of Series Is the Basis of Rationality",
        "METAPHYSICAL AXIOMS.": "Metaphysical Axioms",
        "ÆSTHETIC AND MORAL PRINCIPLES.": "Aesthetic and Moral Principles",
        "SUMMARY OF WHAT PRECEDES.": "Summary of What Precedes",
        "THE ORIGIN OF INSTINCTS.": "The Origin of Instincts",
    },
    "toc_extra": {
        "THE PERCEPTION OF 'THINGS.' PERCEPTION AND SENSATION COMPARED.": "Chapter XIX: The Perception of 'Things'",
        "THE PERCEPTION OF SPACE. THE FEELING OF CRUDE EXTENSITY.": "Chapter XX: The Perception of Space",
        "FEELINGS IN JOINTS AND FEELINGS IN MUSCLES. 1. Feelings of Movement in Joints.":
            "Feelings in Joints and Feelings in Muscles",
        "THE PERCEPTION OF REALITY. BELIEF.": "Chapter XXI: The Perception of Reality",
        "HYPNOTISM. MODES OF OPERATING, AND SUSCEPTIBILITY.": "Chapter XXVII: Hypnotism",
    },
    "toc_drop": {"THE PRINCIPLES OF PSYCHOLOGY", "WILLIAM JAMES", "PROFESSOR OF PSYCHOLOGY IN HARVARD UNIVERSITY",
                 "IN TWO VOLUMES VOL II.", "CONTENTS.", "PSYCHOLOGY.", "THE END.", "INDEX."},
}


# Citations in the running text and in the kept notes. EDITS are applied first: (old, new), where new ""
# deletes old with the space before it. CITES are parenthesised references deleted with the space before
# them (bare page references, "(see Fig. 4)", "(Pflüger's Archiv, vol. 35, p. 137)", ...).
VOL2["edits"] = [
    # note 318: its first paragraph opens with a reading list headed "Literature." and ends with a
    # reference; James's discussion between them ("Mill says that we believe present sensations ...") stays
    ("Literature. D. Hume: Treatise on Human Nature, part iii. §§ vii-x. A. Bain: Emotions and Will, chapter on "
     "Belief (also pp. 20 ff.). J. Sully: Sensation and Intuition, essay iv. J. Mill: Analysis of Human Mind, "
     "chapter xi. Ch. Renouvier: Psychologie Rationnelle, vol. ii. pt. ii. and Esquisse d'une Classification "
     "systématique des Doctrines Philosophiques, part vi. J. H. Newman: The Grammar of Assent. J. Venn: Some "
     "Characteristics of Belief. V. Brochard: De l'Erreur, part ii. chap. vi, ix; and Revue Philosophique, "
     "xxviii. 1. E. Rabier: Psychologie, chap xxi. Appendix. Ollé Laprune: La Certitude Morale (1881). G. F. "
     "Stout: On Genesis of Cognition of Physical Reality, in 'Mind,' Jan. 1890. J. Pikler: The Psychology of "
     "the Belief in Objective Existence (London, 1890).—", ''),
    ('On Belief and Conduct see an article by Leslie Stephen, Fortnightly Review, July 1888.', ''),
    # note 70 opens with references; the Paulhan exchange is cut below
    ('Studien über Sprachvorstellungen, 28, 31, etc. Cf. pp. 49-50, etc. Against Stricker, see Stumpf, '
     'Tonpsychol., 155-162, and Revue Philosophique, xx. 617.', ''),
    ('[cf. Cudworth, note 10, as to', '[cf. Cudworth, as to'),          # note 10 is not heard as a number
    ('Compare also F. H. Bradley, Logic, book i. chap. ii.', ''),
    ('Stumpf: Tonpsychologie, i. pp. 7, 8.', ''),
    ('Stricker replies to Paulhan in vol. xviii. p. 685. P. retorts in vol. xix p. 118.', ''),
    ('See also Paulhan, Rev. Philosophique, xvi. 405.', ''),
    ('Féré in the Revue Philosophique, xx. 364.', ''),
    ("Cf. Th. Reid's Intellectual Powers, essay ii. chap. xxii, and A. Binet, in Mind, ix. 206.", ''),
    ('M. Lazarus: Das Leben d. Seele, ii (1857), p. 32.', ''),
    ("Compare Müller's Physiology, Baly's tr., p. 945.", ''),
    ('Cf. Jastrow: Mind, xi. 546-7; American Journal of Psychology, iii. 53.', ''),
    ("See also Sully's Psychology, pp. 118-121.", ''),
    ("'Pourquoi les Sensations visuelles sont elles étendues?' in Revue Philosophique, iv. 167.—", ''),
    ('Compare Lipps, Psychologische Studien (1885), p. 18, and the other arguments given on pp. 12 to 27.', ''),
    ('Philosophical Transactions, 1841.', ''),
    ('See Grundzüge d. Physiologischen Optik (Leipzig, 1876), pp. 601, 615, 627.', ''),
    ('Bowditch and Hall, in Journal of Physiology, vol. iii. p. 299.', ''),
    ("See also Bowditch and Hall's paper as above, p. 300.", ''),
    ('Cf. Wundt, Physiol. Psych., 2te Aufl. ii. 96-8; Th. Lipps, Grundtatsachen, etc., p. 535.', ''),
    ('Cf. Physiol. Optik, p. 548 ff.', ''),
    ('Essay, bk. iv. chap. 2, § 14.', ''),
    ('Th. Schumann: Journal Daheim, No. 19, 1878.', ''),
    ('Quoted by Strümpell: Die Geisteskräfte der Menschen verglicken mit denen der Thiere (Leipzig, 1878), p. 39.', ''),
    ("On the possible fallacies in interpreting animals' minds, compare C. L. Morgan in Mind, xi. 174 (1886).", ''),
    ("Psychologie de l'Enfant, pp. 72-74.", ''),
    ("See the remarks published at a later date in Janet's Automatisme Psychologique, pp. 214-15.", ''),
    ("Pflüger's Archiv, xlv. 47. Compare also p. 57, and the quotation from Hering on the same page.", ''),
    ('Archiv für Psychiatrie, iii. 618-635.', ''),
    ('Cf. Archives de Physiologie, Oct. 1887, pp. 363-5.', ''),
    ('Medicinische Psychologie, p. 293.', ''),
    ('The Duality of the Mind, pp. 141-2.', ''),
    ('Cf., e.g., the case of the man described by P. Despine, Étude Scientifique sur le Somnambulisme, p. 286 ff.', ''),
    ('Cf. Principles of Logic, bk. ii. pt. i. chap. iii.', ''),
    ("Quoted by Dugald Stewart, Elements, etc. (Hamilton's ed.), iii. 140.", ''),
    (', as has been already shown, p. 492 ff.)', ', as has been already shown)'),
    ('(after what was said in Chapter II. pp. 49-51)', '(after what was said in Chapter II)'),
    (' (to use the words of the latest writer on the subject, O. Schwartzer, Die transitorische Tobsucht, Wien, 1880)', ' (to use the words of the latest writer on the subject, O. Schwartzer)'),
    ('Cf. also such passages as those in his Prolegomena to Ethics, §§ 48, 49.—', ''),
    ('Introd. to Hume, §§ 146, 188.', ''),
    ('(Prolegomena to Ethics, §§ 46, 50.)—I have expressed myself a little more fully on this subject in Mind, x. 27 ff.',
     'I have expressed myself a little more fully on this subject in Mind.'),
    # reading lists left inside kept notes
    ("Cf. on this point Darwin's Origin of Species: Romanes's Mental Evol., chaps. xi to xvi incl., and Appendix; "
     "W. L. Lindsay's Mind in Lower Animals, vol. i. 133-141: ii. chaps. v, xx; and K. Semper's Conditions of "
     "Existence in Animals, where a great many instances will be found.", ''),
    ('See, on this whole matter, D. H. Tuke: Illustrations of the Influence of the Mind on the Body, chap. xiv. § 3; '
     'also J. Braid: Observations on Trance or Human Hybernation (1850). The latest reported case of voluntary '
     'control of the heart is by Dr. S. A. Pease, in Boston Medical and Surgical Journal, May 30, 1889.', ''),
    ("For a fuller account, and for other classificatory schemes, I refer to the Appendix to Bain's Emotions and the "
     "Will, and to Mercier's, Stanley's, and Read's articles on the Emotions, in Mind, vols. ix, x, and xi.", ''),
    ('In vol. ix. p. 421 there is also an article', 'In Mind there is also an article'),
    ('in the Revue Philosophique, xxix. 70 (Jan. 1890)', ''),
    ("In corroboration of my text I must refer to pp. 57-60 of Riehl's book quoted above on page 32, and to Uphues: "
     "Wahrnehmung und Empfindung (1888), especially the Einleitung and pp. 51-61.", ''),
    ("experiments, which were first published in vol. XVII of the Revue Philosophique (1884), are also given in full "
     "in chapter ix of his and Féré's work on 'Animal Magnetism' in the International Scientific Series.",
     "experiments are given in full in his and Féré's work on 'Animal Magnetism.'"),
    ("J. Le Conte's Sight in the Internat. Scient. Series, p. 198 ff.", "J. Le Conte's Sight."),
    ('On Intelligence, part ii. bk. ii. chap. ii. §§ vii, viii.', ''),
    (' (see his Essay towards a new Theory of Vision, §§ 93-98, 113-118)', ''),
    ('—Prolegomena, § 12)', ')'),
    ('(Divine Visual Language, § 12.)', ''),
    ('Reid, Inquiry, ch. ii. § 9:', 'Reid:'),
    ('Loc. cit. § 497.', ''),
    ('(Essay on the Different Species of Philosophy, § 1, note near the end.)', ''),
    ('Cf. also Hodgson: Philos. of Refl., ch. v; Lotze: Logik, §§ 342-351; Sigwart: Logik, §§ 60-63, 105.', ''),
    ("Locke's Essay, bk. ii. ch. xi. § 3.", ''),
    ('(Principles of Human Knowledge, § 109.)', ''),
    (' [see below, p. 473]', ''),
]
VOL2["cites"] = [
    '(see pp. 170 ff.)',
    '(A. Seth: Scottish Philosophy, p. 89)',
    '(J. Dewey: Psychology, p. 34)',
    '(Contemp. Review, vol. xxxi. p. 747)',
    '(Vol. I. p. 276)',
    '(See Vol. I, p. 230 ff.)',
    '(J. Martineau: A Study of Religion (1888), p. 193-4.)',
    '(R. Cudworth: Treatise concerning Eternal and Immutable Morality, bk. iii. chap. ii.)',
    '(see Vol. I p. 196)',
    "(Edward Caird's Philosophy of Kant, 1st ed. pp. 393-4.)",
    '(Contemp. Rev., xxxi. pp. 746, 750.)',
    '(Examn. of Hamilton, p. 6)',
    '(Senses and Intellect, p. 321; Emotions and Will, pp. 550, 570-2; Logic, i. p. 2; Body and Mind, p. 81)',
    '(see W. Preyer in Archiv f. d. ges. Phys., Bd. xxv. p. 79 ff.)',
    '(Ladd, op. cit. p. 391.)',
    '(vol. ii. pp. 47-53.)',
    '(Schopenhauer: Satz vom Grunde, p. 58.)',
    '(Helmholtz: Tonempfindungen, 1870, p. 101.)',
    '(Sergi: Psychologie Physiologique (Paris, 1888), p. 189.)',
    '(vol. I p. 214)',
    '(see Vol. I, p. 276 ff.)',
    '(see Vol. I, p. 473 ff., especially the note to page 477)',
    '(see Vol. I, p. 54)',
    '(pp. 59-60)',
    '(see his Physiology, London, 1843, p. 1394)',
    '(see above, Vol. I p. 500, note)',
    '(Kritische u. klinische Betrachtungen im Gebiete der Sinnestäuschungen (Berlin, 1885), p. 135 ff.)',
    '(Le Magnetisme Animal, 1887, p. 188)',
    '(Psychologie du Raisonnement, 1886, p. 45.)',
    '(Psychologie Physiologique, pp. 99, 189)',
    '(see p. 50)',
    '(see Fig. 47)',
    "(quoted in Müller's Physiology, Baly's tr., p. 1397)",
    '(vol. i. p. 61)',
    '(Lehre von den Sinnestäuschungen, 1867, p. 19)',
    '(Fig. 49)',
    '(above, p. 71)',
    '(Inquiry, chap. iv. § 1.)',
    '(K. Lange, Ueber Apperception, 1879, p. 76—a charming though prolix little work.)',
    '(p. 83, supra)',
    '(p. 75)',
    '(see Vol. I. p. 243)',
    '(vol. I, p. 523 ff.)',
    '(p. 335)',
    '(supra, p. 19)',
    '(vol. xxv. p. 148)',
    '(cf. above, p. 141)',
    '(p. 490)',
    '(Beiträge zur Physiologie, 1881-2, pp. 31, 141)',
    '(p. 142)',
    '(pp. 166, 167)',
    '(pp. 28-30)',
    '(cf. p. 54, above)',
    '(cf. Vol. I, pp. 492-3)',
    '(p. 9)',
    '(cf. p. 136 ff.)',
    '(See his Phys. Optik, pp. 488, 723, 728, 772.)',
    '(Beiträge, p. 344)',
    '(p. 345)',
    '(in Mind, iii. pp. 172-6)',
    '(pp. 96-8)',
    '(p. 69 ff.)',
    '(Fig. 60)',
    '(Fig. 62)',
    '(Inquiry, chap. v. §§ 2, 3.)',
    '(Physiol. Optik, pp. 431-2.)',
    '(Sitzungsber. d. Wiener Akad., Bd. lxi.)',
    '(Fig. 60, p. 232)',
    '(p. 232)',
    '(Fig. 69)',
    "(e.g. by Schweigger, Klin. Untersuch über das Schielen, Berlin, 1881; by Javal, Annales d'Oculistique, lxxxv. p. 217)",
    '(Fig. 73)',
    '(Physiol. Optik, p. 817.)',
    '(on pp. 237-8)',
    '(p. 238)',
    '(Physiol. Optik, p. 715)',
    '(op. cit.. ii. 99 ff.)',
    '(Physiol. Optik, p. 797)',
    '(Theorie der sinnl. Aufmerksamkeit, p. 38)',
    '(Mind, iii. p. 177)',
    '(Physiol. Psych., 1te Aufl. p. 480)',
    "(See Bradley's Principles of Logic, bk. i. ch. 3.)",
    '(T. S. Clouston, Clinical Lectures on Mental Diseases, 1883, p. 43. See also Berger, in Archiv f. Psychiatrie, vi. 217.)',
    '(Vol. I, p. 275)',
    '(Ibid. bk. iv. chap. 11, § 8.)',
    '(see Vol I. p. 258)',
    '(Bain: The Emotions and the Will, pp. 511, 512.)',
    '(Logic, bk. iii. chap. vii. § 1. Cf. also bk. iv. chap. ii.)',
    '(W. Whewell: Hist. of Scientific Ideas, bk. viii. chap. i, § 9.)',
    '(see Vol I. p. 506)',
    '(p. 327)',
    '(Mental Evolution, etc., p. 351, note)',
    '(See especially Vol. I. pp. 578-81.)',
    '(Compare figure 80, p. 347.)',
    '(Vol. I. p. 98)',
    '(p. 208)',
    '(G. H. Schneider, Der Thierische Wille, p. 187.)',
    '(Problems of Life and Mind, prob. i. chap. ii. § 22, note)',
    '(Schneider: Der Menschliche Wille, p. 224. See also Der Thierische Wille, pp. 180-2.)',
    '(Quoted by Guyan, La Morale sans Obligation, etc., p. 210.)',
    "('Anthropoid Apes,' International Scientific Series, vol. lii (New York, 1886), p. 265)",
    '(Die Reize des Spieles, Berlin, 1883, p. 44)',
    '(Th. Waitz, Anthropologie der Naturvölker, vol. i. p 358.)',
    '(see above, Vol. I. p. 300)',
    '(p. 342)',
    "(quoted by F. Paulhan from 'Les Problèmes de l'Æsthétique Contemporaine,' p. 63)",
    '(pp. 453-4)',
    '(see La Paura, chap. ix. § vi)',
    '(see his Expression, etc., pp. 74-5)',
    '(see above, Vol. I. p. 116)',
    '(see above, p. 377)',
    '(see p. 520)',
    '(Beaunis, Les Sensations Internes (1889), p. 253)',
    '(Med. Psych., p. 303.)',
    "(Der Apparat des Willens, in Fichte's Zeitschrift f. Philos., Bd. 38, 1861)",
    '(p. 574)',
    '(British Medical Journal (1869), p. 461, note)',
    '(Am. Ed. pp. 222-4)',
    '(Die Willenshandlung (1888), pp. 73, 82.)',
    '(See above, pp. 89-91.)',
    '(Zur Grundlegung der Psychophysik (1878), p. 318,)',
    '(Physiol. Optik, pp. 607-8.)',
    "(Pflüger's Archiv, xxxvii. p. 1)",
    '(cf. Proceedings of American Soc. for Psych. Research, p. 249)',
    "(Pflüger's Archiv, xliv. p. 1)",
    '(cf. p. 487)',
    '(Rev. Philos., xxiii. p. 479)',
    '(p. 497)',
    '(p. 311)',
    '(p. 526)',
    '(Emotions and Will, pp. 126, 127, 132, 133, 140)',
    '(Compare above, p. 321.)',
    '(p. 123)',
    '(see p. 534)',
    '(see Vol. I. p. 301)',
    '(p. 601)',
    '(vol. I. p. 453)',
    '(pt. ii. chap. xvii)',
    '(Fig. 87)',
    '(See above, p. 488.)',
    '(Vol. I. pp. 54-5)',
    '(Vol. I. p. 116)',
    '(see Vol. I. p. 432)',
    '(Vol. I. p. 25)',
    '(ibid. p. 80)',
    '(Vol. I. p. 71)',
    '(see Vol. I. p. 209)',
    '(Cf. pp. 641-2, infra.)',
    '(J. S. Mill, Logic, bk. iii. chap. vii. § 1.)',
    '(Vol. I. p. 580; Vol. II. p. 364.)',
    '(p. 627)',
    '(see p. 335, above)',
    '(p. 173)',
    '(see above, p. 645)',
    '(p. 645)',
    '(p. 648)',
    '(p. 654)',
    '(System of Psychology, ii. pp. 232 ff.)',
    '(see p. 640)',
    '(see pp. 336, 350)',
    "(Elton Hammond, quoted in Henry Crabb Robinson's Diary, vol. i. p. 424.)",
    '(See above, p. 420 ff.)',
    '(found on p. 24 ff.)',
    '(Religious Aspect of Philosophy, p. 304—the italics are my own.)',
    '(Vol. I. p. 506)',
    '(Vorschule der Aesthetik, 156)',
    "(Hermann's Hdbch., iii. i. 567-8.)",
    '(American Journal of Psychology, ii. 326)',
    '(Psychol., § 355)',
    '(American Journal of Otology, Oct. 1882)',
    '(on Intelligence, i. 50, 58)',
    '(Elem. der Psychophysik, ii, 490-91.)',
    '(Menschen- u. Thierseele, i. 214)',
    '(Vierteljahrsschrift f. wiss. Phil., x. 324-9)',
    '(Revue Philosophique, Sept. 1880, page 291)',
    "(Hermann und Schwalbe's Jahresbericht, xv. 404, Literature 1886)",
    '(Cf. also Fleischl, Physiologische Optische Notizen, 2te Mittheilung, Wiener Sitzungsberichte, 1882.)',
    '(Psychophysik, i. 132)',
    '(Am. Journal of Psychology, iii. 53)',
    '(Dunan, Rev. Phil., xxv. 357.)',
    "(Guerison d'un Aveugle né; 1876)",
    "(see J. J. Müller, 'Raddrehung u. Tiefendimension,' Leipzig Acad. Berichte, 1875, page 124)",
    '(Schopenhauer, Welt als Wille, ii. 44.)',
    '(Philosophical Remains, ii. 330 ff.)',
    "(Pflüger's Archiv, xl. 274)",
    '(Psychology, ii. 168, 172, 218)',
    '(ii. 457-60)',
    '(Logik, ii. 460.)',
    '(Ethics, ii. 49, Scholium.)',
    '(New York: Henry Holt & Co., 1877)',
    '(see Boston Med. and Surg. Journ., May 31, 1888)',
    '(London, 1871)',
    '(Journal of Mental Science, October, 1885)',
    '(Zur Psychologie der Menschlichen Triebe, Leipsic, 1864)',
    '(Mind, ix. 425)',
    '(Principles of Psychology, ii. 546.)',
    '(Turin, 1875)',
    '(Cf. Physiol. Psych., ii. 423.)',
    '(Revue Philosophique, xxv. 478)',
    "(Pflüger's Archiv, xlv. 90)",
    '(cf. Manouvrier in Rev. Phil., xxii. 203)',
    "(see Loeb's own earlier paper, Untersuchungen über den Fühlraum der Hand, in Pflüger's Archiv, xli. 107)",
    "(Pflüger's Archiv, xlv. 57)",
    "(La Psychologie de l'Effort, 1889)",
    "(For reports of two such cases see Bastian in 'Brain,' Binet in Rev. Philos., xxv. 478.)",
    '(Principles of Psychology, i. 503)',
    '(Berlin, 1889; and just translated into English, N. Y., 1890)',
    '(Berlin, 1888)',
    "(Loeb, Pflüger's Archiv, xxxix. 300)",
    '(Mind, viii. 498)',
    '(C. Sigwart: Logik, ii. 380-2.)',
    '(Physiol. Psych., ii. 312)',
    '(Rome, 1880)',
    "(Long's Translation, vi. 13.)",
]


# Greek: "a subject of astonishment, a θαῦμα" (chapter XXVII); "Vol. I" in James's cross-references.
VOL2["fixes"] = [
    ("a θαῦμα,", "a thauma,"),
    ("Stepano, ff. reports", "Stepanoff reports"),      # OCR: the name split as "Stepano, ff."
    ("becomes blurred,, sets", "becomes blurred, sets"),
    # the end of chapter XXVII points to a reading list in a note that is deleted
    (" The recent literature of the subject is quite voluminous, but much of it consists in repetition. The best "
     "compendious work on the subject is 'Der Hypnotismus,' by Dr. A. Moll, which is extraordinarily complete and "
     "judicious. The other writings most recommendable are subjoined in the note. Most of them contain a historical "
     "sketch and much bibliography. A complete bibliography has been published by M. Dessoir.", ""),
    ("in Vol. I, page 617,", "in Volume One, page 617,"),
    ("115-6 of Vol. I.", "115-6 of Volume One."),
    ("275 of Vol. I.", "275 of Volume One."),
    ("404 of Vol. I,", "404 of Volume One,"),
    ("296-7 of Vol. I,", "296-7 of Volume One,"),
    ("in Vol. I. page 81, note.", "in Volume One, page 81."),
]


def front2(pages):
    h0 = pages[0]
    body = h0.body()
    half = one(h0, "//h:h3[@id='pgepubid00010']")
    assert text(half) == "PSYCHOLOGY."
    cut(body[0], half)          # PG header, title page and imprint, CONTENTS, half-title
    ch = body[0]
    while not text(ch):
        nxt = ch.getnext()
        remove(ch)
        ch = nxt
    assert text(ch) == "CHAPTER XVII.", text(ch)
    h4 = one(h0, "//h:h4[@id='pgepubid00011']")
    del h4.attrib["id"]
    ch.addprevious(P(VOL2["opening"], id="pgepubid00011"))   # Chapter XVII's TOC entry starts here


def back2(pages):
    remove(one(pages[11], "//h:h4[@id='pgepubid00801']"))   # "THE END."
    h12 = pages[12]
    body = h12.body()
    cut(one(h12, "//h:h4[@id='pgepubid00804']"), body[-1])   # the INDEX, to the end of the page
    assert text(body) == "", text(body)[:80]


VOL2["front"] = front2
VOL2["back"] = back2


def fix(book):
    _vol1.run(book, VOL2)
