"""The Book of Enoch — tr. R. H. Charles, with an introduction by W. O. E. Oesterley
(SPCK "Translations of Early Documents", 1917; Project Gutenberg #77935).

What this does (see POLICY.md):
  * Opening: drops the PG header and title page with its imprint (h-0: "1962", "First
    published in 1917", "Tenth impression", S.P.C.K., Holy Trinity Church, the Richard Clay
    printer's line, the editors' note of thanks to Canon Charles and the Oxford University
    Press), the Editors' Preface (h-1, only about the series), the page "Abbreviations,
    Brackets, and Symbols specially used in the Translation of 1 Enoch" (h-3) and the PG
    licence (h-12). One opening paragraph "The Book of Enoch. Translated by R. H. Charles,
    with an introduction by W. O. E. Oesterley." takes their place, at the start of the
    Introduction.
  * Keeps Oesterley's Introduction (readable prose about the book), with: its 22 footnote
    markers gone; the table of dates of the component parts dropped, with the sentence that
    introduces it; the citation line "(ii. (iv.) Esdras iv. 36, 37.)" and every parenthetical
    chapter-and-verse citation dropped ("(1 Enoch i. 8)", "(xii.-xvi.)", "(lxxii. 1)",
    "(e. g. cii. 6 ff.)", "(see p. xxvi below)", "(p. 21)", "pp. xcv.-ciii." ...); the roman
    list numbers i.-vi. of the résumé of the five books dropped; the two lists of references in
    Charles's note on the Concluding Section ("The interpolations are: xci. 11, ..." and "The
    original order of the text, therefore, was: xcii. xci. 1-10, ...") dropped; the references
    that are part of a sentence said in words ("chapters xxxvii.-lxxi." -> "chapters 37 to
    71", "lxix. 26-29" -> "chapter 69, verses 26 to 29", "Matt. xxv. 31-46" -> "Matthew
    chapter 25, verses 31 to 46", "Ecclus. xxiv." -> "Ecclesiasticus 24"); "i. e." said as
    "that is", "cp." as "compare".
  * Charles's text (h-4 to h-11): drops the 22 footnotes at the end of h-11 with their heading,
    the printer's line "Printed in Great Britain by Richard Clay and Company" and the
    transcriber's note.
  * Drops the editorial chapter numerals inside the text (I., II., ... CVIII.) and all verse
    numbers ("1.", "6a.", "7c.", "48b.", "9d", "14 a."), including those inside bracketed
    interpolations ("[10. As for the spirits ...", "[LIX. 1. In those days ...").
  * Charles's sigla: the brackets ⌜ ⌝ (words found in the Greek but not the Ethiopic),
    〚 〛 (in the Ethiopic but not the Greek), ‹ › (restored), [ ] (interpolations), ( )
    (words supplied by the editor) and † † (corrupt text) only mark the state of the text, so
    the symbols go and the words stay; thick type (emended words, <b>) is plain text.
    "(brim)full" -> "brim full".
  * Drops Charles's and the editors' glosses and notes in the text: nine "(i. e. ...)"
    explanations (their fathers, the angel, full, the east, the south, the north, the beasts,
    the shepherds, the heathen), six "(lit. ...)" renderings, a "(?)", "(the sun)" after "it" in LXXV, and the editors' two
    bracketed notes "[Only six are mentioned; see Charles' note in his large edition.—Edd.]"
    and "[Lost passage wherein the Son of Man was described ... (as in 46³) ...]" (each a
    paragraph of its own).
    The three "i. e." that belong to the text of chapters LXXII, LXXIV and LXXV are said
    "that is".
  * Chapters XXII, XXVII and XXXII print the Ethiopic (E) and the Greek (Gg) versions of some
    verses one after the other; both are kept, the sigla "E" and "Gg" read as "The Ethiopic
    version." and "The Greek version."
  * Removes the marks of vowel length in transliterated names (Azâzêl -> Azazel, Semjâzâ ->
    Semjaza, Hîlûjâsĕph -> Hilujaseph, Zaddîkim -> Zaddikim ...).
  * Headings: one style throughout, "Chapter XL: The Four Archangels" or "Chapters I–V: ...",
    with Charles's roman chapter numbers and his summary in title case (verse numbers, "(a Noah
    fragment)", "(stars)", "(where vv. 13-15 and 16-18 are doublets)" dropped). The headings
    of the parts (Enoch's Journeys, the Second Journey, the Parables, the First, Second and
    Third Parable, the Book of Noah fragment in LX, the Heavenly Luminaries, the Dream-Visions,
    the Concluding Section) stay in the text and, having no text of their own, are merged into
    the next chapter title: "The Dream-Visions — Chapters LXXXIII–LXXXIV: First Dream-Vision
    on the Deluge". The heading "THE BOOK OF ENOCH I-XXXVI." (the book title again) goes.
    The table of contents uses the first clause of Charles's summary; the heading in the text
    keeps all of it.
"""
import re
from lxml import etree
from epubtools import XHTML, remove, set_text, sub, text, local, has_class, unwrap

OPENING = "The Book of Enoch. Translated by R. H. Charles, with an introduction by W. O. E. Oesterley."

