"""Psychology 2e — OpenStax (Rose M. Spielman, William J. Jenkins, Marilyn D. Lovett et al.), 2020,
CC BY-NC-SA 4.0. Source EPUB: OpenStax web edition text (title, preface, chapter01-16, references, index).

A modern textbook rather than a classic, so most of the apparatus is textbook furniture. What this
does (see POLICY.md):
  * Opening: drops the title page (title.xhtml: contributor list, Rice University imprint, licence,
    ISBN, derivative notice) and puts one opening paragraph at the top of the Preface.
  * Drops the References page (bibliography, about 48,000 words) and the Index page.
  * Every page: drops the "Access for free at openstax.org." attribution line.
  * Preface: keeps the welcome sentence, "About Psychology 2e" (coverage and scope, changes to the
    second edition, pedagogical foundation) and Rose Spielman's biography. Drops OpenStax publisher
    material: About OpenStax, About OpenStax Resources (licence, customization, art attribution,
    errata, format), the list of chapter titles, the accessibility and art-programme notes and the
    "Link to Learning" feature note (they explain web/art apparatus removed here), the two web
    pointers, Answers to Questions, Additional Resources, and the lists of contributing authors and
    reviewers (names and colleges).
  * Chapters 1-16:
      - figures: every figure caption with its photo credits ("Figure 1.2 (a) Wilhelm Wundt ...") is
        removed (352, including the 16 chapter splash images); tables are removed (38);
      - the "Chapter Outline" list at the head of each chapter and the "Learning Objectives" box at
        the head of each section (88) are removed;
      - the 115 "Link to Learning" boxes are removed: each points the reader to a web video, site or
        interactive ("Watch this video about ... to learn more");
      - end-of-chapter "Key Terms" glossaries and "Review Questions" (multiple choice with blanks)
        are removed. "Summary", "Critical Thinking Questions" and "Personal Application Questions"
        are kept; the exercise numbers ("16. ") in front of the questions are removed, and the one
        chapter 5 question about a removed picture ("Take a look at the following figure") is dropped;
      - APA-style in-text citations are removed as reference markers: parenthetical
        "(Sacks, 2007)", "(e.g., Smith & Jones, 1999; Lee et al., 2003, p. 12)" and the year after
        a name in the sentence ("Crawford & Marecek (1989) identify" -> "Crawford & Marecek
        identify"), and page numbers after quotations "(p. 116)". A parenthesis is only removed when every ";"-part of it is an author/year
        citation (or a figure/table cross-reference); mixed parentheses keep their prose parts.
        Kept on purpose: life dates "(1832-1920)", publication years of The Descent of Man (1871)
        and The Expression of the Emotions (1872), "her doctoral degree in psychology (1962)",
        "Atkins v. Virginia (2002)";
      - parenthetical cross-references to the removed figures and tables "(Figure 1.3)",
        "(see Figure 2.3)", "(Table 4.1)" are removed (references inside sentences are kept);
      - four of the five all-caps headings put in title case ("WHY STUDY PSYCHOLOGY?" -> "Why Study
        Psychology?"; "SIDS" is an acronym and stays);
      - "→" arrows in the three classical-conditioning formulas read as "leads to";
      - written-out URLs made speakable (innocenceproject.org, nami.org, ...).
  * Chapter titles: unchanged; the source already has "Preface", "Chapter 1: Introduction to
    Psychology" ... "Chapter 16: Therapy and Treatment".
"""
import re
from lxml import etree
from epubtools import NS, XHTML, BLOCKS, local, remove, set_text, sub, text

OPENING = ("Psychology 2e. By Rose M. Spielman, William J. Jenkins and Marilyn D. Lovett, "
           "with contributing authors. Published by OpenStax.")


def P(s):
    p = etree.Element(f"{{{XHTML}}}p")
    p.text = s
    return p


def rep(page, pattern, repl, n=1, flags=0):
    """Regex replacement inside one page's body that must hit exactly n times."""
    k = sub(page.body(), pattern, repl, flags)
    assert k == n, f"{page.name}: {pattern!r} matched {k} times, expected {n}"


