"""Nicomachean Ethics — Aristotle, tr. D. P. Chase, introduction by J. A. Smith
(Project Gutenberg #8438, Everyman text).

What this does (see POLICY.md):
  * Opening: drops the PG title page (h-0: PG header, title lines, HTML Contents table) and puts
    one clean opening paragraph at the top of the Introduction. Drops the PG licence page (h-13).
  * Drops Chase's NOTES (h-12: 230 endnotes, full of "[Greek: ...]" transliterations, page
    references and cross-references) and the 229 note markers ([1], [2], ...) in Books I-X.
  * Introduction (J. A. Smith): kept, it is readable prose about the work. Dropped: the list of
    the works of Aristotle, editions, translations and lives that follows it (bibliography).
    OCR damage fixed one by one: seventeen full stops lost between sentences ("Politics The
    end" -> "Politics. The end"), "i e" -> "i.e.", "viz" without its stop, "Anstotle's",
    "eudæmomstic", "dehberation", "consumate", "adopted to" (adapted), "It is time that" (true,
    twice), "proper cause of policy" (course), "makes the man positive determinant ... he in
    himself" (main ... lie). Chapter references "(Book I., cc. i-iii.)" are made speakable
    ("Book I, chapters 1 to 3"). The one Greek word is transliterated. "J. A. SMITH" -> "J. A. Smith".
  * Headings: the half-title "ARISTOTLE'S ETHICS" is removed; "BOOK I" -> "Book I",
    "Chapter I." -> "Chapter I"; the two appendix headings are rewritten (see below).
  * Greek: every Greek word in Chase's text is part of the sentence (Aristotle discussing a Greek
    term, or Chase keeping one), so each is transliterated (politike, idea, gnome, kalon, ...);
    in the etymologies of Book V (dikaion/dichaion, charis, nomisma/nomos) the Greek is the point
    of the sentence, so the parentheses stay, transliterated. The one bracketed Greek gloss,
    "[κινήσεις or γενέσεις]" (Book VII appendix), is deleted.
  * Square brackets in the text:
      - Chase's explanatory glosses and comments are deleted (6): "[which we called before
        calculative or deliberative]", "[so that Intuition comes to be of two kinds]", "[moral or
        physical, as the case may be]", "[as included in that of utter absence of Self-Control]",
        "[which makes him to be in this way too a bad low man]", "[though other Principles help,
        of course, to constitute him the man he is]".
      - Words Chase supplies to complete the sentence are kept, brackets dropped (9): "[at
        misfortune of others]", "[than they who are too phlegmatic]", "[Intellect and Will are thus
        connected,]", "[Jove hates]", "[mentioning also ... namely that]", "[the healthy state]",
        "[not of one another, but]", "[yet surely both are goods]", "[necessary to complete the
        whole design]".
      - Book I ch. III: Aristotle's own aside on the categories is in brackets: now in parentheses.
      - Book V ch. X: the two paragraphs Bekker brackets as misplaced are kept, brackets dropped.
  * Book II ch. VII: a source error repeats half of the paragraph on Indignation (from
    ".again, is a state in the mean..." to the second "[at misfortune of others]."); the repeat
    is deleted. The "(a)"/"(b)" labels of Chase's table of virtues are dropped.
  * Book V: the proportion formulas are made speakable ("A:B::C:D" -> "A is to B as C is to D",
    "1/10th" -> "one-tenth"); the missing opening quote of the Rhadamanthian line is restored.
  * Book VI appendix (Chase's translation of Posterior Analytics I. 1-2, on scientific
    knowledge): kept, it is Aristotle's prose. Heading "Appendix to Book VI"; its source line
    "On ἐπισπήμη, from I. Post. Analyt. chap. i. and ii." made speakable; "CHAP. II" ->
    "Chapter II"; full stops lost between sentences restored; "behoving" -> "believing".
  * Book VII appendix (Bekker's Book VII chs. 12-15, on Pleasure, which Chase prints apart):
    kept; heading "Appendix to Book VII"; "dominating" -> "denominating"; Greek transliterated.
  * Other clear typing/OCR errors, each listed in OCR below (denned, themu, buch, cognisiable, tke,
    "such & character", feeings, Anexagoras, communty, appetities, proportiton, choicewortby,
    stray commas for full stops, the small-caps "HAPPINESS", "***" in the Euripides quotation).
  * Ligatures: æ -> ae (14: Lacedaemonians, minae, Hermaeum, ...); œ -> oe is done by prep.py.
  * Chapter titles: Introduction; Book I, Chapter I ... Book X, Chapter VIII;
    Book VI, Appendix: On Scientific Knowledge; Book VII, Appendix: On Pleasure.
"""
import re
from lxml import etree
from epubtools import XHTML, remove, set_text, sub, text

