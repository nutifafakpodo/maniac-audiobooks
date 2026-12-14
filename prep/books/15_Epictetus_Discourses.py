"""A Selection from the Discourses of Epictetus, with the Encheiridion — tr. George Long
(Project Gutenberg #10661).

What this does (see POLICY.md):
  * Opening: drops h-0 (PG header, and the title lines "A SELECTION FROM THE DISCOURSES OF
    EPICTETUS WITH THE ENCHEIRIDION / TRANSLATED BY GEORGE LONG") and h-1 (the CONTENTS table),
    and puts one clean opening paragraph at the top of Long's biographical note.
  * Drops h-5 (Project Gutenberg licence).
  * Biographical note (h-2, Long's own prose about Epictetus and Arrian): kept. Heading
    "EPICTETUS." put in normal case. Its scholarly citations are deleted: "(Coloss. iv., 13)",
    "(Sueton., Domit. 14)", "(Demonax, c. 55, torn, ii., ed. Hemsterh., p. 393)",
    "(Comment., c. 46, p. 432, ed. Schweigh.)", "(Biblioth., 58)", "on iii., 23 (p. 184, Trans.)",
    "(Wolf)", "(ii., 336 of his edition)", and the Greek title "[Greek: Homiliai Epichtaeton]".
    The PG text breaks off mid-sentence ("all that we have under his name was written"): the
    sentence is completed with Long's words "by an affectionate pupil, Arrian, afterwards the
    historian of Alexander the Great." (the following paragraph is about Arrian's works).
  * The Selection (h-3): one long page with 69 discourses, separated by <hr/> (except "On Anxiety",
    which follows a verse quotation); each discourse
    opens with an ALL-CAPS run-in title ("OF CONTENTMENT.—With respect to gods, ...").
    Each title is split off into its own <h3> heading in title case (the "—" after it dropped),
    and each discourse gets its own table-of-contents entry, so the 45,000-word selection is
    no longer one chapter. The part heading "A SELECTION FROM THE DISCOURSES OF EPICTETUS."
    is put in normal case and opens the first discourse's chapter. In titles: the Greek gloss
    "([Greek: phantasias])" and the cross-reference "[Footnote: Compare Encheiridion, 29.]" are
    deleted; "ON PROVIDENCE.-" has a hyphen for the dash.
  * Greek: all 80 "[Greek: ...]" transliterated glosses are deleted (they always follow the English
    word they gloss). Where the Greek sits inside a parenthesis with English alternatives the
    English stays: "(purpose, intention, [Greek: proaireeis])" -> "(purpose, intention)" etc.
    "mistresses ([Greek: churiai], dominae)" loses the whole Greek/Latin gloss.
  * Verse quotations: the source citations after them are deleted ("—Iliad, x., 278.",
    "—Iliad, i., 526.", "Hesiod, Theogony, v. 87.", "Iliad, xiii., 281.", "Iliad, x., 15.",
    "Iliad, x., 91.").
  * One typo: "a friend of God. and so I obey him" -> "a friend of God, and so I obey him".
  * Ligatures for TTS: Æ/æ -> Ae/ae (Caesar, praetor, praecognitions, paedagogue).
  * Long's many parenthetical alternative renderings ("circumstances (difficulties)") and the
    words he supplies in parentheses are his translation and are kept.
  * The Encheiridion (h-4): heading "THE ENCHEIRIDION, OR MANUAL." in normal case and moved into
    the first section's chapter (the anchor of section I moves from its h3 to the h2 directly
    above, and the TOC parent entry is removed). The work's own section numerals I.-LII. are kept.
  * Chapter titles: "Biographical Note", the 69 discourse titles in title case, then
    "Encheiridion, Chapter I" ... "Encheiridion, Chapter LII"; the three pairs of very short sections
    that Maniac merges into one chapter get one title each ("Encheiridion, Chapters VIII and IX",
    "... XXVII and XXVIII", "... XXXVII and XXXVIII").
"""
import os, re
from lxml import etree
from epubtools import NS, XHTML, remove, set_text, sub, text, titlecase

PFX = "2781496825486920227_10661-h-"
OPENING = ("A Selection from the Discourses, with the Encheiridion. By Epictetus. "
           "Translated by George Long.")
