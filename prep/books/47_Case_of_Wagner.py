"""The Case of Wagner, Nietzsche contra Wagner, and Selected Aphorisms -- Friedrich Nietzsche,
tr. Anthony M. Ludovici (Levy edition, T. N. Foulis, third edition 1911; Project Gutenberg #25012).

Spine: wrap0000 (cover image), h-0 (PG header, title page, Contents, Ludovici's Translator's
Preface and Preface to the Third Edition, The Case of Wagner, Nietzsche contra Wagner, the
Selected Aphorisms of summer 1878, and the Footnotes section), h-1 (PG licence).

What this does (see POLICY.md):
  * Opening: removes the PG header (header#pg-header) and the whole div.tei-front: the title page
    ("Friedrich Nietzsche / I: The Case Of Wagner / II: Nietzsche Contra Wagner / III: Selected
    Aphorisms / Translated By / Anthony M. Ludovici / Third Edition / T. N. Foulis / 13 & 15
    Frederick Street / Edinburgh and London / 1911") and the Contents list. One opening paragraph
    is put before the Translator's Preface heading and takes over its TOC anchor (pgepubid00001),
    so it opens the Translator's Preface chapter.
  * Keeps both of Ludovici's prefaces (about 4,300 words of readable prose about Nietzsche, Wagner
    and their quarrel), but takes out his page and volume locators, which mean nothing in audio:
      "On pages 41, 44, 84, 122, 129, &c, we cannot doubt" -> "In many passages we cannot doubt";
      "(“Ecce Homo,” p. 24)" -> "(“Ecce Homo”)";
      "In the works just referred to (pp. 129 et seq. in Halévy's book, and pp. 78 et seq. in
        Lichtenberger's book), the statement" -> "In the works just referred to, the statement";
      "“Thoughts out of Season,” vol. i., and which" -> "“Thoughts out of Season,” and which";
      "(Ecce Homo, p. 88)" -> "(Ecce Homo)";
      "first published in vol. xi. of the first German Library Edition (pp. 99-129)" ->
        "first published in the first German Library Edition"; "German Library Edition
        (vol. xi. pp. 181-202), and once" -> "German Library Edition, and once";
      "aphorisms (Nos. 19 and 20, p. 89):--" -> "aphorisms (numbers 19 and 20):--";
      "While on p. 37 (the note), we read" -> "While in a note, we read";
      "the passage on p. 93 of vol i., in which" -> "the passage in which";
      "criticism, particularly on pp. 14, 15, 16, 17 and 18 of this work," -> "criticism in this
        work,"; "as Nietzsche tells us on p. 19," -> "as Nietzsche tells us,";
      "as Nietzsche rightly points out (p. 37, note), not" -> "as Nietzsche rightly points out, not".
    Paragraphs whose edit crosses inline tags are rewritten as plain text (italics are not heard).
    Ludovici's closing "ANTHONY M. LUDOVICI" is put in normal case.
  * Page numbers: the 118 "[pg ix]" ... "[pg 102]" markers (span.tei-pb) printed inside the text,
    often mid-sentence, are deleted (their empty anchors stay).
  * Footnotes: the 18 superscript markers (a#noteref_N, e.g. "Preface To The Third Edition1",
    "Senta-sentimentality.7", "Biterolf8") are deleted. Of the 18 notes in the Footnotes section:
      - 15 are the translator's and go: bibliography (2 "Fisher Unwin, 1911.", 3 "T. N. Foulis,
        1910.", 4 Chamberlain's Richard Wagner pp. 15, 16, 5 "Constable & Co., 1911."), notes on
        the edition or cross-references (1, 6, 9 "See The Will to Power, vol. ii.", 17 "See note
        on page 37") and glosses marked "Tr." (7 Senta, 8 Biterolf, 11 Hegel's German, 13 Peter
        Gast, 15 Schiller's veiled image at Sais, 16 Schiller on Goethe, 18 the Ultramontane
        party).
      - 3 are Nietzsche's own (10: "Note.--It was a real disaster for aesthetics when the word drama
        got to be translated by action..." in section 9; 12: "Was Wagner a German at all? ..." in
        the Postscript; 14: "My Genealogy of Morals contains the best exposition..." in the
        Epilogue). Following the On Liberty module, each is kept as a plain paragraph straight
        after the paragraph that carried its marker. The Greek word in note 10 is transliterated:
        "δρᾶν in Doric" -> "dran in Doric".
    The Footnotes heading, the rest of div.tei-back and their TOC entry go.
  * Nietzsche's own citation in section 3, "(“Beyond Good and Evil,” pp. 216 et seq.)", keeps the
    title and loses the page locator: "(“Beyond Good and Evil”)." (as in the Birth of Tragedy module;
    the full stop of "seq." also ended the sentence).
  * Greek: "pretends to adorn him (καλὸς Σωκράτης)" (aphorism 31) -> "(kalos Sokrates)": Nietzsche's
    own words, transliterated.
  * ALL CAPS: "A LETTER FROM TURIN, MAY 1888" -> "A Letter from Turin, May 1888",
    "“RIDENDO DICERE SEVERUM.…”" -> "“Ridendo dicere severum.…”", "THE BRIEF OF A PSYCHOLOGIST"
    -> "The Brief of a Psychologist".
  * Headings in normal case without trailing full stops: "Translator's Preface", "Preface to the
    Third Edition", "The Case of Wagner: A Musician's Problem", "Wherein I Admire Wagner",
    "Wherein I Raise Objections", "Wagner as a Danger", "A Music without a Future", "We
    Antipodes", "Where Wagner Is at Home", "Wagner as the Apostle of Chastity", "How I Got Rid of
    Wagner", "The Psychologist Speaks", "Epilogue", "Selected Aphorisms from Nietzsche's
    Retrospect of His Years of Friendship with Wagner". Nietzsche's own section and aphorism
    numbers ("1." ... "12.", "1." ... "76."), "(Summer 1878.)" and the italic sub-headings
    "Wagner's Teutonism.", "Contradictions in the Idea of Musical Drama.", "Wagner's Effects."
    stay as spoken headings.
  * For the voice: "æ"/"Æ" -> "ae"/"Ae" (21 + 2, as in the Genealogy module); "Mdme. Bovary" ->
    "Madame Bovary" (the narrator broke the paragraph after "Mdme."); "&c. &c." (aphorism 67;
    "et cetera. et cetera." after the generic pass) -> "et cetera, et cetera.".
  * Typos: "Kreus-Zeitung" -> "Kreuz-Zeitung" (the Berlin Kreuzzeitung, Second Postscript);
    "greatness-the Old Testament" -> "greatness—the" (hyphen for a dash, A Music without a Future);
    "another art—-a mocking" -> "art—a" (Epilogue 2); "C'est la rage de voulour penser" ->
    "vouloir" (aphorism 24, Doudan).
  * End: the PG licence page h-1 is dropped.
  * Chapter titles: Translator's Preface; Preface to the Third Edition; The Case of Wagner:
    Preface; Section 1 ... Section 12; Postscript; Second Postscript; Epilogue; Nietzsche contra
    Wagner: Preface; Wherein I Admire Wagner; Wherein I Raise Objections; Wagner as a Danger;
    A Music without a Future; We Antipodes; Where Wagner Is at Home; Wagner as the Apostle of
    Chastity; How I Got Rid of Wagner; The Psychologist Speaks; Nietzsche contra Wagner:
    Epilogue; Selected Aphorisms; Wagner's Teutonism; Contradictions in the Idea of Musical
    Drama; Wagner's Effects. The TOC entries of the numbered sub-sections inside Nietzsche contra
    Wagner and of the 76 single aphorisms are removed (each was a chapter of one or two
    sentences, titled "3. — 4." and the like); the numbers are still read in the text.
Kept on purpose: Nietzsche's and Ludovici's French, Latin and Italian phrases; Nietzsche's poem
"Is this the German way?" (Apostle of Chastity 1); "(See Wagner's essay, “Religion and Art.”)";
"Louis XIV."; "i.e." and "e.g."; British spellings; "Rhinoxera" (Nietzsche's pun).
"""
import re
from lxml import etree
from epubtools import XHTML, local, remove, set_text, sub, text

