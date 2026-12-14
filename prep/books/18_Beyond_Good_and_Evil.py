"""Beyond Good and Evil — Friedrich Nietzsche, tr. Helen Zimmern; closing poem "From the Heights"
tr. L. A. Magnus (Project Gutenberg #4363).

What this does (see POLICY.md):
  * Opening: deletes the PG header, the title lines (title, "By Friedrich Nietzsche",
    "Translated by Helen Zimmern"), the transcriber's note (which only explains that italics were
    set in capitals and footnotes put in brackets) and the Contents table, and puts one clean
    opening paragraph at the top of the Preface. The author's Preface is kept.
  * Drops the PG licence page (h-3) and the end-of-book "Transcriber's Notes" box (cover art).
  * Footnotes: the 7 bracketed translator's/editor's footnotes printed inline ([Footnote: Like the
    river Ganges: presto.] x3 in section 27, Schopenhauer page reference in 186, Schiller in 229,
    Horace in 264, Goethe in 286) are deleted.
  * Greek: "[Greek words inserted here.]" (section 190) is replaced by the transliterated Greek
    Nietzsche wrote there, "prosthe Platon opithen te Platon messe te Chimaira"; "[GREEK INSERTED
    HERE]" (section 274), glossed "the right time", becomes "kairos".
  * All-caps: the e-text sets Nietzsche's italics (emphasis, foreign phrases, section captions) in
    capitals. Every run of all-caps words in the text is put in lower case, with a capital kept at
    the start of a sentence or quotation, for "I", and for proper names (Kant, Plato, England,
    Europe, Rome, Dionysus, Bizet, Manfred, Locke, Paris, the Bible, "Will to Power"...). The
    section captions become sentence case ("The sage as astronomer.—").
  * Missing punctuation (full stops and dashes lost in the e-text, so sentences run together, e.g.
    "a definite mode of life For example") restored in 38 places; listed in PUNCT below.
    Also "L'EFFET C'EST MOI. what happens" -> "... What happens" and the caption "OUR Virtues?"
    put wholly in capitals so that it is lowered like the other captions ("Our virtues?—").
  * Typing errors: "tides of lustre" -> "titles", "liben pensatori" -> "liberi pensatori",
    "mulierel" -> "muliere", "SACRIFIZIA DELL' INTELLETO" -> "sacrifizio dell' intelletto" (as
    elsewhere in the book), "IPSISIMOSITY" -> "ipsissimosity", "AERE PERENNUS" -> "aere perennius",
    "'Thing-in-itself" gets its closing quote, "Or—or—-" and "I pray thee—-" lose the
    stray hyphen, "bedecked oftentimes' How" -> "oftentimes! How".
    "Sacchetti, Nov. 86." -> "Sacchetti, Novella 86." (so the voice does not say "November");
    "Sils Maria Upper Engadine, JUNE, 1885." -> "Sils Maria, Upper Engadine, June 1885."
  * From the Heights: drops the "By F W Nietzsche" line; keeps "Translated by L. A. Magnus." as a
    short line under the title; the <pre> poem becomes one paragraph per stanza (as the book's other
    verse is read), without the stanza numbers 1.-15., which are not in Nietzsche's text.
  * Chapter titles: Preface, Chapter I: Prejudices of Philosophers ... Chapter IX: What Is Noble?,
    From the Heights.
  Kept on purpose: Nietzsche's own section numbers 1-296 (with 65A, 73A, 237A); his own citations
  ("page 136 of the Grundprobleme der Ethik", "Sacchetti"); the translator's short glosses that
  render a word of the author's in parentheses ("By means of a means (faculty)", "ARMBRUST
  (cross-bow)", "(goosefeet)").
"""
import re
from lxml import etree
from epubtools import XHTML, local, remove, set_text, sub, text, titlecase

OPENING = "Beyond Good and Evil. By Friedrich Nietzsche. Translated by Helen Zimmern."
PAGE = "4363-h-{}.htm"
ROMAN = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX"]
CHAPTERS = ["PREJUDICES OF PHILOSOPHERS", "THE FREE SPIRIT", "THE RELIGIOUS MOOD",
            "APOPHTHEGMS AND INTERLUDES", "THE NATURAL HISTORY OF MORALS", "WE SCHOLARS",
            "OUR VIRTUES", "PEOPLES AND COUNTRIES", "WHAT IS NOBLE?"]

