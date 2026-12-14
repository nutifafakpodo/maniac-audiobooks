"""The Twelve Caesars — Suetonius, tr. Alexander Thomson, revised by T. Forester
(Project Gutenberg #6400; also holds Suetonius' Lives of the Grammarians, Rhetoricians and Poets).

What this does (see POLICY.md):
  * Drops the PG licence page (h-10), the FOOTNOTES page (h-8, 430 notes), the INDEX (h-9) and the
    footnotes block at the end of h-7; deletes all 976 footnote markers (linked numbers glued to words).
  * Opening: the title page (title, "To which are added...", translator lines) is replaced by one
    paragraph, "The Twelve Caesars. By Suetonius. Translated by Alexander Thomson, revised by T. Forester."
    Forester's Preface is kept (readable prose about Suetonius and the translation); its "(1)"
    page number, the contents list and rules after it are removed.
  * Drops Dr. Thomson's essays appended to each of the twelve Lives (about 47,100 words: his own
    surveys of the politics and of Roman literature of each reign — Cicero, Varro, Catullus, Virgil,
    Horace, Ovid, Seneca, Pliny etc. — with Latin verse quotations and footnote numbers). They are the
    18th-century translator's commentary, not Suetonius, and sit between the Lives.
  * Page numbers: the "(N)" headings and the 409 "(N)" page numbers inside paragraphs are removed;
    "984" and the "465" footnote number on the Claudius heading go with the headings' rewrite.
  * Removes the editors' section numbers (I., II., ...) that open the paragraphs of the twelve Lives
    and the Grammarians/Rhetoricians (count per Life checked against Suetonius' chapters).
  * Translators' bracketed glosses removed: modern-calendar dates ("[15th March]"), English for Latin
    terms ("[the juvenile feast]"), identifications ("[Caligula]", "[Domitilla]"), the Greek
    "[emou xontos]" and six bare footnote numbers ("[411]"). Bracketed words supplied for the sense
    keep the words and lose the brackets ("[bloodstained]", "[for secreted daggers]", Horace's
    "[For he is said ... view.]"). Two date glosses in round brackets go too ("(16th March)",
    "(the first)" twice).
  * Translators' references and verse-translators' names after quoted verse are removed
    ("—Aen. 1.", "—Heauton. IV. iv. 1.", "—Epist. ii. i.", "—Francis.", "Colman.").
    Suetonius' Latin quotations themselves are kept (Roman script, part of the author's text), as are
    the transliterated Greek quotations.
  * Rows of em-dashes reduced: one dash kept where the translators mark an omitted indecent passage
    (Tiberius, Nero), none before verse.
  * All-caps passages in normal case: the names opening each grammarian/rhetorician/poet's life (and "EPIDIUS"),
    "I CAME, I SAW, I CONQUERED", "FATHER OF HIS/YOUR COUNTRY" (6), "EMPEROR" (3), "AUGUSTUS",
    "TAKE NOTICE".
  * OCR/typing fixes: unsetted→unsettled, fridge→bridge, triamphal→triumphal, nemistych→hemistych,
    Caius Delius→Caius Laelius, Strymphalos→Stymphalos, nohiles→nobiles, maledictun→maledictum,
    hahet→habet, venditahat→venditabat, "purpose.," → "purpose.".
  * End lines "END OF THE LIVES OF GRAMMARIANS AND RHETORICIANS." and "THE END OF LIVES OF THE POETS."
    removed; a heading "The Life of Lucan" is added (with nav/NCX entries) where Lucan's life begins
    inside the Horace section.
  * Chapter titles: Preface, Julius Caesar, Augustus, Tiberius, Caligula, Claudius, Nero, Galba, Otho,
    Vitellius, Vespasian, Titus, Domitian, Lives of Eminent Grammarians, Lives of Eminent
    Rhetoricians, The Life of Terence, The Life of Juvenal, The Life of Persius, The Life of Horace,
    The Life of Lucan, The Life of Pliny. Headings in the text become e.g. "Caius Julius Caesar".
"""
import os
import re
from lxml import etree
from epubtools import NS, XHTML, remove, set_text, sub, text, local, titlecase

