"""The Dream of a Ridiculous Man — Fyodor Dostoevsky, tr. Constance Garnett (Project Gutenberg #40745).

The source is not a single story: Gutenberg #40745 is the whole "Short Stories" volume ("By Fiodor
Dostoievski", The World's Popular Classics, Books, Inc., New York/Boston; no translator named, the
text is Garnett's), eight stories in all. This audiobook is the one story it is published as, The
Dream of a Ridiculous Man (the last story, Chapters I-V, about 8,700 words of the 82,000).

Spine: wrap0000 (cover image), h-0 (PG header, title page "SHORT STORIES / By FIODOR DOSTOIEVSKI"
with the publisher's imprint "THE WORLD'S POPULAR CLASSICS / BOOKS, INC. / PUBLISHERS / NEW YORK
BOSTON", the Contents table with page numbers, then An Honest Thief, A Novel in Nine Letters and An
Unpleasant Predicament), h-1 (Another Man's Wife, The Heavenly Christmas Tree, The Peasant Marey and
the start of The Crocodile), h-2 (the rest of The Crocodile, Bobok with its one footnote, then The
Dream of a Ridiculous Man: h2 title and h3 "I" ... "V"), h-3 ("THE END" and a PG "Transcriber's
Notes" box about the cover art), h-4 (PG licence).

The Dream's text is clean: no footnotes, page numbers (the empty x-ebookmaker-pageno spans are not
read), foreign scripts, editorial numbering, all-caps passages, OCR errors or paragraphs split by
page breaks. Maniac splits some very long paragraphs in its dump; those are single <p>s in the
source. Changes (see POLICY.md):
  * Scope: drops h-0 and h-1 (PG header, title page, imprint, Contents and the first six stories)
    and, in h-2, everything before the Dream's h2 heading (the end of The Crocodile, Chapters
    I-IV, and all of Bobok with its footnote "i. e. small bean."), plus their TOC entries.
  * Opening: the h2 "THE DREAM OF A RIDICULOUS MAN" becomes one clean opening paragraph (it keeps
    the h2's id, pgepubid00239, the anchor of the story's TOC entry):
    "The Dream of a Ridiculous Man. By Fyodor Dostoevsky. Translated by Constance Garnett."
  * Chapter headings: the bare h3 numerals "I" ... "V" become "Chapter I" ... "Chapter V" (a bare
    "I" is read as the pronoun).
  * End: "THE END" (h-3) -> "The End"; the PG "Transcriber's Notes" box there is removed; the PG
    licence page h-4 is dropped.
  * Metadata: dc:title and the NCX docTitle "Short Stories" -> "The Dream of a Ridiculous Man".
  * Table of contents: the story's entry (pgepubid00239) becomes "Chapter I" and its sub-entry
    "I" is removed, so the opening paragraph is read at the start of Chapter I; "II" ... "V" become
    "Chapter II" ... "Chapter V", lifted out of the story's entry so the TOC is one flat list of
    five chapters (nav and NCX). Page-list entries (nav landmarks and NCX pageList) that point to
    removed page anchors are pruned.
  * Chapter titles: Chapter I ... Chapter V.
"""
import os
from lxml import etree
from epubtools import NS, XHTML, local, remove, set_text, text

PFX = "40745-h-"
OPENING = "The Dream of a Ridiculous Man. By Fyodor Dostoevsky. Translated by Constance Garnett."
ROMAN = ["I", "II", "III", "IV", "V"]
STORY = "pgepubid00239"                                     # the Dream's h2 and TOC anchor
CHAPTERS = ["pgepubid00240", "pgepubid00246", "pgepubid00250", "pgepubid00256", "pgepubid00261"]
# TOC entries in h-2 that belong to the stories we leave out (Crocodile I-IV, Bobok and its subtitle).
DROPPED_H2 = {"pgepubid00171": "I", "pgepubid00183": "II", "pgepubid00192": "III",
              "pgepubid00206": "IV", "pgepubid00217": "BOBOK", "pgepubid00218": "FROM SOMEBODY'S DIARY"}


