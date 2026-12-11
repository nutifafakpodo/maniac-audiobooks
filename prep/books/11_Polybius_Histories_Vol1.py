"""Polybius, The Histories, Vol. I, tr. Evelyn S. Shuckburgh (Project Gutenberg #44125).

Fixes:
  - Gutenberg transcriber's note, title page, imprint and the translator's Preface and Contents
    dropped (POLICY: Polybius - drop the Preface); one opening sentence plus Shuckburgh's short
    dedication put at the head of the Introduction;
  - the "Roman Camp" figure (heading, caption, image and key table) dropped;
  - Shuckburgh's marginal side-notes (span.sidenote: summaries, dates, consuls, Livy references)
    and the footnote reference markers deleted; the footnote pages (h-8, h-9) and the Gutenberg
    licence (h-10) dropped from the spine;
  - the editorial chapter numbers ("1.", "42.") at the head of paragraphs deleted;
  - cross-references: the two "(See 5, 107)" lines, parenthetical book/chapter citations in the
    Introduction, Livy citations closing the translator's bridging summaries;
  - Greek: parenthetical glosses deleted, Greek words that are part of a sentence transliterated;
  - editorial square brackets dropped (the words kept);
  - "tegus" -> "Strategus" (transcription error);
  - headings and TOC: title case, "Book VI: On the Roman Army" style, no section signs or
    footnote numbers; "THE HISTORIES OF POLYBIUS" heading before Book I removed.
"""
import re
from lxml import etree
from epubtools import XHTML, text, set_text, sub, remove, unwrap, has_class, titlecase

OPENING = "The Histories of Polybius, Volume One. Translated by Evelyn S. Shuckburgh."
DEDICATION = "To F. M. S., in gratitude for much patient help."
H = {"h": XHTML}
GREEK = re.compile("[Ͱ-Ͽἀ-῿]")


def P(s, **attrs):
    el = etree.Element(f"{{{XHTML}}}p", **attrs)
    el.text = s
    return el


def one(page, q):
    hits = page.xpath(q)
    assert len(hits) == 1, (page.name, q, len(hits))
    return hits[0]


def cut(el):
    """remove(), leaving a marker where the element was (see the side-note loop in fix)."""
    el.tail = "\ue000" + (el.tail or "")
    remove(el)


def lit(old):
    """A literal string as a regex; any run of spaces in it matches any whitespace (source line breaks)."""
    return r"\s+".join(re.escape(w) for w in old.split(" "))


def exact(els, old, new, count=1):
    """Replace a literal string inside the text nodes of els; assert how many times it was found."""
    els = els if isinstance(els, list) else [els]
    n = sum(sub(e, lit(old), lambda m: new) for e in els)
    assert n == count, (old, n, count)


def head_title(t):
    t = titlecase(t)
    # titlecase() capitalises after any full stop: "Philip V. Of Macedon" -> "Philip V of Macedon"
    t = re.sub(r"\b([IVX]+)\. (Of|In)\b", lambda m: f"{m.group(1)} {m.group(2).lower()}", t)
    return t


