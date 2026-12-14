"""Anabasis — Xenophon, tr. H. G. Dakyns (Project Gutenberg #1170).

What this does (see POLICY.md):
  * Opening: drops the PG header, the title page (title, "By Xenophon", "Translation by
    H. G. Dakyns"), Dakyns' list-style dedication to Jowett (titles only, no prose), the PG
    preparer's six-line blurb about Xenophon, the Contents table, and the Preparer's Note (with
    its table of Xenophon's works and the note on "{}" Greek transliteration). The second
    "ANABASIS" heading before Book I becomes the one opening paragraph.
  * Drops the Gutenberg licence page (h-5).
  * Drops Dakyns' footnotes: 120 <pre> blocks of numbered notes "(1) ...", the three <p>s that
    continue note (4) of Book VII ch. IV outside its <pre> (the Aeschylus quotation in Greek
    transliteration, its English, and Dakyns' remark on the poet's geography), and the notes
    sharing a <pre> with real text: the "North wind" saying (Book V ch. VII) and the opening
    paragraph of Book VII ch. V. All "{...}" Greek transliterations lived in these notes.
    The last note is the manuscripts' spurious closing list of satraps and stages.
  * Deletes the 158 footnote markers "(1)", "(2)" ... in the text (one, Book II ch. V "(3)",
    has no note).
  * The ancient summaries opening Books II, III, IV, V and VII (doubtful text, which Dakyns
    puts in parentheses) are kept; the enclosing parentheses are dropped. Likewise the
    parentheses Dakyns puts round the doubtful words in Book VII ch. II ("actually gave away
    their arms, some here, some there, and").
  * The all-caps Artemis inscription at Scillus (Book V ch. III) is put in sentence case.
  * 29 typing errors, each listed in OCR below: misspelt words ("proxmity", "enojoying",
    "circumstanecs", "mysef", "parassangs", "pased", "trumpeteer", "manouvering", "salutory",
    "tramelling", "somewither", "chattles", "the Hellene's conquering") and misspelt names
    (Syenesis, Artapes, Helleens, Pesians, Xenonphon, Hieronymous, Ochomenian, Stymphalion,
    Agasis, Aristonymous x3, Asniaean, Lacedeamonians, Archaeans for Achaeans, Byzantim,
    Anixibius, Heracliedes), each corrected to the spelling used elsewhere in the book.
  * Headings in the text: "BOOK II" -> "Book II", chapter numbers "I." / "II" -> "Chapter I" ...
  * Chapter titles: "Book I, Chapter I" ... "Book VII, Chapter VIII" (Book headings merge
    into their first chapter, so the summaries open "Book N, Chapter I").
"""
import re
from lxml import etree
from epubtools import XHTML, remove, set_text, sub, text, local

OPENING = "Anabasis. By Xenophon. Translated by H. G. Dakyns."
ROMAN = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X"]
CHAPTERS = {"I": 10, "II": 6, "III": 5, "IV": 8, "V": 8, "VI": 6, "VII": 8}
NOTE = re.compile(r"\s*\(\d+\)")
MARK = r"\s*\(\d+\)(?!\d)"
# (page, regex, replacement, count) — each must match exactly as often as given. A space in the
# regex also matches the source's line break and indent.
OCR = [
    ("0", r"seeing the Hellene's conquering", "seeing the Hellenes conquering", 1),
    ("1", r"Sophaenetus the Stymphalion", "Sophaenetus the Stymphalian", 1),
    ("4", r"his proxmity", "his proximity", 1),
    ("4", r"goods and chattles", "goods and chattels", 1),
    ("1", r"under the circumstanecs", "under the circumstances", 1),
    ("1", r"After enojoying", "After enjoying", 1),
    ("1", r"older mysef", "older myself", 1),
    ("1", r"fifteen parassangs", "fifteen parasangs", 1),
    ("3", r"decree pased by", "decree passed by", 1),
    ("1", r"any salutory course", "any salutary course", 1),
    ("3", r"Thracian trumpeteer", "Thracian trumpeter", 1),
    ("3", r"manouvering", "manoeuvring", 1),
    ("1", r"avoid tramelling", "avoid trammelling", 1),
    ("3", r"their road somewither", "their road somewhither", 1),
    ("0", r"that Syenesis had", "that Syennesis had", 1),
    ("0", r"that Artapes, the trustiest", "that Artapates, the trustiest", 1),
    ("0", r"watched the Helleens", "watched the Hellenes", 1),
    ("1", r"king of the Pesians", "king of the Persians", 1),
    ("1", r"when Xenonphon turned", "when Xenophon turned", 1),
    ("1", r"Hieronymous the Eleian", "Hieronymus the Eleian", 1),
    ("1", r"Cleanor the Ochomenian", "Cleanor the Orchomenian", 1),
    ("2", r"and Agasis the Stymphalian", "and Agasias the Stymphalian", 1),
    ("2", r"Aristonymous", "Aristonymus", 3),
    ("2", r"Neon the Asniaean", "Neon the Asinaean", 1),
    ("2", r"the Lacedeamonians", "the Lacedaemonians", 1),
    ("2", r"Arcadians and Archaeans", "Arcadians and Achaeans", 1),
    ("3", r"governor at Byzantim,", "governor at Byzantium,", 1),
    ("3", r"that Anixibius had", "that Anaxibius had", 1),
    ("3", r"sent off Heracliedes", "sent off Heracleides", 1),
]
INSCRIPTION_SRC = (r"THE\s+PLACE IS SACRED TO ARTEMIS\. HE WHO HOLDS IT AND ENJOYS THE FRUITS OF IT IS\s+"
                   r"BOUND TO SACRIFICE YEARLY A TITHE OF THE PRODUCE\. AND FROM THE RESIDUE\s+"
                   r"THEREOF TO KEEP IN REPAIR THE SHRINE\. IF ANY MAN FAIL IN AUGHT OF THIS THE\s+"
                   r"GODDESS HERSELF WILL LOOK TO IT THAT THE MATTER SHALL NOT SLEEP\.")
