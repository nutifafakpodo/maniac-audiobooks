"""The House of the Dead — Fyodor Dostoevsky, anonymous English translation (Everyman's Library,
J. M. Dent 1911, reprinted 1914, with an introduction by "Julius Bramont"; the translation is
generally attributed to H. Sutherland Edwards); Project Gutenberg #37536.

Spine: wrap0000 (cover image), h-0 (PG header, Everyman series lines, title, imprint, Bramont's
Introduction and Bibliography, Contents table, the half-title "PRISON LIFE IN SIBERIA.", Part I
Chapters I-VI with the FOOTNOTES block of Chapter II), h-1 (Part I Chapters VII-XI), h-2 (Part I
Chapter XII, Part II Chapters I-III), h-3 (FOOTNOTES of Part II ch. III, Chapters IV-VII with the
FOOTNOTES block of IV), h-4 (FOOTNOTES of ch. VII, Chapters VIII-X with the FOOTNOTES
blocks of VIII and IX, "THE END", printer's colophon, transcriber's note), h-5 (PG licence).
Ebookmaker split the pages between paragraphs, and no paragraph is cut by a page break (page
numbers are empty spans that are not read).

Before cleaning, Maniac lost three whole chapters of Dostoevsky's text: Part II Chapters IV (The
Husband of Akoulka), V (The Summer Season) and VIII (My Companions), about 20,000 words, went
with the "FOOTNOTES:" TOC entries placed in front of them, which the narrator drops as back-matter
notes. Changes (see POLICY.md):
  * Opening: deletes the PG header, "EVERYMAN’S LIBRARY / EDITED BY ERNEST RHYS", "FICTION", the
    h1 "THE HOUSE OF THE DEAD BY FEDOR DOSTOÏEFFSKY", "WITH AN INTRODUCTION BY JULIUS BRAMONT" and
    the imprint "First Issue of this Edition 1911 / Reprinted 1914", and puts one opening
    paragraph in place of the h1 (it takes over the h1's TOC anchor): "The House of the Dead, or
    Prison Life in Siberia. By Fyodor Dostoevsky. With an introduction by Julius Bramont." The
    translation is anonymous, so there is no translator line (as in The Crowd, book 54). The
    half-title h2 "PRISON LIFE IN SIBERIA." before Part I is deleted (the subtitle is now in the
    opening paragraph).
  * Keeps Bramont's Introduction (about 900 words of readable prose on Dostoevsky and this book);
    heading "INTRODUCTION" -> "Introduction", signature "JULIUS BRAMONT." -> "Julius Bramont.".
    Deletes the BIBLIOGRAPHY after it (heading, "(Dostoïeffsky’s works, so far as they have
    appeared in English.)" and the list of translations).
  * Deletes the CONTENTS table (chapter list with page numbers) and its TOC entry.
  * Footnotes: deletes all twelve "[n]" markers and the six "FOOTNOTES:" blocks and their TOC
    entries. Dostoevsky's own notes are kept as plain paragraphs (as in On Liberty, book 25):
      - 4 (on the heading of Part II, ch. III): "What I relate about corporal punishment took
        place during my time. Now, as I am told, everything is changed, and is changing still."
        -> first paragraph after the chapter heading.
      - 11 ("Our Major was not the only officer who spoke of himself in that lofty way; ...") ->
        after the Major's speech "... while I, by God’s grace, am a Major; ..." (Part II, ch. VIII).
      - 12 (marked "—Dostoïeffsky’s Note.") -> after "... killed some peasant for bewitching your
        cattle." (Part II, ch. IX), without the label and without the translator's lead-in "The
        expression of the original is untranslatable; literally “you killed a cattle-kill.”":
        "This phrase means murder of a peasant, male or female, supposed to bewitch cattle. We
        had in our jail a murderer who had done this cattle-kill."
    The other notes are the translator's (or the French translator's) glosses and are deleted:
    1 "Goriantchikoff became himself a soldier in Siberia ..." (wrong for the novel, where he
    becomes a colonist), 2 the "Green Street" note, 3 "Men condemned to hard labour ... are so
    called by the Russian peasantry.", 5 daubing a door with pitch, 6 "A mark of respect paid in
    Russia formerly, now disused.", 7 "An insulting phrase which is untranslatable.", 8 and 10
    "French in the original Russian.", 9 "The Decembrists."
  * Translator's glosses inside the text are deleted: the bracketed "[from “ikot,” hiccough]",
    "[about sixpence]", "[Jesus]", "—[5 kopecks = 2 pence.]" (the sentence now ends "two
    kopecks."), "[about one thousand miles]", "[i.e., the association—in this case of
    convicts]", "[the Russian banjo]", "[inhabitant of Tula]", "[prison slang for knife]",
    "[Russian banjoes]", "[who has arranged the Kamarinskaia ... for full orchestra]" (after
    "Glinka"), "[rods]", "[passport]", "[forest tramps, i.e., who hear the birds sing]"; and the
    parenthesised "(one-third of a mile)" after "half a verst", "(scones)" after "calachi",
    "(Inspector)" after "’spector" and "(the woman of four kopecks)" after the nickname
    "Dougrochva" (the line now ends "Dougrochva.”"). Parentheses that are the narrator's own asides are kept ("(say not more than ten
    pounds)", "(Réaumur)", "(Nietsvitaeff)", "(formerly gentleman)", "(the Major)" after the
    convicts' nickname "eight-eyes", ...).
  * Text fixes: "M—tçki" -> "M—tski" (spelt M—tski everywhere else), "by-means of" -> "by means
    of", "hyperæsthetic" -> "hyperaesthetic", "vice versâ" -> "vice versa".
  * Headings: "PART I." / "Part II." -> "Part I" / "Part II"; chapter h3s "CHAPTER I. TEN YEARS A
    CONVICT" ... -> "Chapter I: Ten Years a Convict" ... (title case, no trailing stops, the [4]
    marker gone, "(continued)" -> "(Continued)").
  * End: "THE END" -> "The End"; deletes the colophon "THE TEMPLE PRESS, PRINTERS, LETCHWORTH" and
    the transcriber's note (its correction "A--v" is already in the text) and drops the licence
    page h-5.
  * Table of contents (nav and NCX), 23 entries: Introduction; Part I, Chapter I: Ten Years a
    Convict ... Part I, Chapter XII: The Performance; Part II, Chapter I: The Hospital ... Part II,
    Chapter X: Freedom! Each Part's Chapter I starts at the Part heading (the separate Chapter I
    entries are removed); the title, Contents, half-title and FOOTNOTES entries are removed.
  Kept on purpose: the narrator's French, Latin and Russian words ("Je hais ces brigands",
  "aides chirurgiens", "Sanat. est", "febris catharalis", "iakchi", "iok", "baïgouch",
  "calachi", "yutchka"), the blanked names (K——, A—v, M—tski, B——), the songs set line by line,
  "harmonigers" (as printed), and the inconsistent spellings of names in the source (Tchérévine /
  Techérévin, Skouratof / Scuratoff, Irtitch / Irtych).
"""
import re
from lxml import etree
from epubtools import XHTML, local, remove, set_text, text