# Oesterley's Introduction, after its inline tags are flattened: (regex, replacement, count).
# A space in a pattern also matches a line break.
INTRO = [
    (r" \(1 Enoch i\. 8\)\.", "", 1),
    (r" The following table will show the dates of the different parts of the book\. Canon Charles believes that these are approximately correct, without committing himself to the certainty of this in each case:", "", 1),
    (r"Chapter cv, which consists of only two verses, cannot be dated; while cviii\. is", "Chapter 105, which consists of only two verses, cannot be dated; while chapter 108 is", 1),
    (r"exception of chapters xxxvii\.-lxxi\. \(the", "exception of chapters 37 to 71 (the", 1),
    (r"the “Dream-Visions” \(chapters lxxxiii\.-xc\.\) belong", "the “Dream-Visions” belong", 1),
    (r"portions only xci\. 12-17, xcii\. xciii\. 1-14;", "portions only chapter 91, verses 12 to 17, chapter 92, and chapter 93, verses 1 to 14;", 1),
    (r"the important section xxxvii\.-lxxi\. \(the", "the important section 37 to 71 (the", 1),
    (r"365 years, i\. e\. his years", "365 years, that is, his years", 1),
    (r"for God took him,” i\. e\. that he", "for God took him,” that is, that he", 1),
    (r"chapters lxxii\.—lxxxii\. are rightly", "chapters 72 to 82 are rightly", 1),
    (r"eternity’ \(lxxii\. 1\)\.", "eternity’.", 1),
    (r"thirty days\.\.\.’ \(lxxxii\. 4-7\)\.", "thirty days...’.", 1),
    (r"some portions \(e\. g\. cii\. 6 ff\.\) are", "some portions are", 1),
    (r"the exception of i\. 9, and cvi\. 1-18;", "the exception of chapter 1, verse 9, and chapter 106, verses 1 to 18;", 1),
    (r"chapters vi\.-xxxvi\., lxxxiii\.-xc\. were Aramaic", "chapters 6 to 36 and 83 to 90 were Aramaic", 1),
    (r"the opening portion \(i\.—xxxvi\.\), which", "the opening portion, which", 1),
    (r"\Ai\. The Book of Enoch \(chapters xii\.-xxxvi\.\)\.", "The Book of Enoch.", 1),
    (r"watchers of heaven, i\. e\. the angels,", "watchers of heaven, that is, the angels,", 1),
    (r"\(cp\. the title", "(compare the title", 1),
    (r"“You have no peace” \(xii\.-xvi\.\)\.", "“You have no peace”.", 1),
    (r" \(xvii\.-xix\.\)", "", 1),
    (r" \(xx\.\)", "", 1),
    (r" \(xxi\.-xxvii\.\)", "", 1),
    (r" \(xxviii\.-xxxvi\.\)", "", 1),
    (r"\Aii\. The Parables \(chapters xxxvii\.-lxxi\.\)\.", "The Parables.", 1),
    (r" \(xxxviii\.-xliv\.\)", "", 1),
    (r" \(cp\. Luke xxiii\. 35\)", "", 1),
    (r" \(xlii\.\), which recalls some passages in Ecclus\. xxiv\.,", ", which recalls some passages in Ecclesiasticus 24,", 1),
    (r" \(xlv\.-lvii\.\)", "", 1),
    (r" \(xlv\. 3\)", "", 1),
    (r" \(xlvi\. 2\)", "", 1),
    (r"passage is chapter xlviii\. 1-7,", "passage is chapter 48, verses 1 to 7,", 1),
    (r" \(chapter l\.\)", "", 1),
    (r" \(lvi\. 5-8\)", "", 1),
    (r" \(lvii\.\)", "", 1),
    (r" \(lviii\.-lxxi\.\)", "", 1),
    (r" \(see p\. xxvi below\)", "", 1),
    (r"contained in lxix\. 26-29;", "contained in chapter 69, verses 26 to 29;", 1),
    (r" \(lxx\.\)", "", 1),
    (r" \(lxxi\.\)", "", 1),
    (r"\Aiii\. The Book of the Courses of the Heavenly Luminaries \(chapters lxxii\.-lxxxii\.\)\. In lxxiv\. 12 it says:",
     "The Book of the Courses of the Heavenly Luminaries. In chapter 74, verse 12, it says:", 1),
    (r"come to chapter lxxx\. this book", "come to chapter 80 this book", 1),
    (r"come to chapter lxxx\. 2-8;", "come to chapter 80, verses 2 to 8;", 1),
    (r"true of chapter lxxxi\.;", "true of chapter 81;", 1),
    (r"\Aiv\. The Dream-Visions \(chapters lxxxiii\.-xc\.\)\.", "The Dream-Visions.", 1),
    (r" \(lxxxiii\.-lxxxiv\.\)", "", 1),
    (r" \(lxxxv\.\)", "", 1),
    (r" \(lxxxvi\.-lxxxviii\.\)", "", 1),
    (r" \(lxxxix\.-xc\. 19\)", "", 1),
    (r" \(xc\. 20-38\)", "", 1),
    (r"\Av\. The Concluding Section of the Book \(xcii\.-cv\.; xci\. 1-10, 18, 19 also belong here\) is",
     "The Concluding Section of the Book is", 1),
    (r" The interpolations are: xci\. 11, xciii\. 11-14, xciv\. 7d, xcvi\. 2\.", "", 1),
    (r"They are confined \(with the exception of xciii\. 13-14, and of cvi\. 17a which should be read immediately after cvi\. 14\) to xci\.-xciii\.",
     "They are confined to chapters 91 to 93.", 1),
    (r"xci\. 12-17 should undoubtedly be read directly after xciii\.\.\.\. Taken together xciii\. 1-10, xci\. 12-17 form",
     "Chapter 91, verses 12 to 17 should undoubtedly be read directly after chapter 93.... Taken together chapter 93, verses 1 to 10, chapter 91, verses 12 to 17 form", 1),
    (r"incorporated in xci\.-civ\.\.\.\.", "incorporated in chapters 91 to 104....", 1),
    (r"we find that xci\.-civ\. is a book", "we find that chapters 91 to 104 is a book", 1),
    (r"begins with xcii\.: ‘Written", "begins with chapter 92: ‘Written", 1),
    (r"On xcii\. follows xci\. 1-10, 18, 19 as", "On chapter 92 follows chapter 91, verses 1 to 10, 18, 19 as", 1),
    (r"the Apocalypse of Weeks, xciii\. 1-10, xci\. 12-17\. The original order of the text, therefore, was: xcii\. xci\. 1-10, 18, 19, xciii\. 1-10, xci\. 12-17, xciv\.",
     "the Apocalypse of Weeks.", 1),
    (r"and added lxxx\. and lxxxi\.”", "and added chapters 80 and 81.”", 1),
    (r"\Avi\. The Noah Fragments \(vi\.-xi\. lvii\. 7-lv\. 2, lx\. lxv\.-lxix\. 25, cvi\., cvii\.\)\.", "The Noah Fragments.", 1),
    (r"mankind, i\. e\. the Deluge,", "mankind, that is, the Deluge,", 1),
    (r"Chapter cviii\., which reads", "Chapter 108, which reads", 1),
    (r"several times, pp\. xcv\.-ciii\.;", "several times;", 1),
    (r"Book of Enoch, pp\. ciii-cx\.", "Book of Enoch.", 1),
    (r"alike” \(p\. 21\)\.", "alike”.", 1),
    (r"from Matt\. xii\. 43-45, Luke xi\. 24-26\.", "from Matthew chapter 12, verses 43 to 45, and Luke chapter 11, verses 24 to 26.", 1),
    (r"between 1 Enoch lxii\. and Matt\. xxv\. 31-46;", "between 1 Enoch chapter 62 and Matthew chapter 25, verses 31 to 46;", 1),
    (r"the words in 1 Enoch v\. 4:", "the words in 1 Enoch chapter 5, verse 4:", 1),
    (r"And again, in xcix\. 2:", "And again, in chapter 99, verse 2:", 1),
]