INSCRIPTION = ("The place is sacred to Artemis. He who holds it and enjoys the fruits of it is "
               "bound to sacrifice yearly a tithe of the produce. And from the residue "
               "thereof to keep in repair the shrine. If any man fail in aught of this the "
               "goddess herself will look to it that the matter shall not sleep.")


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
    P = {str(i): book.page(f"_1170-h-{i}.htm") for i in range(6)}
    h0 = P["0"]
    body0 = h0.body()

    # ---- licence page --------------------------------------------------------------------
    assert P["5"].xpath("//*[@id='pg-footer']")
    assert "PROJECT GUTENBERG" in text(P["5"].body()).upper()
    book.drop_page("_1170-h-5.htm")

    # ---- front matter: PG header, title page, dedication, blurb, contents, preparer's note ---
    h1 = one(h0, "//h:h1[@id='pgepubid00003']")
    assert h1.getparent() is body0 and text(h1) == "ANABASIS", text(h1)
    front = list(h1.itersiblings(preceding=True))
    ids = {e.get("id") for f in front for e in f.iter() if isinstance(e.tag, str)}
    for want in ["pg-header", "pgepubid00000", "pgepubid00001", "pgepubid00002"]:
        assert want in ids, f"front matter lacks #{want}"
    words = " ".join(text(f) for f in front)
    for w in ["START OF THE PROJECT GUTENBERG", "By Xenophon", "Dedicated To Rev. B. Jowett",
              "Xenophon the Athenian was born 431 B.C.", "CONTENTS", "PREPARER'S NOTE",
              "This was typed from Dakyns' series", "Text in brackets"]:
        assert w in words, w
    # nothing in front of Book I may be narrative: every <p>/<pre> must be known front matter
    for f in front:
        for p in ([f] if local(f) in ("p", "pre") else []) + f.xpath(".//h:p|.//h:pre", namespaces={"h": XHTML}):
            t = text(p)
            assert (not t or p.get("class") == "toc"
                    or t.startswith(("This was typed from", "Text in brackets", "Dedicated To",
                                     "Xenophon the Athenian was born", "Work Number of books"))
                    or p.xpath("ancestor::*[@id='pg-header']")), t[:80]
    for f in front:
        remove(f)
    opening = make("p", OPENING, id="pgepubid00003")
    h1.addprevious(opening)
    remove(h1)
    b1 = opening.getnext()
    assert local(b1) == "p" and text(b1) == "BOOK I", text(b1)
    rep(b1, r"BOOK I\b", "Book I")

    # ---- footnotes -------------------------------------------------------------------------
    notes = 0
    for k in "01234":
        for pre in P[k].xpath("//h:pre"):
            raw = "".join(pre.itertext())
            if NOTE.match(raw):
                assert len(pre) == 0, "markup inside a note"
                remove(pre)
                notes += 1
    assert notes == 120, notes

    # notes sharing a <pre> with the text
    wind = [x for x in P["2"].xpath("//h:pre") if text(x).startswith("\"'When the North wind doth blow")]
    assert len(wind) == 1 and len(wind[0]) == 0
    new, k = re.subn(r"\s*\(1\)\.'\n\n \(1\) Whether this was a local saying.*\Z", ".'\n", wind[0].text, flags=re.S)
    assert k == 1
    wind[0].text = new
    cross = [x for x in P["3"].xpath("//h:pre") if text(x).startswith("Crossing over in the direction")]
    assert len(cross) == 1 and len(cross[0]) == 0
    new, k = re.subn(r"\n\n \(1\) See above re previous Teres\..*\Z", "\n", cross[0].text, flags=re.S)
    assert k == 1
    cross[0].text = new

    # note (4) of Book VII ch. IV runs on into three <p>s
    greek = [x for x in P["3"].xpath("//h:p") if text(x).startswith('"{trakheia pontou')]
    assert len(greek) == 1
    g2 = greek[0].getnext()
    g3 = g2.getnext()
    assert text(g2).startswith('"The rugged Salmudesian jaw of the Black Sea'), text(g2)
    assert text(g3) == ('But the poet is at fault in his geography, since he connects '
                        '"the Salmydesian jaw" with the Thermodon.'), text(g3)
    for el in (greek[0], g2, g3):
        remove(el)

    # doubtful words in parentheses (Book VII ch. II), before the markers go
    rep(P["3"].body(), r"others \(actually gave\s+away their arms, some here, some there, and \(1\)\) became",
        "others actually gave away their arms, some here, some there, and became")

    # markers
    total = 0
    for k in "01234":
        body = P[k].body()
        total += sub(body, MARK, "")
        left = re.findall(r"\(\s*\d[^)]*\)", text(body))
        assert not left, (k, left[:5])
        assert "{" not in text(body) and "}" not in text(body), k
    assert total == 156, total   # 155 in <p>s (one more went with the doubtful words), 1 in Book VII ch. V's <pre>

    # ---- ancient Book summaries: drop the parentheses ---------------------------------------
    summ = 0
    for k in "0123":
        for pre in P[k].xpath("//h:pre"):
            t = text(pre)
            if t.startswith("(In the"):
                assert len(pre) == 0 and t.endswith(")"), t[-40:]
                pre.text, n = re.subn(r"\A(\s*)\((In the .*)\)(\s*)\Z", r"\1\2\3", pre.text, flags=re.S)
                assert n == 1
                summ += 1
    assert summ == 5, summ

    # ---- all-caps inscription, typing errors -------------------------------------------------
    rep(P["2"].body(), INSCRIPTION_SRC, INSCRIPTION)
    for k, pat, new, n in OCR:
        rep(P[k].body(), pat.replace(" ", r"\s+"), new, n)

    # ---- headings in the text, and the chapter list ----------------------------------------
    toc = {"pgepubid00000": None, "pgepubid00001": None, "pgepubid00002": None}
    heads = [h for k in "01234" for h in P[k].xpath("//h:h2[starts-with(@id,'pgepubid')]")]
    bk, ch, first = "I", 0, "pgepubid00003"
    seen = {"I": 0}
    for h in heads:
        t = text(h)
        m = re.fullmatch(r"BOOK ([IVX]+)", t)
        if m:
            assert seen[bk] == CHAPTERS[bk], (bk, seen[bk])
            bk, ch = m.group(1), 0
            seen[bk] = 0
            set_text(h, f"Book {bk}")
            first = h.get("id")      # the Book heading starts chapter I
            continue
        r = t.rstrip(".")
        assert r == ROMAN[ch], (bk, t, ROMAN[ch])
        set_text(h, f"Chapter {r}")
        ch += 1
        seen[bk] = ch
        if first:
            toc[first] = f"Book {bk}, Chapter I"
            if first != h.get("id"):
                toc[h.get("id")] = None
            first = None
        else:
            toc[h.get("id")] = f"Book {bk}, Chapter {r}"
    assert seen == CHAPTERS, seen
    titles = [v for v in toc.values() if v]
    assert len(titles) == sum(CHAPTERS.values()) == 51, len(titles)

    done = set()

    def fn(src, title):
        frag = src.split("#")[-1]
        assert frag in toc, f"unexpected TOC entry {title!r} -> {src}"
        done.add(frag)
        return toc[frag]
    book._edit_toc(fn)
    assert done == set(toc), set(toc) - done