OPENING = ("The Twelve Caesars. By Suetonius. Translated by Alexander Thomson, "
           "revised by T. Forester.")
PFX = "6400-h-"
ROMAN_RX = r"(?:C|XC|L?X{0,3})(?:IX|IV|V?I{0,3})"

# h2 id -> (heading as read, chapter title, number of Suetonius' sections)
LIVES = [
    ("pgepubid00006", "Caius Julius Caesar", "Julius Caesar", 89),
    ("pgepubid00007", "D. Octavius Caesar Augustus", "Augustus", 101),
    ("pgepubid00009", "Tiberius Nero Caesar", "Tiberius", 76),
    ("pgepubid00011", "Caius Caesar Caligula", "Caligula", 60),
    ("pgepubid00013", "Tiberius Claudius Drusus Caesar", "Claudius", 46),
    ("pgepubid00015", "Nero Claudius Caesar", "Nero", 57),
    ("pgepubid00017", "Sergius Sulpicius Galba", "Galba", 23),
    ("pgepubid00019", "A. Salvius Otho", "Otho", 12),
    ("pgepubid00021", "Aulus Vitellius", "Vitellius", 18),
    ("pgepubid00023", "T. Flavius Vespasianus Augustus", "Vespasian", 25),
    ("pgepubid00025", "Titus Flavius Vespasianus Augustus", "Titus", 11),
    ("pgepubid00027", "Titus Flavius Domitianus", "Domitian", 23),
    ("pgepubid00029", "Lives of Eminent Grammarians", "Lives of Eminent Grammarians", 24),
    ("pgepubid00031", "Lives of Eminent Rhetoricians", "Lives of Eminent Rhetoricians", 6),
    ("pgepubid00033", "Lives of the Poets", "The Life of Terence", 0),
    ("pgepubid00035", "The Life of Terence", None, 0),
    ("pgepubid00036", "The Life of Juvenal", "The Life of Juvenal", 0),
    ("pgepubid00037", "The Life of Persius", "The Life of Persius", 0),
    ("pgepubid00038", "The Life of Horace", "The Life of Horace", 0),
    ("pgepubid00039", "The Life of Pliny", "The Life of Pliny", 0),
]

MARKERS = 976
PAGE_NUMBERS = 409

# Bracketed glosses of the translators: dates converted to the modern calendar, English for
# Latin/Greek words, identifications, and six bare footnote numbers. (page, text, replacement, count)
BRACKETS = [
    (0, "[the 1st Jan.]", "", 1), (0, "[15th March]", "", 1), (0, "[13th]", "", 1),
    (1, "[the 23rd September]", "", 1), (1, "[15th April]", "", 1), (1, "[1st January]", "", 1),
    (1, "[first]", "", 1), (1, "[Ischia]", "", 1), (1, "[the 19th August]", "", 1),
    (1, "[the 11th of April]", "", 1),
    (2, "[16th Nov.]", "", 1), (2, "[fifteenth]", "", 1), (2, "[the first]", "", 2),
    (3, "[31st August]", "", 1), (3, "[18th May]", "", 1), (3, "[the first]", "", 1),
    (3, "[the 13th]", "", 1), (3, "[411]", "", 1), (3, "[7th January]", "", 1),
    (3, "[the juvenile feast]", "", 1), (3, "[15th March]", "", 1), (3, "[24th January]", "", 1),
    (3, "[29th Dec.]", "", 1), (3, "[13th October]", "", 1),
    (4, "[15th December]", "", 1), (4, "[emou xontos]", "", 1),
    (5, "[24th December]", "", 1), (5, "[650]", "", 1), (5, "[the 1st]", "", 2),
    (5, "[28th April]", "", 1), (5, "[24th September]", "", 1), (5, "[7th September]", "", 1),
    (5, "[Caligula]", "", 1), (5, "[the first]", "", 1), (5, "[27th November]", "", 1),
    (5, "[Domitilla]", "", 1), (5, "[the 28th July]", "", 1), (5, "[24th June]", "", 1),
    (5, "[30th Dec.]", "", 1), (5, "[776]", "", 1), (5, "[the 13th of September]", "", 1),
    (6, "[24th October]", "", 1), (6, "[795]", "", 1), (6, "[the 1st May]", "", 1),
    (6, "[13th January]", "", 1), (6, "[18th Sept.]", "", 1), (6, "[the first]", "", 1),
    (6, "[4th Dec.]", "", 1), (6, "[952]", "", 1), (6, "[24th Nov.]", "", 1),
    (7, "[971]", "", 1), (7, "[27th December]", "", 1), (7, "[27th November]", "", 1),
    # words the translators supplied for the sense: keep the words, drop the brackets
    (0, "[in remainder]", "in remainder", 1), (0, "[bloodstained]", "bloodstained", 1),
    (1, "[for secreted daggers]", "for secreted daggers", 1),
    (1, "[where she was confined]", "where she was confined", 1),
    (2, "[marrying]", "marrying", 1), (3, "[Cisalpine]", "Cisalpine", 1),
    (5, "[his freedman]", "his freedman", 1),
    # Horace: a sentence of Suetonius printed in brackets
    (7, "[For he is said", "For he is said", 1), (7, "present themselves to his view.]", "present themselves to his view.", 1),
]