# Inline footnotes: (regex, replacement), each matching exactly once in the book.
FOOTNOTES = [
    (r"gangasrotogati \[Footnote: Like the river Ganges: presto\.\]\s+among", "gangasrotogati among"),
    (r"kurmagati \[Footnote: Like the tortoise: lento\.\],", "kurmagati,"),
    (r"mandeikagati \[Footnote: Like the frog: staccato\.\]\s+\(I do", "mandeikagati (I do"),
    (r"Ethik\),\s+\[Footnote: Pages 54-55 of Schopenhauer's Basis of Morality,\s+translated by"
          r"\s+Arthur B\. Bullock, M\.A\. \(1903\)\.\]\s+\"the axiom", 'Ethik), "the axiom'),
    (r"sentiment\" \[FOOTNOTE:\s+An expression from Schiller's William Tell, Act IV, Scene 3\.\]\s+to drink",
          'sentiment" to drink'),
    (r"USQUE RECURRET\. \[FOOTNOTE:\s+Horace's \"Epistles,\" I\. x\. 24\.\]", "USQUE RECURRET."),
    (r"exalted\.\" \[FOOTNOTE:\s+Goethe's \"Faust,\" Part II, Act V\. The words of Dr\.\s+Marianus\.\]—But",
          'exalted."—But'),
    # Greek placeholders
    (r"if not—\[Greek words inserted here\.\]",
          "if not—prosthe Platon opithen te Platon messe te Chimaira."),
    (r"over the \[GREEK INSERTED HERE\],", "over the kairos,"),
]

# Lost punctuation and typing errors, fixed before the all-caps pass (so patterns use the source
# capitals): (regex, replacement), each matching exactly once in the book.
PUNCT = [
    (r"mode of life For example", "mode of life. For example"),
    (r"\"the heart\" against it even a doctrine", '"the heart" against it: even a doctrine'),
    (r"less valuable than \"truth\" such", 'less valuable than "truth"—such'),
    (r"'Thing-in-itself—THERE", "'Thing-in-itself'—THERE"),
    (r"ancient values—It was", "ancient values.—It was"),
    (r"\"Salvation Army\"—If it be", '"Salvation Army."—If it be'),
    (r"once before But people", "once before. But people"),
    (r"concern us—What did", "concern us.—What did"),
    (r"INSTINCT—When the house", "INSTINCT.—When the house"),
    (r"even the dinner—Yes", "even the dinner.—Yes"),
    (r"FETTERED HEART, FREE SPIRIT—When", "FETTERED HEART, FREE SPIRIT.—When"),
    (r"THE DISAPPOINTED ONE SPEAKS—\"I", 'THE DISAPPOINTED ONE SPEAKS.—"I'),
    (r"Or—or—-\"", 'Or—or—"'),
    (r"I pray thee—-\"", 'I pray thee—"'),
    (r"bedecked oftentimes' How", "bedecked oftentimes! How"),
    (r"Sacchetti, Nov\. 86\.", "Sacchetti, Novella 86."),
    (r"unlawful What is essential", "unlawful. What is essential"),
    (r"L'EFFET C'EST MOI\. what happens", "L'EFFET C'EST MOI. What happens"),
    (r"philosophy After all", "philosophy. After all"),
    (r"scorn and pity Philosophy", "scorn and pity. Philosophy"),
    (r"every bent bow To relax", "every bent bow. To relax"),
    (r"more powerful He is", "more powerful. He is"),
    (r"surface and film Whatever", "surface and film. Whatever"),
    (r"forms and events He calls", "forms and events. He calls"),
    (r"and negligent Perhaps", "and negligent. Perhaps"),
    (r"help himself He does", "help himself. He does"),
    (r"in their dreams Our", "in their dreams. Our"),
    (r"Western culture It is", "Western culture. It is"),
    (r"historical distrust Owing", "historical distrust. Owing"),
    (r"decidedly prominent whether, for instance", "decidedly prominent—whether, for instance"),
    (r"heart bleeds They will", "heart bleeds. They will"),
    (r"his responsibility Nowadays", "his responsibility. Nowadays"),
    (r"selfishness In the time", "selfishness. In the time"),
    (r"the skeptic I mean", "the skeptic: I mean"),
    (r"European disease—The disease", "European disease.—The disease"),
    (r"while it delights—What\?", "while it delights.—What?"),
    (r"OUR Virtues\?", "OUR VIRTUES?"),
    (r"at breakfast I do not", "at breakfast. I do not"),
    (r"IPSISIMOSITY", "IPSISSIMOSITY"),
    (r"SACRIFIZIA DELL' INTELLETO", "SACRIFIZIO DELL' INTELLETTO"),
    (r"mulier taceat de mulierel\.", "mulier taceat de muliere."),
    (r"\"liben pensatori\" \"free-thinkers,\"", '"liberi pensatori," "free-thinkers,"'),
    (r"when he saw Goethe it reveals", "when he saw Goethe: it reveals"),
    (r"the \"German spirit\" \"VOILA UN HOMME!\"", 'the "German spirit." "VOILA UN HOMME!"'),
    (r"nobility do It stands", "nobility do. It stands"),
    (r"classic reputation But here", "classic reputation. But here"),
    (r"AERE PERENNUS, as the Jews are such", "AERE PERENNIUS, as the Jews are: such"),
    (r"each other it will have to be", "each other—it will have to be"),
    (r"the Will to Life—Granting", "the Will to Life.—Granting"),
    (r"ceremonious tides of lustre", "ceremonious titles of lustre"),
]

