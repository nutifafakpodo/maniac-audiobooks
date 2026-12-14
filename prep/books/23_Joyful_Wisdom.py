"""The Joyful Wisdom ("La Gaya Scienza"), Friedrich Nietzsche, tr. Thomas Common, poetry rendered
by Paul V. Cohn and Maude D. Petre (Levy edition, vol. 10, T. N. Foulis 1910; Project Gutenberg #52881).

Spine: h-0 PG header + title pages, h-1 CONTENTS table, h-2 Editorial Note, h-3 Preface to the
Second Edition, h-4 Jest, Ruse and Revenge, h-5..h-9 Books First-Fifth, h-10/h-11 Appendix (Songs
of Prince Free-as-a-Bird) with the FOOTNOTES block at the end of h-11, h-12 Transcriber's Note,
h-13 PG licence.

What this does (see POLICY.md):
  * Front and back matter: drops page h-0 (the PG header, the transcriber's cover note "This cover
    was produced by the Transcriber and is in the public domain", the series title "The Complete
    Works of Friedrich Nietzsche ... Edited by Dr Oscar Levy, Volume Ten", the portrait, the half
    title, "Of the First Edition of One Thousand Five Hundred Copies this is No.", the title page
    with its translator credits, the T. N. Foulis imprint, 1910, "ALL RIGHTS RESERVED" and "Printed
    at The Darien Press, Edinburgh"), h-1 (the CONTENTS table with page numbers), h-12 (the
    transcriber's note on spelling and hyphenation) and h-13 (the PG licence).
    One opening paragraph is put at the top of h-2 and takes over the Editorial Note's TOC anchor,
    followed by the four-line motto of the title page ("I stay to mine house confined, ...", the
    rhyme Nietzsche put over the second edition), which is the author's and is kept.
    Oscar Levy's Editorial Note (about 260 words of prose about the book and the translation of
    the poems) is kept. Nietzsche's Preface (with its "Ruta, near Genoa, Autumn, 1886" dateline)
    is kept.
  * Footnotes: the 17 footnote bodies (div.footnotes at the end of h-11, with its "FOOTNOTES:"
    heading and TOC entry) are deleted: 11 are the translators' glosses signed "Tr.", "TR." or
    "P. V. C." (Schiller's "Veiled Image of Sais", "Kopf zu waschen", Uhland, Goethe's "Egmont"
    and "Faust" with Bayard Taylor's 8-line rendering of the Chorus Mysticus...), 5 are credit
    lines "Translated by Miss M. D. Petre" (two add "Inserted by permission of the editor of the
    Nation"), and one explains "A and O". Their 17 [n] reference links and a#r* targets go too,
    and so does the bracket-less "(ref. same footnote)" marker after "sorrowful unto death"?
    (Book First, section 12), which the narrator was reading aloud.
  * Section 99: the translators' source reference "(Richard Wagner in Bayreuth, Vol. I. of this
    Translation, pp. 199-200)." becomes "(Richard Wagner in Bayreuth)." (Nietzsche's own citation
    of his essay stays; the volume and page numbers of the English edition go).
  * Greek: "the most unscrupulous πολύτροποι" (section 344) -> "polytropoi".
  * Headings: put in normal case, one paragraph each: "Editorial Note.", "Preface to the Second
    Edition.", "Jest, Ruse and Revenge: A Prelude in Rhyme.", "Book First." ... "Book Fourth:
    Sanctus Januarius.", "Book Fifth: We Fearless Ones.", "Appendix: Songs of Prince
    Free-as-a-Bird.", and the 14 poem titles of the Appendix ("To Goethe.", "The Poet's Call.",
    ... "A Dancing Song to the Mistral Wind.").
  * The Turenne epigraph of Book Fifth ("Carcasse, tu trembles? ...") was set as three broken
    lines of one sentence; it is joined into one line.
  * Typography for the voice: "æ"/"Æ" -> "ae"/"Ae" (Caesar, aesthetic, formulae, Aeschylus,
    crimen laesae majestatis divinae ...); "i.e." -> "that is" (Preface 3); "M. Montaigne" ->
    "Monsieur Montaigne" (22); "St Augustine", "St Petersburg", "St Mark" -> "Saint ..." (3);
    regnal numerals "Louis XIV." (3) -> "Louis the Fourteenth", "Pope Leo X." -> "Pope Leo the
    Tenth" (the narrator otherwise reads the letters and ends the sentence at the full stop).
  * Typo: "Rather then patched-up friendship, take." -> "Rather than" (Prelude 14).
  * Chapter titles: the TOC had one entry per numbered section and per poem (478 entries; the
    narrator made 390 chapters titled "2. — 3.", "BOOK FIRST — 1." ...). The section and poem
    entries are removed, so the chapters are: Editorial Note, Preface to the Second Edition,
    Jest, Ruse and Revenge: A Prelude in Rhyme, Book First, Book Second, Book Third, Book Fourth:
    Sanctus Januarius, Book Fifth: We Fearless Ones, Appendix: Songs of Prince Free-as-a-Bird.
Kept on purpose: Nietzsche's section numbers 1-383 and the numbers 1-63 of the Prelude's poems
(both his own); the section captions; the "A." / "B." speaker labels in Prelude poems 4 and 32;
the Book Fourth dedication poem and its "Genoa, January 1882" line; Latin, French and German
phrases in Latin script; the translator's one-word gloss '"Deutschen" (Germans)' (section 146);
Nietzsche's double dashes ("——But let us leave Herr Nietzsche").
"""
import re
from lxml import etree
from epubtools import XHTML, remove, set_text, sub, text

