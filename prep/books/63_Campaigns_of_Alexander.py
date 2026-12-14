"""The Campaigns of Alexander (The Anabasis of Alexander) — Arrian, tr. E. J. Chinnock
(Project Gutenberg #46976).

What this does (see POLICY.md):
  * Opening: drops the PG header, the transcriber's cover note, the title page and imprint
    ("THE ANABASIS OF ALEXANDER; OR, ...", "Literally translated, with a commentary ... by
    E. J. Chinnock ... Rector of Dumfries Academy", Hodder and Stoughton, MDCCCLXXXIV, the
    Butler & Tanner printer's line), Chinnock's Preface (about his method, his Commentary and
    Notes, the index and the marked vowel quantities, all of which are left out of the
    audiobook), the Contents table and the Errata. One opening paragraph "The Campaigns of
    Alexander. By Arrian. Translated by E. J. Chinnock." takes their place, at the start of
    the "Life and Writings of Arrian" chapter.
  * Keeps Chinnock's "Life and Writings of Arrian" (readable prose about the author), with:
    its footnote markers gone; its citations dropped ("(v. 6)", "(xii. 5; xxv. 1)",
    "(Alexander, 56)", "(xix. 1)", "(cod. 92)", "(cod. 93)" x3, "See Photius (cod. 58).",
    "See Photius (cod. 93).", "(Alex. 2),", "(vii. 85)"); "in Anab. v. 1" (corrected by the
    Errata to v. 5, 1) said as "in the fifth book of the Anabasis"; the roman numerals
    I.-XV. that number Arrian's works dropped (read aloud "I." sounds like the pronoun); the
    Greek title of the Friendly Conversations dropped (its English follows) and the Greek
    title of the Periplus transliterated ("Periplous Pontou Euxeinou"); the closing list of
    "the best editions of the Anabasis" dropped.
  * Keeps Arrian's Preface; drops the half-title "THE ANABASIS OF ALEXANDER." after it.
  * Drops the 985 footnotes (end of h-4, all of h-5 and h-6, start of h-7), the Index of
    Proper Names (rest of h-7), the printer's imprint page (h-8) and the PG licence (h-9),
    and the 985 footnote markers (<a class="fnanchor">, digits glued to words: "died14").
  * Drops the 306 printed page numbers (span.pagenum2 / pagenum3, glued into the text:
    "94or slingers", "mean79time").
  * Drops Chinnock's glosses inside Arrian's text: twelve "(i.e. ...)" explanations
    (Coele-Syria, the angled wings, countermarching, twenty-three miles, a mile and a quarter,
    thigh, the west, Africa, Cadiz, the Mediterranean, Carthage, the Sea of Azov), "(or
    Danube)", "(Epirus)", "(viz. at the river Tanais)", the dates "(B.C. 335)", "(B.C. 334.)" and "(18 April to 18 May, 326 B.C.)", and
    the English renderings of Greek and Latin terms "Equites (Knights)", "Epigoni
    (successors)", "Soter (the preserver)", "Prodromi (runners forward)". Words Chinnock
    supplies to complete Arrian's sense ("crossed (the Hellespont)", "who (went) with
    Xenophon", "(comparing him with)", "(which was fought)" ...) are kept, as are the dates
    in his chapter summaries ("Revolt of Thebes (September, B.C. 335)").
  * Removes the marks of vowel quantity Chinnock put on some names (Elaeūs x2, Sidē x2,
    Borēus, Libănus, Elephantinē, Aeschўlus — with a Cyrillic letter, Philōtas, Aristobūlus,
    Tempē, Dioscūri).
  * Typing errors, each listed in OCR below: "th ligaturee Theban" (a transcriber's markup
    slip), "be" for "he" (31 times), "Amathusiau", "Iazygianns", "Iphricrates", "Perdiceas",
    "Oleander, son of Polemocrates" (Cleander), "Palling upon", "Foundation op Alexandria",
    "true..", and the Errata's "Onares" -> "Omares".
  * Headings: "BOOK I." -> "Book I", "CHAPTER I." -> "Chapter I", "LIFE AND WRITINGS OF
    ARRIAN." and "ARRIAN'S PREFACE." in title case. Chinnock's one-line chapter summaries
    are kept.
  * Chapter titles: "Life and Writings of Arrian", "Arrian's Preface", "Book I, Chapter I"
    ... "Book VII, Chapter XXX" (each Book heading merges into its first chapter).
"""
import re
from lxml import etree
from epubtools import XHTML, remove, set_text, sub, text, local, has_class, unwrap

