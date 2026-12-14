"""The Genealogy of Morals, Friedrich Nietzsche, tr. Horace B. Samuel; with the fragment
"Peoples and Countries", tr. J. M. Kennedy (Levy edition, vol. 13, 1913; Project Gutenberg #52319).

What this does (see POLICY.md):
  * Front and back matter: the Gutenberg header (header#pg-header) and the licence page (h-3)
    are dropped. The title page (title, "A Polemic by", translator lines, portrait, series
    title, "Volume Eight", the T. N. Foulis imprint and 1913) and the CONTENTS list are deleted
    and replaced by one opening paragraph, which starts the first chapter. Oscar Levy's
    104-word Editor's Note (readable prose about the work) is kept.
  * Headings: "FIRST/SECOND/THIRD ESSAY." sat in their own h5 at the end of the previous
    chapter; they are merged into the essay headings ("First Essay: ..."). All headings are put
    in normal case; Kennedy's credit line reads "Translated by J. M. Kennedy."; the bracketed
    editor's note at the start of Peoples and Countries (one sentence saying what the fragments
    are) loses its brackets so it is read (the narrator skips bracketed paragraphs).
  * Footnotes: the 11 footnote bodies (div.footnote at the top of h-1 and h-2, mostly Samuel's
    "H. B. S." glosses on German words) and their 11 [n] reference links are deleted. (The empty
    page-number spans are not read and are left for the NCX page list.)
  * Greek: the 23 Greek words (First Essay sections 5, 10, 11; two places in the Third Essay)
    are part of Nietzsche's sentences and are transliterated (esthlos, kakos, deilos, agathos,
    melas, eu prattein, gennaios, rhathymia, eis heauton, chasm' odonton ...); in the same
    places the stray "]" after "mochtheros" and the "ε" in "nobleε-born" are dropped.
  * Translator's "(sic)" after "misunderstanded" (Second Essay, section 24) is deleted.
  * Typography for the voice: "æ"/"Æ" written "ae"/"Ae" (53 + 1); "â priori" -> "a priori",
    "quâ" -> "qua"; "St." -> "Saint" (5; the narrator otherwise breaks the sentence after "St.");
    "Aph."/"Aphs." -> "Aphorism"/"Aphorisms" and "cp." -> "compare" in Nietzsche's own
    cross-references; the Third Essay's doubled en dashes "––" -> "—", en dashes used as hyphens
    ("pre–dominance") -> "-"; stray spaces around em dashes and quotes removed.
  * Section number "11" (First Essay) gets its full stop.
  * OCR / typesetting errors fixed, each listed in TYPOS below (e.g. "ascetic idea]" -> "ideal",
    "Ail sufferers" -> "All", "rights for strong ideals" -> "fights", "bad science" -> "bad
    conscience", "casual explanation" -> "causal", "to to be had", "Ubigaudeam"), plus two
    words lost at page breaks: the space in "enterprises,Pericles" and the "to" in "we felt
    bound give" (fixed in the tail of the empty page-number span).
  * Chapter titles: Editor's Note, Preface, First Essay: Good and Evil, Good and Bad,
    Second Essay: Guilt, Bad Conscience, and the Like, Third Essay: What Is the Meaning of
    Ascetic Ideals?, Peoples and Countries.
Nietzsche's own section numbers, his parenthetical glosses inside the Tertullian quotation,
his citations (Spinoza's Ethics, Tertullian, I Cor.), his "Note" at the end of the First
Essay, the Preface's dateline and the Zarathustra epigraph of the Third Essay are kept.
"""
import re
from lxml import etree
from epubtools import XHTML, remove, set_text, sub, text

PFX = "8479831583939173584_52319-h-"
OPENING = "The Genealogy of Morals. By Friedrich Nietzsche. Translated by Horace B. Samuel."
GREEK = re.compile(r"[Ͱ-Ͽἀ-῿᾽]")

# Title-page and contents elements between the PG header and the Editor's Note (h-0).
TITLE_PAGE = ["", "", "THE GENEALOGY OF MORALS", "A POLEMIC", "BY", "FRIEDRICH NIETZSCHE",
              "TRANSLATED BY", "HORACE B. SAMUEL, M.A.", "PEOPLES AND COUNTRIES (FRAGMENT)",
              "TRANSLATED BY J. M. KENNEDY", "", "The Complete Works of Friedrich Nietzsche",
              "The First Complete and Authorised English Translation", "Edited by Dr Oscar Levy",
              "Volume Eight", "T.N. FOULIS", "13 & 15 FREDERICK STREET", "EDINBURGH: AND LONDON",
              "1913", "", None, ""]          # None: the CONTENTS paragraph (checked separately)

