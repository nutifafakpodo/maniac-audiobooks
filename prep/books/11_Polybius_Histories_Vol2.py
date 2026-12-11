"""Polybius, The Histories, Vol. II, tr. Evelyn S. Shuckburgh (Project Gutenberg #44126).

Fixes:
  - Gutenberg header, transcriber's note, title page, imprint and Contents dropped; one opening
    sentence put at the head of Book X;
  - POLICY (Vol. 2): the appendices dropped - Appendix I and II (tables of Alexander's successors,
    king lists), Appendix III (notes on passages), and the gazetteer "Geographical names quoted by
    Stephanus"; footnote bodies, index, "THE END"/printer's colophon and licence dropped;
  - Shuckburgh's marginal side-notes (span.sidenote) and the footnote reference markers deleted;
  - the editorial chapter numbers ("1.", "48.") at the head of paragraphs deleted;
  - Shorter Fragments: the "A"/"B" class headings and the 113 Hultsch fragment labels
    ("XII (23)") deleted, so the section is one chapter; inline Hultsch numbers "(132)" deleted;
  - Book XIX: the consul tables reduced to their year ("B.C. 195."), the reading list dropped;
  - cross-references in headings ("See Livy, 28, 12") and the Livy/Appian/Pausanias citations in
    the translator's bridging summaries deleted;
  - Greek: the signal letters in Book X written as their names (kappa, rho);
  - editorial square brackets dropped, the words kept;
  - headings and TOC: title case, "Book XI: Ability of Hannibal" style, no footnote numbers,
    citations or trailing stops.
"""
import re
from lxml import etree
from epubtools import XHTML, text, set_text, sub, remove, unwrap, titlecase

OPENING = "The Histories of Polybius, Volume Two. Translated by Evelyn S. Shuckburgh."
H = {"h": XHTML}
GREEK = re.compile("[\u0370-\u03ff\u1f00-\u1fff]")


def P(s, **attrs):
    el = etree.Element(f"{{{XHTML}}}p", **attrs)
    el.text = s
    return el


def local_name(el):
    return etree.QName(el).localname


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
    t = titlecase(t).rstrip(".,")
    # titlecase() capitalises after any full stop: "Philip V. Wages" -> "Philip V Wages"
    t = re.sub(r"\b([IVX]+)\. (\w)", lambda m: f"{m.group(1)} {m.group(2)}", t)
    t = re.sub(r"\b([IVX]+)\. (Of|In)\b", lambda m: f"{m.group(1)} {m.group(2).lower()}", t)
    return t


def drop_range(first, stop):
    """Remove first and its following siblings up to (not including) stop; return how many."""
    assert first.getparent() is stop.getparent()
    el, n = first, 0
    while el is not stop:
        nxt = el.getnext()
        assert nxt is not None
        remove(el)
        el, n = nxt, n + 1
    return n