def fix(book):
    pages = {int(m.group(1)): p for p in book.pages() if (m := re.search(r"_44125-h-(\d+)\.htm", p.name))}
    assert sorted(pages) == list(range(11)), sorted(pages)
    body = [pages[i] for i in range(8)]

    # --- Footnote pages and licence out of the spine.
    assert pages[8].xpath("//h:a[@id='Footnote_1']") and pages[9].xpath("//h:div[@class='footnote']")
    assert pages[10].xpath("//*[@id='pg-footer']")
    for i in (8, 9, 10):
        book.drop_page(f"44125-h-{i}.htm")
    foot = one(pages[7], "//h:h2[@id='pgepubid00352']")
    assert text(foot) == "FOOTNOTES:"
    remove(foot)
    end = one(pages[7], "//h:p[@class='center'][.='END OF VOL. I']")
    remove(end)

    # --- Front matter: transcriber's note, title page, Preface, Contents.
    h0 = pages[0]
    remove(one(h0, "//h:header[@id='pg-header']"))
    remove(one(h0, "//h:div[@class='tnotes']"))
    tp = one(h0, "//h:div[@class='title-page']")
    assert "HISTORIES OF POLYBIUS" in text(tp) and "F. M. S." in text(tp)
    remove(tp)
    pref = one(h0, "//h:h2[@id='pgepubid00001']")
    intro = one(h0, "//h:h2[@id='pgepubid00010']")
    assert text(pref) == "PREFACE" and text(intro) == "INTRODUCTION"
    assert pref.getparent() is intro.getparent()
    el, n = pref, 0
    while el is not intro:
        nxt = el.getnext()
        remove(el)
        el, n = nxt, n + 1
    assert n == 18, n
    assert not h0.xpath("//h:h2[@id='pgepubid00008']"), "Contents not removed"
    # Opening sentence and dedication start the first chapter (the Introduction).
    del intro.attrib["id"]
    par = intro.getparent()
    i = par.index(intro)
    par.insert(i, P(DEDICATION))
    par.insert(i, P(OPENING, id="pgepubid00010"))
    set_text(intro, "Introduction")
    for hid, old, new in [("pgepubid00011", "I. POLYBIUS", "Polybius"),
                          ("pgepubid00026", "§ 2.—THE SOURCES OF POLYBIUS’S HISTORY", "The Sources of Polybius’s History"),
                          ("pgepubid00030", "§ 3. THE ACHAEAN LEAGUE95", "The Achaean League")]:
        h = one(h0, f"//h:h3[@id='{hid}']")
        assert text(h) == old, text(h)
        set_text(h, new)

    # --- Roman Camp figure (heading, caption, image, key table).
    fig = h0.all("div", cls="figcenter")
    assert len(fig) == 1 and fig[0].xpath(".//h:h3[@id='pgepubid00044']", namespaces=H) \
        and fig[0].xpath(".//h:table[@data-summary='Roman Camp']", namespaces=H), "Roman Camp figure"
    remove(fig[0])

    # --- Book I heading: "THE HISTORIES OF POLYBIUS" / "BOOK I" -> "Book I".
    b1 = one(h0, "//h:h2[@id='pgepubid00046']")
    nxt = b1.getnext()
    assert text(b1) == "THE HISTORIES OF POLYBIUS" and text(nxt) == "BOOK I"
    set_text(b1, "Book I")
    remove(nxt)

    # --- Apparatus in every body page.
    counts = {"sidenote": 0, "fn": 0, "chap": 0}
    for pg in body:
        for el in pg.xpath("//h:span[contains(concat(' ', @class, ' '), ' sidenote ')]"
                           "[not(ancestor::h:span[contains(concat(' ', @class, ' '), ' sidenote ')])]"):
            cut(el); counts["sidenote"] += 1
        for el in pg.xpath("//h:a[contains(@class, 'fnanchor')]"):
            assert re.fullmatch(r"\d+", text(el)), text(el)
            cut(el); counts["fn"] += 1
        for el in pg.xpath("//h:a[starts-with(@id, 'FNanchor_')][not(node())]"):
            cut(el)
        for el in pg.xpath("//h:a[starts-with(@id, 'b')]/h:b"):
            assert re.fullmatch(r"\d+\.", text(el)) and re.fullmatch(r"b\d+_[0-9a-z]+", el.getparent().get("id")), text(el)
            a = el.getparent()
            remove(el); counts["chap"] += 1
            if a.tail:
                a.tail = a.tail.lstrip()
        # Inline formatting goes, so that a citation is one text node.
        for el in pg.xpath("//h:body//h:i | //h:body//h:b | //h:body//h:small | //h:body//h:em"
                           " | //h:body//h:span[contains(@class, 'smcap')] | //h:body//h:a[@href]"):
            if el.get("id") and not (local_name(el) == "a" and el.get("id").startswith("id-")):
                continue
            unwrap(el)
        # Where a side-note sat between two words with no space ("settlement.Nabis"), put one back.
        sub(pg.body(), "(?<=\\S)\ue000+(?=[\\w“‘(])", " ")
        sub(pg.body(), "\ue000", "")
    # 337 markers in all: 2 went with the Preface, 1 with the retitled "Achaean League" heading.
    assert counts == {"sidenote": 1081, "fn": 334, "chap": 632}, counts

    # --- Cross-reference lines under two headings.
    for pg, hid, ref in [(pages[6], "pgepubid00291", "(See 5, 107)"), (pages[7], "pgepubid00309", "(See 7, 15-18)")]:
        p = one(pg, f"//h:h3[@id='{hid}']").getnext()
        assert local_name(p) == "p" and p.get("class") == "center" and text(p) == ref, text(p)
        remove(p)

    # --- Introduction: citations, Greek.
    intro_els = h0.xpath("//h:body/*")
    start = intro_els.index(one(h0, "//h:p[@id='pgepubid00010']"))
    stop = intro_els.index(b1)
    intro_nodes = intro_els[start:stop]
    for old, new, *k in INTRO_EXACT:
        exact(intro_nodes, old, new, *k)
    n = sum(sub(e, CITE, "") for e in intro_nodes)
    assert n == INTRO_CITES, n

    # --- Bridging summaries in the Books: closing Livy citations.
    for pg, old, new in BOOK_EXACT:
        exact(pages[pg].body(), old, new)

    # --- Greek in Polybius's own text (Book VI).
    exact(pages[6].body(), "(which in Greek is ἐπίλεκτοι)", "(which in Greek is epilektoi)")

    # --- Editorial square brackets: keep the words.
    for pg, old, new in [(3, "[Caudium]", "Caudium"), (3, "[a second from Latium]", "a second from Latium"),
                         (7, "[of towns or camps]", "of towns or camps")]:
        exact(pages[pg].body(), old, new)

    # --- Typo.
    exact(pages[7].body(), " tegus of the Aetolians", " Strategus of the Aetolians")

    # --- Leftover checks.
    for pg in body:
        t = text(pg.body())
        assert not GREEK.search(t), (pg.name, GREEK.search(t))
        assert "[" not in t and "]" not in t, pg.name

    # --- Empty paragraphs (sidenote-only) go.
    for pg in body:
        for p in pg.xpath("//h:p"):
            if not re.search(r"\w", text(p)) and not p.xpath(".//*[@id]") and not p.get("id"):
                remove(p)

    # --- Headings in the books: title case.
    nhead = 0
    for pg in body:
        for h in pg.xpath("//h:h2 | //h:h3"):
            t = text(h)
            if t.isupper():
                set_text(h, head_title(t))
                nhead += 1
    assert nhead == 39, nhead

    retoc(book)


