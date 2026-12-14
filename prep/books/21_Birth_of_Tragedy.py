"""The Birth of Tragedy — Friedrich Nietzsche, tr. William A. Haussmann (Project Gutenberg #51356;
Complete Works ed. Oscar Levy, vol. 1, Foulis 1910).

What this does (see POLICY.md):
  * Opening: deletes the title page and imprint (h-0: "THE / BIRTH OF TRAGEDY / OR / HELLENISM AND
    PESSIMISM / By / FRIEDRICH NIETZSCHE / TRANSLATED BY / WM. A. HAUSSMANN, PH.D. / The Complete Works
    ... / Edited by Dr Oscar Levy / Volume One / T.N. FOULIS / 13 & 15 FREDERICK STREET / EDINBURGH:
    AND LONDON / 1910", the portrait and the CONTENTS list) and their eight TOC entries, and puts one
    clean opening paragraph at the top of the Introduction chapter (the TOC anchor moves onto it).
  * Footnotes: all 29 markers ([1]..[24] in the main text, [1] on the Introduction heading, [1] [2] in
    the Appendix) and all 29 footnote bodies are deleted, plus two plain-text markers that have no link
    and no body ("Mothers of Being,[20]" in section 16, "Wehe[21]" in section 20). The bodies are the translators' apparatus:
    the Ludovici credit line for the Introduction; English verse renderings of the German quotations
    (Swanwick's and Bayard Taylor's Faust, the Meistersinger lines, Schiller's "Hymn to Joy", Goethe's
    Prometheus from Haeckel, Gellert, Isolde's Liebestod); German originals of single English words
    (Zuschauer, Schauer, Anschaulicher, Anschaut, Der Frevel, Die Suende, Die maechtige Faust);
    citations of the Haldane-Kemp Schopenhauer, Symons in The Academy, Common's Twilight of the Idols,
    "Faust, Part 1.1. 965", "Cf. Introduction, p. 14"; a gloss on "the will"; and two Greek glosses
    (Scheinbild = eidolon; portico = stoa). As in The Prince (where Pitt's English Virgil went with the
    footnotes), the German verse that Nietzsche quotes stays in the text as printed.
  * Self-Criticism, sections 1-7: merged into one chapter "An Attempt at Self-Criticism"; its first
    section heading "I." becomes "1." like the other six; the citation "lxxiii. 17, 18, and 20" after
    "Thus spake Zarathustra" is removed; small-caps signature "SILS-MARIA, OBERENGADIN" written normally.
  * The half-title headings "THE BIRTH OF TRAGEDY / FROM THE SPIRIT OF MUSIC" (before the Foreword) and
    "THE BIRTH OF TRAGEDY." (before section 1) are deleted with their TOC entries; "BASEL" signature
    written normally.
  * Section 10: its number was a plain <p>, so it had no TOC entry and was read as part of section 9.
    The number becomes an <h4> heading and gets a "Section 10" entry in nav and NCX.
  * Nietzsche's inline references to Schopenhauer keep the work's title but lose the volume and page
    locators ("I. p. 416", "I. 295", "II. 495", "I. p. 309", "I. 310", "I. 498"); the Appendix's
    "Twilight of the Idols, page 139 (1st edit.)" loses "page 139 (1st edit.)". The "I. p." locator
    also made Maniac split a paragraph in section 1 in mid-sentence.
  * Greek: "νοῡς" (twice, section 12) is transliterated "nous".
  * Appendix (Nietzsche's 1888 notes on the book, as in Ecce Homo): the translator's bracketed note
    "[Late in the year 1888, ... TRANSLATOR'S NOTE.]" (a source citation, not narrated by Maniac anyway)
    and the facsimile illustration with its caption "Facsimile of Nietzsches handwriting." are deleted;
    its sections 2-4 are merged into the one "Appendix" chapter.
  * Translator's Note at the end (Haussmann's plans for a second, Elizabethan-English translation with
    an index, and his acknowledgments, signed "WILLIAM AUGUST HAUSSMANN, A.B., Ph.D.") is deleted with
    its TOC entry: it is about the edition, not the author or the work.
  * Introduction (Elisabeth Foerster-Nietzsche's biographical introduction, readable prose about the
    author and the book) is kept; its small-caps signature "ELIZABETH FORSTER-NIETZSCHE. / WEIMAR"
    is written normally.
  * Text fixes (OCR / typesetting slips), each listed in TYPOS below: lost full stops between sentences
    ("all It is", "contempt The", "attachment In", "Dionysus In", "lost Agreeably", "deeply He"),
    stray commas ("two, spectators", "Apollonian, effect", "this, rationalistic", "drives, music",
    "most, difficult, victory"), a stray full stop ("longing for. Nothingness"), "art—-and",
    "upon—which", "Olden-burg", "Billow's" (Hans von Buelow), "enraptured By", "in place Dionysean",
    "objiects", "perceptiple", "conspicious", "Hellena" (Faust's Helena), "hostile,mdash;namely",
    "orbit-all", "Dithyramb? where", "sub speci saeculi", "Alexandro—Roman", "Tragedy(1872)".
  * Chapter titles: Introduction, An Attempt at Self-Criticism, Foreword to Richard Wagner,
    Section 1 ... Section 25, Appendix.
"""
import re
from lxml import etree
from epubtools import NS, XHTML, remove, unwrap, set_text, sub, text