# Proper names that stay capitalised when an all-caps run is lowered (per word part).
PROPER = {w.lower(): w for w in (
    "Kant Plato England English German France Dionysus Bible Bizet Manfred Rome Europe European "
    "Europeans God Christianity Platonism Orientals Locke Paris French Romanticism Tartuffism "
    "June Tiusche Volk Armbrust Pococurante South Olympian Christian Catholic").split()}
# Runs after an opening quote that are not the start of a quoted sentence.
NO_CAP_AFTER_QUOTE = {"GAI SABER", "PEOPLE", "BIG", "FROM", "TOWARDS", "TOWARDS WHICH", "AWAY FROM WHICH",
                      "MERELY", "NOT", "EVIL", "YOU", "NITIMUR IN VETITUM", "SIAO-SIN"}
# A run of all-caps words: the first has two or more capitals ("WHAT", "C'EST"); the following
# words may be single letters ("I", "A") and are joined by spaces, commas or dashes.
WORD = r"[A-Z]+(?:'[A-Z]+)*"
RUN = re.compile(rf"\b(?:[A-Z]{{2,}}(?:'[A-Z]+)*|[A-Z]'[A-Z]+(?:'[A-Z]+)*)\b(?:[\s,\-—]+\b{WORD}\b)*")
CAPS_LOG = []          # (old, new) for review


def rep(page, pattern, repl, n=1, flags=0):
    """Regex replacement inside one page's body that must hit exactly n times."""
    k = sub(page.body(), pattern, repl, flags)
    assert k == n, f"{page.name}: {pattern!r} matched {k} times, expected {n}"


def rep_book(pages, pattern, repl, n=1):
    """Regex replacement over all text pages that must hit exactly n times in total.
    A space in the pattern matches any whitespace (the XHTML wraps lines)."""
    pattern = pattern.replace(" ", r"\s+")
    k = sum(sub(p.body(), pattern, repl) for p in pages)
    assert k == n, f"{pattern!r} matched {k} times, expected {n}"


def one(page, q):
    hits = page.xpath(q)
    assert len(hits) == 1, f"{page.name}: {q} matched {len(hits)}"
    return hits[0]


def lower_run(run, prefix):
    """Sentence-case one all-caps run, given the paragraph text before it."""
    def word(m):
        w = m.group(0)
        if w == "I":
            return w
        return PROPER.get(w.lower(), w.lower())
    new = re.sub(r"[A-Za-z]+", word, run)
    new = re.sub(r"will to power", "Will to Power", new)
    p = prefix.rstrip()
    start = (not p or re.search(r"[.!?](?:—)?$", p) is not None
             or (prefix.endswith('"') and re.sub(r"\s+", " ", run) not in NO_CAP_AFTER_QUOTE))
    if start:
        new = new[0].upper() + new[1:]
    return new


def lower_caps(el):
    """Lower every all-caps run in a paragraph-like element; returns the number of runs."""
    order = []          # text slots in reading order

    def walk(n):
        order.append((n, "text"))
        for c in n:
            if isinstance(c.tag, str):
                walk(c)
                order.append((c, "tail"))
    walk(el)
    prefix, count = "", 0
    for node, attr in order:
        s = getattr(node, attr)
        if not s:
            continue
        out, last = [], 0
        for m in RUN.finditer(s):
            old = m.group(0)
            new = lower_run(old, prefix + s[:m.start()])
            out.append(s[last:m.start()] + new)
            last = m.end()
            count += 1
            CAPS_LOG.append((old, new))
        out.append(s[last:])
        new_s = "".join(out)
        setattr(node, attr, new_s)
        prefix += new_s
    return count