def local_name(el):
    return etree.QName(el).localname


def retoc(book):
    toc = [(src, t) for src, t in book.toc_titles() if "#pgepubid" in src]
    new, cur = {}, None
    drop = {"pgepubid00000", "pgepubid00001", "pgepubid00008", "pgepubid00011", "pgepubid00044", "pgepubid00352"}
    fixed = {"pgepubid00010": "Introduction I: Polybius",
             "pgepubid00026": "Introduction II: The Sources of Polybius’s History",
             "pgepubid00030": "Introduction III: The Achaean League",
             "pgepubid00046": "Book I"}
    books = {}
    for k, (src, t) in enumerate(toc):
        aid = src.split("#")[1]
        if aid in drop:
            new[aid] = None
        elif aid in fixed:
            new[aid] = fixed[aid]
        elif re.fullmatch(r"BOOK [IVX]+", t):
            cur = t.split()[1]
            nxt = toc[k + 1] if k + 1 < len(toc) else None
            new[aid] = f"Book {cur}"
            books[aid] = cur
        else:
            assert cur, t
            new[aid] = f"Book {cur}: {head_title(t)}"
    # A book heading followed at once by its first section: one chapter, "Book VI: Preface".
    ids = [src.split("#")[1] for src, _ in toc]
    for aid, num in books.items():
        k = ids.index(aid)
        if k + 1 < len(ids) and new[ids[k + 1]] and new[ids[k + 1]].startswith(f"Book {num}: "):
            new[aid] = new[ids[k + 1]]
            new[ids[k + 1]] = None
    assert len(new) == 49, len(new)

    def fn(src, title):
        if "#" in src and src.split("#")[1] in new:
            return new[src.split("#")[1]]
        return title
    book._edit_toc(fn)
    # Every remaining chapter must still find its anchor.
    for src, t in book.toc_titles():
        f, _, aid = src.partition("#")
        pg = book.page(f)
        assert not aid or pg.xpath(f"//*[@id='{aid}']"), (src, t)