PFX = "9065399228702319702_51356-"
OPENING = "The Birth of Tragedy. By Friedrich Nietzsche. Translated by William A. Haussmann."

# (page, pattern, replacement, expected count). Spaces in patterns match any whitespace (line wraps).
TYPOS = [
    (0, "Grand Duchess of Olden-burg,", "Grand Duchess of Oldenburg,", 1),
    (0, "and reared them all It is said", "and reared them all. It is said", 1),
    (0, "the heartiest contempt The aristocratic", "the heartiest contempt. The aristocratic", 1),
    (0, r"from the time Billow's", "from the time Bülow's", 1),
    (0, "Richard Wagner, art—-and", "Richard Wagner, art—and", 1),
    (0, "a longing for. Nothingness, for the end", "a longing for Nothingness, for the end", 1),
    (0, "of our attachment In this consists", "of our attachment. In this consists", 1),
    (0, "Schiller rightly perceived, upon—which", "Schiller rightly perceived, upon which", 1),
    (0, "reveller enraptured By the proximity", "reveller enraptured by the proximity", 1),
    (1, "give birth to Dionysus In the", "give birth to Dionysus. In the", 1),
    (1, r"^Of these two, spectators the one", "Of these two spectators, the one", 1),
    (1, "the Apollonian, effect of the epos", "the Apollonian effect of the epos", 1),
    (1, "—in place Dionysean ecstasies", "—in place of Dionysean ecstasies", 1),
    (1, "productivity of this, rationalistic method", "productivity of this rationalistic method", 1),
    (1, r"Optimistic dialectics drives, $", "Optimistic dialectics drives ", 1),      # "drives, <i>music</i> out"
    (1, r"\bobjiects\b", "objects", 1),
    (1, r"\bperceptiple\b", "perceptible", 1),
    (1, r"\bconspicious\b", "conspicuous", 1),
    (1, "gaining the most, difficult, victory,", "gaining the most difficult victory,", 1),
    (1, "tragedy, as the Hellena belonging", "tragedy, as the Helena belonging", 1),
    (1, "or nature as lost Agreeably to this", "or nature as lost. Agreeably to this", 1),
    (1, "overwhelmingly hostile,mdash;namely,", "overwhelmingly hostile,—namely,", 1),
    (1, r"in a double orbit-all$", "in a double orbit—all", 1),
    (1, r"New Attic Dithyramb\? where", "New Attic Dithyramb, where", 1),
    (1, "νοῡς", "nous", 2),
    (1, r"the Mothers of Being,\[20\] to the", "the Mothers of Being, to the", 1),      # unlinked markers
    (1, r"^\[21\]—Yes, my friends", "—Yes, my friends", 1),                       # after <i>Wehe</i>
    (2, r"^sub speci sæculi,$", "sub specie sæculi,", 1),
    (2, "the Alexandro—Roman antiquity", "the Alexandro-Roman antiquity", 1),
    (2, "from penetrating more deeply He who", "from penetrating more deeply. He who", 1),
    (2, r"^\(1872\), one will have", " (1872), one will have", 1),
]