def fix(book):
    pages = {int(m.group(1)): p for p in book.pages() if (m := re.search(r"_44126-h-(\d+)\.htm", p.name))}
    assert sorted(pages) == list(range(10)), sorted(pages)
    body = [pages[i] for i in range(7)]

    # --- Footnotes + index (h-7), "THE END" + printer (h-8), licence (h-9) out of the spine.
    assert pages[7].xpath("//h:h2[@id='pgepubid00495']") and pages[7].xpath("//h:div[@class='footnote']")
    assert "Printed by" in text(pages[8].body()) and "THE END" in text(pages[8].body())
    assert pages[9].xpath("//*[@id='pg-footer']")
    for i in (7, 8, 9):
        book.drop_page(f"44126-h-{i}.htm")

    # --- Appendices, gazetteer, Appendix III notes and the footnotes heading at the end of h-6.
    h6 = pages[6]
    geo = one(h6, "//h:h2[@id='pgepubid00471']")
    assert text(geo).startswith("II.—GEOGRAPHICAL NAMES")
    for hid, t in [("pgepubid00474", "APPENDIX I."), ("pgepubid00477", "APPENDIX II."),
                   ("pgepubid00480", "APPENDIX III"), ("pgepubid00493", "FOOTNOTES:")]:
        assert text(one(h6, f"//h:h2[@id='{hid}']")) == t
    tail = []
    el = geo
    while el is not None:
        tail.append(el)
        el = el.getnext()
    assert not any(e.xpath(".//h:a[starts-with(@id, 'b')][h:b]", namespaces=H) for e in tail), "Polybius text in appendices?"
    for e in tail:
        remove(e)
    assert len(tail) == 142, len(tail)

    # --- Front matter.
    h0 = pages[0]
    remove(one(h0, "//h:header[@id='pg-header']"))
    tp = one(h0, "//h:div[@class='title-page']")
    assert "HISTORIES OF POLYBIUS" in text(tp) and "All rights reserved" in text(tp) and tp.xpath(".//h:div[@class='tnotes']", namespaces=H)
    contents = one(h0, "//h:h2[@id='pgepubid00001']")
    series = one(h0, "//h:h2[@id='pgepubid00003']")
    b10 = one(h0, "//h:h2[@id='pgepubid00004']")
    assert text(contents) == "CONTENTS" and text(series) == "THE HISTORIES OF POLYBIUS" and text(b10) == "BOOK X"
    n = drop_range(tp, b10)
    assert n == 8, n
    del b10.attrib["id"]
    b10.addprevious(P(OPENING, id="pgepubid00004"))

    # --- Headings: footnote markers first (they sit inside two headings).
    for hid in ("pgepubid00145", "pgepubid00126"):
        h = one(pages[2] if hid == "pgepubid00145" else pages[1], f"//h:*[@id='{hid}']")
        a = h.xpath(".//h:a[contains(@class, 'fnanchor')]", namespaces=H)
        assert len(a) == 1
        remove(a[0])

    # --- Apparatus in every body page.
    counts = {"sidenote": 0, "fn": 0, "chap": 0, "dot": 0, "letter": 0}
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
            if text(a):                # "4. (a)" - the Hultsch sub-division letter goes too
                assert text(a) == "(a)" and a.get("id") == "b12_4a", text(a)
                set_text(a, "")
            if a.tail:
                a.tail = a.tail.lstrip()
            if a.tail and a.tail.startswith(". "):     # "<b>18.</b></a>. After the Ptolemies"
                a.tail = a.tail[2:]; counts["dot"] += 1
        # Inline formatting goes, so that a citation is one text node.
        for el in pg.xpath("//h:body//h:i | //h:body//h:b | //h:body//h:small | //h:body//h:em"
                           " | //h:body//h:span[contains(@class, 'smcap') or contains(@class, 'oldtype')"
                           " or @class='lowercase'] | //h:body//h:a[@href]"):
            if el.get("id") and not (local_name(el) == "a" and el.get("id").startswith("id-")):
                continue
            unwrap(el)
        # Where a side-note sat between two words with no space, put one back.
        sub(pg.body(), "(?<=\\S)\ue000+(?=[\\w“‘(])", " ")
        sub(pg.body(), "\ue000", "")
        # Hultsch's sub-division letters "(a)" ... "(k)" opening a paragraph (after the chapter number).
        for p in pg.xpath("//h:p"):
            first = next((t for t in p.xpath(".//text()") if t.strip()), None)
            if first is None or not re.match(r"\s*\([a-k]\)\.?\s", first):
                continue
            new = re.sub(r"^\s*\([a-k]\)\.?\s*", "", first)
            owner = first.getparent()
            if first.is_text:
                owner.text = new
            else:
                owner.tail = new
            counts["letter"] += 1
    # 286 markers in all: 3 went with the appendices, 2 sat in headings (removed above).
    assert counts == {"sidenote": 1032, "fn": 281, "chap": 621, "dot": 1, "letter": 23}, counts

    def by_id(hid):
        hits = [e for pg in body for e in pg.xpath(f"//*[@id='{hid}']")]
        assert len(hits) == 1, (hid, len(hits))
        return hits[0]

    # --- Lines of apparatus under headings.
    for hid, line in [("pgepubid00044", "B.C. 207"), ("pgepubid00122", "See supra 15, 20-24; Livy, 31, 17, sqq."),
                      ("pgepubid00328", "[Including Book XL. of Dindorf’s Text.]")]:
        p = by_id(hid).getnext()
        assert local_name(p) == "p" and p.get("class") == "center" and text(p) == line, text(p)
        remove(p)

    # --- Headings that carry citations, footnote numbers or dangling punctuation.
    for hid, old, new in HEADINGS:
        h = by_id(hid)
        assert text(h) == old, (hid, text(h))
        set_text(h, new)

    # --- Shorter Fragments: one chapter, no class or fragment-number labels.
    frag = by_id("pgepubid00339")
    labels = frag.xpath("following-sibling::h:h3 | following-sibling::h:h4", namespaces=H)
    assert len(labels) == 115 and all(re.fullmatch(r"[AB]|(?:[IVXLC]+ )?\(\d+(?:, \d+|-\d+)?\)", text(e)) for e in labels), \
        [text(e) for e in labels if not re.fullmatch(r"[AB]|(?:[IVXLC]+ )?\(\d+(?:, \d+|-\d+)?\)", text(e))]
    for e in labels:
        remove(e)
    note = frag.getnext()
    exact(note, " I have divided these fragments into two classes: (A) those which seem to have some distinct "
          "reference which can be recognised or guessed: (B) those which though fairly complete in themselves "
          "cannot be so classed.", "")
    exact(note, " The numbers in brackets are those of Hultsch’s text.", "")
    # What is left only explains how the translator arranged the (now unlabelled) fragments.
    assert text(note) == ("The first eight of these fragments belong to book 6, but as they do not fall in with "
                          "what remains of the text, I have placed them here. A good many more, generally quoted by "
                          "Suidas for the sake of some one word, did not seem worth putting in an English dress."), text(note)
    remove(note)
    n = sum(sub(e, r" ?\(1[0-9]{2}\)(?= )", "") for e in frag.itersiblings())
    assert n == 4, n          # (132), (135), (136), (137) inside the fragments
    exact(pages[3].body(), "assert this,(138)...", "assert this,...")

    # --- Book XIX: consul tables -> the year only; reading list dropped.
    tabs = pages[2].xpath("//h:table[@data-summary='fragmentary book']")
    assert len(tabs) == 5
    for t in tabs:
        year = text(t.xpath(".//h:td", namespaces=H)[0])
        assert re.fullmatch(r"B\.C\. 19[1-5]\.", year) and "Coss." in text(t), text(t)
        t.addprevious(P(year))
        remove(t)
    reading = [p for p in pages[2].xpath("//h:p[@class='small']") if text(p).startswith("See Livy, 34, 43")]
    assert len(reading) == 1 and text(reading[0]).endswith("Appian, Syriacae, 6-21."), [text(p) for p in reading]
    remove(reading[0])

    # --- Citations, Greek, brackets: listed one by one (see the tables below).
    bodies = [pg.body() for pg in body]
    for old, new, *k in EXACT:
        exact(bodies, old, new, *k)
    # This one is split by a page-number element.
    exact(bodies, "Macedonia and Greece (Livy,", "Macedonia and Greece.")
    exact(bodies, "42, 15-17).", "")
    n = sum(sub(b, CITE, "") for b in bodies)
    assert n == CITES, n

    # --- Editorial square brackets: keep the words. (One pair spans a page-number element.)
    exact(bodies, "with me!” [Polybius says", "with me!” Polybius says")
    exact(bodies, "and intelligence.]...", "and intelligence....")
    n = 0
    for pg in body:
        n += sub(pg.body(), r"\[([^\[\]]*)\]", lambda m: m.group(1))
    assert n == BRACKETS, n

    # --- Leftover checks.
    for pg in body:
        t = text(pg.body())
        assert not GREEK.search(t), (pg.name, t[GREEK.search(t).start() - 80:][:120])
        assert "[" not in t and "]" not in t, pg.name

    # --- Empty paragraphs (side-note-only) go.
    for pg in body:
        for p in pg.xpath("//h:p"):
            if not re.search(r"\w", text(p)) and not p.xpath(".//*[@id]") and not p.get("id"):
                remove(p)

    # --- Headings in the books: title case.
    nhead = 0
    for pg in body:
        for h in pg.xpath("//h:h2 | //h:h3"):
            t = text(h)
            if re.search(r"[A-Z]{2}", t) and t == t.upper():
                set_text(h, head_title(t))
                nhead += 1
    assert nhead == 76, nhead

    retoc(book, by_id)