OPENING = "The Campaigns of Alexander. By Arrian. Translated by E. J. Chinnock."
ROMAN = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X",
         "XI", "XII", "XIII", "XIV", "XV", "XVI", "XVII", "XVIII", "XIX", "XX",
         "XXI", "XXII", "XXIII", "XXIV", "XXV", "XXVI", "XXVII", "XXVIII", "XXIX", "XXX"]
CHAPTERS = {"I": 29, "II": 27, "III": 30, "IV": 30, "V": 29, "VI": 30, "VII": 30}

# Life and Writings of Arrian, after its inline tags are flattened: (regex, replacement, count)
LIFE = [
    (r" \(v\. 6\);", ";", 1),
    (r" \(xii\. 5; xxv\. 1\),", ",", 1),
    (r"Lucian \(Alexander, 56\) calls", "Lucian calls", 1),
    (r"Gellius \(xix\. 1\) speaks", "Gellius speaks", 1),
    (r"under the title of “Ὁμιλίαι Ἐπικτήτου”, or Friendly", "under the title of Friendly", 1),
    (r"from the remark in Anab\. v\. 1,", "from the remark in the fifth book of the Anabasis,", 1),
    (r"Photius \(cod\. 92\) has", "Photius has", 1),
    (r"Photius \(cod\. 93\) says", "Photius says", 1),
    (r"seventeen books\. See Photius \(cod\. 58\)\.", "seventeen books.", 1),
    (r"History of the Alani\. See Photius \(cod\. 93\)\. Only", "History of the Alani. Only", 1),
    (r"from Photius \(cod\. 93\) that", "from Photius that", 1),
    (r"Lucian \(Alex\. 2\), also", "Lucian also", 1),
    (r"called “Περίπλους πόντου Εὐξείνου,” a", "called “Periplous Pontou Euxeinou,” a", 1),
    (r"Leo Tacticus \(vii\. 85\) expressly", "Leo Tacticus expressly", 1),
]

# Glosses in Arrian's text (regex; a space also matches a line break), each removed.
GLOSSES = [
    (r" \(i\.e\. Coele-Syria\)", 1),
    (r" \(i\.e\. in such a way that the wings were thrown forward at an angle with the centre, so as to take the enemy in flank\)", 1),
    (r" \(i\.e\. of deepening it by countermarching from front to rear\)", 1),
    (r" \(i\.e\. about twenty-three miles\)", 1),
    (r" \(i\.e\., about a mile and a quarter\)", 1),
    (r" \(i\.e\. thigh\)", 1),
    (r" \(i\.e\. the west\)", 1),
    (r" \(i\.e\. Africa\)", 1),
    (r" \(i\.e\. Cadiz\)", 1),
    (r" \(i\.e\. the Mediterranean\)", 1),
    (r" \(i\.e\. Carthage\)", 1),
    (r" \(i\.e\. the Sea of Azov\)", 1),
    (r" \(or Danube\)", 1),
    (r" \(Epirus\)", 1),                       # "king of the mainland (Epirus) around Ambracia"
    (r" \(namely, at the river Tanais\)", 1),  # "(viz. at ...)", after generic() has run
    (r" \(B\.C\. 335\)", 1),
    (r"\(B\.C\. 334\.\) ", 1),
    (r" \(18 April to 18 May, 326 B\.C\.\)", 1),
    (r" \(Knights\)", 1),
    (r" \(successors\)", 1),
    (r" \(the preserver\)", 1),
    (r" \(runners forward\)", 1),
]

QUANTITY = [("Elaeūs", "Elaeus", 2), ("Sidē", "Side", 2), ("Borēus", "Boreus", 1),
            ("Libănus", "Libanus", 1), ("Elephantinē", "Elephantine", 1),
            ("Aeschўlus", "Aeschylus", 1), ("Philōtas", "Philotas", 1),
            ("Aristobūlus", "Aristobulus", 1), ("Tempē", "Tempe", 1), ("Dioscūri", "Dioscuri", 1)]