PFX = "3873631692539383499_52881-h-"
OPENING = ("The Joyful Wisdom (La Gaya Scienza). By Friedrich Nietzsche. Translated by Thomas Common, "
           "with poetry rendered by Paul V. Cohn and Maude D. Petre.")
MOTTO = ["I stay to mine house confined,", "Nor graft my wits on alien stock;",
         "And mock at every master mind", "That never at itself could mock."]
GREEK = re.compile(r"[Ͱ-Ͽἀ-῿]")

# (page, regex, replacement, expected count)
FIXES = [
    (9, r"πολύτροποι", "polytropoi", 1),
    (6, r"^, Vol\. I\. of this Translation,\s+pp\. 199-200\)\.$", ").", 1),   # tail of <i>Richard Wagner in Bayreuth</i>
    (3, r"^i\.e\.$", "that is", 1),                                          # inside <i>
    (5, r"the arrival of M\. Montaigne", "the arrival of Monsieur Montaigne", 1),
    (9, r"—St\s+Augustine was", "—Saint Augustine was", 1),
    (9, r"in the St Petersburg style", "in the Saint Petersburg style", 1),
    (11, r"^Once more, St Mark,", "Once more, Saint Mark,", 1),
    (7, r"Pope Leo X\.\s+once", "Pope Leo the Tenth once", 1),
    (4, r"^Rather then patched-up friendship, take\.$", "Rather than patched-up friendship, take.", 1),
]
LOUIS = [   # Louis XIV. (3), wherever they are
    (r"court of Louis XIV\. \(to cite", "court of Louis the Fourteenth (to cite"),
    (r"nobility had in Louis XIV\. This nobility", "nobility had in Louis the Fourteenth. This nobility"),
    (r"even under Louis XIV\.$", "even under Louis the Fourteenth."),
]

HEADINGS = [   # (page, tag, old text, new text)
    (2, "h2", "EDITORIAL NOTE", "Editorial Note."),
    (3, "h2", "PREFACE TO THE SECOND EDITION.", "Preface to the Second Edition."),
    (4, "h2", "JEST, RUSE AND REVENGE. A PRELUDE IN RHYME.", "Jest, Ruse and Revenge: A Prelude in Rhyme."),
    (5, "h2", "BOOK FIRST", "Book First."),
    (6, "h2", "BOOK SECOND", "Book Second."),
    (7, "h2", "BOOK THIRD", "Book Third."),
    (8, "h2", "BOOK FOURTH SANCTUS JANUARIUS", "Book Fourth: Sanctus Januarius."),
    (9, "h2", "BOOK FIFTH WE FEARLESS ONES", "Book Fifth: We Fearless Ones."),
    (10, "h2", "APPENDIX SONGS OF PRINCE FREE-AS-A-BIRD", "Appendix: Songs of Prince Free-as-a-Bird."),
    (10, "h3", "TO GOETHE.", "To Goethe."),
    (10, "h3", "THE POET'S CALL.", "The Poet's Call."),
    (10, "h3", "IN THE SOUTH.", "In the South."),
    (10, "h3", "BEPPA THE PIOUS.", "Beppa the Pious."),
    (10, "h3", "THE BOAT OF MYSTERY.", "The Boat of Mystery."),
    (10, "h3", "AN AVOWAL OF LOVE (during which, however, the poet fell into a pit).",
     "An Avowal of Love (during which, however, the poet fell into a pit)."),
    (10, "h3", "SONG OF A THEOCRITEAN GOATHERD.", "Song of a Theocritean Goatherd."),
    (10, "h3", '"SOULS THAT LACK DETERMINATION."', '"Souls That Lack Determination."'),
    (11, "h2", "THE FOOL'S DILEMMA.", "The Fool's Dilemma."),
    (11, "h3", "RIMUS REMEDIUM (or a Consolation to Sick Poets).", "Rimus Remedium (or a Consolation to Sick Poets)."),
    (11, "h3", "MY BLISS.", "My Bliss."),
    (11, "h3", "COLUMBUS REDIVIVUS.", "Columbus Redivivus."),
    (11, "h3", "SILS-MARIA.", "Sils-Maria."),
    (11, "h3", "A DANCING SONG TO THE MISTRAL WIND.", "A Dancing Song to the Mistral Wind."),
]