ROMAN = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X",
         "XI", "XII", "XIII", "XIV", "XV", "XVI", "XVII", "XVIII", "XIX", "XX",
         "XXI", "XXII", "XXIII", "XXIV", "XXV", "XXVI", "XXVII", "XXVIII", "XXIX", "XXX",
         "XXXI", "XXXII", "XXXIII", "XXXIV", "XXXV", "XXXVI", "XXXVII", "XXXVIII", "XXXIX", "XL",
         "XLI", "XLII", "XLIII", "XLIV", "XLV", "XLVI", "XLVII", "XLVIII", "XLIX", "L", "LI", "LII"]
N_DISCOURSES = 69
PAIRS = [("VIII", "IX"), ("XXVII", "XXVIII"), ("XXXVII", "XXXVIII")]

# Biographical note (h-2): citations and the Greek title, and the broken sentence.
INTRO = [
    (r"Colossae \(Coloss\. iv\., 13\);", "Colossae;"),
    (r"Domitian \(Sueton\., Domit\. 14\), afterwards", "Domitian afterwards"),
    (r"from Lucian \(Demonax, c\. 55, torn, ii\., ed\. Hemsterh\., p\. 393\)\.", "from Lucian."),
    (r"Simplicius says \(Comment\., c\. 46, p\. 432, ed\. Schweigh\.\) that", "Simplicius says that"),
    (r"Photius \(Biblioth\., 58\) mentions", "Photius mentions"),
    (r"Epictetus,” \[Greek: Homiliai Epichtaeton\], in twelve", "Epictetus,” in twelve"),
    (r"in a note on iii\., 23 \(p\. 184, Trans\.\), that", "in a note that"),
    (r"the speaker \(Wolf\)\.", "the speaker."),
    (r"in a note \(ii\., 336 of his edition\) that", "in a note that"),
    (r"under his name was written(?=\s*$)",
     "under his name was written by an affectionate pupil, Arrian, afterwards the historian of Alexander the Great."),
]

# Greek glosses that share a parenthesis with English words (or are malformed): exact fixes.
GREEK_SPECIAL = {
    3: [(r"\s*\(\[Greek: eisagogaen\)\]", ""),
        (r"\s*\(\[Greek: anarchonti\)\]", ""),
        (r"\(purpose, intention, \[Greek: proaireeis\]\)", "(purpose, intention)"),
        (r"\(topics, \[Greek: topoi\]\)", "(topics)"),
        (r"\(\[Greek: ta pathae\] perturbations\)", "(perturbations)"),
        (r"\(leading things, \[Greek: ta proaegoumena\]\)", "(leading things)"),
        (r"\(efforts, \[Greek: hormae\]\)", "(efforts)"),
        (r"\(\[Greek: proairesis\], the purpose, the intention\)", "(the purpose, the intention)")],
    4: [(r"\s*\(\[Greek: churiai\], dominæ\)", ""),
        (r"\(part, \[Greek: topos\]\)", "(part)"),
        (r"\(precepts, \[Greek: theoraemata\]\)", "(precepts)")],
}
GREEK_PLAIN = r"\s*\(\[Greek: [^\]\)]*\]\)"     # " ([Greek: proairesis])" -> ""
GREEK_PLAIN_COUNT = {3: 57, 4: 10}

# Source citations after verse quotations (h-3). Inline ones: (pattern, replacement).
CITE_INLINE = [(r"knowledge\.—Iliad,\s+x\.,\s+278\.", "knowledge."),
               (r"fail\.—Iliad,\s+i\.,\s+526\.", "fail.")]
# Ones on their own line after a <br/> inside the poem paragraph.
CITE_LINES = ["Hesiod, Theogony, v. 87.", "Iliad, xiii., 281.", "Iliad, x., 15.", "Iliad, x., 91."]

TYPOS = [(3, r"a friend of God\. and so I obey", "a friend of God, and so I obey")]


def rep(page, pattern, repl, n=1, flags=0):
    """Regex replacement inside one page's body that must hit exactly n times."""
    pattern = pattern.replace(" ", r"\s+")       # the source wraps lines inside paragraphs
    k = sub(page.body(), pattern, repl, flags)
    assert k == n, f"{page.name}: {pattern!r} matched {k} times, expected {n}"


def one(page, q):
    hits = page.xpath(q)
    assert len(hits) == 1, f"{page.name}: {q} matched {len(hits)}"
    return hits[0]


def new_el(tag, s, **attrs):
    el = etree.Element(f"{{{XHTML}}}{tag}", **attrs)
    el.text = s
    el.tail = "\n"
    return el