# Fixes applied across all the text pages: (literal, replacement, total count). Literal spaces
# match any whitespace.
CAPS = [
    # names in capitals opening the lives of the grammarians, rhetoricians and poets
    ("SAEVIUS NICANOR", "Saevius Nicanor", 1), ("AURELIUS OPILIUS", "Aurelius Opilius", 1),
    ("MARCUS ANTONIUS GNIPHO", "Marcus Antonius Gnipho", 1),
    ("M. POMPILIUS ANDRONICUS", "M. Pompilius Andronicus", 1),
    ("ORBILIUS PUPILLUS", "Orbilius Pupillus", 1),
    ("ATTEIUS, THE PHILOLOGIST", "Atteius, the Philologist", 1),
    ("VALERIUS CATO was", "Valerius Cato was", 1),
    ("CORNELIUS EPICADIUS", "Cornelius Epicadius", 1), ("LABERIUS HIERA", "Laberius Hiera", 1),
    ("CURTIUS NICIA", "Curtius Nicia", 1), ("LENAEUS was", "Lenaeus was", 1),
    ("QUINTUS CAECILIUS", "Quintus Caecilius", 1), ("VERRIUS FLACCUS", "Verrius Flaccus", 1),
    ("LUCIUS CRASSITIUS", "Lucius Crassitius", 1),
    ("SCRIBONIUS APHRODISIUS", "Scribonius Aphrodisius", 1),
    ("C. JULIUS HYGINUS", "C. Julius Hyginus", 1), ("CAIUS MELISSUS", "Caius Melissus", 1),
    ("MARCUS POMPONIUS MARCELLUS", "Marcus Pomponius Marcellus", 1),
    ("REMMIUS PALAEMON", "Remmius Palaemon", 1), ("MARCUS VALERIUS PROBUS", "Marcus Valerius Probus", 1),
    ("LUCIUS PLOTIUS GALLUS", "Lucius Plotius Gallus", 1),
    ("LUCIUS OCTACILIUS PILITUS", "Lucius Octacilius Pilitus", 1),
    ("SEXTUS CLODIUS", "Sextus Clodius", 1), ("CAIUS ALBUTIUS SILUS", "Caius Albutius Silus", 1),
    ("D. JUNIUS JUVENALIS", "D. Junius Juvenalis", 1), ("AULUS PERSIUS FLACCUS", "Aulus Persius Flaccus", 1),
    ("HORATIUS FLACCUS was", "Horatius Flaccus was", 1), ("M. ANNAEUS LUCANUS", "M. Annaeus Lucanus", 1),
    ("PLINIUS SECUNDUS", "Plinius Secundus", 1),
    ("time, EPIDIUS having", "time, Epidius having", 1),
    # titles and inscriptions printed in capitals
    ("I CAME, I SAW, I CONQUERED", "I came, I saw, I conquered", 1),
    ("TO THE FATHER OF HIS COUNTRY", "To the Father of his Country", 1),
    ("FATHER OF HIS COUNTRY", "Father of his Country", 4),
    ("FATHER OF YOUR COUNTRY", "Father of your Country", 1),
    ("EMPEROR", "Emperor", 3), ("name of AUGUSTUS", "name of Augustus", 1),
    ("TAKE NOTICE:", "Take notice:", 1),
]
OCR = [
    ("unsetted state", "unsettled state", 1),
    ("the fall of a fridge", "the fall of a bridge", 1),
    ("have triamphal decorations", "have triumphal decorations", 1),
    ("the nemistych of Nero", "the hemistych of Nero", 1),
    ("Caius Delius,", "Caius Laelius,", 1),
    ("dying at Strymphalos,", "dying at Stymphalos,", 1),
    ("homines nohiles", "homines nobiles", 1),
    ("maledictun vehemens", "maledictum vehemens", 1),
    ("Auriculas asini quis non hahet?", "Auriculas asini quis non habet?", 1),
    ("urbe venditahat.", "urbe venditabat.", 1),
    ("for that purpose., In his", "for that purpose. In his", 1),
    # the translators' references and verse-translators' names after quotations
    ("secundis.—Aen. 1. Bear up", "secundis. Bear up", 1),
    ("promessa—Heauton. IV. iv. 1. I’faith!", "promessa— I’faith!", 1),
    ("Caesar.—Epist. ii. i. While you", "Caesar. While you", 1),
    ("our Caesar’s time.—Francis.", "our Caesar’s time.", 1),
    ("faculties so meekly. Colman.", "faculties so meekly.", 1),
    # date glosses in round brackets, like the bracketed ones removed above
    ("calends of April (16th March), in", "calends of April, in", 1),
    ("the calends (the first) of January", "the calends of January", 2),
    # rows of dashes: keep one dash where the translators mark an omission, none before verse
    ("credited. —————————When", "credited.— When", 1),
    ("the old goat————", "the old goat—", 1),
    ("to Agrippina.————", "to Agrippina.—", 1),
    ("——O Lachaes,", "O Lachaes,", 1),
    ("superbia. ————For this,", "superbia. For this,", 1),
    ("————nihil Publius", "nihil Publius", 1),
]