def one(page, q):
    hits = page.xpath(q)
    assert len(hits) == 1, f"{page.name}: {q} matched {len(hits)}"
    return hits[0]


def fix(book):
    pg = lambda n: book.page(f"{PFX}{n}.htm")

    # ---- the other stories: h-0, h-1 ------------------------------------------------------------
    h0, h1 = pg(0), pg(1)
    assert h0.xpath("//*[@id='pg-header']") and one(h0, "//h:h1").text == "SHORT STORIES"
    assert [text(h) for h in h0.xpath("//h:h2")] == [
        "The Project Gutenberg eBook of Short Stories", "CONTENTS", "AN HONEST THIEF", "A NOVEL IN NINE LETTERS", "AN UNPLEASANT PREDICAMENT"], \
        [text(h) for h in h0.xpath("//h:h2")]
    assert [text(h) for h in h1.xpath("//h:h2")] == [
        "ANOTHER MAN'S WIFE > OR THE HUSBAND UNDER THE BED", "THE HEAVENLY CHRISTMAS TREE", "THE PEASANT MAREY", "THE CROCODILE"], \
        [text(h) for h in h1.xpath("//h:h2")]
    for p in (h0, h1):
        assert "I am a ridiculous person" not in text(p.body()) and not p.xpath(f"//*[@id='{STORY}']")
    book.drop_page(f"{PFX}0.htm")
    book.drop_page(f"{PFX}1.htm")

    # ---- h-2: end of The Crocodile and Bobok, before the Dream ----------------------------------
    h2p = pg(2)
    body = h2p.body()
    head = one(h2p, f"//h:h2[@id='{STORY}']")
    assert head.getparent() is body and text(head) == "THE DREAM OF A RIDICULOUS MAN"
    kids = list(body)
    before = kids[:kids.index(head)]
    assert [text(h) for h in before if local(h) == "h2"] == ["BOBOK"]
    assert [text(h) for h in before if local(h) == "h3"] == ["I", "II", "III", "IV", "FROM SOMEBODY'S DIARY"]
    first = [e for e in before if text(e)][0]
    assert text(first).startswith("A true story of how a gentleman of a certain age"), text(first)[:60]
    last = [e for e in before if text(e)][-1]
    assert text(last).startswith("I shall take it to the Citizen;"), text(last)[:60]
    assert len(h2p.all("div", cls="footnote")) == 1
    for e in before:
        remove(e)
    assert not h2p.all("div", cls="footnote") and not h2p.all("a", cls="fnanchor")
    assert "Crocodile" not in text(body) and "bobok" not in text(body).lower()

    # ---- opening paragraph in place of the h2 ---------------------------------------------------
    opening = etree.Element(f"{{{XHTML}}}p")
    opening.set("id", STORY)
    opening.text = OPENING
    opening.tail = "\n\n"
    body.replace(head, opening)

    # ---- chapter headings -----------------------------------------------------------------------
    heads = h2p.xpath("//h:h3")
    assert [h.get("id") for h in heads] == CHAPTERS and [text(h) for h in heads] == ROMAN, \
        [(h.get("id"), text(h)) for h in heads]
    for h, r in zip(heads, ROMAN):
        assert len(h) == 0
        set_text(h, f"Chapter {r}")
    assert text(body).endswith("And I tracked out that little girl ... and I shall go on and on!")

    # ---- end: THE END, transcriber's note, licence ----------------------------------------------
    h3p = pg(3)
    end = one(h3p, "//h:body/h:div[@class='h3']")
    assert text(end) == "THE END"
    set_text(end, "The End")
    tn = [d for d in h3p.all("div") if text(d).startswith("Transcriber’s Notes") and "cover art" in text(d)]
    assert len(tn) == 1
    remove(tn[0])
    assert text(h3p.body()) == "The End", text(h3p.body())
    lic = pg(4)
    assert lic.xpath("//*[@id='pg-footer']")
    book.drop_page(f"{PFX}4.htm")

    book.set_meta(title="The Dream of a Ridiculous Man")

    # ---- table of contents ----------------------------------------------------------------------
    titles = {STORY: ("THE DREAM OF A RIDICULOUS MAN", "Chapter I"), CHAPTERS[0]: ("I", None)}
    for aid, r in zip(CHAPTERS[1:], ROMAN[1:]):
        titles[aid] = (r, f"Chapter {r}")
    for aid, old in DROPPED_H2.items():
        titles[aid] = (old, None)
    toc = {s.split("#")[1]: t for s, t in book.toc_titles()}
    assert set(toc) == set(titles), set(toc) ^ set(titles)
    for aid, (old, new) in titles.items():
        assert toc[aid] == old, (aid, toc[aid], old)
    seen = set()

    def fn(src, t):
        f, _, aid = src.partition("#")
        if aid in titles:                       # the TOC proper (nav toc and NCX navMap)
            seen.add(aid)
            return titles[aid][1]
        # nav landmarks "Page List" entries ("[225]" ...): keep only those whose anchor survives
        assert t.startswith("[") and t.endswith("]"), (src, t)
        if f.endswith(f"{PFX}2.htm.xhtml") and h2p.xpath(f"//*[@id='{aid}']"):
            return t
        return None
    book._edit_toc(fn)  # book.retitle() matches by title only; "I" ... "IV" occur in two stories
    assert seen == set(titles)
    # Chapters II-V were sub-entries of the story's entry (now Chapter I): make the TOC flat.
    for path in book.nav:
        t = etree.parse(path)
        lis = t.getroot().xpath(f"//h:nav[@*[local-name()='type']='toc']/h:ol/h:li", namespaces=NS)
        assert len(lis) == 1 and lis[0].xpath("./h:a/@href", namespaces=NS)[0].endswith(STORY)
        (sub_ol,) = lis[0].xpath("./h:ol", namespaces=NS)
        assert len(sub_ol) == 4
        for li in reversed(list(sub_ol)):
            lis[0].addnext(li)
        lis[0].remove(sub_ol)
        t.write(path, xml_declaration=True, encoding="utf-8")
    for path in book.ncx:
        t = etree.parse(path)
        nps = t.getroot().xpath("//ncx:navMap/ncx:navPoint", namespaces=NS)
        assert len(nps) == 1 and nps[0].xpath("./ncx:content/@src", namespaces=NS)[0].endswith(STORY)
        subs = nps[0].xpath("./ncx:navPoint", namespaces=NS)
        assert len(subs) == 4
        for np in reversed(subs):
            nps[0].addnext(np)
        (title,) = t.getroot().xpath("//ncx:docTitle/ncx:text", namespaces=NS)
        assert title.text == "Short Stories"
        title.text = "The Dream of a Ridiculous Man"
        t.write(path, xml_declaration=True, encoding="utf-8")
    assert [t for s, t in book.toc_titles()] == [f"Chapter {r}" for r in ROMAN], book.toc_titles()
    for src, t in book.toc_titles():
        f, _, aid = src.partition("#")
        assert book.page(f).xpath(f"//*[@id='{aid}']"), (src, t)

    # NCX pageList: drop pageTargets whose anchor is gone (drop_page/_edit_toc only see navPoints).
    alive = {os.path.basename(p.name): {e.get("id") for e in p.xpath("//*[@id]")} for p in book.pages()}
    for path in book.ncx:
        t = etree.parse(path)
        n = 0
        for pt in t.getroot().xpath("//ncx:pageTarget", namespaces=NS):
            src = pt.xpath("./ncx:content/@src", namespaces=NS)[0]
            f, _, aid = src.partition("#")
            if aid not in alive.get(os.path.basename(f), set()):
                pt.getparent().remove(pt)
                n += 1
        assert n > 200, n
        t.write(path, xml_declaration=True, encoding="utf-8")
