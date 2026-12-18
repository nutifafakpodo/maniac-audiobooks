"""Ulysses — James Joyce (Shakespeare and Company, Paris, 1922; Project Gutenberg #4300).

Spine: wrap0000 (cover image), h-0 (PG header, cover figure, title "Ulysses / by James Joyce",
Contents table), h-1 ... h-18 (one page per episode: h-1, h-4 and h-16 also carry the part
headings "— I —", "— II —", "— III —" as h2; every episode opens with an h3 "[ n ]"), h-19 (PG
licence). Ebookmaker's TOC has 88 entries, read by Maniac as 78 chapters, because the 63
newspaper headlines of episode 7 are h4 headings with TOC entries of their own; Maniac also
dropped the "[ n ]" headings (a paragraph wholly in brackets reads as an editor's note).

Joyce's text is kept exactly: his punctuation, dashes for dialogue, run-ons, coinages, the
Oxen of the Sun pastiches, the unpunctuated Penelope (8 sentences, 8 paragraphs) and the closing
signature "Trieste-Zurich-Paris / 1914-1921", which is Joyce's own. Changes (see POLICY.md):
  * Opening: drops h-0 (PG header, cover figure, title page, Contents) and puts one paragraph
    "Ulysses. By James Joyce." at the top of h-1. Drops the licence page h-19.
  * Chapters: exactly 18, one per episode, with the Homeric names used in criticism (Joyce
    printed no episode titles): "Part I — Episode 1: Telemachus", "Episode 2: Nestor", ...
    "Part II — Episode 4: Calypso", ... "Part III — Episode 16: Eumaeus", ... "Episode 18:
    Penelope". In the text the part headings read "Part I" / "Part II" / "Part III" and each
    "[ n ]" heading reads "Episode n: Name". The first words of every episode are asserted.
  * Episode 7 (Aeolus): the 63 headlines stay in the text where Joyce put them, written in
    title case ("THE WEARER OF THE CROWN" -> "The Wearer of the Crown", "HOUSE OF KEY(E)S" ->
    "House of Key(e)s"); "K.M.A.", "K.M.R.I.A." and "???" are kept as they are. Their TOC
    entries go (Maniac had made 61 "chapters" of this one episode).
  * Speaker names in capitals, written in title case so the voice does not spell them: the
    play-script of episode 15 (Circe; 1,000+ labels, "BLOOM:" -> "Bloom:", "THE NYMPH:" ->
    "The Nymph:", "J. J. O'MOLLOY:" -> "J. J. O'Molloy:", "PROFESSOR MACHUGH:" -> "Professor
    MacHugh:") and the five lines of script in episode 9 (STEPHEN, MAGEEGLINJOHN, BEST,
    BUCKMULLIGAN, QUAKERLYSTER). Stage directions untouched.
  * Other capitals in Joyce's text, title case: "POST NO BILLS. POST 110 PILLS." (8); the
    procession "borne by BLOOM ... borne by STEPHEN" (17); "BALANCE" in Bloom's budget (17).
  * Layout for listening, words unchanged:
      - 9: Mulligan's cast list was a <pre> with ")" characters drawing a brace; now one line
        per character, "Medical Dick and Medical Davy (two birds with one stone)", "Fresh Nelly
        and Rosalie (the coalquay whore)." (names title-cased).
      - 17: Bloom's budget (two <pre> columns) becomes one line per item, money said in words:
        "1 Pork kidney, 3 pence", "Loan (Stephen Dedalus) refunded, 1 pound 7 shillings",
        totals "2 pounds 19 shillings 3 pence"; the "£. s. d." column heads and the rule lines
        go. "0—0—3" etc. would otherwise be read as dashes and noughts.
      - 17: the long s of the 1711 title page Bloom owns ("Engliſh", "Biſhop’s", "eſquire",
        ... 11 times) is written "s".
  * E-text error fixed: 15 "A chain of children ’s hands" -> "children’s hands" (stray space).
  * Left as they are (silent or harmless): the music images in 9 and 17 (no text), the
    asterisms of episode 10 and the final "•" of Ithaca (Maniac does not voice them), "William
    ✠", "(† 266 A.D.)", "(† 1901)", Molly's struck-through letters "symph̸athy", "new̸phew",
    the cryptogram "N. IGS./WI. UU. OX/W. OKS. MH/Y. IM".
"""
import re
from lxml import etree
from epubtools import NS, XHTML, local, remove, set_text, sub, text

