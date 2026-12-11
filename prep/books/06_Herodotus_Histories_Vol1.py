"""The History of Herodotus, tr. G. C. Macaulay (Project Gutenberg #2707 = Vol. I, #2456 = Vol. II).

Both volumes come from the same PG HTML edition, so the cleaning logic lives here and
06_Herodotus_Histories_Vol2.py calls clean(book, VOL2) with its own expected counts.

What is cleaned:
  * title page, Greek epigraphs, PG preparer's note, printed Contents -> one opening paragraph
  * duplicate running title "THE HISTORY OF HERODOTUS" before the first Book
  * Macaulay's note-reference anchors (a[id*=noteref-], digits only) and the punctuation
    they leave doubled ("journey. 47." -> "journey.")
  * editorial section numbers ("1. ", "15, and", "18.Beyond", "113 So", "76.... and")
    at paragraph starts, plus the few that sit mid-paragraph; a paragraph that a section
    number split mid-sentence ("...made," / "15, and I will speak...", "...said:" /
    "171. but Harpagos...") is rejoined
  * the translator's lacuna mark in "76.... and they had" is kept ("... and they had")
  * Stein's sub-section letters "(a)" ... "(h)" (cited by the notes, e.g. "cp. ii. 121 (e)")
  * source typos: paragraph-final "..", ":." and ";.", ";:", "OEdipus"
  * Vol. II: brackets that only mark suspected interpolations (words kept)
  * chapter titles: "Preface", "Book I: Clio" ...; body headings in sentence case
The NOTES TO ... sections are left in place: Maniac drops chapters titled "Notes ...".
"""
import re
from lxml import etree
from epubtools import XHTML, local, text, remove, set_text, sub, has_class

VOL1 = {
    "volume": "One",
    "noterefs": 730,                 # linknoteref 233, link2noteref 165, link32noteref 141, link4noteref 191
    "noteref_punct": 0,               # anchors followed by a now-doubled '.' or ','
    "running_title": "pgepubid00006",
    "toc_drop": ["THE HISTORY OF HERODOTUS", "Translated into English by G. C. Macaulay",
                 "IN TWO VOLUMES VOL. I", "Contents"],
    "books": ["I", "II", "III", "IV"],
    "preface": True,
    "sections_lead": 761,             # 735 "N. ", 25 "N, ", 1 "N.Beyond"
    "joins": 26,                      # 25 "N, ..." + 1 "171. but Harpagos" continuing the previous sentence
    "subsections": 6,                 # Stein's sub-section letters (a)-(f) in II.121 (Rhampsinitos)
    "inline": [(r"slain\.\s+166\.\s+Now", "slain. Now")],
    "fixes": [
        # Greek in braces glossing the author's own pun (gods / "set in order"): keep the
        # transliteration, drop the braces Maniac would delete (leaving "gods () from").
        (r"\(\{theous\}\)", "(theous)"),
        (r"\(\{thentes\}\)", "(thentes)"),
        (r"\bOEdipus\b", "Oedipus"),
        (r"sacrifices;: also", "sacrifices; also"),
    ],
    "double_period": 0,
    "colon_period": 0,
    "allowed_digits": ["1869-1871"],  # Preface: date of Stein's edition
}


def _first_text(el):
    """(node, attr) of the first non-blank text inside el, in document order."""
    def walk(e):
        if e.text and e.text.strip():
            return (e, "text")
        for c in e:
            if not isinstance(c.tag, str):
                if c.tail and c.tail.strip():
                    return (c, "tail")
                continue
            r = walk(c)
            if r:
                return r
            if c.tail and c.tail.strip():
                return (c, "tail")
        return None
    return walk(el)


def _get(node_attr):
    n, a = node_attr
    return getattr(n, a)


def _set(node_attr, v):
    n, a = node_attr
    setattr(n, a, v)


def _join(prev, p):
    """Append paragraph p to paragraph prev (one space between), then delete p."""
    head = (p.text or "").lstrip()
    sep = "" if head.startswith("—") else " "
    if len(prev):
        last = prev[-1]
        last.tail = (last.tail or "").rstrip() + sep + head
    else:
        prev.text = (prev.text or "").rstrip() + sep + head
    for c in list(p):
        prev.append(c)
    p.getparent().remove(p)


def _body_blocks(book):
    """Yield (page, element) for every <p>/<pre> of the translator's preface and the Books,
    skipping title page, contents and the NOTES TO ... sections."""
    state = None
    for page in book.pages():
        if "-h-" not in page.name:
            continue
        for el in list(page.body().iter()):
            tag = local(el)
            if tag in ("h1", "h2", "h3", "h4", "h5"):
                t = text(el)
                if re.match(r"(BOOK [IVX]+\.|The \w+ book of the Histories|PREFACE$|Preface$)", t):
                    state = "body"
                elif re.match(r"NOTES TO", t):
                    state = "notes"
            elif tag in ("p", "pre") and state == "body":
                if el.xpath("ancestor::*[@id='pg-footer']"):
                    continue
                yield page, el