def roman(n):
    out = ""
    for v, r in [(100, "C"), (90, "XC"), (50, "L"), (40, "XL"), (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")]:
        while n >= v:
            out += r
            n -= v
    return out


def add_toc_after(book, after_href_frag, entries):
    """Insert TOC entries [(href, title)] after the nav li / NCX navPoint whose href ends with after_href_frag."""
    for path in book.nav:
        t = etree.parse(path)
        a = [x for x in t.getroot().xpath("//h:nav//h:a", namespaces=NS) if (x.get("href") or "").endswith(after_href_frag)]
        assert len(a) == 1, f"nav entry {after_href_frag}: {len(a)}"
        li = a[0].getparent()
        for k, (href, title) in enumerate(entries):
            new_li = etree.Element(f"{{{XHTML}}}li")
            new_a = etree.SubElement(new_li, f"{{{XHTML}}}a", href=href, id=f"np-x{k}")
            new_a.text = title
            new_li.tail = li.tail
            li.addnext(new_li)
            li = new_li
        t.write(path, xml_declaration=True, encoding="utf-8")
    for path in book.ncx:
        t = etree.parse(path)
        root = t.getroot()
        nps = [x for x in root.xpath("//ncx:navPoint", namespaces=NS)
               if (x.xpath("./ncx:content/@src", namespaces=NS) or [""])[0].endswith(after_href_frag)]
        assert len(nps) == 1, f"NCX navPoint {after_href_frag}: {len(nps)}"
        N = NS["ncx"]
        prev = nps[0]
        for k, (href, title) in enumerate(entries):
            np_ = etree.Element(f"{{{N}}}navPoint", id=f"np-x{k}", playOrder="0")
            lab = etree.SubElement(np_, f"{{{N}}}navLabel")
            etree.SubElement(lab, f"{{{N}}}text").text = title
            etree.SubElement(np_, f"{{{N}}}content", src=href)
            np_.tail = prev.tail
            prev.addnext(np_)
            prev = np_
        for k, el in enumerate(root.xpath("//ncx:navPoint", namespaces=NS), 1):
            el.set("playOrder", str(k))
        t.write(path, xml_declaration=True, encoding="utf-8")


def one(page, q):
    hits = page.xpath(q)
    assert len(hits) == 1, f"{page.name}: {q} matched {len(hits)}"
    return hits[0]


def rep(el, pattern, repl, n=1, flags=0):
    k = sub(el, pattern, repl, flags)
    assert k == n, f"{pattern!r} matched {k} times, expected {n}"


def make(tag, s, id=None):
    el = etree.Element(f"{{{XHTML}}}{tag}")
    if id:
        el.set("id", id)
    el.text = s
    el.tail = "\n"
    return el


def drop_marker(a):
    """Remove a footnote link and the space in front of it."""
    prev = a.getprevious()
    if prev is not None:
        prev.tail = (prev.tail or "").rstrip()
    else:
        par = a.getparent()
        par.text = (par.text or "").rstrip()
    remove(a)


def fix(book):
    P = {i: book.page(f"{PFX}{i}.htm") for i in range(11)}
    T = [P[i] for i in range(8)]

    # ---- licence, footnote and index pages ----------------------------------------------
    assert P[10].xpath("//*[@id='pg-footer']")
    assert len(P[8].xpath("//h:p[@class='foot']")) == 430
    assert text(one(P[9], "//h:h2")) == "INDEX."
    for i in (8, 9, 10):
        book.drop_page(f"{PFX}{i}.htm")
    fh = one(P[7], "//h:h2[@id='pgepubid00041']")
    assert text(fh) == "FOOTNOTES"
    for el in list(fh.itersiblings()):
        remove(el)
    remove(fh)

    # ---- markers --------------------------------------------------------------------------
    n = 0
    for pg in T:
        for a in pg.xpath("//h:a[contains(@href,'#linknote-')]"):
            drop_marker(a)
            n += 1
    assert n == MARKERS, n

    # ---- front matter ---------------------------------------------------------------------
    h0 = P[0]
    pref = one(h0, "//h:h2[@id='pgepubid00004']")
    front = list(pref.itersiblings(preceding=True))
    for el in front:
        remove(el)
    set_text(pref, "Preface")
    pref.addprevious(make("p", OPENING, id="pgepubid00000"))
    # contents, "(1)", hr between the preface and the Lives
    h1 = one(h0, "//h:h1[@id='pgepubid00005']")
    for el in list(pref.itersiblings()):
        if el is h1:
            break
        if el.xpath("self::h:blockquote|self::h:hr", namespaces=NS) or not text(el) or text(el) == "(1)":
            if local(el) == "p" and text(el) == "" and el.xpath(".//h:a[@id]", namespaces=NS):
                continue
            remove(el)
    set_text(h1, "The Twelve Caesars")

    # ---- Thomson's essays -----------------------------------------------------------------
    starts = []
    for i, pg in enumerate(T):
        for pre in pg.xpath("//h:pre"):
            if re.fullmatch(r"[*\s]+", "".join(pre.itertext())):
                starts.append((i, pre))
    assert len(starts) == 11, len(starts)
    jul = [p for p in h0.xpath("//h:p") if text(p).startswith("(56) The termination of the civil war")]
    assert len(jul) == 1
    starts.insert(0, (0, jul[0]))
    ends = [lid for lid, *_ in LIVES[1:13]]
    words = 0
    for (i, el), end in zip(starts, ends):
        while True:
            nxt = el.getnext()
            if local(el) == "h2":
                assert el.get("id") == end, (el.get("id"), end)
                break
            if text(el) or local(el) == "pre":
                words += len(text(el).split())
                remove(el)
            el = nxt
            if el is None:
                i += 1
                el = T[i].body()[0]
    assert 47000 < words < 47200, words

    # ---- page-number headings and page numbers -------------------------------------------
    for h3 in [x for pg in T for x in pg.xpath("//h:h3")]:
        assert re.fullmatch(r"\(\d+\)|", text(h3)), text(h3)
        remove(h3)
    n = 0
    for pg in T:
        n += sub(pg.body(), r"\s*\(\d{1,3}\)", "")
    assert n == PAGE_NUMBERS, n

    # ---- Suetonius' section numbers (editorial) -----------------------------------------
    life_of = {lid: (lid, cnt) for lid, _, _, cnt in LIVES}
    cur, k, counts = None, 0, {}
    for pg in T:
        for el in pg.body():
            if local(el) == "h2" and el.get("id") in life_of:
                cur, k = el.get("id"), 0
                counts[cur] = 0
                continue
            if cur is None or local(el) not in ("p", "pre"):
                continue
            want = roman(k + 1)
            node_text = el.text or ""
            m = re.match(r"\s*" + want + r"\.\s+", node_text)
            if m:
                el.text = node_text[:m.start()] + "\n" + node_text[m.end():]
                k += 1
                counts[cur] = k
    assert counts == {lid: cnt for lid, _, _, cnt in LIVES}, counts

    # ---- headings -------------------------------------------------------------------------
    for lid, head, _, _ in LIVES:
        h = [x for pg in T for x in pg.xpath(f"//h:h2[@id='{lid}']")]
        assert len(h) == 1, lid
        old = text(h[0]).replace("CASAR", "CAESAR")
        assert titlecase(old.rstrip(".")) == head, (old, head)
        set_text(h[0], head)
    luc = [x for x in P[7].xpath("//h:p") if text(x).startswith("M. ANNAEUS LUCANUS, a native of Corduba")]
    assert len(luc) == 1
    luc[0].addprevious(make("h2", "The Life of Lucan", id="life-of-lucan"))
    for k, s in ((6, "END OF THE LIVES OF GRAMMARIANS AND RHETORICIANS."), (7, "THE END OF LIVES OF THE POETS.")):
        el = [x for x in P[k].xpath("//h:p") if text(x) == s]
        assert len(el) == 1, s
        remove(el[0])

    # ---- brackets, capitals, typing errors --------------------------------------------------
    for k, lit, new, cnt in BRACKETS:
        pat = re.escape(lit).replace(r"\ ", r"\s+")
        if new == "":
            pat = r"\s*" + pat
        rep(P[k].body(), pat, new, cnt)
    for lit, new, cnt in CAPS + OCR:
        pat = re.escape(lit).replace(r"\ ", r"\s+")
        k = sum(sub(pg.body(), pat, new) for pg in T)
        assert k == cnt, f"{lit!r} matched {k} times, expected {cnt}"
    for pg in T:
        left = re.findall(r".{30}[\[\]].{30}", text(pg.body()))
        assert not left, (pg.name, left)

    # ---- table of contents ----------------------------------------------------------------
    add_toc_after(book, "#pgepubid00038", [(os.path.basename(P[7].name) + "#life-of-lucan", "The Life of Lucan")])
    mapping = {"THE LIVES OF THE TWELVE CAESARS": "Preface", "To which are added,": None,
               "HIS LIVES OF THE GRAMMARIANS, RHETORICIANS, AND POETS.": None,
               "The Translation of Alexander Thomson, M.D. Revised and corrected by T.Forester, Esq., A.M.": None,
               "PREFACE": None, "THE TWELVE CAESARS.": "Julius Caesar", "CAIUS JULIUS CASAR.": None,
               "984": None, "FOOTNOTES": None}
    for lid, head, title, _ in LIVES[1:]:
        old = head.upper() + ("." if head != "Lives of Eminent Grammarians" else "")
        mapping[old if lid != "pgepubid00013" else old + " 465"] = title
    seen = set()

    def retitle(t):
        if t in mapping:
            seen.add(t)
            return mapping[t]
        if re.fullmatch(r"\(\d+\)", t):
            return None
        assert t == "The Life of Lucan", t
        return t
    book.retitle(retitle)
    assert seen == set(mapping), set(mapping) - seen