PFX = "1471490836921852263_4300-h-"
OPENING = "Ulysses. By James Joyce."
EPISODES = ["Telemachus", "Nestor", "Proteus", "Calypso", "Lotus Eaters", "Hades", "Aeolus",
            "Lestrygonians", "Scylla and Charybdis", "Wandering Rocks", "Sirens", "Cyclops",
            "Nausicaa", "Oxen of the Sun", "Circe", "Eumaeus", "Ithaca", "Penelope"]
PARTS = {1: "I", 4: "II", 16: "III"}
OPENS = {1: "Stately, plump Buck Mulligan came from the stairhead",
         2: "—You, Cochrane, what city sent for him?",
         3: "Ineluctable modality of the visible",
         4: "Mr Leopold Bloom ate with relish the inner organs",
         5: "By lorries along sir John Rogerson’s quay Mr Bloom walked soberly",
         6: "Martin Cunningham, first, poked his silkhatted head",
         7: "IN THE HEART OF THE HIBERNIAN METROPOLIS Before Nelson’s pillar",
         8: "Pineapple rock, lemon platt, butter scotch.",
         9: "Urbane, to comfort them, the quaker librarian purred:",
         10: "The superior, the very reverend John Conmee S. J.",
         11: "Bronze by gold heard the hoofirons, steelyringing.",
         12: "I was just passing the time of day with old Troy",
         13: "The summer evening had begun to fold the world",
         14: "Deshil Holles Eamus.",
         15: "(The Mabbot street entrance of nighttown",
         16: "Preparatory to anything else Mr Bloom brushed off",
         17: "What parallel courses did Bloom and Stephen follow returning?",
         18: "Yes because he never did a thing like that before"}
ENDS = {1: "far out on the water, round. Usurper.",
        3: "homing, upstream, silently moving, a silent ship.",
        15: "A white lambkin peeps out of his waistcoat pocket.)",
        17: "Darkinbad the Brightdayler. Where? •",
        18: "and yes I said yes I will Yes. Trieste-Zurich-Paris 1914-1921"}

SMALL = {"a", "an", "and", "as", "at", "but", "by", "for", "in", "of", "on", "or", "the", "to",
         "with", "from", "into", "upon", "nor"}
SPECIAL = {"MACHUGH": "MacHugh", "MACLIR": "MacLir"}
KEEP_HEADLINES = {"K.M.A.", "K.M.R.I.A.", "???"}


def tc(s):
    """Title case for Joyce's capitals: small words lower except first; O'/M' names; no roman
    numeral guessing (DID, MIX, CIVIL are words here)."""
    state = {"first": True}

    def word(m):
        w = m.group(0)
        first = state["first"]
        state["first"] = False
        if w in SPECIAL:
            return SPECIAL[w]
        lw = w.lower()
        if not first and lw in SMALL:
            return lw
        mm = re.fullmatch(r"([om])’(\w+)", lw)
        if mm:
            return mm.group(1).upper() + "’" + mm.group(2)[:1].upper() + mm.group(2)[1:]
        return lw[:1].upper() + lw[1:]
    return re.sub(r"[A-ZÀ-Ý]+(?:’[A-ZÀ-Ý]+)?", word, s)


def rep(page, pattern, repl, n=1, flags=0):
    k = sub(page.body(), pattern, repl, flags)
    assert k == n, f"{page.name}: {pattern!r} matched {k} times, expected {n}"


def one(hits, what):
    assert len(hits) == 1, f"{what}: {len(hits)} matches"
    return hits[0]


def new(tag, s, **attrs):
    el = etree.Element(f"{{{XHTML}}}{tag}", **attrs)
    el.text = s
    el.tail = "\n\n"
    return el


def lines_p(lines, **attrs):
    """A p.poem with one line per <br/>."""
    p = new("p", lines[0], **{"class": "poem", **attrs})
    for s in lines[1:]:
        br = etree.SubElement(p, f"{{{XHTML}}}br")
        br.tail = "\n" + s
    return p


def money(amount):
    """'0—16—6' -> '16 shillings 6 pence' (zero units left out)."""
    l, s, d = (int(x) for x in amount.split("—"))
    out = []
    if l:
        out.append(f"{l} pound" + ("s" if l != 1 else ""))
    if s:
        out.append(f"{s} shilling" + ("s" if s != 1 else ""))
    if d:
        out.append("1 penny" if d == 1 else f"{d} pence")
    return " ".join(out)