# Glosses and editorial notes in Charles's text, each removed (regex; a space also matches a
# line break). Applied after inline tags are flattened, before brackets are dropped.
GLOSSES = [
    (r" \(i\. e\. their fathers\)", 1),
    (r" \(i\. e\. the angel\)", 1),
    (r" \(i\. e\. full\)", 1),
    (r" \(i\. e\. the east\)", 1),
    (r" \(i\. e\. the south\)", 1),
    (r" \(i\. e\. the north\)", 1),
    (r" \(i\. e\. the beasts\)", 1),
    (r" \(i\. e\. the shepherds\)", 1),
    (r" \(i\. e\. the heathen\)", 1),
    (r" \(lit\. ‘their parable’\)", 1),
    (r" \(lit\. ‘number’\)", 1),
    (r" \(lit\. ‘their judgement’\)", 1),
    (r" \(lit\. ‘that’\)", 1),
    (r" \(lit\. ‘they are separated’\)", 1),
    (r" \(lit\. “had fallen asleep and led them”\)", 1),
    (r" \(\?\)", 1),
]

# "i. e." that is part of Charles's text (not a gloss of his): said "that is".
IE_TEXT = [
    (r"rises, i\. e\. the great luminary", "rises, that is, the great luminary", 1),
    (r"\[i\. e\. to the sum", "[that is, to the sum", 1),
    (r"the night, i\. e\. the sun, moon", "the night, that is, the sun, moon", 1),
]

LENGTH_MARKS = {"â": "a", "ê": "e", "î": "i", "ô": "o", "û": "u", "Ê": "E", "Î": "I", "ĕ": "e", "ě": "e"}