def heading_title(raw):
    """'THAT WE OUGHT NOT TO BE ANGRY WITH THE ERRORS (FAULTS) OF OTHERS.' -> title case, no stop."""
    t = raw.strip().rstrip(".")
    t = titlecase(t)
    # titlecase() leaves the first word after "(" capitalised; keep that, but lower-case
    # "or" inside "(Or Firmness)" / "(Or Against)" like the rest of the small words.
    t = re.sub(r"\(Or ", "(or ", t)
    return t.replace("Æ", "Ae").replace("æ", "ae")


def split_discourses(p3):
    """Split each discourse's ALL-CAPS run-in title into its own <h3 id='discourse-N'>."""
    div = one(p3, "//h:div[@id='pgepubid00004']")
    kids = [k for k in div if isinstance(k.tag, str)]
    after_hr = [kids[1]] + [k.getnext() for k in kids if etree.QName(k).localname == "hr" and k.getnext() is not None]
    # Discourses are separated by <hr/>, except "ON ANXIETY (SOLICITUDE)", which follows a verse.
    caps = [k for k in kids if etree.QName(k).localname == "p" and re.match(r"\s*[A-Z]{2,}\W+[A-Z]{2,}", k.text or "")]
    extra = [k for k in caps if k not in after_hr]
    assert len(extra) == 1 and extra[0].text.lstrip().startswith("ON ANXIETY (SOLICITUDE).—"), [text(k)[:40] for k in extra]
    starts = [k for k in kids if k in after_hr or k is extra[0]]
    assert len(starts) == N_DISCOURSES, len(starts)
    titles = []
    for n, p in enumerate(starts, 1):
        assert etree.QName(p).localname == "p" and len(p) == 0, (n, text(p)[:60])
        s = p.text
        s = re.sub(r"\s*\(\[Greek: phantasias\]\)", "", s, count=1)
        s = re.sub(r"\[Footnote: Compare\s+Encheiridion, 29\.\]", "", s, count=1)
        m = re.match(r"\s*([^a-z—]+?)(?:—|\.-)", s)
        assert m and m.group(1).upper() == m.group(1), (n, s[:80])
        raw = re.sub(r"\s+", " ", m.group(1))
        assert "[" not in raw and "]" not in raw, raw
        rest = s[m.end():]
        assert rest[:1].isalpha() or rest[:1] in "“", (n, rest[:20])
        title = heading_title(raw)
        h = new_el("h3", title, id=f"discourse-{n}")
        p.addprevious(h)
        p.text = "\n" + rest
        titles.append(title)
    return titles


def add_toc_after(book, after_href_frag, entries):
    """Insert TOC entries [(href, title)] after the nav li / NCX navPoint whose href ends with after_href_frag."""
    for path in book.nav:
        t = etree.parse(path)
        a = [x for x in t.getroot().xpath("//h:nav//h:a", namespaces=NS) if (x.get("href") or "").endswith(after_href_frag)]
        assert len(a) == 1, f"nav entry {after_href_frag}: {len(a)}"
        li = a[0].getparent()
        for k, (href, title) in enumerate(entries):
            new_li = etree.Element(f"{{{XHTML}}}li")
            new_a = etree.SubElement(new_li, f"{{{XHTML}}}a", href=href, id=f"np-d{k}")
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
            np_ = etree.Element(f"{{{N}}}navPoint", id=f"np-d{k}", playOrder="0")
            lab = etree.SubElement(np_, f"{{{N}}}navLabel")
            etree.SubElement(lab, f"{{{N}}}text").text = title
            etree.SubElement(np_, f"{{{N}}}content", src=href)
            np_.tail = prev.tail
            prev.addnext(np_)
            prev = np_
        for k, el in enumerate(root.xpath("//ncx:navPoint", namespaces=NS), 1):
            el.set("playOrder", str(k))
        t.write(path, xml_declaration=True, encoding="utf-8")