# Nietzsche's own references: keep the work's title, drop volume/page locators.
# Applied after the <i> around the title is unwrapped, so each match lies in one text node.
CITES = [
    (0, r"of Mâyâ: Welt als Wille und Vorstellung, I\. p\. 416: \"Just as",
        "of Mâyâ (Welt als Wille und Vorstellung): \"Just as", 1),
    (0, r"as follows \(Welt als Wille und Vorstellung, I\. 295\):—", "as follows (Welt als Wille und Vorstellung):—", 1),
    (0, r"says in Welt als Wille und Vorstellung, II\. 495—", "says in Welt als Wille und Vorstellung—", 1),
    (1, r"\(Welt als Wille und Vorstellung, I\. p\. 309\):", "(Welt als Wille und Vorstellung):", 1),
    (1, r"\(Schopenhauer, Welt als Wille und Vorstellung, I\. 310\.\)",
        "(Schopenhauer, Welt als Wille und Vorstellung.)", 1),
    (1, r"\(Welt als Wille und Vorstellung, I\. 498\)\.", "(Welt als Wille und Vorstellung).", 1),
    (2, r"in the Twilight of the Idols, page 139 \(1st edit\.\): 'The", "in the Twilight of the Idols: 'The", 1),
]

TITLE_IDS = [f"pgepubid0000{i}" for i in range(8)]          # title page / imprint entries
SECTION_IDS = ["pgepubid00061", "pgepubid00068", "pgepubid00072", "pgepubid00078", "pgepubid00084",
               "pgepubid00092", "pgepubid00098", "pgepubid00107", "pgepubid00117", "sec-10",
               "pgepubid00132", "pgepubid00140", "pgepubid00149", "pgepubid00155", "pgepubid00162",
               "pgepubid00170", "pgepubid00178", "pgepubid00186", "pgepubid00193", "pgepubid00205",
               "pgepubid00208", "pgepubid00219", "pgepubid00225", "pgepubid00232", "pgepubid00239"]
TOC = {
    "pgepubid00008": "Introduction",
    "pgepubid00032": "An Attempt at Self-Criticism",
    "pgepubid00057": "Foreword to Richard Wagner",
    "pgepubid00243": "Appendix",
    **{sid: f"Section {n}" for n, sid in enumerate(SECTION_IDS, 1)},
}
DROP = set(TITLE_IDS) | {
    "pgepubid00035", "pgepubid00038", "pgepubid00040", "pgepubid00043", "pgepubid00047", "pgepubid00050",  # Self-Criticism 2-7
    "pgepubid00054", "pgepubid00055", "pgepubid00060",                     # half-titles
    "pgepubid00246", "pgepubid00248", "pgepubid00251",                     # Appendix 2-4
    "pgepubid00253",                                                       # Translator's Note
}


def pg(book, n):
    return book.page(f"{PFX}h-{n}.htm")


def expect(n, want, what):
    assert n == want, f"Birth of Tragedy: expected {want} {what}, found {n}"


def by_id(page, i):
    el = page.xpath(f"//*[@id='{i}']")
    expect(len(el), 1, f"element #{i}")
    return el[0]


def H(tag):
    return f"{{{XHTML}}}{tag}"


def fix_opening(book):
    h0 = pg(book, 0)
    intro = by_id(h0, "pgepubid00008")
    assert text(intro) == "INTRODUCTION.[1]", text(intro)
    first = by_id(h0, "pgepubid00000")
    lead = first.getprevious()                       # empty figcenter div left by the frontispiece
    assert local_name(lead) == "div" and not text(lead) and not len(lead), "empty div before title"
    doomed = [lead]
    el = first
    while el is not intro:
        doomed.append(el)
        el = el.getnext()
    got = [text(e) for e in doomed if text(e)]
    want = ["THE", "BIRTH OF TRAGEDY", "OR", "HELLENISM AND PESSIMISM", "By", "FRIEDRICH NIETZSCHE",
            "TRANSLATED BY", "WM. A. HAUSSMANN, PH.D.", "The Complete Works of Friedrich Nietzsche",
            "The First Complete and Authorised English Translation", "Edited by Dr Oscar Levy",
            "Volume One", "T.N. FOULIS", "13 & 15 FREDERICK STREET", "EDINBURGH: AND LONDON", "1910"]
    assert got[:16] == want, got
    assert len(got) == 17 and got[16].startswith("CONTENTS. BIOGRAPHICAL INTRODUCTION"), got[16:]
    expect(len(doomed), 21, "title-page elements")     # 16 lines, contents, 2 figure divs, 2 rules
    for e in doomed:
        remove(e)
    set_text(intro, "Introduction")
    del intro.attrib["id"]
    p = etree.Element(H("p"), id="pgepubid00008")
    p.text = OPENING
    p.tail = "\n"
    intro.addprevious(p)
    # signature of the Introduction
    sig = [q for q in h0.all("p") if text(q) == "ELIZABETH FORSTER-NIETZSCHE."]
    expect(len(sig), 1, "Introduction signature")
    set_text(sig[0], "Elizabeth Förster-Nietzsche.")
    sig = [q for q in h0.all("p") if text(q) == "WEIMAR, September 1905."]
    expect(len(sig), 1, "Weimar date line")
    set_text(sig[0], "Weimar, September 1905.")