PFX = "25012-h-"
OPENING = ("The Case of Wagner, Nietzsche contra Wagner, and Selected Aphorisms. "
           "By Friedrich Nietzsche. Translated by Anthony M. Ludovici.")
GREEK = re.compile(r"[Ͱ-Ͽἀ-῿]")
NS = {"h": XHTML}

KEEP_NOTES = {
    10: "Note.—It was a real disaster for æsthetics when the word drama got to be translated by",
    12: "Was Wagner a German at all? There are reasons enough for putting this question.",
    14: "My “Genealogy of Morals” contains the best exposition of the antithesis",
}
DROP_NOTES = {
    1: "It should be noted that the first and second editions of these essays on Wagner appeared "
       "in pamphlet form, for which the above first preface was written.",
    2: "Fisher Unwin, 1911.",
    3: "T. N. Foulis, 1910.",
    4: "See Richard Wagner, by Houston Stuart Chamberlain (translated by G. A. Hight), pp. 15, 16.",
    5: "Constable & Co., 1911.",
    6: "See Author's Preface to “The Case of Wagner” in this volume.",
    7: "Senta is the heroine in the “Flying Dutchman”—Tr.",
    8: "A character in “Tannhauser.”—Tr.",
    9: "See “The Will to Power,” vol. ii., authorised English edition.—Tr.",
    11: "Hegel and his school wrote notoriously obscure German.—Tr.",
    13: "This undoubtedly refers to Nietzsche's only disciple and friend, Peter Gast—Tr.",
    15: "An allusion to Schiller's poem: “Das verschleierte Bild zu Sais.”—Tr.",
    16: "What Schiller said of Goethe.—Tr.",
    17: "See note on page 37.",
    18: "It should be noted that the German Catholic party is called the Ultramontane Party. The "
        "river which can thus flow over mountains is Catholicism, towards which Nietzsche thought "
        "Wagner's art to be tending.—Tr.",
}