# (page, pattern, replacement, expected count). Greek words are transliterated in place.
GREEK_FIXES = [
    (0, r"ἐσθλος", "esthlos", 1),
    (0, r"κακός", "kakos", 1),
    (0, r"δειλός", "deilos", 1),
    (0, r"ἀγαθός", "agathos", 2),
    (0, r"μέλας", "melas", 1),
    (0, r"δειλο, δείλαιος, πονηρός, μοχθηρός\];", "deilos, deilaios, poneros, mochtheros;", 1),
    (0, r"ὀιζυρός, ἄνολβος, τλήμων,\s+δυστυχεῑν, ξυμφορά",
        "oizyros, anolbos, tlemon, dystychein, xymphora", 1),
    (0, r"εὖ\s+πρἆττειν", "eu prattein", 1),
    (0, r"γενναῐος, \"nobleε-born,\"", "gennaios, \"noble-born,\"", 1),
    (0, r"᾽ραθυμία", "rhathymia", 1),
    (1, r"εἰς ἑαντόν", "eis heauton", 1),
    (1, r"χάσμ' ὀδοντων", "chasm' odonton", 1),
]

# Clear OCR / typesetting errors, each checked.
TYPOS = [
    (0, r"Ubigaudeam!", "Ubi gaudeam!", 1),                   # Tertullian, First Essay 15
    (0, r"fruit to to be had", "fruit to be had", 1),         # Second Essay 3
    (0, r"makes itself a bad science in", "makes itself a bad conscience in", 1),  # II 18 ("schlechtes Gewissen")
    (0, r"undubitably", "indubitably", 1),                    # II 22
    (0, r"world\s+docs,", "world does,", 1),   # II 24
    (0, r"misunderstanded \(sic\) of", "misunderstanded of", 1),   # II 24, translator's "(sic)"
    (0, r"otherwise tresspass", "otherwise trespass", 1),     # II 25
    (1, r"ascetic idea\],", "ascetic ideal,", 1),             # III 7
    (1, r"awaited, A philosopher", "awaited. A philosopher", 1),   # III 8
    (1, r"intellegible character", "intelligible character", 1),   # III 12 (Kant's term)
    (1, r"Ail sufferers", "All sufferers", 1),                # III 15
    (1, r"\(a casual explanation\)", "(a causal explanation)", 1),  # III 16
    (1, r"mistrust of out $", "mistrust of our ", 1),      # III 19
    (1, r"just as theirs' was", "just as theirs was", 1),     # III 7
    (1, r"dubbed,without", "dubbed, without", 1),             # III 21
    (1, r"beautiful—;that", "beautiful;—that", 1),            # III 6
    (1, r"the basis, I say, oft the same", "the basis, I say, of the same", 1),   # III 25
    (1, r"rests on the same, basis", "rests on the same basis", 1),   # III 25
    (1, r"his\s+uniquenesses irreplaceableness", "his uniqueness, irreplaceableness", 1),  # III 25
    (1, r"^\?—--By reason", "?—By reason", 1),           # III 27
    (2, r"the strong man, rights for strong", "the strong man, fights for strong", 1),  # P&C 26
]

# Spoken-English normalisations in Nietzsche's text.
SPEECH = [
    (0, r"\bAph\.(?=\s)", "Aphorism", 8), (1, r"\bAph\.(?=\s)", "Aphorism", 6),
    (0, r"\bAphs\.(?=\s)", "Aphorisms", 4),
    (0, r"\(cp\. ", "(compare ", 1), (1, r", cp\. Book V\.", ", compare Book V,", 1),
    (1, r"\bSt\. (?=Theresa|Vitus|John|Petersburg|Anacreon)", "Saint ", 5),
    (0, r"\bquâ\b", "qua", 1), (0, r"â\s+priori", "a priori", 3),
    (1, r"––", "—", 24), (1, r"(?<=[a-z])–(?=[a-z])", "-", 3),
    (1, r"\)\?—\s+And", ")?—And", 1),                    # after the "––" fix above
]