def one(page, q):
    hits = page.xpath(q)
    assert len(hits) == 1, f"{page.name}: {q} matched {len(hits)}"
    return hits[0]


def drop_all(page, q, expect=None):
    hits = page.xpath(q)
    if expect is not None:
        assert len(hits) == expect, f"{page.name}: {q} matched {len(hits)}, expected {expect}"
    for el in hits:
        remove(el)
    return len(hits)


# ---------------------------------------------------------------- citations

YEARS = r"(?:\d{4}[a-z]?(?:/\d{4})?|n\.d\.|in press)"
PAGES = (r"(?:,\s(?:pp?\.|paras?\.|pars?\.)\s[\d–\-, ]+|,\sn\.p\.|"
         r",\s(?:January|February|March|April|May|June|July|August|September|October|November|December)\s\d{1,2})")
PREFIX = (r"(?:(?:e\.g\.|i\.e\.|see also|see|cf\.|as cited in|as discussed in|for examples, see|for example|"
          r"for one such example, see|for a review, see|for reviews, see|for review, see|adapted from|"
          r"reviewed in)\s*,?\s*)?")
CIT_TAIL = re.compile(r"^(?P<who>.+?),?\s" + YEARS + r"(?:,\s" + YEARS + r")*" + PAGES + r"?$")
PARTICLES = {"&", "and", "et", "al.", "al", "de", "van", "der", "von", "la", "le", "du", "y", "of", "on",
             "for", "the", "in", "at", "to", "v.", "interACT", "a"}
# whole parenthetical contents that are citations but do not fit the general pattern
SPECIAL = {
    "Nobel Prize-winning scientist Frances Arnold retracts paper, 2020 January 3",
    "personal communication, September 5, 2013",
    "Buck v. Bell, 274 U.S. 200; Ko, 2016",
    "1993, originally published in 1977",
    "Merikangas et al. 2011",
    "Sibley et al 2016",
    "Phillips & Bedeian; Bauer et al, 2006",
    "Selye, 1936; 1976",
}
XREF = re.compile(r"^(?:see |as shown in )?(?:Figures?|Tables?) \d+\.\d+[a-z]?"
                  r"(?:(?:,| and|, and) (?:Figure |Table )?\d+\.\d+[a-z]?)*$")
BARE = re.compile(r"^(?:" + YEARS + r"(?:,\s" + YEARS + r")*" + PAGES + r"?|(?:pp?|paras?|pars?)\.\s[\d.–\-, ]+)$")
# bare years that are information, not citations (checked against the text just before the "(")
KEEP_BARE = ("The Descent of Man", "Animals", "doctoral degree in psychology", "Atkins v. Virginia")


def is_citation(seg):
    seg = seg.strip()
    if XREF.match(seg):
        return True
    m = re.match(PREFIX + r"(.*)$", seg)
    body = m.group(1)
    m = CIT_TAIL.match(body)
    if not m:
        return False
    who = re.sub(r"[“\"][^”\"]*[”\"]", "Q", m.group("who"))     # quoted titles count as one name
    who = re.sub(r"\[[A-Z]+\]", "", who)                       # "[NIDA]"
    for tok in who.split():
        t = tok.rstrip(",;")
        if not t:
            continue
        if t in PARTICLES or t[0].isupper() or t[0] in "“\"‘'":
            continue
        return False
    return True


def segments(el):
    """(node, 'text'|'tail') text slots of el's own inline content, in order (not inside nested blocks)."""
    out = [(el, "text")]
    for c in el:
        if isinstance(c.tag, str) and local(c) not in BLOCKS:
            out.extend(segments(c))
        out.append((c, "tail"))
    return out