# Paragraphs rewritten as plain text: (text found in the paragraph, [(old, new), ...]); each old once.
PARA_EDITS = [
    ("Nietzsche declares (“Ecce Homo,” p. 24) that", [
        ("(“Ecce Homo,” p. 24)", "(“Ecce Homo”)")]),
    ("In the works just referred to (pp. 129", [
        (" (pp. 129 et seq. in Halévy's book, and pp. 78 et seq. in Lichtenberger's book), the",
         ", the"),
        ("“Thoughts out of Season,” vol. i., and which", "“Thoughts out of Season,” and which")]),
    ("as Nietzsche rightly points out (p. 37, note)", [
        ("as Nietzsche rightly points out (p. 37, note), not", "as Nietzsche rightly points out, not")]),
    ("Il faut méditerraniser la musique", [
        ("(“Beyond Good and Evil,” pp. 216 et seq.)", "(“Beyond Good and Evil”).")]),
]

# (regex with spaces standing for any whitespace, replacement, expected count) inside h-0's body.
TEXT = [
    (r"On pages 41, 44, 84, 122, 129, &c, we cannot doubt", "In many passages we cannot doubt", 1),
    (r", p\. 88\)", ")", 1),
    (r"first published in vol\. xi\. of the first German Library Edition \(pp\. 99-129\) only",
     "first published in the first German Library Edition only", 1),
    (r"German Library Edition \(vol\. xi\. pp\. 181-202\), and once",
     "German Library Edition, and once", 1),
    (r"aphorisms \(Nos\. 19 and 20, p\. 89\):—", "aphorisms (numbers 19 and 20):—", 1),
    (r"While on p\. 37 \(the note\), we read:—", "While in a note, we read:—", 1),
    (r"I refer to the passage on p\. 93 of vol i\., in which", "I refer to the passage in which", 1),
    (r", particularly on pp\. 14, 15, 16, 17 and 18 of this work,", " in this work,", 1),
    (r"as Nietzsche tells us on p\. 19,", "as Nietzsche tells us,", 1),
    (r"\bMdme\. Bovary", "Madame Bovary", 1),
    (r"\bKreus-Zeitung\b", "Kreuz-Zeitung", 1),
    (r"greatness-the\b", "greatness—the", 1),
    (r"art—-a\b", "art—a", 1),
    (r"\bvoulour penser\b", "vouloir penser", 1),
    (r"et cetera\. et cetera\.", "et cetera, et cetera.", 1),
    (r"\(καλὸς Σωκράτης\)", "(kalos Sokrates)", 1),
    (r"δρᾶν in Doric", "dran in Doric", 1),
    (r"^A LETTER FROM TURIN, MAY 1888$", "A Letter from Turin, May 1888", 1),
    (r"^“RIDENDO DICERE SEVERUM\.…”$", "“Ridendo dicere severum.…”", 1),
    (r"^THE BRIEF OF A PSYCHOLOGIST$", "The Brief of a Psychologist", 1),
    (r"^ANTHONY M\. LUDOVICI$", "Anthony M. Ludovici", 1),
    (r"æ", "ae", 21),
    (r"Æ", "Ae", 2),
]