PFX = "37536-h-"
OPENING = ("The House of the Dead, or Prison Life in Siberia. By Fyodor Dostoevsky. "
           "With an introduction by Julius Bramont.")
ROMAN = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII"]
# (page, h3 id, part, numeral, source heading after "CHAPTER n.", clean title)
CHAPTERS = [
    (0, 15, "I", "I", "TEN YEARS A CONVICT", "Ten Years a Convict"),
    (0, 21, "I", "II", "THE DEAD-HOUSE", "The Dead-House"),
    (0, 40, "I", "III", "FIRST IMPRESSIONS", "First Impressions"),
    (0, 60, "I", "IV", "FIRST IMPRESSIONS (continued).", "First Impressions (Continued)"),
    (0, 79, "I", "V", "FIRST IMPRESSIONS (continued)", "First Impressions (Continued)"),
    (0, 99, "I", "VI", "THE FIRST MONTH", "The First Month"),
    (1, 114, "I", "VII", "THE FIRST MONTH (continued)", "The First Month (Continued)"),
    (1, 130, "I", "VIII", "NEW ACQUAINTANCES—PETROFF", "New Acquaintances—Petroff"),
    (1, 145, "I", "IX", "MEN OF DETERMINATION—LUKA", "Men of Determination—Luka"),
    (1, 153, "I", "X", "ISAIAH FOMITCH—THE BATH—BAKLOUCHIN.", "Isaiah Fomitch—The Bath—Baklouchin"),
    (1, 172, "I", "XI", "THE CHRISTMAS HOLIDAYS", "The Christmas Holidays"),
    (2, 192, "I", "XII", "THE PERFORMANCE.", "The Performance"),
    (2, 217, "II", "I", "THE HOSPITAL", "The Hospital"),
    (2, 233, "II", "II", "THE HOSPITAL (continued).", "The Hospital (Continued)"),
    (2, 250, "II", "III", "THE HOSPITAL[4] (continued).", "The Hospital (Continued)"),
    (3, 275, "II", "IV", "THE HUSBAND OF AKOULKA", "The Husband of Akoulka"),
    (3, 293, "II", "V", "THE SUMMER SEASON", "The Summer Season"),
    (3, 316, "II", "VI", "THE ANIMALS AT THE CONVICT ESTABLISHMENT", "The Animals at the Convict Establishment"),
    (3, 333, "II", "VII", "GRIEVANCES", "Grievances"),
    (4, 358, "II", "VIII", "MY COMPANIONS", "My Companions"),
    (4, 379, "II", "IX", "THE ESCAPE", "The Escape"),
    (4, 400, "II", "X", "FREEDOM!", "Freedom!"),
]
PARTS = {"I": (0, 14, "PART I."), "II": (2, 216, "Part II.")}   # part -> (page, h2 id, source text)
# FOOTNOTES blocks: (page, h4 id, note numbers)
FOOTNOTE_BLOCKS = [(0, 38, [1, 2, 3]), (3, 273, [4]), (3, 291, [5, 6]), (4, 356, [7, 8]),
                   (4, 377, [9, 10, 11]), (4, 398, [12])]