def clean(book, cfg):
    pages = [p for p in book.pages() if "-h-" in p.name]
    first = pages[0]
    assert first.name.endswith("-h-0.htm.xhtml"), first.name

    # ---- 1. Title page, epigraphs, preparer's note, printed contents -> one opening paragraph
    def one(q, page=first):
        hits = page.xpath(q)
        assert len(hits) == 1, (q, len(hits))
        return hits[0]

    h1 = one("//h:h1[@id='pgepubid00000']")
    assert text(h1) == "THE HISTORY OF HERODOTUS", text(h1)
    by = one("//h:h2[normalize-space()='By Herodotus']")
    tr = one("//h:h3[@id='pgepubid00001']")
    assert text(tr) == "Translated into English by G. C. Macaulay", text(tr)
    vol = one("//h:h4[@id='pgepubid00002']")
    assert text(vol).startswith("IN TWO VOLUMES"), text(vol)
    epi = one("//h:h5")
    assert "Dion. Halic." in text(epi), text(epi)
    note = one("//h:div[contains(@class,'mynote')]")
    assert text(note).startswith("PREPARER'S NOTE"), text(note)[:40]
    contents = one("//h:h2[@id='pgepubid00003']")
    assert text(contents) == "Contents"
    toc_block = contents.getnext()
    assert local(toc_block) == "blockquote" and toc_block.xpath(".//h:p[@class='toc']", namespaces={"h": XHTML})

    opening = etree.Element(f"{{{XHTML}}}p")
    opening.text = (f"The History of Herodotus, Volume {cfg['volume']}. "
                    f"Translated into English by G. C. Macaulay.")
    h1.addprevious(opening)
    for el in (h1, by, tr, vol, epi, note, contents, toc_block):
        remove(el)

    # Duplicate running title before the first Book.
    dup = one(f"//*[@id='{cfg['running_title']}']")
    assert text(dup) == "THE HISTORY OF HERODOTUS", text(dup)
    remove(dup)

    # ---- 2. Table of contents
    seen = []
    drop = set(cfg["toc_drop"]) | {"PREPARER'S NOTE"}
    ordinals = {}

    def retitle(t):
        t = re.sub(r"\s+", " ", t or "").strip()
        if t in drop:
            seen.append(t)
            return None
        if t == "PREFACE":
            seen.append(t)
            return "Preface"
        m = re.fullmatch(r"BOOK ([IVX]+)\. THE ([A-Z]+) BOOK OF THE HISTORIES, CALLED ([A-Z]+)", t)
        if m:
            seen.append(m.group(1))
            return f"Book {m.group(1)}: {m.group(3).capitalize()}"
        return t
    book.retitle(retitle)
    for t in cfg["toc_drop"]:
        assert t in seen, ("TOC entry not found", t)
    for n in cfg["books"]:
        assert n in seen, ("Book not in TOC", n)
    assert ("PREFACE" in seen) == cfg["preface"]

    # Body headings: sentence case, without repeating "Book N" (the chapter title says it).
    for page in pages:
        for h in page.xpath("//h:h2"):
            t = text(h)
            m = re.fullmatch(r"BOOK ([IVX]+)\. THE ([A-Z]+) BOOK OF THE HISTORIES, CALLED ([A-Z]+)", t)
            if m:
                ordinals[m.group(1)] = True
                set_text(h, f"The {m.group(2).lower()} book of the Histories, called {m.group(3).capitalize()}")
            elif t == "PREFACE":
                set_text(h, "Preface")
    assert sorted(ordinals) == sorted(cfg["books"]), ordinals

    # ---- 3. Note-reference anchors
    n_refs = n_punct = 0
    for page in pages:
        for a in page.xpath("//h:a[@id]"):
            if not re.fullmatch(r"link\d*noteref-\d+", a.get("id")):
                continue
            assert re.fullmatch(r"\d{1,5}", text(a)), text(a)
            prev = a.getprevious()
            before = (prev.tail if prev is not None else a.getparent().text) or ""
            tail = a.tail or ""
            # "journey. <a>47</a>." / "hundred, <a>3001</a>, and": drop the now-doubled mark.
            m = re.match(r"\s*([.,])(?![.])", tail)
            if m and re.search(r"[.!?][\"'\]]?\s*$" if m.group(1) == "." else r",\s*$", before):
                a.tail = tail[m.end():]
                n_punct += 1
            # glued on both sides ("word<a>12</a>word"): keep a space
            elif before and not before[-1].isspace() and tail and tail[0].isalnum():
                a.tail = " " + tail
            remove(a)
            n_refs += 1
    assert n_refs == cfg["noterefs"], n_refs
    assert n_punct == cfg["noteref_punct"], n_punct

    # ---- 4. Editorial section numbers at paragraph starts (+ rejoin mid-sentence splits)
    body = list(_body_blocks(book))
    assert body, "no body paragraphs found"
    nums, n_join, n_lead, n_lacuna = [], 0, 0, 0
    lead = re.compile(r"\s*(\d{1,3})(\.{1,4}|,)?(?:\s+|(?=[A-Z—]))")
    for page, p in body:
        if local(p) != "p":
            continue
        ft = _first_text(p)
        if not ft:
            continue
        s = _get(ft)
        m = lead.match(s)
        if not m:
            continue
        num, punct = int(m.group(1)), m.group(2) or ""
        rest = s[m.end():]
        assert rest[:1].isalpha() or rest[:1] == "—", (num, rest[:30])
        if len(punct) > 1:
            # "76.... and they had": the section number's '.' plus the translator's '...'
            # marking a lacuna (the people's name is lost). Keep the lacuna mark.
            assert punct == "....", (num, punct)
            rest = "... " + rest
            n_lacuna += 1
        _set(ft, rest)
        nums.append(num)
        n_lead += 1
        # A sentence split by the section number: "N, and ..." or (5 cases) "N. and ...".
        if punct == "," or (punct == "." and rest[:1].islower()):
            prev = p.getprevious()
            if prev is not None and local(prev) == "p" and re.search(
                    r"[,;:]\.?\s*$|\),\s*$|!\"\s*$", text(prev) + " "):
                # source has a stray period after ':' / ';' at the split ("asked of him:.")
                sub(prev, r"([,;:])\.(\s*)$", r"\1\2")
                if ft[0] is p and ft[1] == "text":
                    _join(prev, p)
                    n_join += 1
    assert n_lead == cfg["sections_lead"], n_lead
    assert n_join == cfg["joins"], n_join
    assert n_lacuna == cfg.get("lacunae", 0), n_lacuna
    # Sanity: numbers rise within a Book and restart at 1 (or 2) with the next Book.
    resets = dups = 0
    for a, b in zip(nums, nums[1:]):
        if b <= 2 and a > 50:
            resets += 1
        elif a == b:
            dups += 1                  # misprint in the source (Vol. II Book VII has two "38.")
        else:
            assert a < b <= a + 3, ("section sequence", a, b)
    assert resets == len(cfg["books"]) - 1, resets
    assert dups == cfg.get("dup_sections", 0), dups

    body = list(_body_blocks(book))     # joined paragraphs are gone now

    # Section numbers that sit mid-paragraph (exact contexts).
    for pat, rep in cfg["inline"]:
        k = sum(sub(p, pat, rep) for _, p in body)
        assert k == 1, (pat, k)

    # Stein's sub-section letters "(a)" ... "(h)" (II.121, V.92, VI.86, VII.8-10, VII.16,
    # VIII.68, VIII.140): editorial numbering, which the notes cite ("cp. viii. 140 (a)").
    n_sub = 0
    for _, p in body:
        ft = _first_text(p)
        if ft:
            v, k = re.subn(r"^\s*\([a-h]\)\s+", "", _get(ft))
            if k:
                _set(ft, v)
                n_sub += k
        n_sub += sub(p, r"(?<=[\s—])\([a-h]\)\s+", "")
    assert n_sub == cfg["subsections"], ("(a)-(h)", n_sub)

    # ---- 5. Explicit text fixes
    for pat, rep in cfg["fixes"]:
        k = sum(sub(p, pat, rep) for _, p in body)
        assert k == 1, (pat, k)
    k = sum(sub(p, r"(?<![.])\.\.(?![.])(?=\s*$)", ".") for _, p in body)
    assert k == cfg["double_period"], ("..", k)
    k = sum(sub(p, r"([:;])\.(?=\s*$)", r"\1") for _, p in body)
    assert k == cfg["colon_period"], (":.", k)

    # ---- 6. Nothing left that the narrator should not read
    for _, p in body:
        t = text(p)
        for a in cfg["allowed_digits"]:
            t = t.replace(a, "")
        assert not re.search(r"\d", t), ("digit left", t[:120])
        assert not re.search(r"[\[\]{}]", t), ("bracket left", t[:120])
        assert not re.search(r"\([a-z]\)", t), ("sub-section letter left", t[:120])
        assert not re.search(r"(?<![.])\.\s*\.(?![.])|,\s*,", t), ("doubled mark", t[:120])

    book.log.append(f"noterefs {n_refs}, punct {n_punct}, sections {n_lead}+{len(cfg['inline'])}, joins {n_join}")


def fix(book):
    clean(book, VOL1)