# (regex, replacement, count) over the text pages. A space also matches a line break.
OCR = [
    (r"not to th ligaturee Theban", "not to the Theban", 1),
    (r"Darius, and Onares, commander", "Darius, and Omares, commander", 1),     # Errata, p. 48
    (r"Androcles the Amathusiau", "Androcles the Amathusian", 1),
    (r"then the Iazygianns,", "then the Iazygians,", 1),
    (r"he kept Iphricrates", "he kept Iphicrates", 1),
    (r"that of Perdiceas, son of Orontes", "that of Perdiccas, son of Orontes", 1),
    (r"he found Oleander, son of Polemocrates", "he found Cleander, son of Polemocrates", 1),
    (r"Palling upon the commander", "Falling upon the commander", 1),
    (r"Foundation op Alexandria", "Foundation of Alexandria", 1),
    (r"whether the report was true\.\.", "whether the report was true.", 1),
    # "be" for "he"
    (r"After doing this, be set forth", "After doing this, he set forth", 1),
    (r"heard this, be sent Leonnatus", "heard this, he sent Leonnatus", 1),
    (r"whatever be might command", "whatever he might command", 1),
    (r"all the triremes be could", "all the triremes he could", 1),
    (r"these matters be offered sacrifice", "these matters he offered sacrifice", 1),
    (r"the other route be found", "the other route he found", 1),
    (r"but when be reached it", "but when he reached it", 1),
    (r"There be made his army rest", "There he made his army rest", 1),
    (r"and so be did most", "and so he did most", 1),
    (r"reached Ecbatana, be sent", "reached Ecbatana, he sent", 1),
    (r"When be observed that", "When he observed that", 1),
    (r"while be himself took", "while he himself took", 1),
    (r"because be thought he was", "because he thought he was", 1),
    (r"until be himself arrived", "until he himself arrived", 1),
    (r"rock Aornus, be left Craterus", "rock Aornus, he left Craterus", 1),
    (r"all the time be was waiting", "all the time he was waiting", 1),
    (r"or before be ascertained", "or before he ascertained", 1),
    (r"great degree, be called a council", "great degree, he called a council", 1),
    (r"In this city be settled", "In this city he settled", 1),
    (r"with him, be made the voyage", "with him, he made the voyage", 1),
    (r"because be knew that", "because he knew that", 1),
    (r"After accomplishing this, be returned", "After accomplishing this, he returned", 1),
    (r"When be had ascertained this", "When he had ascertained this", 1),
    (r"mishap, be grew confident", "mishap, he grew confident", 1),
    (r"The next day be bathed", "The next day he bathed", 1),
    (r"perceived be was unlikely", "perceived he was unlikely", 1),
    (r"by sea; and be ordered the mound", "by sea; and he ordered the mound", 1),
    (r"ascertained that be had been arrested", "ascertained that he had been arrested", 1),
    (r"natives, and be had told", "natives, and he had told", 1),
    (r"but be was the slave", "but he was the slave", 1),
    (r"Then be sailed rapidly", "Then he sailed rapidly", 1),
]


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