def retoc(book, by_id):
    toc = [(src, t) for src, t in book.toc_titles() if "#pgepubid" in src]
    drop = {"pgepubid00000", "pgepubid00001", "pgepubid00003", "pgepubid00471", "pgepubid00474",
            "pgepubid00477", "pgepubid00478", "pgepubid00480", "pgepubid00493"}
    drop |= {f"pgepubid{n:05d}" for n in range(481, 493)}
    new, books, cur, frag = {}, {}, None, False
    for src, t in toc:
        aid = src.split("#")[1]
        if aid in drop:
            new[aid] = None
            continue
        if aid == "pgepubid00339":
            new[aid], frag = "Shorter Fragments", True
            continue
        if frag:                       # the A/B classes and fragment labels
            new[aid] = None
            continue
        if aid == "pgepubid00004":
            cur = "X"
            new[aid], books[aid] = "Book X", "X"
            continue
        m = re.fullmatch(r"BOOK ([IVXL]+)(?:77)?", t)
        if m:
            cur = m.group(1)
            new[aid], books[aid] = f"Book {cur}", cur
            continue
        assert cur, t
        h = by_id(aid)
        assert local_name(h) in ("h2", "h3"), (aid, local_name(h))
        new[aid] = f"Book {cur}: {SHORT.get(aid, text(h))}"
    # A book heading followed at once by its first section: one chapter, "Book XII: Criticism of Timaeus".
    ids = [src.split("#")[1] for src, _ in toc]
    for aid, num in books.items():
        k = ids.index(aid)
        nxt = ids[k + 1]
        if not (new.get(nxt) or "").startswith(f"Book {num}: "):
            continue
        el, between = by_id(aid).getnext(), ""
        while el is not None and el.get("id") != nxt:
            if local_name(el) not in ("h2", "h3"):
                between += text(el)
            el = el.getnext()
        assert el is not None, (aid, nxt)
        if not re.search(r"\w", between):
            new[aid], new[nxt] = new[nxt], None

    def fn(src, title):
        if "#" in src and src.split("#")[1] in new:
            return new[src.split("#")[1]]
        return title
    book._edit_toc(fn)
    for src, t in book.toc_titles():
        f, _, aid = src.partition("#")
        assert not aid or book.page(f).xpath(f"//*[@id='{aid}']"), (src, t)