def rewrite_toc(book, entries):
    """Replace the whole TOC (nav and NCX) with entries [(href, title)]."""
    for path in book.nav:
        t = etree.parse(path)
        nav = one(t.getroot().xpath("//h:nav[@*[local-name()='type']='toc']", namespaces=NS), "nav")
        ol = one(nav.xpath("./h:ol", namespaces=NS), "nav ol")
        for c in list(ol):
            ol.remove(c)
        for k, (href, title) in enumerate(entries, 1):
            li = etree.SubElement(ol, f"{{{XHTML}}}li")
            a = etree.SubElement(li, f"{{{XHTML}}}a", href=href, id=f"np-{k}")
            a.text = title
        t.write(path, xml_declaration=True, encoding="utf-8")
    for path in book.ncx:
        t = etree.parse(path)
        N = NS["ncx"]
        navmap = one(t.getroot().xpath("//ncx:navMap", namespaces=NS), "navMap")
        for c in list(navmap):
            navmap.remove(c)
        for k, (href, title) in enumerate(entries, 1):
            np_ = etree.SubElement(navmap, f"{{{N}}}navPoint", id=f"np-{k}", playOrder=str(k))
            lab = etree.SubElement(np_, f"{{{N}}}navLabel")
            etree.SubElement(lab, f"{{{N}}}text").text = title
            etree.SubElement(np_, f"{{{N}}}content", src=href)
        t.write(path, xml_declaration=True, encoding="utf-8")


def label_case(page, expected):
    """Title-case the ALL-CAPS speaker label that opens a paragraph ('BLOOM: ...', 'CISSY
    CAFFREY:'). The label must sit in the paragraph's leading text. Returns the count."""
    n = 0
    for p in page.xpath("//h:p"):
        s = p.text or ""
        m = re.match(r"(\s*)([A-ZÀ-Ý][^a-z:()]*?):(?=\s|$)", s)
        if not m or not re.search(r"[A-Z]{2}", m.group(2)):
            continue
        p.text = m.group(1) + tc(m.group(2)) + ":" + s[m.end():]
        n += 1
    assert n == expected, f"{page.name}: {n} speaker labels, expected {expected}"