PFX = "5039685555790037879_8438-h-"
OPENING = "Nicomachean Ethics. By Aristotle. Translated by D. P. Chase."
GREEK = re.compile(r"[Ͱ-Ͽἀ-῿]")
ROMAN = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X"]


def page(book, n):
    return book.page(f"{PFX}{n}.htm.xhtml")


def ws(s):
    """Literal text -> regex in which any run of spaces may be a line break in the XHTML."""
    return r"\s+".join(re.escape(w) for w in s.split())


def rep(pg, old, new, n=1):
    """Replace literal text (whitespace-flexible) inside one page; must hit exactly n times."""
    k = sub(pg.body(), ws(old), new.replace("\\", "\\\\"))
    assert k == n, f"{pg.name}: {old!r} matched {k} times, expected {n}"


def rx(pg, pattern, repl, n=1):
    k = sub(pg.body(), pattern, repl)
    assert k == n, f"{pg.name}: {pattern!r} matched {k} times, expected {n}"


def P(s):
    el = etree.Element(f"{{{XHTML}}}p")
    el.text = s
    el.tail = "\n"
    return el


# Greek words, page by page: (Greek, transliteration, count). All are part of the sentence.
TRANSLIT = {
    1: [("πολιτικὴ", "politike", 1)],
    2: [("πολιτικὴ", "politike", 7), ("εἴδη", "eide", 2), ("ἰδέα", "idea", 9),
        ("ἐν βίῳ τελείῳ", "en bio teleio", 1), ("λόγος", "logos", 2)],
    3: [("χαυνότης", "chaunotes", 1)],
    6: [("πολιτικὴ", "politike", 1), ("κλεὶς", "kleis", 1), ("μεσίδιοι", "mesidioi", 1),
        ("δίκαιον quasi δίχαιον", "dikaion quasi dichaion", 1),
        ("δικάστης quasi διχάστης", "dikastes quasi dichastes", 1),
        ("χάριτες", "Charites", 1), ("χάρις", "charis", 2), ("νομισμα", "nomisma", 1),
        ("νόμος", "nomos", 1), ("νόμισμα", "nomisma", 1), ("δικαιοπράγημα", "dikaiopragema", 1),
        ("δικαίωμα", "dikaioma", 1)],
    7: [("πολιτικὴ", "politike", 5), ("ἀκρατὴς", "akrates", 1), ("συνιέναι", "synienai", 3),
        ("μανθάνειν", "manthanein", 1), ("εὐ and καλῶς", "eu and kalos", 1),
        ("εὐγνώμονες", "eugnomones", 1), ("συγγνώμη", "syngnome", 1), ("γνώμη", "gnome", 9),
        ("θέσις", "thesis", 1)],
    8: [("σεῖος ἀνὴρ", "seios aner", 1), ("φιλοπάτωρ", "philopator", 1),
        ("μακάριος", "makarios", 1), ("χαίρειν", "chairein", 1)],
    10: [("καλὸν", "kalon", 3)],
}

