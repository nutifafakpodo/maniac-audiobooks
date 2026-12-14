"""Human, All-Too-Human: A Book for Free Spirits, Part II (Miscellaneous Maxims and Opinions; The
Wanderer and His Shadow), Friedrich Nietzsche, tr. Paul V. Cohn (Macmillan, New York 1913, the
Levy edition's vol. 7; Project Gutenberg #37841, a TEI transcription).

Spine: wrap0000 cover image, h-0 PG header, h-1 title page + Contents, h-2 Translator's
Introduction + Preface, h-3..h-6 Miscellaneous Maxims and Opinions (1-408), h-7 an empty page
holding only the page number "[pg 181]", h-8..h-11 The Wanderer and His Shadow (opening dialogue,
1-350, closing dialogue), h-12 Footnotes, h-13 PG licence.

What this does (see POLICY.md):
  * Front and back matter: drops h-0 (PG header), h-1 (the title page read line by line:
    "Friedrich Nietzsche / Human / All-Too-Human / A Book For Free Spirits / Part II / Translated
    By / Paul V. Cohn, B.A. / New York / The MacMillan Company / 1913", and the Contents list),
    h-7 (nothing but "[pg 181]"), h-12 (the Footnotes page) and h-13 (PG licence). One opening
    paragraph is put at the top of h-2 and takes over the Translator's Introduction's TOC anchor.
  * Paul V. Cohn's Translator's Introduction (about 700 words of prose about the book) is kept.
    Its page references to this edition "(p. 60, No. 113)", "(p. 77, No. 150)", "(p. 81, No. 162)"
    become "(aphorism 113)" etc.; the signature "P. V. C." becomes "Paul V. Cohn.". His closing
    thanks to Thomas Common is a sentence of his prose and stays.
  * Page numbers: the 281 "[pg 013]"-style page markers (span.tei-pb), which the narrator read
    aloud in mid-sentence ("of his professorship [pg viii] at Bâle"), are deleted (all 365 in the
    kept pages; the empty a.tei-anchor targets stay).
  * Footnotes: the 31 superscript reference numbers, read glued to the words ("apologia1",
    "down!2", "“dog”31"), are deleted; the footnote bodies go with page h-12. All are the
    translator's glosses, 30 signed "—Tr." (word plays such as Gewissen/Wissen, Mitfreude,
    Barockstil, Freizügig, Freudenschaften/Leidenschaften, Aufklärung; Bible references; Schiller;
    Herostratus; Penthesilea; Arria; Pythagoras; "Stendhal"; the note that the original has
    "seventh"; Diogenes with Greek "κυών"), and one unsigned (Schiller's Wallenstein, quoted in
    German and English).
  * Translator's gloss in brackets: "the word Mensch [man] means 'the measurer'" -> "the word
    Mensch means 'the measurer'" (The Wanderer and His Shadow 21).
  * Headings: "Part I. Miscellaneous Maxims And Opinions." -> "Part I: Miscellaneous Maxims and
    Opinions.", "Part II. The Wanderer And His Shadow." -> "Part II: The Wanderer and His Shadow."
  * Spoken forms: "Louis xiv." (small caps, Maxims 171) and "Louis XIV." (Wanderer 63) -> "Louis
    the Fourteenth"; "St. Martin's Summer" -> "Saint Martin's Summer" (Wanderer 109); "i.e." ->
    "that is" (Wanderer 22); "e.g." -> "for example" (Wanderer 23);
    ligatures "æ"/"Æ" -> "ae"/"Ae" (16: aesthetics, mediaeval, Judaeo-, formulae, aeons ...).
  * Chapter titles: the TOC had one entry per aphorism (765 numbered entries, so the narrator made
    660 chapters titled "1.", "6. — 7." ...). They are removed, with "Contents" and "Footnotes",
    leaving: Translator's Introduction, Preface, Part I: Miscellaneous Maxims and Opinions, Part
    II: The Wanderer and His Shadow.
Kept on purpose: Nietzsche's numbers for the Preface's sections 1-7 and the aphorisms (1-408,
1-350); the captions; the Wanderer/Shadow dialogue; the "Sils-Maria, Upper Engadine, September,
1886" dateline; Latin, French and German phrases in Latin script; Nietzsche's own reference "on
page 46 of the above-named work" (Preface 1). The source is a clean transcription: a dictionary
and punctuation scan found no OCR errors to correct.
"""
import re
from lxml import etree
from epubtools import XHTML, remove, set_text, sub, text

PFX = "1044634056838981591_37841-h-"
OPENING = ("Human, All-Too-Human: A Book for Free Spirits, Part Two. By Friedrich Nietzsche. "
           "Translated by Paul V. Cohn.")

# (page, regex, replacement, expected count). Matches stay inside one text node.
FIXES = [
    (2, r"\(p\. , No\. (\d+)\)", r"(aphorism \1)", 3),          # after the page links are removed
    (2, r"^P\. V\. C\.$", "Paul V. Cohn.", 1),
    (8, r"^ \[man\] means", " means", 1),                         # tail of <span>Mensch</span>
    (4, r"the age of Louis\s+$", "the age of Louis the Fourteenth", 1),
    (4, r"^xiv\.$", "", 1),                                       # small-caps numeral after it
    (8, r"the society of Louis XIV\.:", "the society of Louis the Fourteenth:", 1),
    (9, r"^St\. Martin's Summer$", "Saint Martin's Summer", 1),
    (8, r"^i\.e\.$", "that is", 1),
    (8, r"^e\.g\.$", "for example", 1),
]