TOC = {
    "EDITORIAL NOTE": "Editorial Note",
    "PREFACE TO THE SECOND EDITION.": "Preface to the Second Edition",
    "JEST, RUSE AND REVENGE. A PRELUDE IN RHYME.": "Jest, Ruse and Revenge: A Prelude in Rhyme",
    "BOOK FIRST": "Book First",
    "BOOK SECOND": "Book Second",
    "BOOK THIRD": "Book Third",
    "BOOK FOURTH SANCTUS JANUARIUS": "Book Fourth: Sanctus Januarius",
    "BOOK FIFTH WE FEARLESS ONES": "Book Fifth: We Fearless Ones",
    "APPENDIX SONGS OF PRINCE FREE-AS-A-BIRD": "Appendix: Songs of Prince Free-as-a-Bird",
}
# TOC entries removed: every numbered section/poem, the Appendix poem titles and FOOTNOTES:.
TOC_DROP = {"1. Invitation.", "TO GOETHE.[15]", "THE POET'S CALL.", "IN THE SOUTH.[16]", "BEPPA THE PIOUS.",
            "THE BOAT OF MYSTERY.", "AN AVOWAL OF LOVE (during which, however, the poet fell into a pit).",
            "SONG OF A THEOCRITEAN GOATHERD.", '"SOULS THAT LACK DETERMINATION."', "THE FOOL'S DILEMMA.",
            "RIMUS REMEDIUM (or a Consolation to Sick Poets).", "MY BLISS.", "COLUMBUS REDIVIVUS.",
            "SILS-MARIA.", "A DANCING SONG TO THE MISTRAL WIND.[17]", "FOOTNOTES:"}


def P(s):
    el = etree.Element(f"{{{XHTML}}}p")
    el.text = s
    return el