# Clear OCR / typing errors and unspeakable notation, page by page: (old, new, count).
OCR = {
    1: [  # J. A. Smith's Introduction
        ("(Welfare or Well-being)", "(Welfare or Well-being).", 1),
        ("makes the man positive determinant of man’s happiness he in himself",
         "makes the main positive determinant of man’s happiness lie in himself", 1),
        ("thus or thus” But once", "thus or thus.” But once", 1),
        ("i e", "i.e.", 2),
        ("acquired characteristics But they", "acquired characteristics. But they", 1),
        ("regularities systems", "regularities, systems", 1),
        ("viz our instincts", "namely, our instincts", 1),
        ("restricted sense viz as that", "restricted sense, namely as that", 1),
        ("(Book I., cc. i-iii.)", "(Book I, chapters 1 to 3)", 1),
        ("Book I., cc. iv.-xii. may", "Book I, chapters 4 to 12, may", 1),
        ("(Book III, cc i-v)", "(Book III, chapters 1 to 5)", 1),
        ("would be philosophic jurists", "would-be philosophic jurists", 1),
        ("rules of conduct Taking them", "rules of conduct. Taking them", 1),
        ("dehberation", "deliberation", 1),
        ("rational or reasonable He has", "rational or reasonable. He has", 1),
        ("consumate", "consummate", 1),
        ("the proper cause of policy", "the proper course of policy", 1),
        ("amount adopted to the requirements", "amount adapted to the requirements", 1),
        ("perception of the conditions of action,", "perception of the conditions of action.", 1),
        ("It is time that", "It is true that", 2),
        ("the best life The great", "the best life. The great", 1),
        ("into metaphysics The result", "into metaphysics. The result", 1),
        ("Anstotle’s", "Aristotle’s", 1),
        ("eudæmomstic", "eudaemonistic", 1),
        ("to Happiness Thus his", "to Happiness. Thus his", 1),
        ("or prudential Right action", "or prudential. Right action", 1),
        ("and foreknowable Action itself", "and foreknowable. Action itself", 1),
        ("its substance The source", "its substance. The source", 1),
        ("such a result It arises", "such a result. It arises", 1),
        ("means and end For this", "means and end. For this", 1),
        ("be maintained In morality", "be maintained. In morality", 1),
        ("J. A. SMITH", "J. A. Smith", 1),
    ],
    2: [
        ("let it suffice to have denned thus much", "let it suffice to have defined thus much", 1),
        # Aristotle's own aside on the categories, printed in square brackets.
        ("modes of existence [for it", "modes of existence (for it", 1),
        ("and other such like things], it", "and other such like things), it", 1),
    ],
    3: [
        ("capacity for receiving themu and", "capacity for receiving them and", 1),
        ("In respect of wealth (b):", "In respect of wealth:", 1),
        ("honour and dishonour (a):", "honour and dishonour:", 1),
        ("honour and dishonour (b):", "honour and dishonour:", 1),
    ],
    4: [
        ("on all buch things", "on all such things", 1),
        ("cognisiable", "cognisable", 1),
    ],
    5: [
        ("that is to say tke large scale", "that is to say the large scale", 1),
        ("to such & character", "to such a character", 1),
        ("show their feeings", "show their feelings", 1),
        ("are worse to live with [than they who are too phlegmatic].",
         "are worse to live with than they who are too phlegmatic.", 1),
    ],
    6: [
        ("thus A:B:C may be expressed A:B::B:C.",
         "thus A to B to C may be expressed A is to B as B is to C.", 1),
        ("A:B::C:D", "A is to B as C is to D", 2),
        ("permutando A:C::B:D", "permutando A is to C as B is to D", 1),
        ("A+C:B+D::A:B.", "A plus C is to B plus D as A is to B.", 1),
        ("Agriculturist : Shoemaker : : wares of Shoemaker : wares of Agriculturist;",
         "Agriculturist is to Shoemaker as wares of Shoemaker are to wares of Agriculturist;", 1),
        ("a bed worth 1/10th of B", "a bed worth one-tenth of B", 1),
        ("held together, For either", "held together. For either", 1),
    ],
    7: [
        ("Intuition [so that Intuition comes to be of two kinds], and", "Intuition, and", 1),
        ("of the Opinionative [which we called before calculative or deliberative], because",
         "of the Opinionative, because", 1),
        ("[Intellect and Will are thus connected,] what", "Intellect and Will are thus connected, what", 1),
        ("the army *** for them", "the army … for them", 1),
        ("meddlesome [Jove hates],”", "meddlesome Jove hates,”", 1),
        ("Anexagoras", "Anaxagoras", 1),
        ("making equitable decisions, By “right”", "making equitable decisions. By “right”", 1),
        ("the “state” [mentioning also to what standard it has reference, namely that] “which",
         "the “state” mentioning also to what standard it has reference, namely that “which", 1),
        ("things in the communty.", "things in the community.", 1),
        # Appendix: Posterior Analytics
        ("otherwise than it is Whether or no", "otherwise than it is. Whether or no", 1),
        ("known to exist (The terms", "known to exist. (The terms", 1),
        ("such as are further Those are furthest", "such as are further. Those are furthest", 1),
        ("most universal those nearest", "most universal, those nearest", 1),
        ("same as first And the principle", "same as first. And the principle", 1),
        ("our knowing and behoving we", "our knowing and believing we", 1),
    ],
    8: [
        ("Sense [moral or physical, as the case may be] is cognisant", "Sense is cognisant", 1),
        ("have been mentioned, [as included in that of utter absence of Self-Control], the one",
         "have been mentioned, the one", 1),
        ("grosser appetities", "grosser appetites", 1),
        ("in dominating any object", "in denominating any object", 1),
        ("those [κινήσεις or γενέσεις] which", "those which", 1),
        ("that he avoids [which makes him to be in this way too a bad low man], because",
         "that he avoids, because", 1),
        ("better to have [the healthy state] originally", "better to have the healthy state originally", 1),
    ],
    9: [
        ("according to proportiton", "according to proportion", 1),
    ],
    10: [
        ("they were friends [not of one another, but] of", "they were friends not of one another, but of", 1),
        ("he wishes himself And specially", "he wishes himself, and specially", 1),
        ("or at least eminently so [though other Principles help, of course, to constitute him the man he is].",
         "or at least eminently so.", 1),
    ],
    11: [
        ("more choicewortby", "more choice-worthy", 1),
        ("neither is Happiness [yet surely both are goods].", "neither is Happiness; yet surely both are goods.", 1),
        ("whole time [necessary to complete the whole design],", "whole time necessary to complete the whole design,", 1),
        ("is beyond our purpose,", "is beyond our purpose.", 1),
        ("by reason of certain divine agency,", "by reason of certain divine agency.", 1),
    ],
}