def P(s):
    el = etree.Element(f"{{{XHTML}}}p")
    el.text = s
    return el


def fix(book):
    pages = {int(m.group(1)): p for p in book.pages() if (m := re.search(r"52319-h-(\d+)\.htm", p.name))}
    assert sorted(pages) == [0, 1, 2, 3], sorted(pages)

    # --- Licence page.
    assert pages[3].xpath("//*[@id='pg-footer']"), "licence page not where expected"
    book.drop_page(f"{PFX}3.htm")
    p0, p1, p2 = pages[0], pages[1], pages[2]

    # --- Gutenberg header and title page (h-0).
    body = p0.body()
    hdr = p0.xpath("//h:header[@id='pg-header']")
    assert len(hdr) == 1 and hdr[0].getparent() is body
    body.remove(hdr[0])
    note = p0.xpath("//h:h4[@id='pgepubid00006']")
    assert len(note) == 1 and text(note[0]) == "EDITOR'S NOTE." and note[0].getparent() is body
    note = note[0]
    junk = []
    for el in body:
        if el is note:
            break
        junk.append(el)
    assert len(junk) == len(TITLE_PAGE), [text(e) for e in junk]
    for el, want in zip(junk, TITLE_PAGE):
        if want is None:
            assert text(el).startswith("CONTENTS. PREFACE. FIRST ESSAY."), text(el)
        else:
            assert text(el) == want, (text(el), want)
        body.remove(el)
    # The opening paragraph takes over the nav anchor, so it starts the Editor's Note chapter.
    op = P(OPENING)
    op.set("id", "pgepubid00006")
    del note.attrib["id"]
    note.addprevious(op)
    set_text(note, "Editor's Note.")

    # --- Headings.
    def heading(pg, xp, old, new):
        h = pg.xpath(xp)
        assert len(h) == 1 and text(h[0]) == old, (xp, [text(e) for e in h])
        set_text(h[0], new)
        return h[0]

    heading(p0, "//h:h4[@id='pgepubid00008']", "PREFACE.", "Preface.")
    for pg, essay, hid, old, new in (
            (p0, "FIRST", "pgepubid00023", '"GOOD AND EVIL," "GOOD AND BAD."',
             'First Essay: "Good and Evil," "Good and Bad."'),
            (p0, "SECOND", "pgepubid00066", '"GUILT," "BAD CONSCIENCE," AND THE LIKE.',
             'Second Essay: "Guilt," "Bad Conscience," and the Like.'),
            (p1, "THIRD", "pgepubid00123", "WHAT IS THE MEANING OF ASCETIC IDEALS?",
             "Third Essay: What Is the Meaning of Ascetic Ideals?")):
        h5 = pg.xpath(f"//h:h5[h:a[@id='{essay}_ESSAY']]")
        assert len(h5) == 1 and text(h5[0]) == f"{essay} ESSAY.", essay
        remove(h5[0])
        heading(pg, f"//h:h4[@id='{hid}']", old, new)
    heading(p2, "//h:h4[@id='pgepubid00217']", "PEOPLES AND COUNTRIES.", "Peoples and Countries.")
    cred = [h for h in p2.all("h5") if text(h) == "Translated by J. M. KENNEDY."]
    assert len(cred) == 1
    set_text(cred[0], "Translated by J. M. Kennedy.")
    intro = [p for p in p2.all("p") if text(p).startswith("[The following twenty-seven fragments")]
    assert len(intro) == 1 and text(intro[0]).endswith("dealing with Peoples and Countries.]"), text(intro[0])
    set_text(intro[0], "The following twenty-seven fragments were intended by Nietzsche to form a "
                       "supplement to Chapter VIII of Beyond Good and Evil, dealing with Peoples and Countries.")

    n11 = [p for p in p0.all("p", cls="parnum") if text(p) == "11"]
    assert len(n11) == 1
    set_text(n11[0], "11.")

    # --- Footnotes, reference links, page-number spans.
    fns = p1.all("div", cls="footnote") + p2.all("div", cls="footnote")
    assert len(fns) == 11, len(fns)
    for d in fns:
        t = text(d)
        assert re.match(r"\[\d\] ", t), t
        remove(d)
    refs = [a for pg in (p0, p1) for a in pg.all("a", cls="fnanchor")]
    assert len(refs) == 11 and all(re.fullmatch(r"\[\d\]", text(a)) for a in refs), [text(a) for a in refs]
    for a in refs:
        remove(a)
    k = 0
    for pg in (p0, p1):
        for a in pg.all("a", id_prefix="FNanchor_"):
            remove(a); k += 1
    assert k == 11, k

    # "enterprises," lost its following space at a page break (First Essay 11): the empty
    # page-number span is kept (the NCX page list points at it), the space goes in its tail.
    hits = [s for s in p0.all("span", cls="x-ebookmaker-pageno") if s.get("title") == "[Pg 41]"]
    assert len(hits) == 1 and (hits[0].tail or "").startswith("Pericles sets")
    hits[0].tail = " " + hits[0].tail
    # "we felt bound give" (Second Essay 23): the missing "to" goes after the [Pg 114] span.
    hits = [s for s in p0.all("span", cls="x-ebookmaker-pageno") if s.get("title") == "[Pg 114]"]
    assert len(hits) == 1 and hits[0].tail.startswith(" give),") and text(hits[0].getparent()).count("felt bound give") == 1
    hits[0].tail = " to" + hits[0].tail

    # --- Greek, typos, spoken forms.
    bad = []
    for n, pat, rep, want in GREEK_FIXES + TYPOS + SPEECH:
        got = sub(pages[n].body(), pat, rep)
        if got != want:
            bad.append((n, pat, got, want))
    assert not bad, bad
    for pg in (p0, p1, p2):
        left = GREEK.findall(text(pg.body()))
        assert not left, (pg.name, left)

    # auto-da-fé", -> auto-da-fé,  (the stray quote is in the tail of the <i>)
    i = [e for e in p0.all("i") if text(e) == "auto-da-fé" and (e.tail or "").startswith('",')]
    assert len(i) == 1
    i[0].tail = i[0].tail[1:]

    # Stray spaces/line breaks around em dashes (7) and inside closing quotes (2).
    k = 0
    for pg in (p0, p1, p2):
        b = pg.body()
        k += sub(b, r"(?<=[a-z\"])\s+—(?=[a-z])", "—")    # "better" —the, itself —science, Germany —for
        k += sub(b, r"^\s+—(?=what)", "—")                 # <i>of themselves</i> —what
        k += sub(b, r"(?<=[a-z!])—\s+(?=[a-z]|$)", "—")    # vegetation— in, aim— this, man!— rumination
        k += sub(b, r"(?<=to-day) \"—", "\"—")
        k += sub(b, r"\"consequently \";", "\"consequently\";")
    assert k == 9, k

    # --- Ligatures: æ -> ae (Judæa, æsthetic, Latin quotations).
    k = sum(sub(pg.body(), "æ", "ae") + sub(pg.body(), "Æ", "Ae") for pg in (p0, p1, p2))
    assert k == 54, k

    # --- Table of contents.
    drop = {"THE GENEALOGY OF MORALS", "A POLEMIC BY", "FRIEDRICH NIETZSCHE",
            "TRANSLATED BY HORACE B. SAMUEL, M.A. PEOPLES AND COUNTRIES (FRAGMENT) TRANSLATED BY J. M. KENNEDY",
            "The Complete Works of Friedrich Nietzsche", "Edited by Dr Oscar Levy Volume Eight"}
    new = {"EDITOR'S NOTE.": "Editor's Note",
           "PREFACE.": "Preface",
           '"GOOD AND EVIL," "GOOD AND BAD."': "First Essay: Good and Evil, Good and Bad",
           '"GUILT," "BAD CONSCIENCE," AND THE LIKE.': "Second Essay: Guilt, Bad Conscience, and the Like",
           "WHAT IS THE MEANING OF ASCETIC IDEALS?": "Third Essay: What Is the Meaning of Ascetic Ideals?",
           "PEOPLES AND COUNTRIES.": "Peoples and Countries"}
    toc = [t for _, t in book.toc_titles()]
    assert set(toc) == drop | set(new), toc
    book.retitle(lambda t: None if t in drop else new.get(t, t))

    book.set_meta(title="The Genealogy of Morals", author="Friedrich Nietzsche")