# In-text headings (whitespace-collapsed text -> new text).
HEADINGS = {
    "Translator's Preface.": "Translator's Preface",
    "Preface To The Third Edition": "Preface to the Third Edition",
    "The Case Of Wagner: A Musician's Problem": "The Case of Wagner: A Musician's Problem",
    "Wherein I Admire Wagner.": "Wherein I Admire Wagner",
    "Wherein I Raise Objections.": "Wherein I Raise Objections",
    "Wagner As A Danger.": "Wagner as a Danger",
    "A Music Without A Future.": "A Music without a Future",
    "We Antipodes.": "We Antipodes",
    "Where Wagner Is At Home.": "Where Wagner Is at Home",
    "Wagner As The Apostle Of Chastity.": "Wagner as the Apostle of Chastity",
    "How I Got Rid Of Wagner.": "How I Got Rid of Wagner",
    "The Psychologist Speaks.": "The Psychologist Speaks",
    "Epilogue.": "Epilogue",
    "Selected Aphorisms from Nietzsche's Retrospect of his Years of Friendship with Wagner.":
        "Selected Aphorisms from Nietzsche's Retrospect of His Years of Friendship with Wagner",
}

# TOC, by anchor id: new title, or None to drop the entry (its text joins the previous chapter).
TOC = {0: None, 1: "Translator's Preface", 2: "Preface to the Third Edition",
       3: "The Case of Wagner: Preface", 4: None,
       17: "Postscript", 18: "Second Postscript", 19: "Epilogue",
       20: "Nietzsche contra Wagner: Preface", 21: None,
       22: "Wherein I Admire Wagner", 23: "Wherein I Raise Objections", 24: "Wagner as a Danger",
       25: None, 26: None, 27: "A Music without a Future", 28: "We Antipodes",
       29: "Where Wagner Is at Home", 30: "Wagner as the Apostle of Chastity",
       31: None, 32: None, 33: None, 34: "How I Got Rid of Wagner", 35: None, 36: None,
       37: "The Psychologist Speaks", 38: None, 39: None, 40: None,
       41: "Nietzsche contra Wagner: Epilogue", 42: None, 43: None,
       44: "Selected Aphorisms", 81: "Wagner's Teutonism",
       97: "Contradictions in the Idea of Musical Drama", 122: "Wagner's Effects", 125: None}
for _n in range(5, 17):
    TOC[_n] = f"Section {_n - 4}"
for _n in list(range(45, 81)) + list(range(82, 97)) + list(range(98, 122)) + [123, 124]:
    TOC[_n] = None


def ws(pattern):
    return pattern.replace(" ", r"\s+")


def one(page, q):
    hits = page.xpath(q)
    assert len(hits) == 1, f"{page.name}: {q} matched {len(hits)}"
    return hits[0]


def P(s, id=None):
    el = etree.Element(f"{{{XHTML}}}p")
    el.set("class", "tei tei-p")
    el.text = s
    if id:
        el.set("id", id)
    el.tail = "\n"
    return el