# Introduction: whole citation parentheses that are not the plain "(2, 42)" kind, and Greek.
INTRO_EXACT = [
    ("the Greeks called χάρις.", "the Greeks called charis."),
    ("young men (νεανίσκοι),", "young men,"),
    ("public speaking (δημηγορία).", "public speaking."),
    ("Polities (πολιτείαι), and Founding of Cities (κτίσεις).", "Polities, and Founding of Cities."),
    ("He was nicknamed ἐπιτίμαιος,", "He was nicknamed Epitimaeus,"),
    ("The community (τὸ κοινὸν) of the Ionians", "The community of the Ionians"),
    ("territory (μέρος):", "territory:"),
    ("deputies (πρόβουλοι)", "deputies", 2),
    ("ἄγειν λάφυρον ἀπὸ λαφύρου—that is", "agein laphyron apo laphyrou—that is"),
    ("league (σύνοδος) met", "league met"),
    ("council (βουλή),", "council,"),
    ("Demiurgi (δημιουργοὶ 23, 5).", "Demiurgi."),
    ("appellation of οἱ ἄρχοντες (5, 1), οἱ συνάρχοντες (23, 16), αἱ ἀρχαὶ (22, 13), αἱ συναρχίαι (27, 2).",
     "appellation of hoi archontes, hoi synarchontes, hai archai, hai synarchiai."),
    ("judges (δίκασται)", "judges"),
    ("an εἰσφορά or contribution", "an eisphora or contribution"),
    ("ten triremes (2, 9; δεκαναία μακρῶν πλοίων 22, 10).", "ten triremes."),
    ("(e.g. at Sicyon, 23, 17)", "(as at Sicyon)"),
    (" (C. I. G. 2350)", ""),
    (" (13, 1, C. I. G. 3046)", ""),
]
# "(2, 42)", "(4, 26; 22, 12)", "(5, 31, 91)", "(See Livy, 24, 21)" ...
_REF = r"(?:Livy,\s?)?\d+(?:,\s?\d+)+(?:[-–]\d+)?"
CITE = rf"\s*\((?:[Ss]ee\s)?{_REF}(?:;\s?{_REF})*\)"
INTRO_CITES = 22

# Livy references in the translator's bridging summaries (Books VIII and IX).
BOOK_EXACT = [
    (6, " (Livy, 24, 21).", "."),
    (6, "(B.C. 215. Livy, 24, 21-28)", "(B.C. 215)"),
    (6, " (Livy, 24, 29-32).", "."),
    (7, "of Tarentum. See Livy, 25, 22.", "of Tarentum."),
    (7, "to join. See Livy, 26, 24.", "to join."),
    (7, "invading Aetolians. Livy, 26, 25.", "invading Aetolians."),
    (7, "returned home. Livy, l. c.", "returned home."),
]