def local_name(el):
    return etree.QName(el).localname


def fix_footnotes(book):
    anchors = bodies = 0
    for n in (0, 1, 2):
        page = pg(book, n)
        for a in page.xpath("//h:a[contains(concat(' ', @class, ' '), ' fnanchor ')]"):
            assert re.fullmatch(r"\[\d+\]", text(a)), text(a)
            remove(a); anchors += 1
        for a in page.xpath("//h:a[starts-with(@id, 'FNanchor_')]"):
            assert not text(a) and not len(a)
            remove(a)
        for div in page.xpath("//h:div[@class='footnote']"):
            ps = [c for c in div if local_name(c) == "p" and text(c)]
            assert ps and re.match(r"\[\d+\]", text(ps[0])), text(div)[:60]
            assert len(ps) <= 2, text(div)[:60]
            for c in ps:
                remove(c)
            bodies += 1
            if not text(div) and not div.xpath(".//*[@id]"):
                remove(div)
    expect(anchors, 28, "footnote markers")         # the 29th, on the Introduction heading, went in fix_opening
    expect(bodies, 29, "footnote bodies")


def fix_headings(book):
    h0, h1, h2 = pg(book, 0), pg(book, 1), pg(book, 2)
    # Self-Criticism
    sc = by_id(h0, "pgepubid00032")
    assert text(sc) == "AN ATTEMPT AT SELF-CRITICISM.", text(sc)
    set_text(sc, "An Attempt at Self-Criticism")
    one = sc.getnext()
    assert local_name(one) == "h4" and text(one) == "I.", text(one)
    set_text(one, "1.")
    zara = [q for q in h0.all("p") if text(q) == "Thus spake Zarathustra, lxxiii. 17, 18, and 20."]
    expect(len(zara), 1, "Zarathustra citation line")
    i = zara[0][0]
    assert local_name(i) == "i" and i.tail == ", lxxiii. 17, 18, and 20."
    i.tail = "."
    sig = [q for q in h0.all("p") if text(q) == "SILS-MARIA, OBERENGADIN, August 1886."]
    expect(len(sig), 1, "Sils-Maria date line")
    set_text(sig[0], "Sils-Maria, Oberengadin, August 1886.")
    # half-titles
    for i, want in (("pgepubid00054", "THE BIRTH OF TRAGEDY"), ("pgepubid00055", "FROM THE SPIRIT OF MUSIC"),
                    ("pgepubid00060", "THE BIRTH OF TRAGEDY.")):
        el = by_id(h0, i)
        assert text(el) == want, text(el)
        remove(el)
    fw = by_id(h0, "pgepubid00057")
    assert text(fw) == "FOREWORD TO RICHARD WAGNER.", text(fw)
    set_text(fw, "Foreword to Richard Wagner")
    sig = [q for q in h0.all("p") if text(q) == "BASEL, end of the year 1871."]
    expect(len(sig), 1, "Basel date line")
    set_text(sig[0], "Basel, end of the year 1871.")
    # Section 10: plain <p>10.</p> -> heading with an id for the TOC
    ten = [q for q in h1.all("p") if text(q) == "10."]
    expect(len(ten), 1, "section 10 number")
    ten[0].tag = H("h4")
    ten[0].set("id", "sec-10")
    # Appendix
    ap = by_id(h2, "pgepubid00243")
    assert text(ap) == "APPENDIX.", text(ap)
    set_text(ap, "Appendix")
    note = ap.getnext()
    assert local_name(note) == "p" and text(note).startswith("[Late in the year 1888") \
        and text(note).endswith("TRANSLATOR'S NOTE.]"), text(note)[:60]
    remove(note)
    img = h2.xpath("//h:img[@src='579637453476900202_trag_facs.jpg']")
    expect(len(img), 1, "facsimile image")
    fig = img[0].getparent()
    assert local_name(fig) == "div" and text(fig) == "Facsimile of Nietzsches handwriting.", text(fig)
    remove(fig)
    # Translator's Note: heading and everything after it
    tn = by_id(h2, "pgepubid00253")
    assert text(tn) == "TRANSLATOR'S NOTE.", text(tn)
    rest = [tn] + list(tn.itersiblings())
    got = [text(e) for e in rest if text(e)]
    expect(len(got), 4, "Translator's Note blocks")
    assert got[1].startswith("While the translator flatters himself") and \
        got[3] == "WILLIAM AUGUST HAUSSMANN, A.B., Ph.D.", got
    for e in rest:
        remove(e)