def fix(book):
    h0 = book.page(PFX + "0.html")
    body = h0.body()

    # ---- PG header, title page, Contents ---------------------------------------------------------
    remove(one(h0, "//h:header[@id='pg-header']"))
    front = one(h0, "//h:div[@class='tei tei-front']")
    ft = text(front)
    assert ft.startswith("Friedrich Nietzsche I: The Case Of Wagner II: Nietzsche Contra Wagner "
                         "III: Selected Aphorisms Translated By Anthony M. Ludovici Third Edition "
                         "T. N. Foulis 13 & 15 Frederick Street Edinburgh and London 1911 Contents "
                         "Translator's Preface."), ft
    assert ft.endswith("Friendship with Wagner.Footnotes"), ft
    remove(front)

    # ---- opening paragraph takes over the Translator's Preface anchor ------------------------------
    tp = one(h0, "//h:h1[@id='pgepubid00001']")
    assert text(tp) == "Translator's Preface.", text(tp)
    del tp.attrib["id"]
    tp.addprevious(P(OPENING, id="pgepubid00001"))

    # ---- page numbers ------------------------------------------------------------------------------
    pbs = h0.all("span", cls="tei-pb")
    assert len(pbs) == 118, len(pbs)
    for s in pbs:
        assert re.fullmatch(r"\[pg [0-9ivxl]+\]", text(s)), text(s)
        remove(s)

    # ---- footnotes ---------------------------------------------------------------------------------
    for n in range(1, 19):
        a = one(h0, f"//h:a[@id='noteref_{n}']")
        assert text(a) == str(n), (n, text(a))
        para = a.getparent()
        while local(para) not in ("p", "h1"):
            para = para.getparent()
        remove(a)
        dd = one(h0, f"//h:a[@id='note_{n}']/../following-sibling::h:dd[1]")
        t = text(dd)
        if n in DROP_NOTES:
            assert t == DROP_NOTES[n], (n, t)
            continue
        assert t.startswith(KEEP_NOTES[n]) and local(para) == "p", (n, t[:90])
        dd.tag = f"{{{XHTML}}}p"
        dd.set("class", "tei tei-p")
        dd.text = (dd.text or "").lstrip()
        para.addnext(dd)
        dd.tail = "\n"
    back = one(h0, "//h:div[@class='tei tei-back']")
    left = [text(dd) for dd in back.xpath(".//h:dd", namespaces=NS)]
    assert left == [DROP_NOTES[n] for n in sorted(DROP_NOTES)], left
    assert text(back).startswith("Footnotes 1.It should be noted"), text(back)[:40]
    remove(back)
    assert not h0.xpath("//*[contains(@class,'tei-noteref')]")

    # ---- paragraphs whose edits cross inline tags ---------------------------------------------------
    for start, edits in PARA_EDITS:
        ps = [p for p in h0.all("p") if start in text(p)]
        assert len(ps) == 1, (start, len(ps))
        t = text(ps[0])
        for old, new in edits:
            assert t.count(old) == 1, (old, t.count(old))
            t = t.replace(old, new)
        set_text(ps[0], t)

    # ---- text fixes ---------------------------------------------------------------------------------
    for pat, rep, n in TEXT:
        got = sub(body, ws(pat), rep, re.M)
        assert got == n, f"{pat!r}: expected {n}, found {got}"
    assert not GREEK.search(text(body)), GREEK.search(text(body))
    assert not re.search(r"\bpp?\. \d|\bvol\. [ivx]|\[pg ", text(body)), \
        re.search(r".{40}(\bpp?\. \d|\bvol\. [ivx]|\[pg ).{40}", text(body))

    # ---- headings ---------------------------------------------------------------------------------
    seen = set()
    for h in h0.xpath("//h:h1|//h:h2|//h:h3|//h:h4"):
        t = text(h)
        if t in HEADINGS:
            assert t not in seen or t == "Epilogue.", t
            seen.add(t)
            set_text(h, HEADINGS[t])
        else:
            assert (re.fullmatch(r"\d+\.", t) or t in ("Preface", "Postscript", "Second Postscript",
                    "Epilogue", "Nietzsche contra Wagner", "(Summer 1878.)", "Wagner's Teutonism.",
                    "Contradictions in the Idea of Musical Drama.", "Wagner's Effects.")), t
    assert seen == set(HEADINGS), set(HEADINGS) - seen

    # ---- licence page -----------------------------------------------------------------------------
    lic = book.page(PFX + "1.html")
    assert lic.xpath("//*[@id='pg-footer']") and not lic.xpath("//*[starts-with(@id,'pgepubid')]"), \
        "licence page not as expected"
    book.drop_page(PFX + "1.html")

    # ---- table of contents ------------------------------------------------------------------------
    done = set()

    def retitle(src, t):
        m = re.search(r"#pgepubid(\d{5})$", src)
        assert m, (src, t)
        n = int(m.group(1))
        assert n in TOC, (n, t)
        done.add(n)
        return TOC[n]
    book._edit_toc(retitle)
    assert done == set(TOC), set(TOC) - done
    book.set_meta(title="The Case of Wagner", author="Friedrich Nietzsche")