# TOC titles too long for a player (the heading in the text keeps its full wording).
SHORT = {"pgepubid00126": "The Battle off Lade",
         "pgepubid00055": "Scipio on the Expulsion of the Carthaginians from Spain",
         "pgepubid00124": "The Sea-Fight off Chios, B.C. 201"}

HEADINGS = [
    ("pgepubid00034", "ANTIOCHUS IN PARTHIA, B.C. 209-5. See ch. 31.", "Antiochus in Parthia, B.C. 209-205"),
    ("pgepubid00044", "PHILOPOEMEN IN THE PELOPONNESE,", "Philopoemen in the Peloponnese, B.C. 207"),
    ("pgepubid00051", "ABILITY OF HANNIBAL. See Livy, 28, 12", "Ability of Hannibal"),
    ("pgepubid00056", "SCIPIO’S VISIT TO SYPHAX, KING OF MASAESYLIANS. See Livy, 28, 17, 18",
     "Scipio’s Visit to Syphax, King of Masaesylians"),
    ("pgepubid00063", "ANTIOCHUS IN BACTRIA. See 10, 48, 49", "Antiochus in Bactria"),
    ("pgepubid00126", "THE INDECISIVE BATTLE OF CHIOS WAS FOLLOWED BY ANOTHER OFF LADE, IN WHICH PHILIP WAS PARTLY SUCCESSFUL",
     "The Indecisive Battle of Chios Was Followed by Another off Lade, in Which Philip Was Partly Successful"),
    ("pgepubid00124", "GREAT SEA-FIGHT OFF CHIOS BETWEEN PHILIP AND THE ALLIED FLEETS OF ATTALUS AND RHODES, B.C. 201",
     "Great Sea-Fight off Chios Between Philip and the Allied Fleets of Attalus and Rhodes, B.C. 201"),
    ("pgepubid00138", "ITALY (LIVY, 30, 45)", "Italy"),
    ("pgepubid00145", "BOOK XVIII", "Book XVIII"),
    ("pgepubid00204", "CONTENTS", "Summary"),
    ("pgepubid00206", "EGYPT UNDER PTOLEMY EPIPHANES AFTER THE DEATH OF ARISTOMENES (18, 53, 54)",
     "Egypt under Ptolemy Epiphanes after the Death of Aristomenes"),
    ("pgepubid00339", "I.—SHORTER FRAGMENTS", "Shorter Fragments"),
]