def fix(book):
    pg = lambda n: book.page(f"{PFX}{n}.htm.xhtml")
    href = lambda n, pid: f"{PFX}{n}.htm.xhtml#{pid}"
    book.set_meta(title="Ulysses", author="James Joyce")

    # ---- front and back matter ------------------------------------------------------------
    h0 = pg(0)
    t0 = text(h0.body())
    assert t0.startswith("The Project Gutenberg eBook of Ulysses") and "Contents" in t0 \
        and t0.endswith("— III — [ 16 ] [ 17 ] [ 18 ]"), t0[-80:]
    book.drop_page(f"{PFX}0.htm")
    lic = pg(19)
    assert lic.xpath("//*[@id='pg-footer']")
    book.drop_page(f"{PFX}19.htm")

    # ---- part and episode headings ----------------------------------------------------------
    toc = []
    for n in range(1, 19):
        page = pg(n)
        body = page.body()
        h3 = one(page.xpath("//h:h3"), f"h-{n} episode heading")
        assert text(h3) == f"[ {n} ]", text(h3)
        name = f"Episode {n}: {EPISODES[n - 1]}"
        set_text(h3, name)
        h3.set("id", f"ul-ep-{n}")
        h2s = page.xpath("//h:h2")
        if n in PARTS:
            h2 = one(h2s, f"h-{n} part heading")
            assert text(h2) == f"— {PARTS[n]} —", text(h2)
            set_text(h2, f"Part {PARTS[n]}")
            h2.set("id", f"ul-part-{PARTS[n]}")
            title = f"Part {PARTS[n]} — {name}"
            anchor = f"ul-part-{PARTS[n]}"
        else:
            assert not h2s, n
            title, anchor = name, f"ul-ep-{n}"
        if n == 1:
            first = body[0]
            assert local(first) == "div" and first.xpath(".//h:h2", namespaces=NS)
            first.addprevious(new("p", OPENING, id="ul-opening"))
            anchor = "ul-opening"
        toc.append((href(n, anchor), title))
        # the episode text right after the heading is the one we expect
        after = []
        for el in h3.itersiblings():
            after.append(text(el))
            if sum(map(len, after)) > 300:
                break
        start = " ".join(after)
        assert start.startswith(OPENS[n]), (n, start[:100])

    for n, end in ENDS.items():
        assert text(pg(n).body()).endswith(end), (n, text(pg(n).body())[-80:])

    # ---- episode 7: headlines -------------------------------------------------------------
    h7 = pg(7)
    heads = h7.xpath("//h:h4")
    assert len(heads) == 63, len(heads)
    for h in heads:
        t = text(h)
        assert t == t.upper(), t
        if t in KEEP_HEADLINES:
            continue
        new_t = "House of Key(e)s" if t == "HOUSE OF KEY(E)S" else tc(t)
        b = one(h.xpath("./h:b", namespaces=NS), f"headline {t}")
        set_text(b, new_t)
    assert [text(h) for h in heads[:3]] == ["In the Heart of the Hibernian Metropolis",
                                             "The Wearer of the Crown", "Gentlemen of the Press"]

    # ---- episode 8: POST NO BILLS ---------------------------------------------------------
    rep(pg(8), r"POST NO BILLS\. POST 110(\s+)PILLS\.", r"Post No Bills. Post 110\1Pills.")

    # ---- episode 9: script lines and Mulligan's cast list ----------------------------------
    h9 = pg(9)
    label_case(h9, 8)
    pre = one(h9.xpath("//h:pre"), "cast list")
    assert text(pre) == ("TOBY TOSTOFF (a ruined Pole) CRAB (a bushranger) MEDICAL DICK ) and ) "
                         "(two birds with one stone) MEDICAL DAVY ) MOTHER GROGAN (a watercarrier) "
                         "FRESH NELLY and ROSALIE (the coalquay whore)."), text(pre)
    cast = lines_p(["Toby Tostoff (a ruined Pole)", "Crab (a bushranger)",
                    "Medical Dick and Medical Davy (two birds with one stone)",
                    "Mother Grogan (a watercarrier)", "Fresh Nelly and Rosalie (the coalquay whore)."])
    pre.addprevious(cast)
    remove(pre)

    # ---- episode 15: Circe speaker labels; e-text error -------------------------------------
    h15 = pg(15)
    label_case(h15, 1115)
    rep(h15, r"children ’s hands", "children’s hands")

    # ---- episode 17: procession, budget, long s ---------------------------------------------
    h17 = pg(17)
    proc = one([p for p in h17.xpath("//h:p") if text(p).startswith("Lighted Candle in Stick")],
               "procession")
    assert text(proc) == "Lighted Candle in Stick borne by BLOOM Diaconal Hat on Ashplant borne by STEPHEN"
    rep(h17, r"\bBLOOM\b", "Bloom")
    rep(h17, r"\bSTEPHEN\b", "Stephen")
    pres = h17.xpath("//h:pre")
    assert len(pres) == 2
    for pre in pres:
        raw = "".join(pre.itertext()).replace("\xa0", " ")
        rows = [r.strip() for r in raw.split("\n") if r.strip()]
        head, rows = rows[0], rows[1:]
        assert head in ("Debit", "Credit") and rows[0] == "£. s. d.", rows[:2]
        out = [head]
        for r in rows[1:]:
            if re.fullmatch(r"—+", r):
                continue
            m = re.fullmatch(r"(.*?)\s*(\d+—\d+—\d+)", r)
            assert m, r
            item = "Balance" if m.group(1) == "BALANCE" else m.group(1)
            out.append(f"{item}, {money(m.group(2))}" if item else money(m.group(2)))
        assert out[-1] == "2 pounds 19 shillings 3 pence", out
        pre.addprevious(lines_p(out))
        remove(pre)
    budget = [text(p) for p in h17.xpath("//h:p[@class='poem']") if text(p).startswith(("Debit", "Credit"))]
    assert budget[0].startswith("Debit 1 Pork kidney, 3 pence 1 Copy Freeman’s Journal, 1 penny"), budget[0]
    assert "Balance, 16 shillings 6 pence" in budget[0] and len(budget) == 2
    rep(h17, "ſ", "s", 11)

    # ---- checks -------------------------------------------------------------------------------
    for p in book.pages():
        if p.name.endswith("wrap0000.xhtml"):
            continue
        b = p.body()
        t = text(b)
        assert "Project Gutenberg" not in t, p.name
        assert "[" not in t and "]" not in t, p.name
        for el in p.xpath("//h:p|//h:h4"):
            caps = [w for w in re.findall(r"\b[A-Z][A-Z’]*[A-Z]\b", text(el))
                    if not re.fullmatch(r"[IVXLCDM]+|CP|IGS|UU|OX|OKS|MH|IM|M’C", w)
                    and not re.search(re.escape(w) + r"\.", text(el))]
            assert not caps, (p.name, caps, text(el)[:100])

    # ---- table of contents ----------------------------------------------------------------------
    assert len(toc) == 18
    rewrite_toc(book, toc)
    assert [t for s, t in book.toc_titles()] == [t for s, t in toc]
    for src, t in book.toc_titles():
        f, _, aid = src.partition("#")
        assert len(book.page(f).xpath(f"//*[@id='{aid}']")) == 1, (src, t)