TOC = {"Translator's Introduction.": "Translator's Introduction", "Preface.": "Preface",
       "Part I. Miscellaneous Maxims And Opinions.": "Part I: Miscellaneous Maxims and Opinions",
       "Part II. The Wanderer And His Shadow.": "Part II: The Wanderer and His Shadow"}
TOC_DROP = {"Contents", "Footnotes"}


def P(s, **attrs):
    el = etree.Element(f"{{{XHTML}}}p")
    el.text = s
    for k, v in attrs.items():
        el.set(k, v)
    return el


def fix(book):
    pages = {int(m.group(1)): p for p in book.pages() if (m := re.search(r"37841-h-(\d+)\.html", p.name))}
    assert sorted(pages) == list(range(14)), sorted(pages)
    content = [pages[n] for n in (2, 3, 4, 5, 6, 8, 9, 10, 11)]

    # --- Pages dropped whole.
    t0 = text(pages[0].body())
    assert "START OF THE PROJECT GUTENBERG EBOOK" in t0 and len(t0) < 1000, len(t0)
    t1 = text(pages[1].body())
    assert t1 == ("Friedrich Nietzsche Human All-Too-Human A Book For Free Spirits Part II Translated By "
                  "Paul V. Cohn, B.A. New York The MacMillan Company 1913 Contents Translator's Introduction. "
                  "Preface. Part I. Miscellaneous Maxims And Opinions. Part II. The Wanderer And His Shadow. "
                  "Footnotes"), t1
    assert text(pages[7].body()) == "[pg 181]"
    t12 = text(pages[12].body())
    assert t12.startswith("Footnotes 1. “Foreword” and “forword”") and t12.endswith("derived its name from κυών (dog).—Tr.")
    assert len(pages[12].all(cls="tei-notetext")) == 31 and t12.count("—Tr.") == 30
    assert pages[13].xpath("//*[@id='pg-footer']")
    for n in (0, 1, 7, 12, 13):
        book.drop_page(f"{PFX}{n}.html")

    # --- Opening paragraph before the Translator's Introduction heading.
    h = pages[2].xpath("//h:h1[@id='pgepubid00001']")
    assert len(h) == 1 and text(h[0]) == "Translator's Introduction."
    del h[0].attrib["id"]
    h[0].addprevious(P(OPENING, id="pgepubid00001"))

    # --- Page markers, footnote references, page links in the Introduction.
    pbs = [s for pg in content for s in pg.all("span", cls="tei-pb")]
    assert len(pbs) == 365 and all(re.fullmatch(r"\[pg [0-9ivx]+\]", text(s)) for s in pbs), len(pbs)
    for s in pbs:
        remove(s)
    refs = [a for pg in content for a in pg.all("a", id_prefix="noteref_")]
    assert len(refs) == 31 and all(re.fullmatch(r"\d+", text(a)) for a in refs)
    assert sorted(int(text(a)) for a in refs) == list(range(1, 32))
    for a in refs:
        remove(a)
    links = pages[2].all("a", cls="tei-ref")
    assert [text(a) for a in links] == ["60", "77", "81"]
    for a in links:
        remove(a)

    # --- Headings.
    for n, hid, old, new in [(3, "pgepubid00010", "Part I. Miscellaneous Maxims And Opinions.",
                              "Part I: Miscellaneous Maxims and Opinions."),
                             (8, "pgepubid00419", "Part II. The Wanderer And His Shadow.",
                              "Part II: The Wanderer and His Shadow.")]:
        hs = pages[n].xpath(f"//*[@id='{hid}']")
        assert len(hs) == 1 and text(hs[0]) == old, [text(e) for e in hs]
        set_text(hs[0], new)

    # --- Text fixes.
    bad = []
    for n, pat, rep, want in FIXES:
        got = sub(pages[n].body(), pat, rep)
        if got != want:
            bad.append((n, pat, got, want))
    assert not bad, bad

    # --- Ligatures, and nothing left in brackets, Greek, or as abbreviations.
    k = sum(sub(pg.body(), "æ", "ae") + sub(pg.body(), "Æ", "Ae") for pg in content)
    assert k == 16, k
    for pg in content:
        t = text(pg.body())
        assert not re.search(r"[Ͱ-Ͽἀ-῿æÆ\[\]]", t), pg.name
        assert not re.search(r"\b(i\.e\.|e\.g\.|St\.|xiv\.|XIV\.)", t), pg.name

    # --- Table of contents: one chapter per part.
    toc = [t for _, t in book.toc_titles()]
    numbered = [t for t in toc if re.fullmatch(r"\d+\.", t)]
    assert len(numbered) == 7 + 408 + 350, len(numbered)
    for t in toc:
        assert t in TOC or re.fullmatch(r"\d+\.", t), t
    assert set(TOC) <= set(toc)
    book.retitle(lambda t: None if (t in TOC_DROP or re.fullmatch(r"\d+\.", t)) else TOC.get(t, t))

    book.set_meta(title="Human, All-Too-Human, Part Two", author="Friedrich Nietzsche")