# Chapter headings: TOC id -> (part heading or None, label, [clauses of Charles's summary]).
# A part heading with no text of its own stays in the text and is merged into the next title.
P = {
    "JOURNEYS": "Enoch’s Journeys Through the Earth and Sheol",
    "SECOND": "The Second Journey of Enoch",
    "FIRSTP": "The First Parable",
    "SECONDP": "The Second Parable",
    "THIRDP": "The Third Parable",
    "NOAH": "Book of Noah, a Fragment",
    "LUM": "The Book of the Courses of the Heavenly Luminaries",
    "DREAM": "The Dream-Visions",
    "CONCL": "The Concluding Section of the Book",
}
PARTS = {   # part heading id -> (part key, id of the chapter heading it merges into)
    "pgepubid00014": ("JOURNEYS", "pgepubid00015"),
    "pgepubid00017": ("SECOND", "pgepubid00018"),
    "pgepubid00028": ("FIRSTP", "pgepubid00029"),
    "pgepubid00035": ("SECONDP", "pgepubid00036"),
    "pgepubid00049": ("THIRDP", "pgepubid00050"),
    "pgepubid00052": ("NOAH", "pgepubid00053"),
    "pgepubid00066": ("LUM", "pgepubid00067"),
    "pgepubid00077": ("DREAM", "pgepubid00078"),
    "pgepubid00095": ("CONCL", "pgepubid00096"),
}
CHAPTERS = [   # (id, label, clauses); each tuple's first clause is the TOC title
    ("pgepubid00011", "Chapters I–V", ["Parable of Enoch on the Future Lot of the Wicked and the Righteous"]),
    ("pgepubid00012", "Chapters VI–XI", ["The Fall of the Angels", "The Demoralisation of Mankind",
        "The Intercession of the Angels on Behalf of Mankind", "The Dooms Pronounced by God on the Angels",
        "The Messianic Kingdom"]),
    ("pgepubid00013", "Chapters XII–XVI", ["Dream Vision of Enoch", "His Intercession for Azazel and the Fallen Angels",
        "And His Announcement to Them of Their First and Final Doom"]),
    ("pgepubid00015", "Chapters XVII–XIX", ["The First Journey"]),
    ("pgepubid00016", "Chapter XX", ["Names and Functions of the Seven Archangels"]),
    ("pgepubid00018", "Chapter XXI", ["Preliminary and Final Place of Punishment of the Fallen Angels"]),
    ("pgepubid00019", "Chapter XXII", ["Sheol, or the Underworld"]),
    ("pgepubid00020", "Chapter XXIII", ["The Fire That Deals with the Luminaries of Heaven"]),
    ("pgepubid00021", "Chapters XXIV–XXV", ["The Seven Mountains in the North-West and the Tree of Life"]),
    ("pgepubid00022", "Chapter XXVI", ["Jerusalem and the Mountains, Ravines, and Streams"]),
    ("pgepubid00023", "Chapter XXVII", ["The Purpose of the Accursed Valley"]),
    ("pgepubid00024", "Chapters XXVIII–XXXIII", ["Further Journey to the East"]),
    ("pgepubid00025", "Chapters XXXIV–XXXV", ["Enoch’s Journey to the North"]),
    ("pgepubid00026", "Chapter XXXVI", ["The Journey to the South"]),
    ("pgepubid00027", "The Parables — Chapter XXXVII", []),
    ("pgepubid00029", "Chapter XXXVIII", ["The Coming Judgement of the Wicked"]),
    ("pgepubid00030", "Chapter XXXIX", ["The Abode of the Righteous and of the Elect One", "The Praises of the Blessed"]),
    ("pgepubid00031", "Chapters XL–XLI", ["The Four Archangels"]),
    ("pgepubid00032", "Chapter XLI", ["Astronomical Secrets"]),
    ("pgepubid00033", "Chapter XLII", ["The Dwelling-Places of Wisdom and of Unrighteousness"]),
    ("pgepubid00034", "Chapters XLIII–XLIV", ["Astronomical Secrets"]),
    ("pgepubid00036", "Chapter XLV", ["The Lot of the Apostates", "The New Heaven and the New Earth"]),
    ("pgepubid00037", "Chapter XLVI", ["The Head of Days and the Son of Man"]),
    ("pgepubid00038", "Chapter XLVII", ["The Prayer of the Righteous for Vengeance and Their Joy at Its Coming"]),
    ("pgepubid00039", "Chapter XLVIII", ["The Fount of Righteousness", "The Son of Man, the Stay of the Righteous",
        "Judgement of the Kings and the Mighty"]),
    ("pgepubid00040", "Chapter XLIX", ["The Power and Wisdom of the Elect One"]),
    ("pgepubid00041", "Chapter L", ["The Glorification and Victory of the Righteous", "The Repentance of the Gentiles"]),
    ("pgepubid00042", "Chapter LI", ["The Resurrection of the Dead, and the Separation by the Judge of the Righteous and the Wicked"]),
    ("pgepubid00043", "Chapter LII", ["The Seven Metal Mountains and the Elect One"]),
    ("pgepubid00044", "Chapters LIII–LIV", ["The Valley of Judgement", "The Angels of Punishment", "The Communities of the Elect One"]),
    ("pgepubid00045", "Chapters LIV–LV", ["Noachic Fragment on the First World Judgement"]),
    ("pgepubid00046", "Chapters LV–LVI", ["Final Judgement of Azazel, the Watchers and Their Children"]),
    ("pgepubid00047", "Chapter LVI", ["Last Struggle of Heathen Powers Against Israel"]),
    ("pgepubid00048", "Chapter LVII", ["The Return from the Dispersion"]),
    ("pgepubid00050", "Chapter LVIII", ["The Blessedness of the Saints"]),
    ("pgepubid00051", "Chapter LIX", ["The Lights and the Thunder"]),
    ("pgepubid00053", "Chapter LX", ["Quaking of the Heaven", "Behemoth and Leviathan", "The Elements"]),
    ("pgepubid00054", "Chapter LXI", ["Angels Go Off to Measure Paradise", "The Judgement of the Righteous by the Elect One",
        "The Praise of the Elect One and of God"]),
    ("pgepubid00055", "Chapter LXII", ["Judgement of the Kings and the Mighty", "Blessedness of the Righteous"]),
    ("pgepubid00056", "Chapter LXIII", ["The Unavailing Repentance of the Kings and the Mighty"]),
    ("pgepubid00057", "Chapter LXIV", ["Vision of the Fallen Angels in the Place of Punishment"]),
    ("pgepubid00058", "Chapter LXV", ["Enoch Foretells to Noah the Deluge and His Own Preservation"]),
    ("pgepubid00059", "Chapter LXVI", ["The Angels of the Waters Bidden to Hold Them in Check"]),
    ("pgepubid00060", "Chapter LXVII", ["God’s Promise to Noah", "Places of Punishment of the Angels and of the Kings"]),
    ("pgepubid00061", "Chapter LXVIII", ["Michael and Raphael Astonied at the Severity of the Judgement"]),
    ("pgepubid00062", "Chapter LXIX", ["The Names and Functions of the Fallen Angels and Satans", "The Secret Oath"]),
    ("pgepubid00063", "Chapter LXIX", ["Close of the Third Parable"]),
    ("pgepubid00064", "Chapter LXX", ["The Final Translation of Enoch"]),
    ("pgepubid00065", "Chapter LXXI", ["Two Earlier Visions of Enoch"]),
    ("pgepubid00067", "Chapter LXXII", ["The Sun"]),
    ("pgepubid00068", "Chapter LXXIII", ["The Moon and Its Phases"]),
    ("pgepubid00069", "Chapters LXXIV–LXXV", ["The Lunar Year"]),
    ("pgepubid00070", "Chapter LXXVI", ["The Twelve Winds and Their Portals"]),
    ("pgepubid00071", "Chapter LXXVII", ["The Four Quarters of the World", "The Seven Mountains, the Seven Rivers, et cetera"]),
    ("pgepubid00072", "Chapter LXXVIII", ["The Sun and Moon", "The Waxing and Waning of the Moon"]),
    ("pgepubid00073", "Chapters LXXIX–LXXX", ["Recapitulation of Several of the Laws"]),
    ("pgepubid00074", "Chapter LXXX", ["Perversion of Nature and the Heavenly Bodies Owing to the Sin of Men"]),
    ("pgepubid00075", "Chapter LXXXI", ["The Heavenly Tablets and the Mission of Enoch"]),
    ("pgepubid00076", "Chapter LXXXII", ["Charge Given to Enoch", "The Four Intercalary Days",
        "The Stars Which Lead the Seasons and the Months"]),
    ("pgepubid00078", "Chapters LXXXIII–LXXXIV", ["First Dream-Vision on the Deluge"]),
    ("pgepubid00079", "Chapter LXXXV", ["The Second Dream-Vision of Enoch",
        "The History of the World to the Founding of the Messianic Kingdom"]),
    ("pgepubid00080", "Chapter LXXXVI", ["The Fall of the Angels and the Demoralization of Mankind"]),
    ("pgepubid00081", "Chapter LXXXVII", ["The Advent of the Seven Archangels"]),
    ("pgepubid00082", "Chapter LXXXVIII", ["The Punishment of the Fallen Angels by the Archangels"]),
    ("pgepubid00083", "Chapter LXXXIX", ["The Deluge and the Deliverance of Noah"]),
    ("pgepubid00084", "Chapter LXXXIX", ["From the Death of Noah to the Exodus"]),
    ("pgepubid00085", "Chapter LXXXIX", ["Israel in the Desert, the Giving of the Law, the Entrance into Palestine"]),
    ("pgepubid00086", "Chapter LXXXIX", ["From the Time of the Judges Till the Building of the Temple"]),
    ("pgepubid00087", "Chapter LXXXIX", ["The Two Kingdoms of Israel and Judah, to the Destruction of Jerusalem"]),
    ("pgepubid00088", "Chapter LXXXIX", ["First Period of the Angelic Rulers, from the Destruction of Jerusalem to the Return from the Captivity"]),
    ("pgepubid00089", "Chapter LXXXIX", ["Second Period, from the Time of Cyrus to That of Alexander the Great"]),
    ("pgepubid00090", "Chapter XC", ["Third Period, from Alexander the Great to the Graeco-Syrian Domination"]),
    ("pgepubid00091", "Chapter XC", ["Fourth Period, from the Graeco-Syrian Domination to the Maccabæan Revolt"]),
    ("pgepubid00092", "Chapter XC", ["The Last Assault of the Gentiles on the Jews"]),
    ("pgepubid00093", "Chapter XC", ["Judgement of the Fallen Angels, the Shepherds, and the Apostates"]),
    ("pgepubid00094", "Chapter XC", ["The New Jerusalem, the Conversion of the Surviving Gentiles, the Resurrection of the Righteous, the Messiah"]),
    ("pgepubid00096", "Chapter XCII", ["Enoch’s Book of Admonition for His Children"]),
    ("pgepubid00097", "Chapter XCI", ["Enoch’s Admonition to His Children"]),
    ("pgepubid00098", "Chapter XCIII", ["The Apocalypse of Weeks"]),
    ("pgepubid00099", "Chapter XCI", ["The Last Three Weeks"]),
    ("pgepubid00100", "Chapter XCIV", ["Admonitions to the Righteous"]),
    ("pgepubid00101", "Chapter XCIV", ["Woes for the Sinners"]),
    ("pgepubid00102", "Chapter XCV", ["Enoch’s Grief", "Fresh Woes Against the Sinners"]),
    ("pgepubid00103", "Chapter XCVI", ["Grounds of Hopefulness for the Righteous", "Woes for the Wicked"]),
    ("pgepubid00104", "Chapter XCVII", ["The Evils in Store for Sinners and the Possessors of Unrighteous Wealth"]),
    ("pgepubid00105", "Chapter XCVIII", ["Self-Indulgence of Sinners", "Sin Originated by Man", "All Sin Recorded in Heaven",
        "Woes for the Sinners"]),
    ("pgepubid00106", "Chapter XCIX", ["Woes Pronounced on the Godless, the Lawbreakers", "Evil Plight of Sinners in the Last Days",
        "Further Woes"]),
    ("pgepubid00107", "Chapter C", ["The Sinners Destroy Each Other", "Judgement of the Fallen Angels", "The Safety of the Righteous",
        "Further Woes for the Sinners"]),
    ("pgepubid00108", "Chapter CI", ["Exhortation to the Fear of God", "All Nature Fears Him, but Not the Sinners"]),
    ("pgepubid00109", "Chapter CII", ["Terrors of the Day of Judgement", "The Adverse Fortunes of the Righteous on the Earth"]),
    ("pgepubid00110", "Chapter CIII", ["Different Destinies of the Righteous and the Sinners", "Fresh Objections of the Sinners"]),
    ("pgepubid00111", "Chapter CIV", ["Assurances Given to the Righteous",
        "Admonitions to Sinners and the Falsifiers of the Words of Uprightness"]),
    ("pgepubid00112", "Chapter CV", ["God and the Messiah to Dwell with Man"]),
    ("pgepubid00113", "Chapters CVI–CVII", ["Fragment of the Book of Noah"]),
    ("pgepubid00114", "Chapter CVIII", ["An Appendix to the Book of Enoch"]),
]
INTRO_TITLES = {
    "pgepubid00002": "Introduction: The Apocalyptic Literature",
    "pgepubid00003": None,
    "pgepubid00004": "Its Component Parts and Their Dates",
    "pgepubid00005": "Authorship",
    "pgepubid00006": "Language",
    "pgepubid00007": "General Contents",
    "pgepubid00008": "The Importance of the Book for the Study of Christian Origins",
}