def fix(book):
    P = {i: book.page(f"_46976-h-{i}.htm") for i in range(10)}
    TEXT = [P[i] for i in range(5)]

    def rep_all(pattern, repl, n):
        k = sum(sub(p.body(), pattern.replace(" ", r"\s+"), repl) for p in TEXT)
        assert k == n, f"{pattern!r} matched {k} times, expected {n}"

    # ---- back matter: footnote pages, index, printer's imprint, licence ---------------------
    for i in (5, 6):
        kids = [k for k in P[i].body() if isinstance(k.tag, str)]
        assert all(local(k) == "div" and has_class(k, "footnote") for k in kids), i
    idx = one(P[7], "//h:h2[@id='pgepubid00347']")
    assert text(idx) == "INDEX OF PROPER NAMES."
    for k in idx.itersiblings(preceding=True):          # only notes before the index
        assert (local(k) == "div" and has_class(k, "footnote")) or not text(k), text(k)[:60]
    assert text(P[8].body()) == "Butler & Tanner, The Selwood Printing Works, Frome, and London.", text(P[8].body())
    assert P[9].xpath("//*[@id='pg-footer']")
    for i in (5, 6, 7, 8, 9):
        book.drop_page(f"_46976-h-{i}.htm")

    fn_head = one(P[4], "//h:h2[@id='pgepubid00345']")
    assert text(fn_head) == "FOOTNOTES:"
    hr = fn_head.getprevious()
    assert local(hr) == "hr"
    end = hr.getprevious()
    assert text(end) == "The End of the History of Alexander’s Deeds.", text(end)
    notes = list(fn_head.itersiblings())
    assert len(notes) == 216 and all(local(k) == "div" and has_class(k, "footnote") for k in notes)
    for k in notes + [fn_head, hr]:
        remove(k)

    # ---- footnote markers and page numbers ---------------------------------------------------
    marks = pnums = 0
    for p in TEXT:
        for a in p.xpath("//h:a[contains(@class,'fnanchor')]"):
            assert re.fullmatch(r"\d+", text(a)), text(a)
            remove(a)
            marks += 1
        for a in p.xpath("//h:a[starts-with(@id,'FNanchor_')]"):   # empty targets; they split text nodes
            assert not text(a) and not len(a), a.get("id")
            remove(a)
        for s in p.xpath("//h:span[@class='pagenum2' or @class='pagenum3']"):
            assert re.fullmatch(r"\d+|[ivx]+", text(s)), text(s)
            remove(s)
            pnums += 1
        for s in p.xpath("//h:span[@class='smcap lowercase']"):     # "B.C." / "A.D." in small caps
            assert re.fullmatch(r"(B\.C\.|A\.D\.)( \d+)?", text(s)), text(s)
            unwrap(s)
    assert marks == 985, marks
    assert pnums == 306, pnums

    # ---- front matter ----------------------------------------------------------------------
    h0 = P[0]
    life = one(h0, "//h:h2[@id='pgepubid00007']")
    assert text(life) == "LIFE AND WRITINGS OF ARRIAN."
    front = list(life.itersiblings(preceding=True))
    ids = {e.get("id") for f in front for e in f.iter() if isinstance(e.tag, str)}
    for want in ["pg-header", "pgepubid00000", "pgepubid00001", "pgepubid00004", "pgepubid00005"]:
        assert want in ids, f"front matter lacks #{want}"
    words = " ".join(text(f) for f in front)
    for w in ["START OF THE PROJECT GUTENBERG", "The cover image was created by the transcriber",
              "LITERALLY TRANSLATED, WITH A COMMENTARY", "HODDER AND STOUGHTON", "Butler & Tanner",
              "When I began this Translation", "E. J. C.", "CONTENTS.", "Index of Proper Names",
              "ERRATA.", "For Onares read Omares."]:
        assert w in words, w
    for f in front:
        remove(f)
    life.set("id", "life-heading")
    life.addprevious(make("p", OPENING, id="pgepubid00007"))
    set_text(life, "Life and Writings of Arrian")

    pref = one(h0, "//h:h2[@id='pgepubid00012']")
    assert text(pref) == "ARRIAN'S PREFACE."
    life_ps = []
    for e in life.itersiblings():
        if e is pref:
            break
        if local(e) == "p" and text(e):
            life_ps.append(e)
    else:
        raise AssertionError("Arrian's Preface does not follow the Life")
    assert len(life_ps) == 19, len(life_ps)
    for p in life_ps:
        for c in list(p.iter())[1:]:
            if local(c) in ("i", "span", "a"):
                assert not (local(c) == "span" and text(c) and has_class(c, "x-ebookmaker-pageno"))
    for p in life_ps:
        for c in list(p.iterdescendants()):
            if local(c) in ("i", "span"):
                unwrap(c)
    editions = life_ps[-1]
    assert has_class(editions, "tb") and text(editions).startswith("The best editions of the Anabasis are the following:—The editio princeps by Trincavelli"), text(editions)[:80]
    remove(editions)
    life_ps = life_ps[:-1]
    body0 = h0.body()
    for pat, new, n in LIFE:
        k = sum(sub(p, pat.replace(" ", r"\s+"), new) for p in life_ps)
        assert k == n, (pat, k)
    num = 0
    for p in life_ps:
        m = re.match(r"([IVX]+)\. ", text(p))
        if m:
            assert m.group(1) == ROMAN[num], (m.group(1), num)
            rep(p, r"\A" + m.group(1) + r"\. ", "")
            num += 1
    assert num == 15, num
    for p in life_ps:
        assert not re.search(r"[Ͱ-Ͽἀ-῿]", text(p)), text(p)[:80]

    set_text(pref, "Arrian's Preface")
    half = [e for e in pref.itersiblings() if local(e) == "p" and text(e)][1]
    assert text(half) == "THE ANABASIS OF ALEXANDER." and has_class(half, "f15"), text(half)
    remove(half)

    # ---- glosses, vowel quantities, typing errors -------------------------------------------
    ie = 0
    for p in TEXT:                     # "(<i>i.e.</i> Coele-Syria)": join the text nodes first
        for i in p.xpath("//h:i"):
            if text(i) in ("i.e.", "i.e.,"):
                unwrap(i)
                ie += 1
    assert ie == 11, ie
    for pat, n in GLOSSES:
        rep_all(pat, "", n)
    for old, new, n in QUANTITY:
        rep_all(re.escape(old), new, n)
    for pat, new, n in OCR:
        rep_all(pat, new, n)
    for p in TEXT:
        t = text(p.body())
        assert not re.search(r"[Ͱ-Ͽἀ-῿Ѐ-ӿ]", t), p.name
        assert not re.search(r"\(i\.e\.", t), p.name
        assert not re.search(r"[a-z]\d|\d[a-z]", t), re.findall(r".{20}(?:[a-z]\d|\d[a-z]).{20}", t)[:3]

    # ---- headings in the text, and the chapter list ----------------------------------------
    toc = {"pgepubid00007": "Life and Writings of Arrian", "pgepubid00012": "Arrian's Preface"}
    for k in ("pgepubid00000", "pgepubid00001", "pgepubid00004", "pgepubid00005", "pgepubid00345"):
        toc[k] = None
    bk, ch, first = None, 0, None
    seen = {}
    for p in TEXT:
        for h in p.xpath("//h:h2[starts-with(@id,'pgepubid')]|//h:h3[starts-with(@id,'pgepubid')]"):
            t = text(h)
            if h.get("id") == "pgepubid00012":
                continue
            m = re.fullmatch(r"BOOK ([IVX]+)\.", t)
            if m:
                bk, ch = m.group(1), 0
                seen[bk] = 0
                set_text(h, f"Book {bk}")
                first = h.get("id")
                continue
            m = re.fullmatch(r"CHAPTER ([IVX]+)\.", t)
            assert m, (h.get("id"), t)
            r = m.group(1)
            assert r == ROMAN[ch], (bk, t, ROMAN[ch])
            set_text(h, f"Chapter {r}")
            ch += 1
            seen[bk] = ch
            if first:
                toc[first] = f"Book {bk}, Chapter I"
                toc[h.get("id")] = None
                first = None
            else:
                toc[h.get("id")] = f"Book {bk}, Chapter {r}"
    assert seen == CHAPTERS, seen
    assert sum(1 for v in toc.values() if v) == 2 + sum(CHAPTERS.values())

    gone = set()          # page-list targets inside removed front matter
    for k in ("pgepubid00002", "pgepubid00003", "pgepubid00006"):
        assert not h0.xpath(f"//*[@id='{k}']"), k
        gone.add(k)
    done = set()

    def fn(src, title):
        frag = src.split("#")[-1]
        if re.fullmatch(r"\d+|[ivx]+", title):       # the page list
            return None if frag in gone else title
        assert frag in toc, f"unexpected TOC entry {title!r} -> {src}"
        done.add(frag)
        return toc[frag]
    book._edit_toc(fn)
    assert done == set(toc), set(toc) - done

    # A voice reads "II." as "I I".
    rep_all(r"King Cotys II\.", "King Cotys the Second", 1)