def fix(book):
    pages = {int(m.group(1)): p for p in book.pages() if (m := re.search(r"52881-h-(\d+)\.htm", p.name))}
    assert sorted(pages) == list(range(14)), sorted(pages)

    # --- Pages dropped whole: title pages, contents, transcriber's note, licence.
    t0 = text(pages[0].body())
    for s in ("START OF THE PROJECT GUTENBERG EBOOK", "This cover was produced by the Transcriber",
              "VOLUME TEN", "One Thousand Five Hundred", "TRANSLATED BY THOMAS COMMON",
              "I stay to mine house confined,", "That never at itself could mock.",
              "T. N. FOULIS", "ALL RIGHTS RESERVED", "Printed at The Darien Press, Edinburgh."):
        assert s in t0, s
    assert not pages[0].all("p", cls="c010") and len(t0) < 2200, len(t0)
    t1 = text(pages[1].body())
    assert t1.startswith("CONTENTS PAGE Editorial Note vii Preface to the Second Edition 1") and len(t1) < 400, t1
    t12 = text(pages[12].body())
    assert t12 == ("Transcriber's Note The original spelling and punctuation has been retained. "
                   "Variations in hyphenation and compound words have been preserved."), t12
    assert pages[13].xpath("//*[@id='pg-footer']")
    for n in (0, 1, 12, 13):
        book.drop_page(f"{PFX}{n}.htm")

    # --- Opening paragraph and motto at the top of the Editorial Note (h-2).
    p2 = pages[2]
    h = p2.xpath("//h:h2[@id='pgepubid00002']")
    assert len(h) == 1 and text(h[0]) == "EDITORIAL NOTE"
    del h[0].attrib["id"]
    chap = h[0].getparent()
    assert chap.getparent() is p2.body() and p2.body().index(chap) == 0
    op = P(OPENING)
    op.set("id", "pgepubid00002")
    chap.addprevious(op)
    for line in MOTTO:
        chap.addprevious(P(line))

    # --- Footnotes: bodies, reference links and their targets, the "(ref. same footnote)" marker.
    fdiv = pages[11].all("div", cls="footnotes")
    assert len(fdiv) == 1
    bodies = fdiv[0].xpath("./h:div[@class='footnote']", namespaces={"h": XHTML})
    assert len(bodies) == 17 and [b.get("id") for b in bodies] == [f"f{i}" for i in range(1, 18)]
    for b in bodies:
        assert re.match(r"\d+\. ", text(b)), text(b)
    assert text(fdiv[0]).startswith("FOOTNOTES: 1. This means literally")
    pb = fdiv[0].getprevious()      # the page-break rule before it
    assert pb is not None and pb.get("class") == "pbb" and text(pb) == ""
    remove(pb)
    remove(fdiv[0])
    refs, targets = [], []
    for n in range(3, 12):
        refs += [a for a in pages[n].all("a", cls="c011") if (a.get("href") or "").startswith(f"{PFX}11.htm.xhtml#f")]
        targets += [a for a in pages[n].all("a", id_prefix="r") if re.fullmatch(r"r\d+", a.get("id"))]
    assert len(refs) == 17 and all(re.fullmatch(r"\[\d+\]", text(a)) for a in refs), [text(a) for a in refs]
    assert len(targets) == 17 and all(not text(a) for a in targets)
    for a in refs + targets:
        remove(a)
    small = pages[5].all("span", cls="small")
    assert len(small) == 1 and text(small[0]) == "(ref. same footnote)"
    remove(small[0])

    # --- Headings in normal case, one line each.
    for n, tag, old, new in HEADINGS:
        hs = [e for e in pages[n].all(tag) if text(e) == old]
        assert len(hs) == 1, (n, old, [text(e) for e in pages[n].all(tag)][:5])
        set_text(hs[0], new)

    # --- Book Fifth epigraph: one sentence set as three lines.
    lines = [d for d in pages[9].all("div", cls="line")][:4]
    assert [text(d) for d in lines] == ['"Carcasse, tu trembles? Tu', "tremblerais bien davantage, si",
                                        'tu savais, où je te mène."—', "Turenne."], [text(d) for d in lines]
    set_text(lines[0], '"Carcasse, tu trembles? Tu tremblerais bien davantage, si tu savais, où je te mène."—')
    remove(lines[1])
    remove(lines[2])

    # --- Greek, citation, spoken forms, typo.
    bad = []
    for n, pat, rep, want in FIXES:
        got = sub(pages[n].body(), pat, rep, re.M)
        if got != want:
            bad.append((n, pat, got, want))
    for pat, rep in LOUIS:
        got = sum(sub(pages[n].body(), pat, rep, re.M) for n in range(2, 12))
        if got != 1:
            bad.append(("Louis", pat, got, 1))
    assert not bad, bad

    # --- Ligatures: æ -> ae, Æ -> Ae.
    k = sum(sub(pages[n].body(), "æ", "ae") + sub(pages[n].body(), "Æ", "Ae") for n in range(2, 12))
    assert k == 28, k
    for n in range(2, 12):
        t = text(pages[n].body())
        assert not GREEK.search(t) and "æ" not in t and "Æ" not in t, n
        assert "[" not in t and "]" not in t, n

    # --- Table of contents: one chapter per part.
    toc = [t for _, t in book.toc_titles()]
    for t in toc:
        assert t in TOC or t in TOC_DROP or re.fullmatch(r"\d+\.", t), t
    assert sum(1 for t in toc if re.fullmatch(r"\d+\.", t)) == 4 + 62 + 383, len(toc)
    assert set(TOC) <= set(toc)
    # (the nav's page list, "i" ... "374", is left alone: TOC.get(t, t))
    book.retitle(lambda t: None if (t in TOC_DROP or re.fullmatch(r"\d+\.", t)) else TOC.get(t, t))

    book.set_meta(title="The Joyful Wisdom", author="Friedrich Nietzsche")