def one(page, q):
    hits = page.xpath(q)
    assert len(hits) == 1, f"{page.name}: {q} matched {len(hits)}"
    return hits[0]


def make(tag, s, id=None):
    el = etree.Element(f"{{{XHTML}}}{tag}")
    if id:
        el.set("id", id)
    el.text = s
    el.tail = "\n"
    return el


def prev_text(el):
    """(owner, attribute) of the text node just before el."""
    p = el.getprevious()
    return (p, "tail") if p is not None else (el.getparent(), "text")


def heading(page, hid):
    el = one(page, f"//*[@id='{hid}']")
    if local(el) in ("h2", "h3", "h4"):
        return el
    hs = el.xpath("./h:h2", namespaces={"h": XHTML})
    assert len(hs) == 1, hid
    return hs[0]


def full_title(label, clauses):
    return f"{label}: {'; '.join(clauses)}" if clauses else label


def toc_title(label, clauses):
    return f"{label}: {clauses[0]}" if clauses else label


def fix(book):
    PG = {i: book.page(f"_77935-h-{i}.htm") for i in range(13)}
    TEXT = [PG[i] for i in range(4, 12)]

    # ---- pages dropped whole --------------------------------------------------------------
    t0 = text(PG[0].body())
    for w in ["START OF THE PROJECT GUTENBERG", "First published in 1917", "S.P.C.K.",
              "Printed in Great Britain by Richard Clay", "We desire to express our hearty thanks"]:
        assert w in t0, w
    t1 = text(PG[1].body())
    assert t1.startswith("EDITORS’ PREFACE The object of this series of translations") and t1.endswith("G. H. Box."), t1[-60:]
    t3 = text(PG[3].body())
    assert t3.startswith("ABBREVIATIONS, BRACKETS, AND SYMBOLS") and t3.endswith("some words which have been lost."), t3[-60:]
    assert PG[12].xpath("//*[@id='pg-footer']")
    for i in (0, 1, 3, 12):
        book.drop_page(f"_77935-h-{i}.htm")

    # ---- end of h-11: printer's line, footnotes, transcriber's note ------------------------
    h11 = PG[11]
    printed = [p for p in h11.xpath("//h:p") if text(p).startswith("Printed in Great Britain by Richard Clay")]
    assert len(printed) == 1
    printed = printed[0]
    assert printed.getparent() is h11.body()
    tail = list(printed.itersiblings())
    notes = [k for k in tail if local(k) == "div" and has_class(k, "footnote")]
    assert len(notes) == 22, len(notes)
    assert any(has_class(k, "tnotes") for k in tail)
    assert any(text(k) == "Footnotes" for k in tail)
    for k in [printed] + tail:
        remove(k)

    # ---- page numbers (empty spans; they split the text) and the page list -------------------
    pages_kept = [PG[2]] + TEXT
    for p in pages_kept:
        for s in p.xpath("//h:span[@class='x-ebookmaker-pageno']"):
            assert not text(s) and not len(s), s.get("id")
            remove(s)

    # ---- Introduction ------------------------------------------------------------------------
    h2p = PG[2]
    marks = 0
    for a in h2p.xpath("//h:a[contains(@class,'pginternal')]"):
        assert re.fullmatch(r"\[\d+\]", text(a)), text(a)
        remove(a)
        marks += 1
    assert marks == 22, marks
    for a in h2p.xpath("//h:a[@id]"):
        assert not text(a) and not len(a), a.get("id")
        remove(a)
    table = one(h2p, "//h:table")
    assert text(table).startswith("CHAPTERS xii.-xxxvi. The oldest pre-Maccabæan"), text(table)[:60]
    remove(table)
    esdras = [d for d in h2p.xpath("//h:div[@class='line']") if text(d) == "(ii. (iv.) Esdras iv. 36, 37.)"]
    assert len(esdras) == 1
    grp = esdras[0].getparent()
    remove(esdras[0])
    if not text(grp):
        remove(grp)
    intro_blocks = [b for b in h2p.blocks() if local(b) in ("p", "div")]
    for b in intro_blocks:
        for c in list(b.iterdescendants()):
            if local(c) in ("i", "abbr", "span", "sup", "b"):
                unwrap(c)
    for pat, new, n in INTRO:
        k = sum(sub(b, pat.replace(" ", r"\s+"), new) for b in intro_blocks)
        assert k == n, (pat, k)
    for b in intro_blocks:
        t = text(b)
        assert not re.search(r"\b[ivxlc]+\.(?:-|—|\s+\d)", t), t[:120]
        assert not re.search(r"\bi\. e\.|\bp\. |\bpp\. |\bcp\.", t), t[:120]
    k = sum(sub(b, r"Zaddîkim", "Zaddikim") for b in intro_blocks)
    assert k == 1, k

    intro = heading(h2p, "pgepubid00002")
    assert text(intro) == "INTRODUCTION"
    intro.set("id", "intro-heading")
    intro.addprevious(make("p", OPENING, id="pgepubid00002"))
    set_text(intro, "Introduction")
    for hid in ("pgepubid00004",):
        h = heading(h2p, hid)
        assert text(h) == "The Book of Enoch: its Component Parts and their Dates", text(h)
        set_text(h, INTRO_TITLES[hid])
    h = heading(h2p, "pgepubid00008")
    assert text(h) == INTRO_TITLES["pgepubid00008"], text(h)

    # ---- Charles's text: Ethiopic / Greek sigla in the parallel passages ----------------------
    sig = {"E": 0, "Gg": 0}
    for p in TEXT:
        for para in p.xpath("//h:p[@class='c018' or @class='c019']"):
            t = text(para)
            if t in sig:
                sig[t] += 1
                set_text(para, "The Ethiopic version." if t == "E" else "The Greek version.")
    assert sig == {"E": 7, "Gg": 7}, sig

    # ---- headings (text and TOC) ---------------------------------------------------------------
    toc = dict(INTRO_TITLES)
    toc["pgepubid00010"] = None
    h = heading(PG[4], "pgepubid00010")
    assert text(h) == "THE BOOK OF ENOCH I-XXXVI.", text(h)
    remove(h)
    head_pages = {}
    for p in TEXT:
        for el in p.xpath("//*[starts-with(@id,'pgepubid')]"):
            head_pages[el.get("id")] = p
    merged_into = {child: key for key, child in PARTS.values()}
    for hid, (key, child) in PARTS.items():
        h = heading(head_pages[hid], hid)
        nxt = [e for e in h.getparent().itersiblings()] if local(h.getparent()) == "div" else list(h.itersiblings())
        # the part heading is followed directly by its first chapter heading: no text of its own
        first = next(e for e in nxt if local(e) in ("h3", "h4", "p", "div") and text(e))
        assert first.get("id") == child, (hid, first.get("id"), text(first)[:40])
        set_text(h, P[key])
        toc[child] = None
    for hid, label, clauses in CHAPTERS:
        h = heading(head_pages[hid], hid)
        set_text(h, full_title(label, clauses))
        title = toc_title(label, clauses)
        parent = next((k for k, (key, child) in PARTS.items() if child == hid), None)
        if parent:
            toc[parent] = f"{P[PARTS[parent][0]]} — {title}"
        else:
            toc[hid] = title
    assert len(CHAPTERS) == 104 - len(PARTS), len(CHAPTERS)   # pgepubid00011..00114

    # ---- the editors' two notes, each a paragraph of its own -----------------------------------
    for start in ("[Only six are mentioned; see Charles’ note in his large edition.—Edd.]",
                  "[Lost passage wherein the Son of Man was described as accompanying the Head of Days"):
        hits = [e for e in PG[6].xpath("//h:p") if text(e).startswith(start)]
        assert len(hits) == 1 and text(hits[0]).endswith("]"), start
        remove(hits[0])

    # ---- Charles's text: inline markup ---------------------------------------------------------
    sups = 0
    for p in TEXT:
        for s in p.xpath("//h:sup"):
            assert re.fullmatch(r"[a-j]", text(s)), text(s)
            owner, attr = prev_text(s)
            before = getattr(owner, attr) or ""
            assert re.search(r"\d+$", before), before[-20:]
            setattr(owner, attr, re.sub(r"\d+$", "", before))
            s.tail = re.sub(r"\A\.", "", s.tail or "")
            remove(s)
            sups += 1
    assert sups == 3, sups
    letters = 0
    for p in TEXT:
        for i in p.xpath("//h:i"):
            if re.fullmatch(r"[a-j]\.", text(i)):
                owner, attr = prev_text(i)
                before = getattr(owner, attr) or ""
                assert re.search(r"(\A|\s)(\d+ ?)?\Z", before), before[-20:]
                setattr(owner, attr, re.sub(r"\d+ ?\Z", "", before))
                remove(i)
                letters += 1
    assert letters == 24, letters
    numerals = 0
    for p in TEXT:
        for a in p.xpath("//h:abbr"):
            t = text(a)
            if re.fullmatch(r"[IVXLC]+\.?", t):
                assert not a.xpath("ancestor::h:h2|ancestor::h:h3|ancestor::h:h4", namespaces={"h": XHTML}), t
                if not t.endswith("."):
                    a.tail = re.sub(r"\A\.", "", a.tail or "")
                remove(a)
                numerals += 1
            else:
                assert t == "i. e.", t
                unwrap(a)
    assert numerals == 108, numerals
    for p in TEXT:
        for c in list(p.body().iterdescendants()):
            if local(c) in ("i", "b", "abbr", "span", "sup") and not c.xpath(
                    "ancestor::h:h2|ancestor::h:h3|ancestor::h:h4", namespaces={"h": XHTML}):
                unwrap(c)

    def rep_all(pattern, repl, n):
        k = sum(sub(p.body(), pattern.replace(" ", r"\s+"), repl) for p in TEXT)
        assert k == n, f"{pattern!r} matched {k} times, expected {n}"

    for pat, n in GLOSSES:
        rep_all(pat, "", n)
    for pat, new, n in IE_TEXT:
        rep_all(pat, new, n)
    rep_all(r"\(brim\)full", "brim full", 1)
    rep_all(r"through which it \(the sun\) rises", "through which it rises", 1)
    rep_all(r"beyond these mountains 10\. is a region", "beyond these mountains is a region", 1)

    # sigla: keep the words, drop the marks
    rep_all(r"[⌜⌝〚〛‹›\[\]†()]", "", 759)

    # verse numbers: at the start of a line or text node, or after punctuation and a space
    verse = (r"(\A\s*|(?<=[.,;:!?’”—…])\s+)\d+(?: ?[a-j])?\.?(?=\s)")
    n = sum(sub(p.body(), verse, r"\1") for p in TEXT)
    assert n == 1065, n

    # vowel-length marks in names
    for old, new in LENGTH_MARKS.items():
        for p in TEXT:
            sub(p.body(), old, new)

    for p in TEXT:
        sub(p.body(), r"[ \t\r\n]{2,}", " ")
        sub(p.body(), r" +([,.;:!?’”])(?=\s|$)", r"\1")
        body = text(p.body())
        assert not re.search(r"[⌜⌝〚〛‹›\[\]†()âêîôû]", body), (p.name, re.findall(r".{20}[⌜⌝〚〛‹›\[\]†()âêîôû].{20}", body)[:3])
        assert not re.search(r"\bi\. e\.|\blit\.", body), p.name
        assert not re.search(r"\b\d+[a-j]?\b", body) or p is PG[7], (p.name, re.findall(r".{20}\b\d+[a-j]?\b.{20}", body)[:3])
    nums = re.findall(r"\d+", text(PG[7].body()))
    assert nums == ["364", "5", "6", "30", "30", "364", "3", "1092", "5", "1820", "8", "2912", "3", "1062",
                    "5", "50", "1770", "1000", "62", "5", "1770", "8", "2832", "8", "80", "8", "80", "30"], nums

    # ---- table of contents ---------------------------------------------------------------------
    done = set()

    def fn(src, title):
        frag = src.split("#")[-1]
        if frag.startswith("Page_"):           # the page list: its anchors are gone
            return None
        assert frag in toc, f"unexpected TOC entry {title!r} -> {src}"
        done.add(frag)
        return toc[frag]
    book._edit_toc(fn)
    assert done == set(toc), set(toc) - done