def apply_edits(el, edits):
    """edits: sorted, non-overlapping (start, end, replacement) over the concatenated own text of el."""
    segs = segments(el)
    vals = [getattr(n, a) or "" for n, a in segs]
    total = sum(len(v) for v in vals)
    off = 0
    for (n, a), v in zip(segs, vals):
        lo, hi = off, off + len(v)
        out, pos = [], 0
        for s, e, r in edits:
            if e <= lo and not (s == e == lo) or s > hi:
                continue
            ins_here = (lo <= s < hi) or (s == hi == total)
            cs, ce = max(s, lo) - lo, min(e, hi) - lo
            if cs > pos:
                out.append(v[pos:cs])
            if ins_here:
                out.append(r)
            pos = max(pos, ce)
        out.append(v[pos:])
        new = "".join(out)
        if new != v:
            setattr(n, a, new)
        off = hi


def strip_citations(el, log):
    segs = segments(el)
    full = "".join((getattr(n, a) or "") for n, a in segs)
    edits = []
    # citations in square brackets inside a parenthesis: "[APA, 2013]"
    for m in re.finditer(r"\s*\[([^\[\]]*,\s" + YEARS + r")\]", full):
        if is_citation(m.group(1)):
            edits.append((m.start(), m.end(), "")); log.append(m.group(0).strip())
    for m in re.finditer(r"\s*\(([^()]*)\)", full):
        inner = m.group(1)
        if any(s <= m.start() < e for s, e, _ in edits):
            continue
        if inner in SPECIAL:
            edits.append((m.start(), m.end(), "")); log.append("(" + inner + ")"); continue
        if BARE.match(inner):
            before = full[:m.start()]
            if any(before.rstrip().endswith(k) or before.rstrip()[-40:].find(k) >= 0 for k in KEEP_BARE):
                continue
            if re.search(r"\d{4}\s*$", before):      # date ranges etc. never hit, but be safe
                continue
            edits.append((m.start(), m.end(), "")); log.append("(" + inner + ")"); continue
        if not (re.search(YEARS, inner) or XREF.match(inner)):
            continue
        parts = [p.strip() for p in inner.split(";")]
        cites = [is_citation(p) for p in parts]
        if all(cites):
            edits.append((m.start(), m.end(), "")); log.append("(" + inner + ")")
        elif any(cites):
            keep = "; ".join(p for p, c in zip(parts, cites) if not c)
            lead = m.group(0)[:m.group(0).index("(")]
            edits.append((m.start(), m.end(), lead + "(" + keep + ")"))
            log.append("(" + inner + ") -> (" + keep + ")")
    edits.sort()
    if edits:
        apply_edits(el, edits)
    return len(edits)


# ---------------------------------------------------------------- fixes per page

CAPS_HEADINGS = {
    "chapter01.xhtml": [("WHY STUDY PSYCHOLOGY?", "Why Study Psychology?"),
                        ("WOMEN IN PSYCHOLOGY", "Women in Psychology")],
    "chapter02.xhtml": [("NOTABLE RESEARCHERS", "Notable Researchers")],
    "chapter09.xhtml": [("SOCIOCULTURAL THEORY OF DEVELOPMENT", "Sociocultural Theory of Development")],
}

URLS = {   # link text of written-out web addresses -> speakable form
    "chapter08.xhtml": [("http://www.innocenceproject.org", "innocenceproject.org")],
    "chapter13.xhtml": [("www.onetonline.org", "onetonline.org"),
                        ("www.bestplacestowork.org", "bestplacestowork.org"),
                        ("www.fedview.opm.gov", "fedview.opm.gov")],
    "chapter14.xhtml": [("https://www.healthypeople.gov/2020/data-search/health-disparities-data", "healthypeople.gov")],
    "chapter15.xhtml": [("http://www.afsp.org", "afsp.org")],
    "chapter16.xhtml": [("http://www.nami.org/", "nami.org")],
}