def fix(book):
    P = {k: book.page(PAGE.format(k)) for k in "0123"}

    # ---- PG licence page and end box --------------------------------------------------------
    assert P["3"].xpath("//h:footer[@id='pg-footer']"), "h-3 is not the PG footer"
    book.drop_page(PAGE.format(3))
    box = [d for d in P["2"].xpath("//h:div[h:div/h:b]") if text(d).startswith("Transcriber’s Notes")]
    assert len(box) == 1 and "cover art" in text(box[0]), [text(b) for b in box]
    remove(box[0])

    # ---- opening: header, title lines, transcriber's note, contents -------------------------
    p0 = P["0"]
    body0 = p0.body()
    pref = one(p0, "//h:h2[@id='pgepubid00003']")
    assert text(pref) == "PREFACE" and pref.getparent() is body0
    front = list(pref.itersiblings(preceding=True))
    ids = {e.get("id") for f in front for e in f.iter() if isinstance(e.tag, str)}
    for want in ("pg-header", "pgepubid00000", "pgepubid00001", "pgepubid00002"):
        assert want in ids, want
    note = one(p0, "//h:div[@class='mynote']")
    assert "Italics in the original book are capitalized" in text(note)
    for el in front:
        remove(el)
    body0.text = "\n"
    opening = etree.Element(f"{{{XHTML}}}p")
    opening.text = OPENING
    opening.tail = "\n"
    pref.addprevious(opening)
    opening.set("id", "pgepubid00003")      # the TOC entry now starts at the opening paragraph
    del pref.attrib["id"]
    set_text(pref, "Preface")

    # ---- chapter headings -------------------------------------------------------------------
    titles = {}
    for i, name in enumerate(CHAPTERS):
        old = f"CHAPTER {ROMAN[i]}. {name}"
        new = f"Chapter {ROMAN[i]}: {titlecase(name)}"
        hs = [h for k in "012" for h in P[k].xpath("//h:h2") if text(h) == old]
        assert len(hs) == 1, old
        set_text(hs[0], new)
        titles[old] = new

    # ---- footnotes, Greek, punctuation, typing errors ---------------------------------------
    text_pages = [P[k] for k in "012"]
    for pat, new in FOOTNOTES:
        rep_book(text_pages, pat, new)
    for k in "012":
        assert not re.search(r"\[|\]", text(P[k].body())), f"{P[k].name}: bracket left"
    for pat, new in PUNCT:
        rep_book(text_pages, pat, new)
    rep(p0, r"Sils Maria Upper Engadine, JUNE, 1885\.", "Sils Maria, Upper Engadine, June 1885.")

    # ---- From the Heights -------------------------------------------------------------------
    p2 = P["2"]
    h = one(p2, "//h:h2[@id='pgepubid00013']")
    assert text(h) == "FROM THE HEIGHTS"
    set_text(h, "From the Heights")
    by = h.getnext()
    assert local(by) == "h3" and text(by) == "By F W Nietzsche"
    remove(by)
    tr = h.getnext()
    assert local(tr) == "h4" and text(tr) == "Translated by L. A. Magnus"
    del tr.attrib["id"]                      # its TOC entry is removed below
    tr.tag = f"{{{XHTML}}}p"
    set_text(tr, "Translated by L. A. Magnus.")
    pre = tr.getnext()
    assert local(pre) == "pre"
    stanzas = re.split(r"\n\s*(\d+)\.\s*\n", "\n" + pre.text)
    assert stanzas[0].strip() == "" and stanzas[1::2] == [str(i) for i in range(1, 16)], stanzas[1::2]
    stanzas = stanzas[2::2]
    assert stanzas[0].strip().startswith("MIDDAY of Life!")
    stanzas[0] = stanzas[0].replace("MIDDAY of Life!", "Midday of Life!", 1)
    parent = pre.getparent()
    idx = parent.index(pre)
    for j, st in enumerate(stanzas):
        lines = [ln.strip() for ln in st.strip().split("\n") if ln.strip()]
        assert len(lines) == 5, lines
        p = etree.Element(f"{{{XHTML}}}p")
        p.text = "\n".join(lines)
        p.tail = "\n"
        parent.insert(idx + j, p)
    pre.tail = None
    parent.remove(pre)

    # ---- all-caps runs -> sentence case -----------------------------------------------------
    n = 0
    for k in "012":
        for el in P[k].body().iter(f"{{{XHTML}}}p", f"{{{XHTML}}}pre"):
            n += lower_caps(el)
    assert n == 901, n
    for k in "012":
        left = [m.group(0) for m in RUN.finditer(text(P[k].body()))
                if m.group(0) not in ROMAN and not re.fullmatch(r"CHAPTER [IVX]+", m.group(0))]
        assert not left, (P[k].name, left)

    # ---- table of contents ------------------------------------------------------------------
    titles.update({"BEYOND GOOD AND EVIL": None, "Translated by Helen Zimmern": None,
                   "Contents": None, "PREFACE": "Preface", "FROM THE HEIGHTS": "From the Heights",
                   "Translated by L. A. Magnus": None})
    seen = set()

    def retitle(t):
        if t in titles:
            seen.add(t)
            return titles[t]
        assert "GUTENBERG" in t.upper(), f"unexpected TOC entry {t!r}"
        return t
    book.retitle(retitle)
    assert seen == set(titles), set(titles) - seen