def fix_text(book):
    for n, pat, rep, want in TYPOS:
        got = sub(pg(book, n).body(), pat.replace(" ", r"\s+"), rep, re.M)
        expect(got, want, f"typo {pat!r}")
    # unwrap the italics around the cited titles so that each citation is one text node
    for n in (0, 1, 2):
        for i in pg(book, n).all("i"):
            if re.match(r"(Welt\s+als\s+Wille|Twilight\s+of\s+the\s+Idols)", text(i)):
                assert not len(i), text(i)
                unwrap(i)
    for n, pat, rep, want in CITES:
        got = sub(pg(book, n).body(), pat.replace(" ", r"\s+"), rep)
        expect(got, want, f"citation {pat!r}")
    for n in (0, 1, 2):
        b = pg(book, n).body()
        left = re.findall(r"Vorstellung,?\s+I+\.|[Ͱ-Ͽἀ-῿]|\[\d+\]", "".join(b.itertext()))
        assert not left, (n, left)


def add_section10_toc(book):
    href9 = f"{PFX}h-1.htm.xhtml#pgepubid00117"
    href10 = f"{PFX}h-1.htm.xhtml#sec-10"
    for path in book.nav:
        t = etree.parse(path)
        a = t.getroot().xpath(f"//h:nav//h:a[@href='{href9}']", namespaces=NS)
        expect(len(a), 1, "nav entry for section 9")
        li = a[0].getparent()
        new_li = etree.Element(H("li"))
        new_a = etree.SubElement(new_li, H("a"), href=href10, id="np-sec-10")
        new_a.text = "10."
        new_li.tail = li.tail
        li.addnext(new_li)
        t.write(path, xml_declaration=True, encoding="utf-8")
    N = NS["ncx"]
    for path in book.ncx:
        t = etree.parse(path)
        root = t.getroot()
        np9 = [c.getparent() for c in root.xpath("//ncx:navPoint/ncx:content", namespaces=NS)
               if c.get("src") == href9]
        expect(len(np9), 1, "NCX navPoint for section 9")
        np_ = etree.Element(f"{{{N}}}navPoint", id="np-sec-10", playOrder="0")
        lab = etree.SubElement(np_, f"{{{N}}}navLabel")
        etree.SubElement(lab, f"{{{N}}}text").text = "10."
        etree.SubElement(np_, f"{{{N}}}content", src=href10)
        np_.tail = np9[0].tail
        np9[0].addnext(np_)
        for k, el in enumerate(root.xpath("//ncx:navPoint", namespaces=NS), 1):
            el.set("playOrder", str(k))
        t.write(path, xml_declaration=True, encoding="utf-8")


def fix_toc(book):
    seen = set()

    def fn(src, t):
        frag = src.split("#", 1)[1] if "#" in src else ""
        if frag in DROP:
            seen.add(frag)
            return None
        if frag in TOC:
            seen.add(frag)
            return TOC[frag]
        if frag == "pg-footer-heading" or re.fullmatch(r"\[Pg [ivxl\d]+\]", t or ""):
            return t
        raise AssertionError(f"unexpected TOC entry {src!r} {t!r}")

    book._edit_toc(fn)
    expect(len(seen), len(DROP) + len(TOC), "TOC entries handled")


def fix(book):
    fix_opening(book)
    fix_footnotes(book)
    fix_headings(book)
    fix_text(book)
    add_section10_toc(book)
    fix_toc(book)
    book.set_meta(title="The Birth of Tragedy", author="Friedrich Nietzsche")