NOTE4 = ("What I relate about corporal punishment took place during my time. Now, as I am told, "
         "everything is changed, and is changing still.")
NOTE11 = ("Our Major was not the only officer who spoke of himself in that lofty way; a good many "
          "officers did the same, men who had risen from the ranks chiefly.")
NOTE12_LEAD = "The expression of the original is untranslatable; literally “you killed a cattle-kill.” "
NOTE12 = ("This phrase means murder of a peasant, male or female, supposed to bewitch cattle. "
          "We had in our jail a murderer who had done this cattle-kill.")
# (page, exact text to delete — spaces match any whitespace —, replacement)
GLOSSES = [
    (0, " [from “ikot,” hiccough]", ""),
    (0, " [about sixpence]", ""),
    (0, " [Jesus]", ""),
    (0, "—[5 kopecks = 2 pence.]", "."),
    (0, " [about one thousand miles]", ""),
    (0, " [i.e., the association—in this case of convicts]", ""),
    (0, "Dougrochva” (the woman of four kopecks).", "Dougrochva.”"),
    (0, " (scones)", ""),
    (1, " [the Russian banjo]", ""),
    (1, " [inhabitant of Tula]", ""),
    (1, " [prison slang for knife]", ""),
    (1, " [Russian banjoes]", ""),
    (2, " [who has arranged the Kamarinskaia in the most ingenious manner, and with harmonies "
        "of his own devising, for full orchestra]", ""),
    (2, " (one-third of a mile)", ""),
    (2, " [rods]", ""),
    (2, " [passport]", ""),
    (2, " [forest tramps, i.e., who hear the birds sing]", ""),
    (3, " (Inspector)", ""),
    # text fixes
    (2, "M—tçki", "M—tski"),
    (2, "by-means of", "by means of"),
    (3, "hyperæsthetic", "hyperaesthetic"),
    (1, "vice versâ", "vice versa"),
]


def one(page, q):
    hits = page.xpath(q)
    assert len(hits) == 1, f"{page.name}: {q} matched {len(hits)}"
    return hits[0]


def pid(n):
    return f"pgepubid{n:05d}"


def P(s, **attrs):
    el = etree.Element(f"{{{XHTML}}}p", **attrs)
    el.text = s
    el.tail = "\n"
    return el


def segments(el):
    """(element, 'text'|'tail') slots holding el's text, in reading order."""
    out = [(el, "text")]
    for c in el:
        out += segments(c)
        out.append((c, "tail"))
    return out


def loose(old):
    """Regex for old in which each space matches any run of whitespace."""
    return re.compile(r"\s+".join(re.escape(w) for w in old.split(" ")))


def raw_text(p):
    return "".join(getattr(e, s) or "" for e, s in segments(p))


def replace_in(p, old, new):
    """Replace the one occurrence of old in paragraph p's text (it may run across inline tags);
    spaces in old match any whitespace. Inline elements left empty (<i>) are removed."""
    segs = segments(p)
    vals = [getattr(e, s) or "" for e, s in segs]
    raw = "".join(vals)
    hits = list(loose(old).finditer(raw))
    assert len(hits) == 1, (old, len(hits))
    a, b = hits[0].span()
    pos, put = 0, False
    for (e, s), v in zip(segs, vals):
        lo, hi = pos, pos + len(v)
        pos = hi
        if hi <= a or lo >= b:
            continue
        cut_lo, cut_hi = max(a, lo) - lo, min(b, hi) - lo
        nv = v[:cut_lo] + ("" if put else new) + v[cut_hi:]
        put = True
        setattr(e, s, nv)
    for el in list(p.iter()):
        if el is not p and local(el) in ("i", "em", "b") and not len(el) and not (el.text or "").strip():
            remove(el)