def fix(book):
    pages = {int(m.group(1)): p for p in book.pages() if (m := re.search(r"_8438-h-(\d+)\.htm", p.name))}
    assert sorted(pages) == list(range(14)), sorted(pages)
    body = {n: pages[n] for n in range(1, 12)}

    # ---- pages that are not narration ----------------------------------------------------
    h0 = pages[0]
    assert h0.xpath("//*[@id='pg-header']") and [text(e) for e in h0.xpath("//h:h2[@id='pgepubid00002']")] == ["Contents"]
    h12 = pages[12]
    assert [text(e) for e in h12.xpath("//h:h2")] == ["NOTES"] and len(h12.all("p", cls="footnote")) == 234
    assert pages[13].xpath("//*[@id='pg-footer']")
    book.drop_page(f"{PFX}0.htm")      # PG header, title lines, Contents table
    book.drop_page(f"{PFX}12.htm")     # Chase's endnotes
    book.drop_page(f"{PFX}13.htm")     # PG licence

    # ---- note markers --------------------------------------------------------------------
    marks = [a for n in body for a in body[n].all("a", id_prefix="fnref-")]
    assert len(marks) == 229, len(marks)
    for a in marks:
        assert re.fullmatch(r"\[\d+\]", text(a)), text(a)
        remove(a)

    # ---- Introduction --------------------------------------------------------------------
    p1 = body[1]
    div = p1.xpath("//h:div[@id='pgepubid00003']")[0]
    h2 = div.xpath("./h:h2", namespaces={"h": XHTML})
    assert len(h2) == 1 and text(h2[0]) == "INTRODUCTION"
    set_text(h2[0], "Introduction")
    div.insert(div.index(h2[0]), P(OPENING))
    # bibliography: the h3 "The following is a list of the works of Aristotle" and all after it
    h3 = p1.xpath("//h:h3[@id='pgepubid00004']")
    assert len(h3) == 1 and text(h3[0]).startswith("The following is a list of the works of Aristotle")
    sig = h3[0].getprevious()
    assert text(sig) == "J. A. SMITH", text(sig)
    rest = [h3[0]] + list(h3[0].itersiblings())
    assert [etree.QName(e).localname for e in rest].count("p") == 13, len(rest)
    assert text(rest[-2]).startswith("LIFE, ETC"), text(rest[-2])[:40]
    for e in rest:
        remove(e)

    # ---- headings ------------------------------------------------------------------------
    half = body[2].xpath("//h:div[@id='pgepubid00005']")
    assert len(half) == 1 and text(half[0]) == "ARISTOTLE’S ETHICS"
    remove(half[0])
    for i, n in enumerate(range(2, 12)):
        h = body[n].all("h2")
        assert len(h) == 1 and text(h[0]) == f"BOOK {ROMAN[i]}", (n, [text(x) for x in h])
        set_text(h[0], f"Book {ROMAN[i]}")
    nchap = 0
    for n in range(2, 12):
        for h in body[n].all("h3"):
            t = text(h)
            m = re.fullmatch(r"Chapter ([IVXL]+)\.", t)
            if m:
                set_text(h, f"Chapter {m.group(1)}")
                nchap += 1
            elif t == "APPENDIX":
                assert n == 7
                set_text(h, "Appendix to Book VI")
            elif t == "APPENDIX. Book VII. Chapters 12 to 15. (Bekker.)":
                assert n == 8
                set_text(h, "Appendix to Book VII")
            else:
                raise AssertionError((n, t))
    assert nchap == 117, nchap

    # Book VI appendix: source line and chapter heading.
    centers = body[7].all("p", cls="center")
    assert [text(c) for c in centers] == ["On ἐπισπήμη, from I. Post. Analyt. chap. i. and ii.",
                                          "(Such parts only are translated as throw light on the Ethics.)",
                                          "CHAP. II"], [text(c) for c in centers]
    set_text(centers[0], "On episteme, or scientific knowledge: from the Posterior Analytics, Book I, chapters 1 and 2.")
    set_text(centers[2], "Chapter II")

    # Rhadamanthian rule (Book V ch. VIII): the verse paragraph lost its opening quote.
    poem = [p for p in body[6].all("p", cls="poem") if text(p).startswith("If a man should suffer what he hath done")]
    assert len(poem) == 1 and len(poem[0]) == 0
    poem[0].text = "“" + poem[0].text.lstrip()

    # Book I ch. IV: small-caps HAPPINESS.
    sm = body[2].all("small")
    assert len(sm) == 1 and text(sm[0]) == "HAPPINESS"
    set_text(sm[0], "Happiness")

    # Book II ch. VII: half of the Indignation paragraph printed twice in the source.
    rx(body[3], r"(?s)rejoices \[at misfortune of others\]\.again, is a state in the mean between Envy\s+and"
                r"\s+Malevolence:.*?rejoices\s+\[at misfortune of others\]\.", "rejoices at misfortune of others.", 1)

    # Full stops lost right after an italic title or term (the text node starts after </i>).
    rx(body[1], r"^\s+The\s+end of life in the state", ". The end of life in the state")       # Politics</i>
    rx(body[1], r"^\s+His ultimate object", ". His ultimate object")                           # Ethics</i>
    rx(body[7], r"^\s+I mean,(?=\s+by\s*$)", ". I mean,")                                          # better known to us</i>

    # Book II ch. VII: the "(a)" label of Chase's table spans an <i>.
    lab = [p for p in body[3].all("p") if text(p) == "III. In respect of giving and taking wealth (a):"]
    assert len(lab) == 1
    set_text(lab[0], "III. In respect of giving and taking wealth:")

    # Book V ch. X: brackets marking two paragraphs as misplaced (Bekker) — keep the words.
    rep(body[6], "[Again, since a man may do unjust acts", "Again, since a man may do unjust acts")
    rep(body[6], "which might be enumerated.]", "which might be enumerated.")

    # ---- Greek ---------------------------------------------------------------------------
    for n, items in TRANSLIT.items():
        for gk, lat, k in items:
            rep(body[n], gk, lat, k)

    # ---- OCR, brackets, notation ---------------------------------------------------------
    for n, items in OCR.items():
        for old, new, k in items:
            rep(body[n], old, new, k)
    for n in body:
        t = text(body[n].body())
        assert not GREEK.search(t), (n, GREEK.findall(t))
        assert "[" not in t and "]" not in t, (n, re.findall(r".{30}[\[\]].{30}", t))
        assert "*" not in t and "&" not in t, n

    # ---- ligatures -----------------------------------------------------------------------
    k = sum(sub(body[n].body(), "æ", "ae") + sub(body[n].body(), "Æ", "Ae") for n in body)
    assert k == 14, k

    # ---- table of contents ---------------------------------------------------------------
    toc = [t for _, t in book.toc_titles()]
    new, cur = [], None
    for i, t in enumerate(toc):
        m = re.fullmatch(r"BOOK ([IVX]+)", t)
        c = re.fullmatch(r"Chapter ([IVXL]+)\.", t)
        if t == "INTRODUCTION":
            new.append("Introduction")
        elif t.startswith("The following is a list of the works") or t == "ARISTOTLE’S ETHICS":
            new.append(None)
        elif m:
            cur = m.group(1)
            assert toc[i + 1] == "Chapter I.", toc[i + 1]
            new.append(f"Book {cur}, Chapter I")        # the book entry opens the page and carries Chapter I
        elif c:
            new.append(None if c.group(1) == "I" else f"Book {cur}, Chapter {c.group(1)}")
        elif t == "APPENDIX":
            new.append("Book VI, Appendix: On Scientific Knowledge")
        elif t.startswith("APPENDIX. Book VII."):
            new.append("Book VII, Appendix: On Pleasure")
        else:
            raise AssertionError(f"unexpected TOC entry {t!r}")
    assert len(toc) == 132, len(toc)
    calls = {"i": 0}

    def retitle(t):
        i = calls["i"] % len(toc)
        calls["i"] += 1
        assert re.sub(r"\s+", " ", t or "").strip() == toc[i], (i, t, toc[i])
        return new[i]
    book.retitle(retitle)
    assert calls["i"] == 2 * len(toc), calls

    book.set_meta(title="Nicomachean Ethics", author="Aristotle")