def fix_preface(book):
    pg = book.page("preface.xhtml")
    h1 = one(pg, "//h:h1")
    div = h1.getparent()
    div.insert(div.index(h1), P(OPENING))
    for sid in ["s1-fs-idp112472064",   # About OpenStax
                "s1-fs-idp115889712",   # About OpenStax Resources (licence, customization, art, errata, format)
                "s1-zip-idm335329360",  # Art and illustrations
                "s1-zip-idm311387056",  # Accessibility improvements (+ accessibility statement, transition guide)
                "s1-fs-idp156319200",   # Art, interactives, and assessments (Link to Learning note)
                "s1-sect-00001",        # Answers to Questions in the Book
                "s1-fs-idp152344432",   # Additional Resources
                "s1-zip-idm348060048",  # Contributing Authors (list)
                "s1-eip-860"]:          # Reviewers (list)
        remove(one(pg, f"//*[@id='{sid}']"))
    remove(one(pg, "//h:ul[@id='s1-fs-idp59668784']"))      # list of chapter titles
    p = one(pg, "//h:p[@id='s1-eip-99']")                   # "William J. Jenkins, Mercer University / Marilyn D. Lovett, ..."
    assert text(p).startswith("William J. Jenkins, Mercer University"), text(p)
    remove(p)


def fix_chapter(book, page, log):
    n = {}
    n["attribution"] = drop_all(page, "//h:p[@class='openstax-attribution']", 1)
    n["figures"] = drop_all(page, "//h:div[contains(concat(' ', @class, ' '), ' os-figure ')]")
    n["tables"] = drop_all(page, "//h:div[contains(concat(' ', @class, ' '), ' os-table ')]")
    n["outline"] = drop_all(page, "//h:div[@class='os-chapter-outline']", 1)
    n["objectives"] = drop_all(page, "//h:div[@data-type='abstract']")
    n["link2learn"] = drop_all(page, "//h:div[@data-type='note'][contains(@class, 'link-to-learning')]")
    n["glossary"] = drop_all(page, "//h:div[contains(@class, 'os-glossary-container')]", 1)
    n["review_q"] = drop_all(page, "//h:div[contains(@class, 'os-review-questions-container')]", 1)
    # exercise numbers in front of the questions we keep
    for prob in page.xpath("//h:div[@data-type='problem']"):
        for sp in prob.xpath("./h:span[@class='os-number' or @class='os-divider']", namespaces=NS):
            remove(sp)
    # no stray captions left over
    assert not page.xpath("//h:div[@class='os-caption-container']"), page.name
    for old, new in CAPS_HEADINGS.get(page.name, []):
        h = [x for x in page.xpath("//h:h3|//h:h4") if text(x) == old]
        assert len(h) == 1, (page.name, old)
        rep(page, re.escape(old), new)
    for old, new in URLS.get(page.name, []):
        a = [x for x in page.xpath("//h:a") if text(x) == old]
        assert len(a) == 1, (page.name, old)
        set_text(a[0], new)
    if page.name == "chapter05.xhtml":
        # personal application question about a picture ("Take a look at the following figure")
        ex = one(page, "//h:div[@data-type='exercise'][@id='s55-fs-idm31851488']")
        assert text(ex).startswith("Take a look at the following figure"), text(ex)[:60]
        remove(ex)
    if page.name == "chapter06.xhtml":
        rep(page, r"\s*→\s*", " leads to ", 3)
    c = 0
    for el in list(page.body().iter()):
        if isinstance(el.tag, str) and local(el) in BLOCKS:
            c += strip_citations(el, log)
    n["citations"] = c
    return n


def fix(book):
    book.drop_page("title.xhtml")
    book.drop_page("references.xhtml")
    book.drop_page("index.xhtml")
    fix_preface(book)
    pre = book.page("preface.xhtml")
    drop_all(pre, "//h:p[@class='openstax-attribution']", 1)
    log = []
    strip_citations_count = 0
    for el in list(pre.body().iter()):
        if isinstance(el.tag, str) and local(el) in BLOCKS:
            strip_citations_count += strip_citations(el, log)
    totals = {}
    for i in range(1, 17):
        pg = book.page(f"chapter{i:02d}.xhtml")
        for k, v in fix_chapter(book, pg, log).items():
            totals[k] = totals.get(k, 0) + v
    book.log.append(totals)
    book.log.append(log)