BRACKETS = 23
# "(Livy, 41, 22-24)", "(see Livy, 28, 7)" in the translator's bridging summaries.
CITE = r"\s\((?:[Ss]ee\s)?Livy,\s\d+(?:,\s\d+(?:-\d+)?)+\)"
CITES = 11
EXACT = [
    # Book X: the signal letters (Greek) by name.
    ("The first letter is κ,", "The first letter is kappa,"),
    ("because κ is the fifth letter", "because kappa is the fifth letter"),
    ("for ρ is", "for rho is"),
    ("will write ρ on his tablet", "will write rho on his tablet"),
    # Book XIX.
    ("are told by Frontinus, Strateg. 1, 1, 1.", "are told by Frontinus."),
    # Citations closing or inside the translator's bridging summaries.
    ("B.C. 212-205. See above 8, 25.", "B.C. 212-205."),
    ("attacked Hasdrubal. See above, 10, 39; Livy, 27, 39-49.", "attacked Hasdrubal."),
    ("north of the Ebro, B.C. 206. See Livy, 28, 31-34", "north of the Ebro, B.C. 206."),
    ("Elected Consul for B.C. 205 (see 11, 33) Scipio", "Elected Consul for B.C. 205 Scipio"),
    ("finished the war (id. 30, 1).", "finished the war."),
    ("fleet at Utica (14, 10) had", "fleet at Utica had"),
    ("by Laelius [Livy, 39, 11].", "by Laelius."),
    (" are related by Livy, 36, 41-45. Acilius", " are related by Livy. Acilius"),
    ("early in B.C. 190. Livy, 37, 30.", "early in B.C. 190."),
    ("autumn of B.C. 190. See Livy, 37, 38-44.", "autumn of B.C. 190."),
    ("Fulvius Nobilior. Livy, 38, 1-11.", "Fulvius Nobilior."),
    ("is described by Livy, 38, 19-23; that over the Tectosages, a few miles from Ancyra, in 38, 24-27.",
     "is described by Livy, as is that over the Tectosages, a few miles from Ancyra."),
    ("their own frontiers. Livy, 38, 27 and 40.", "their own frontiers."),
    ("definite settlement was made. Livy, 39, 25-28.", "definite settlement was made."),
    ("is described in Livy, 40, 5-24.", "is described in Livy."),
    ("without opposition. See Livy, 40, 55-57.", "without opposition."),
    ("B.C. 164. See 31, 11. For the following extract preserved by Athenaeus, see the translation of Livy, 41, 19.",
     "B.C. 164."),
    ("proposals of peace. See Livy, 42, 51-62. B.C. 171", "proposals of peace. B.C. 171"),
    ("Winter of B.C. 171-170. Livy, 42, 64-67.", "Winter of B.C. 171-170."),
    ("conveyance of provisions. Livy, 43, 19-23; 44, 1-9.]", "conveyance of provisions.]"),
    ("communication with Perseus. Livy, 44, 10-13, B.C. 169.", "communication with Perseus. B.C. 169."),
    ("Philometor. B.C. 171. See infra, bk. 29. ch. 23.", "Philometor. B.C. 171."),
    ("rear of Perseus. Livy, 44 30-35. Plutarch, Aemil. 15.", "rear of Perseus."),
    ("the Macedonian kingdom. (Livy, 44, 36-43; 45, 1-8. Plutarch, Aemil. 16-23.)", "the Macedonian kingdom."),
    ("besieged by Antiochus. See above, 28, 18.", "besieged by Antiochus."),
    ("Ariarathes Philopator. B.C. 164. Livy, Ep. 46.", "Ariarathes Philopator. B.C. 164."),
    ("B.C. 164. (Livy, Ep. 46. Diod. Sic. fr. xi.) Fresh", "B.C. 164. Fresh"),
    ("by his brother, (Diod. Sic. fr. of 31), and", "by his brother, and"),
    ("in Cyrene. B.C. 162. (Livy, Ep. 47.)", "in Cyrene. B.C. 162."),
    ("commissioners (see ch. 12) arrived", "commissioners arrived"),
    ("his innocence. Appian, Syr. 46.", "his innocence."),
    ("in arms, B.C. 154. Livy, Ep. 47.", "in arms, B.C. 154."),
    ("the continents. Strabo, 9, 1, 1.", "the continents."),
    ("arrange peace.—Appian, Hispan. 44-50.", "arrange peace."),
    ("among the Lusitani. Appian, Hisp. 49-55.", "among the Lusitani."),
    ("was mentioned in 32, 2. Frequentcomplaints", "was mentioned in Book XXXII. Frequent complaints"),
    ("protection of Rome. Livy, Ep. 48; Appian, Pun. 75.", "protection of Rome."),
    ("a new city. Livy, Ep. 49.", "a new city."),
    ("known to us from Appian, Pun. 91 sq. Livy, Ep. 49.", "known to us from Appian and Livy."),
    ("the next fragment. See Pausanias, vii. 12-14; Livy, Ep. 51.", "the next fragment."),
    ("the Byrsa itself. Appian, Pun. 123-126. Livy, Ep. 51.", "the Byrsa itself."),
    ("the burning streets. Livy, Ep. 51.", "the burning streets."),
    ("legates of Metellus (38, 11), Critolaus", "legates of Metellus, Critolaus"),
    ("poisoned himself. Pausanias, 7, 14, 15. Livy, Ep. 52. Orosius, 5, 3.", "poisoned himself."),
    ("reelected Strategus. Pausanias, 7, 15, 10.", "reelected Strategus."),
    ("riot at Corinth (38, 7), and", "riot at Corinth, and"),
    ("the whole of Greece. Pausanias, 7, 16-17; Livy, Ep. 52.", "the whole of Greece."),
    # Typing errors in the source.
    ("for the future,when he", "for the future, when he"),
    ("as time went on,the Senate", "as time went on, the Senate"),
    # Shorter Fragments.
    ("SHIPS WITH SIX BANKS OF OARS", "Ships with six banks of oars."),
    ("to make two four. (? Cp. Livy, 35, 28.)", "to make two four."),
    ("A swipe (φρεατοτόπανον) is one", "A swipe is one"),
    ("mentioned by Polybius. (See 9, 43, Hultsch.)", "mentioned by Polybius."),
]