def fix(book):
    P = {i: book.page(f"{PFX}{i}.htm") for i in range(6)}

    # ---- pages that are not narration -------------------------------------------------------
    assert P[0].xpath("//*[@id='pg-header']") and text(one(P[0], "//h:h2[@id='pgepubid00001']")) == "TRANSLATED BY GEORGE LONG"
    assert text(one(P[1], "//h:div[@id='pgepubid00002']/h:h2")) == "CONTENTS."
    assert len(P[1].xpath("//h:p")) == 0 and len(P[1].xpath("//h:td")) == 3
    assert P[5].xpath("//*[@id='pg-footer']"), "licence page not where expected"
    for i in (0, 1, 5):
        book.drop_page(f"{PFX}{i}.htm")

    # ---- biographical note ------------------------------------------------------------------
    p2 = P[2]
    h = one(p2, "//h:div[@id='pgepubid00003']/h:h2")
    assert text(h) == "EPICTETUS."
    set_text(h, "Epictetus")
    h.addprevious(new_el("p", OPENING))
    for pat, new in INTRO:
        rep(p2, pat, new)
    assert text(p2.xpath("//h:p")[-1]) == "G.L."
    assert not re.search(r"\d|\[|\]", text(p2.body()).replace("A.D. 89", "")), "citation left in note"

    # ---- the Selection: headings and TOC ----------------------------------------------------
    p3 = P[3]
    h = one(p3, "//h:div[@id='pgepubid00004']/h:h2")
    assert text(h) == "A SELECTION FROM THE DISCOURSES OF EPICTETUS."
    set_text(h, "A Selection from the Discourses of Epictetus")
    titles = split_discourses(p3)

    # ---- Greek ------------------------------------------------------------------------------
    for k, items in GREEK_SPECIAL.items():
        for pat, new in items:
            rep(P[k], pat, new)
    for k, n in GREEK_PLAIN_COUNT.items():
        rep(P[k], GREEK_PLAIN, "", n)
    for k in (2, 3, 4):
        assert "[Greek:" not in text(P[k].body()), (P[k].name, re.findall(r".{60}\[Greek:.{30}", text(P[k].body())))

    # ---- verse citations, typos -------------------------------------------------------------
    for pat, new in CITE_INLINE:
        rep(p3, pat, new)
    for cite in CITE_LINES:
        brs = [b for b in p3.xpath("//h:p[@class='poem']/h:br") if (b.tail or "").strip() == cite]
        assert len(brs) == 1, (cite, len(brs))
        brs[0].tail = "\n"
        assert brs[0].getnext() is None
        remove(brs[0])
    for k, pat, new in TYPOS:
        rep(P[k], pat, new)
    assert not re.search(r"\d", text(p3.body())), re.findall(r".{40}\d.{10}", text(p3.body()))
    assert "[" not in text(p3.body()) and "]" not in text(p3.body())

    # ---- the Encheiridion -------------------------------------------------------------------
    p4 = P[4]
    h = one(p4, "//h:div[@id='pgepubid00005']/h:h2")
    assert text(h) == "THE ENCHEIRIDION, OR MANUAL."
    set_text(h, "The Encheiridion, or Manual")
    heads = p4.xpath("//h:h3")
    assert [text(x) for x in heads] == [r + "." for r in ROMAN], [text(x) for x in heads]
    # The "I." TOC entry points at h3#pgepubid00006; move that anchor to the h2 right above it so
    # the spoken heading opens Chapter I instead of closing the last discourse.
    assert heads[0].get("id") == "pgepubid00006" and heads[0].getprevious() is h
    del heads[0].attrib["id"]
    h.set("id", "pgepubid00006")
    assert not re.search(r"\d|\[|\]", text(p4.body()))

    # ---- ligatures (TTS) --------------------------------------------------------------------
    for k in (2, 3, 4):
        sub(P[k].body(), "Æ", "Ae")
        sub(P[k].body(), "æ", "ae")

    # ---- table of contents ------------------------------------------------------------------
    h3 = os.path.basename(p3.name)
    add_toc_after(book, "#pgepubid00004",
                  [(f"{h3}#discourse-{n}", titles[n - 1]) for n in range(2, N_DISCOURSES + 1)])
    mapping = {"EPICTETUS.": "Biographical Note",
               "A SELECTION FROM THE DISCOURSES OF EPICTETUS.": titles[0],
               "THE ENCHEIRIDION, OR MANUAL.": None}
    for r in ROMAN:
        mapping[r + "."] = f"Encheiridion, Chapter {r}"
    # Maniac merges these very short sections into one chapter anyway ("... VIII — ... IX"):
    # give the pair one title and drop the second entry.
    for a, b in PAIRS:
        mapping[a + "."] = f"Encheiridion, Chapters {a} and {b}"
        mapping[b + "."] = None
    keep = set(titles[1:])
    seen = set()

    def retitle(t):
        if t in mapping:
            seen.add(t)
            return mapping[t]
        assert t in keep or "GUTENBERG" in t.upper(), f"unexpected TOC entry {t!r}"
        return t
    book.retitle(retitle)
    assert seen == set(mapping), set(mapping) - seen