def fix(book):
    pg = lambda n: book.page(f"{PFX}{n}.htm")
    h0 = pg(0)

    # ---- opening -------------------------------------------------------------------------------
    remove(one(h0, "//*[@id='pg-header']"))
    bold2 = h0.xpath("//h:p[@class='bold2']")
    assert [text(p) for p in bold2] == ["EVERYMAN’S LIBRARY EDITED BY ERNEST RHYS", "FICTION",
                                        "WITH AN INTRODUCTION BY JULIUS BRAMONT"], [text(p) for p in bold2]
    for p in bold2:
        remove(p)
    for p in h0.xpath("//h:p[@class='tbrk']"):
        assert not text(p)
        remove(p)
    imprint = one(h0, "//h:p[@class='bold']")
    assert text(imprint) == "First Issue of this Edition 1911 Reprinted 1914", text(imprint)
    remove(imprint)
    h1 = one(h0, "//h:h1")
    assert h1.get("id") == pid(1) and text(h1) == "THE HOUSE OF THE DEAD BY FEDOR DOSTOÏEFFSKY"
    h1.addprevious(P(OPENING, id=pid(1)))
    remove(h1)

    # ---- introduction, bibliography, contents, half-title -----------------------------------------
    intro = one(h0, f"//h:h2[@id='{pid(7)}']")
    assert text(intro) == "INTRODUCTION"
    set_text(intro, "Introduction")
    sig = one(h0, "//h:p[@class='right']")
    assert text(sig) == "JULIUS BRAMONT."
    set_text(sig, "Julius Bramont.")
    centers = h0.xpath("//h:p[@class='center']")
    assert [text(p) for p in centers] == ["BIBLIOGRAPHY", "(Dostoïeffsky’s works, so far as they have "
                                          "appeared in English.)", "PART I", "PART II"], [text(p) for p in centers]
    for p in centers:
        remove(p)
    bib = one(h0, "//h:blockquote")
    assert text(bib).startswith("Translations of Dostoïeffsky’s novels have appeared as follows:")
    assert text(bib).endswith("Landmarks in Russian Literature (chapter on Dostoïeffsky), 1910.")
    remove(bib)
    contents = one(h0, f"//h:h2[@id='{pid(11)}']")
    assert text(contents) == "CONTENTS"
    remove(contents)
    tables = h0.xpath("//h:table")
    assert len(tables) == 2 and "Ten Years a Convict" in text(tables[0]) and "Freedom!" in text(tables[1])
    for t in tables:
        remove(t)
    half = one(h0, f"//h:h2[@id='{pid(13)}']")
    assert text(half) == "PRISON LIFE IN SIBERIA."
    remove(half)
    # nothing readable may remain between the opening paragraph and the Introduction heading
    # (only empty page-number paragraphs and the two decorative images)
    for p in h0.xpath(f"//h:p[@id='{pid(1)}']/following-sibling::*[following-sibling::h:h2[@id='{pid(7)}']]"):
        assert not text(p), text(p)

    # ---- footnotes -----------------------------------------------------------------------------
    notes = {}
    for page_no, hid, nums in FOOTNOTE_BLOCKS:
        p = pg(page_no)
        h4 = one(p, f"//h:h4[@id='{pid(hid)}']")
        assert text(h4) == "FOOTNOTES:"
        block = h4.getparent()
        assert local(block) == "div" and block.get("class") == "footnotes"
        fns = block.xpath("./h:div[@class='footnote']", namespaces={"h": XHTML})
        assert len(fns) == len(nums)
        for n, fn in zip(nums, fns):
            t = text(fn)
            assert t.startswith(f"[{n}] "), t
            notes[n] = t[len(f"[{n}] "):]
        remove(block)
    assert notes[4] == NOTE4 and notes[11] == NOTE11, (notes[4], notes[11])
    assert notes[12] == NOTE12_LEAD + NOTE12 + "—Dostoïeffsky’s Note.", notes[12]
    assert notes[9] == "The Decembrists." and notes[8] == notes[10] == "French in the original Russian."
    anchors = {}
    for p in book.pages():
        for a in p.xpath("//h:a[contains(@class,'fnanchor')]"):
            n = int(text(a).strip("[]"))
            anchors[n] = (p, a)
    assert sorted(anchors) == list(range(1, 13)), sorted(anchors)
    for n, (p, a) in anchors.items():
        prev = a.getprevious()
        assert prev is not None and local(prev) == "a" and prev.get("id") == f"FNanchor_{n}_{n}"
        holder = a.getparent()
        while local(holder) not in ("p", "h3"):
            holder = holder.getparent()
        remove(prev)
        remove(a)
        if n == 4:
            assert local(holder) == "h3" and holder.get("id") == pid(250)
            holder.addnext(P(NOTE4))
        elif n == 11:
            assert text(holder).endswith("while I, by God’s grace, am a Major; Major ——, do you understand?”")
            holder.addnext(P(NOTE11))
        elif n == 12:
            assert text(holder).endswith("killed some peasant for bewitching your cattle.”"), text(holder)
            holder.addnext(P(NOTE12))

    # ---- glosses and text fixes ------------------------------------------------------------------
    for page_no, old, new in GLOSSES:
        cands = [q for q in pg(page_no).xpath("//h:p") if loose(old).search(raw_text(q))]
        assert len(cands) == 1, (old, len(cands))
        replace_in(cands[0], old, new)
    for pno in range(5):
        body = text(pg(pno).body())
        assert "[" not in body and "]" not in body, (pno, re.findall(r".{40}[\[\]].{40}", body))
        assert "tçki" not in body and "æ" not in body and "versâ" not in body

    # ---- headings ------------------------------------------------------------------------------
    for part, (page_no, hid, src) in PARTS.items():
        h2 = one(pg(page_no), f"//h:h2[@id='{pid(hid)}']")
        assert text(h2) == src, text(h2)
        set_text(h2, f"Part {part}")
    for page_no, hid, part, num, src, title in CHAPTERS:
        h3 = one(pg(page_no), f"//h:h3[@id='{pid(hid)}']")
        want = f"CHAPTER {num}. {src}".replace("[4]", "")
        assert text(h3) == want, (text(h3), want)
        set_text(h3, f"Chapter {num}: {title}")
    for p in map(pg, range(5)):
        for h in p.xpath("//h:h1|//h:h2|//h:h3|//h:h4"):
            assert re.fullmatch(r"Introduction|Part I+|Chapter [IVX]+: .+", text(h)), (p.name, text(h))

    # ---- end -----------------------------------------------------------------------------------
    h4p = pg(4)
    end = one(h4p, "//h:p[@class='bold']")
    assert text(end) == "THE END"
    set_text(end, "The End")
    colophon = one(h4p, "//h:p[@class='center']")
    assert text(colophon) == "THE TEMPLE PRESS, PRINTERS, LETCHWORTH"
    remove(colophon)
    tn = one(h4p, "//h:p[contains(@class,'transnote')]")
    assert text(tn).startswith("Note: On page 325, “the other two were the spy A----n” changed to")
    remove(tn)
    assert "the spy A—v, and the supposed parricide" in text(h4p.body())
    lic = pg(5)
    assert lic.xpath("//*[@id='pg-footer']")
    book.drop_page(f"{PFX}5.htm")
    for p in book.pages():
        b = text(p.body())
        assert "Gutenberg" not in b and "FOOTNOTE" not in b, p.name

    # ---- table of contents ---------------------------------------------------------------------
    titles = {pid(1): "Introduction", pid(7): None, pid(11): None, pid(13): None}
    for page_no, hid, nums in FOOTNOTE_BLOCKS:
        titles[pid(hid)] = None
    for page_no, hid, part, num, src, title in CHAPTERS:
        full = f"Part {part}, Chapter {num}: {title}"
        if num == "I":
            titles[pid(PARTS[part][1])] = full
            titles[pid(hid)] = None
        else:
            titles[pid(hid)] = full
    before = {s.split("#")[1]: t for s, t in book.toc_titles()}
    assert set(before) == set(titles), set(before) ^ set(titles)
    seen = set()

    def fn(src, t):
        aid = src.split("#")[-1]
        if aid in titles:
            seen.add(aid)
            return titles[aid]
        assert re.fullmatch(r"\[Pg [0-9ivx]+\]", t or ""), (src, t)   # page list
        return t
    book._edit_toc(fn)
    assert seen == set(titles)
    want = ["Introduction"] + [f"Part {c[2]}, Chapter {c[3]}: {c[5]}" for c in CHAPTERS]
    assert [t for s, t in book.toc_titles()] == want, book.toc_titles()
    for src, t in book.toc_titles():
        f, _, aid = src.partition("#")
        assert book.page(f).xpath(f"//*[@id='{aid}']"), (src, t)
