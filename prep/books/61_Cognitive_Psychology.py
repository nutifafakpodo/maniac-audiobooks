"""Cognitive Psychology — Mehgan Andrade and Neil Walker, College of the Canyons
(LibreTexts, CC BY 4.0) — cleaning rules.

A compiled open textbook (LibreTexts/Pressbooks/Noba/Lumen sources), 12 chapters.

Removed (apparatus):
- title.xhtml (title, authors, college, CC BY licence paragraph) and references.xhtml
  (a list of source web addresses); one opening paragraph is inserted instead.
- All 145 <figure> elements (caption-only; the images are not in the EPUB), the
  "Thumbnail:" credit paragraphs, and stray figure legends left inside running text
  ("Figure 4, Deductive and inductive reasoning", "Clockwise from left: The frontal lobe
  is in blue…", "Simon Reinhard’s ability to memorize huge numbers of digits.").
- Tables: the schools-of-psychology, CNS/PNS, ch5 table 3, problem-solving strategies,
  three ch8 brain-region tables and the ch12 table are dropped; the Baddeley component
  table and the War of the Ghosts table are unwrapped into paragraphs.
- 66 study-aid boxes by heading (Learning Objectives, Link to Learning, Interactive
  Element, Glossary, Vocabulary, Key Terms, TERMS, Self Check Questions, Answers, Outside
  Resources, Discussion Questions, THINK IT OVER, MEMORY TESTS, Exercises, Scientific
  Psychology Blogs, Try it Now), 7 "Key Terms" lists and the "Key Points" labels.
- The Nobel Prize web-site paragraphs (ch2), "Criteria for Automaticity:" (an orphan
  label, ch11), "The table below (Figure 6) summarizes…" and its heading "Induction vs.
  deduction" (ch8; the table is missing),
  "Click here to watch a short video…", "(from www.Statisticbrain.com)", a Noba URL,
  "As [link] shows,", "Interactive Element" glued to a paragraph end.
- Footnote/link markers: 30 bracketed [n], bold "17)"/"18)", "Melton 8)",
  "Shiffrni 9)", the ch12 journal reference numbers (deficits4, population7, CFMT17,
  CFPT<sup>18</sup>, also33,34, manner15, refs39,40, difficulties33), the reference
  appended to the War of the Ghosts, and 15 parenthetical "(Figure n)"/"(Table n)".
- Section 2.4 repeated the whole of section 2.5 under an h3; that copy is removed.
  The heading "Limbic system, brain stem, and spinal cord" (its section held only a
  figure) and the h2s "8.3: Propositional Reasoning" and "10.8: McGurk Effect…" (their
  sections held only video boxes) are removed.

Repaired:
- 27 paragraphs split mid-sentence are rejoined (JOINS).
- Headings run into paragraphs are split out (SPLIT_HEAD, "Self-Reference Effect",
  "Amnesia from Brain / Damage …").
- Headings put in title case and punctuated (HEADINGS); all-caps emphasis lowered.
- OCR and typing errors (TEXT): solely, Prejudice, milliseconds, whether, Shiffrin, to,
  actual, "(1904–1990)", "the the", backticks as apostrophes, "\&", run-together words,
  hyphens left from line breaks, hyphens used as dashes, lowercase list starts.
- The ch5 peg-word list gets back its numbers 1–10 (they were the list numbering).
- Venn-diagram set notation in 8.4 is written out (union, intersect, complement).

Kept: in-text author–year citations, Key Takeaways summaries, Summary sections, the
Dig Deeper / Everyday Connections / case-study boxes, section numbers ("5.6: …"), and
references in running text to figures ("As you can see in Figure 15").
"""
import re
from lxml import etree
from epubtools import XHTML, local, remove, unwrap, set_text, sub, text, titlecase

OPENING = "Cognitive Psychology. By Mehgan Andrade and Neil Walker, College of the Canyons."
H = "{%s}" % XHTML

BOX_HEADINGS = {
    "Learning Objectives", "Link to Learning", "Interactive Element", "Glossary", "GLOSSARY",
    "Vocabulary", "Key Terms", "TERMS", "Self Check Questions", "Answers", "Outside Resources",
    "Discussion Questions", "THINK IT OVER", "MEMORY TESTS", "Exercises", "Scientific Psychology Blogs",
    "Try it Now",
}
N_BOXES = 66
N_FIGURES = 145

# (chapter, start of paragraph) -> deleted
DROP_P = [
    (1, "Thumbnail: William James, shown here in a self-portrait"),
    (3, "Thumbnail: A model of the scientific research process"),
    (4, "Thumbnail: Macro photography of elephant."),
    (5, "Thumbnail: Working memory. (Pixabay License"),
    (6, "Thumbnail: How To Solve A Rubik’s Cube"),
    (9, "Thumnbail: Man at the Crossroads."),
    (12, "Thumbnail: Choices, choices."),
    (2, "=Visit the Nobel Prize web site to play an interactive game that demonstrates the use of this technology and compares it with other types of imaging technologies."),
    (2, "Visit the Nobel Prize web site to play an interactive game that demonstrates the use of this technology and compares it with other types of imaging technologies. Also,"),
    (11, "Criteria for Automaticity:"),
    (8, "The table below (Figure 6) summarizes the most prevalent properties"),
]

# (chapter, table index, action)  action: "drop" or "unwrap"
TABLES = [(1, 0, "drop"), (2, 0, "drop"), (5, 0, "unwrap"), (5, 1, "unwrap"), (5, 2, "drop"),
          (6, 0, "drop"), (8, 0, "drop"), (8, 1, "drop"), (8, 2, "drop"), (12, 0, "drop")]

# paragraphs split mid-sentence: (chapter, end of first part, start of second part)
JOINS = [
    (1, "feature snow as part", "of the setting"),
    (1, "information you receive from", "the world around you"),
    (1, "always produced the same", "experience in the subject"),
    (1, "interested in the operation of", "the whole mind"),
    (1, "a time when we", "were a kid"),
    (2, "The subject has been instructed", "to push a button"),
    (2, "no activity in her", "cerebral cortex"),
    (2, "adjacent to the upper body", "fibers."),
    (3, "people with doctoral degrees", "(usually the doctor"),
    (3, "in the first place.) Science", "grew out of"),
    (4, "People with damage to the", "hippocampus may still"),
    (4, "capable of holding information for", "seconds at most"),
    (4, "two types of errors can also", "occur."),
    (4, "Sensory information", "about sights"),
    (4, "assumed to be factual", "because it"),
    (4, "highly-readable article,", "Miller considers"),
    (4, "average human mind, they", "have"),
    (4, "within three years, but", "that after that time"),
    (5, "planning and decision-making,", "sequencing, updating"),
    (5, "and an articulatory", "processor which"),
    (5, "people he had met", "after his surgery"),
    (5, "one-way glass (Wells,", "Memon, & Penrod"),
    (5, "in a sequential fashion", "(see Technical Working Group"),
    (5, "the difference between a", "fender-bender"),
    (5, "correct order of the", "planets:"),
    (6, "professors used their deep", "structure (the general"),
    (6, "confronted with a problem", "and given certain objects"),
]

# (pattern, replacement, expected count over all chapters) on text nodes; spaces in patterns match any whitespace
TEXT = [
    # list items and paragraphs that begin in lower case
    (r"^cognition is the set", "Cognition is the set", 1),
    (r"^cognitive processes can", "Cognitive processes can", 1),
    (r"^memory refers to the mental", "Memory refers to the mental", 1),
    (r"^distal stimuli$", "Distal stimuli", 1),
    (r"^proximal stimuli$", "Proximal stimuli", 1),
    (r"Tulving writes,$", "Tulving writes:", 1),
    (r"^the outstanding fact about K", "The outstanding fact about K", 1),
    # footnote and reference markers
    (r"our own language \[5\] \[6\] For instance", "our own language. For instance", 1),
    (r"\s?\[\d{1,2}\]", "", 30),
    (r"^1[78]\) $", " ", 2),                # bold note numbers after "speed." and "reproductions."
    (r"^8\) argued", "argued", 1),           # after "Arthur Melton"
    (r"^Richard Shiffrni $", "Richard Shiffrin", 1),
    (r"^9\)\. Their", ". Their", 1),
    (r"deficits4,", "deficits,", 1),
    (r"population7 and", "population and", 1),
    (r"\(CFMT17\)", "(CFMT)", 1),
    (r"\(see also33,34\)", "", 1),
    (r"manner15\.", "manner.", 1),
    (r" \(e\.g\. refs39,40\)", "", 1),
    (r"difficulties33\.", "difficulties.", 1),
    (r"As \[link\] shows, our perception", "Our perception", 1),
    (r"Memory Biases\(http://noba\.to/uy49tm37\)", "Memory Biases", 1),
    (r" \(from $", "", 1),
    (r"^www\.Statisticbrain\.com\)\.$", ".", 1),
    (r" Click here to watch a short video explaining his condition\.", "", 1),
    (r"on record\.Interactive Element", "on record.", 1),
    (r"Figure 4, Deductive and inductive reasoning ", "", 1),
    (r" Clockwise from left: The frontal lobe is in blue, the parietal lobe in yellow, the occipital lobe in red, and the temporal lobe in green\.", "", 1),
    (r"Simon Reinhard’s ability to memorize huge numbers of digits\. ", "", 1),
    (r"as described in table below\.", "as described below.", 1),
    # references to figures and tables that are not in the audiobook
    (r" ?\((?:Figure|Table) \d+\)", "", 15),
    (r"\(Figure 3, (yellow|green) cards\)", r"(\1 cards)", 2),
    # spelling and OCR
    (r"B\.F\. Skinner \(1904-199 expanded", "B.F. Skinner (1904–1990) expanded", 1),
    (r"\bsoley\b", "solely", 1),
    (r"Preiudice", "Prejudice", 1),
    (r"\bIts also processes", "It also processes", 1),
    (r"miliseconds", "milliseconds", 1),
    (r"was weather human memory", "was whether the human memory", 1),
    (r"vital t0 memory", "vital to memory", 1),
    (r"atcual", "actual", 1),
    (r"All crows Knut and hson that all crows on earth are black\.", "All crows Knut and his wife have ever seen are black.", 1),
    (r"These illustration show called $", "These illustrations are called ", 1),
    (r"`", "’", 11),
    (r"\\&", "&", 4),
    # words run together
    (r"isapparently", "is apparently", 1),
    (r"problemand", "problem and", 1),
    (r"tochoose", "to choose", 1),
    (r"tosolve", "to solve", 1),
    (r"samerace", "same-race", 1),
    (r"Memoryretrieval", "Memory retrieval", 1),
    (r"eventsthrough", "events through", 1),
    (r"formthat", "form that", 1),
    (r"wordfrom", "word from", 1),
    (r"beforethe", "before the", 1),
    (r"\blongterm\b", "long-term", 2),
    (r"thatsubjects", "that subjects", 1),
    (r"another,and", "another, and", 1),
    (r"leadingquestions", "leading questions", 1),
    (r"apoint", "a point", 1),
    (r"^\(Guilford, 1967\)", " (Guilford, 1967)", 1),
    (r"^mission to the moon", " mission to the moon", 1),
    (r"90%believe", "90% believe", 1),
    (r"subconscious\)and", "subconscious) and", 1),
    (r"Theory\.Although", "Theory. Although", 1),
    (r"„Towers of Hanoi“", "“Towers of Hanoi.”", 1),
    # hyphens left from line breaks, and dashes typed as hyphens
    (r"\b(short|long|post|other|well|ill|war|two|stimulus|self|real|pre|pop|non|modern|meta|memory|less|four|fading|cork|brain|re)- (term|central|race|defined|party|dimensional|response|serving|reference|world|life|categorical|psychology|insight|day|analysis|enhancing|similar|legged|affect|board|damaged|incorporate)\b", r"\1-\2", 28),
    (r"day-to- day", "day-to-day", 1),
    (r"Deese- Roediger", "Deese-Roediger", 1),
    (r"high-information- content", "high-information-content", 1),
    (r"unexpected-and devastating- consequences", "unexpected—and devastating—consequences", 1),
    (r"factors - such as personality traits or one’s stress level- and", "factors—such as personality traits or one’s stress level—and", 1),
    (r"printed number or letter- is", "printed number or letter—is", 1),
    (r"involve- when examined in detail- a big", "involve—when examined in detail—a big", 1),
    # capitals used for emphasis
    (r"but BEFORE the food", "but before the food", 1),
    (r"“ATTENTION! USE ONLY AS DIRECTED!”", "“Attention! Use only as directed!”", 1),
]

# paragraphs rewritten whole (formatting split them into many text nodes): (chapter, old text, new text)
REWRITE = [
    (5, "He was dead. (Bartlett, 1932)Bartlett, F. C. (1932). Remembering. Cambridge: Cambridge University Press.",
        "He was dead."),
    (10, "To understand what perception does, you must understand the difference between the the proximal (~approximate = close) stimulus and the distal(~ distant) stimulus or object.",
         "To understand what perception does, you must understand the difference between the proximal (close) stimulus and the distal (distant) stimulus or object."),
    # set notation in 8.4, written out for listening
    (8, "Create Venn diagrams to illustrate A ⋃ B, A ⋂ B, and Ac ⋂ B A ⋃ B contains all elements in either set.",
        "Create Venn diagrams to illustrate A union B, A intersect B, and A complement intersect B. A union B contains all elements in either set."),
    (8, "A ⋂ B contains only those elements in both sets – in the overlap of the circles.",
        "A intersect B contains only those elements in both sets – in the overlap of the circles."),
    (8, "Ac will contain all elements not in the set A. Ac ⋂ B will contain the elements in set B that are not in set A.",
        "A complement will contain all elements not in the set A. A complement intersect B will contain the elements in set B that are not in set A."),
    (8, "Use a Venn diagram to illustrate (H ⋂ F)c ⋂ W",
        "Use a Venn diagram to illustrate the complement of H intersect F, intersected with W."),
    (8, "We’ll start by identifying everything in the set H ⋂ F",
        "We’ll start by identifying everything in the set H intersect F."),
    (8, "Now, (H ⋂ F)c ⋂ W will contain everything not in the set identified above that is also in set W.",
        "Now, the complement of H intersect F, intersected with W, will contain everything not in the set identified above that is also in set W."),
    (8, "The elements in the outlined set are in sets H and F, but are not in set W. So we could represent this set as H ⋂ F ⋂ Wc",
        "The elements in the outlined set are in sets H and F, but are not in set W. So we could represent this set as H intersect F intersect W complement."),
]

# in-text headings: (chapter, old, new)
HEADINGS = [
    (1, "KEY TAKEAWAYS", "Key Takeaways"),
    (1, "1.2: Historical Roots- History of Cognition", "1.2: Historical Roots: History of Cognition"),
    (1, "What is the nature of thought/how is it organized?", "What Is the Nature of Thought, and How Is It Organized?"),
    (2, "THE CASE OF HENRY MOLAISON (H.M.)", "The Case of Henry Molaison (H. M.)"),
    (2, "WHAT DO YOU THINK?: BRAIN DEAD AND ON LIFE SUPPORT", "What Do You Think? Brain Dead and on Life Support"),
    (2, "2.7: Split-Brain Measures-severing the corpus callosum", "2.7: Split-Brain Measures: Severing the Corpus Callosum"),
    (4, "Methods of studying-whole report and partial report techniques:- Miller’s Magic Number",
        "Methods of Study: Whole Report and Partial Report Techniques, and Miller’s Magic Number"),
    (4, "4.8: William James- isolating Short-term and Long-term memory", "4.8: William James: Isolating Short-Term and Long-Term Memory"),
    (5, "Sir Frederick Bartlett’s studies", "Sir Frederic Bartlett’s Studies"),
    (5, "5.13: Cross –Race effect", "5.13: Cross-Race Effect"),
    (5, "Amnesia from Brain", "Amnesia from Brain Damage"),
    (6, "Common obstacles to solving problems", "Common Obstacles to Solving Problems"),
    (7, "7.1: Creativity - What Is It?", "7.1: Creativity: What Is It?"),
    (8, "8.2: Deductive Reasoning + Inductive Reasoning", "8.2: Deductive Reasoning and Inductive Reasoning"),
    (8, "Deductive Reasoning + Inductive Reasoning", "Deductive Reasoning and Inductive Reasoning"),
    (10, "10.4: Top-Down vs. Bottom-Up (Conceptually-driven vs. Data-driven processing)",
         "10.4: Top-Down versus Bottom-Up (Conceptually Driven versus Data-Driven Processing)"),
    (11, "DICHOTIC LISTENING STUDIES", "Dichotic Listening Studies"),
    (11, "MODELS OF SELECTIVE ATTENTION", "Models of Selective Attention"),
    (11, "TREISMAN’S ATTENUATION MODEL", "Treisman’s Attenuation Model"),
    (11, "LATE SELECTION MODELS", "Late Selection Models"),
    (11, "MULTIMODE MODEL", "Multimode Model"),
    (11, "DIVIDED ATTENTION TASKS", "Divided Attention Tasks"),
    (11, "DISTRACTED DRIVING", "Distracted Driving"),
]

# headings run into the start of their paragraph: (chapter, heading text)
SPLIT_HEAD = [
    (2, "Unique Functions of the Left and Right Hemispheres Using Split-Brain Patients"),
    (5, "Why Is Eyewitness Testimony an Important Area of Psychological Research?"),
    (6, "Well-defined Problems"),
    (6, "Ill-defined Problems"),
]


def ws(pattern):
    return pattern.replace(" ", r"\s+")


def only(seq, what):
    seq = list(seq)
    assert len(seq) == 1, f"{what}: found {len(seq)}"
    return seq[0]


def para(page, start, tag="p"):
    return only((p for p in page.all(tag) if text(p).startswith(start) and
                 (len(text(p)) > len(start) or text(p) == start)), f"{page.name} {start!r}")


def exact(page, t, tag="p"):
    return only((p for p in page.all(tag) if text(p) == t), f"{page.name} {t!r}")


def new_el(tag, s, tail="\n"):
    e = etree.Element(H + tag)
    e.text = s
    e.tail = tail
    return e


def remove_box(head):
    """Remove an apparatus heading and the paragraphs/lists that follow it in its container."""
    sib = head.getnext()
    while sib is not None and local(sib) in ("p", "ul", "ol", "table"):
        nxt = sib.getnext()
        remove(sib)
        sib = nxt
    remove(head)


def drop_empty_divs(page):
    again = True
    while again:
        again = False
        for d in page.all("div"):
            if not text(d):
                remove(d)
                again = True


def join(page, end, start):
    a = only((p for p in page.all("p") if text(p).endswith(end)), f"{page.name} join end {end!r}")
    b = a.getnext()
    assert b is not None and local(b) == "p" and text(b).startswith(start), (page.name, end, text(b)[:60] if b is not None else None)
    # append b's content to a
    last = a[-1] if len(a) else None
    lead = " " + (b.text or "").lstrip()
    if last is not None:
        last.tail = (last.tail or "").rstrip() + lead
    else:
        a.text = (a.text or "").rstrip() + lead
    for c in list(b):
        a.append(c)
    b.getparent().remove(b)


def fix(book):
    ch = {i: book.page(f"chapter{i:02d}.xhtml") for i in range(1, 13)}

    # ---------- Title page and references ----------
    tp = book.page("title.xhtml")
    assert [text(p) for p in tp.all("p")][:2] == ["Mehgan Andrade and Neil Walker", "College of the Canyons"]
    ref = book.page("references.xhtml")
    assert text(ref.body()).startswith("References (https://pressbooks.bccampus.ca/kpupsyc1100/")
    book.drop_page("title.xhtml")
    book.drop_page("references.xhtml")
    h1 = only(ch[1].all("h1"), "h1")
    h1.addprevious(new_el("p", OPENING))

    # ---------- Figures (captions only; the images are not in the EPUB) ----------
    n = 0
    for pg in ch.values():
        for f in pg.all("figure"):
            assert [local(k) for k in f if isinstance(k.tag, str)] == ["figcaption"]
            remove(f)
            n += 1
    assert n == N_FIGURES, n

    # ---------- Tables ----------
    tabs = {i: pg.all("table") for i, pg in ch.items()}
    for i, k, action in TABLES:
        tb = tabs[i][k]
        if action == "drop":
            remove(tb)
            continue
        cap = tb.xpath("./h:caption", namespaces={"h": XHTML})
        for c in cap:
            tb.remove(c)
        ps = tb.xpath(".//h:p", namespaces={"h": XHTML})
        for p in ps:
            p.tail = "\n"
            tb.addprevious(p)
        remove(tb)
    assert sum(len(pg.all("table")) for pg in ch.values()) == 0

    # ---------- Study-aid boxes ----------
    n = 0
    for pg in ch.values():
        for h in pg.xpath("//h:h3|//h:h4|//h:h5|//h:h6"):
            if text(h) in BOX_HEADINGS:
                remove_box(h)
                n += 1
    assert n == N_BOXES, n
    # "Key Terms" lists inside Key Takeaways boxes, and the "Key Points" label right under the heading
    n = 0
    for pg in ch.values():
        for p in pg.all("p"):
            if text(p) == "Key Terms":
                ul = p.getnext()
                assert local(ul) == "ul"
                remove(ul); remove(p)
                n += 1
            elif text(p) == "Key Points":
                prev = p.getprevious()
                assert prev is not None and text(prev).lower() == "key takeaways", text(prev) if prev is not None else None
                remove(p)
    assert n == 7, n

    for i, start in DROP_P:
        remove(exact(ch[i], start[1:]) if start.startswith("=") else para(ch[i], start))

    # 2.4 repeats the whole of section 2.5 under an h3 of the same name
    h = only((e for e in ch[2].all("h3") if text(e) == "Somatosensory and Motor Cortex"), "dup h3")
    d = h.getparent()
    assert local(d) == "div" and d.index(h) == 0
    remove(d)
    # a heading whose section held only a figure
    remove(only((e for e in ch[2].all("h4") if text(e) == "Limbic system, brain stem, and spinal cord"), "limbic h4"))

    # its only content was a pointer to a missing table (removed in DROP_P)
    h = only((e for e in ch[8].all("h5") if text(e) == "Induction vs. deduction"), "ind h5")
    assert h.getnext() is None, local(h.getnext())
    remove(h)

    for pg in ch.values():
        drop_empty_divs(pg)

    # section headings whose sections held only a video box
    for i, t in ((8, "8.3: Propositional Reasoning"), (10, "10.8: McGurk Effect-Bimodal Speech Perception")):
        h = only((e for e in ch[i].all("h2") if text(e) == t), t)
        nxt = h.getnext()
        assert nxt is None or local(nxt) in ("h1", "h2"), (t, local(nxt))
        remove(h)

    # ---------- Headings run into paragraphs ----------
    for i, head in SPLIT_HEAD:
        p = para(ch[i], head + " ")
        if len(p) and local(p[0]) in ("b", "strong") and text(p[0]) == head and not (p.text or "").strip():
            p.text = (p[0].tail or "").lstrip()
            p.remove(p[0])
        else:
            assert p.text.startswith(head + " "), head
            p.text = p.text[len(head) + 1:]
        p.addprevious(new_el("p", head))
    p = only((e for e in ch[5].all("p") if text(e).endswith(" other items. Self-Reference Effect")), "self-ref")
    assert len(p) == 0
    p.text = p.text[: -len(" Self-Reference Effect")]
    p.addnext(new_el("p", "Self-Reference Effect"))
    p = para(ch[5], "Damage Amnesia typically")
    assert len(p) == 0
    p.text = p.text[len("Damage "):]

    # peg-word list: the list numbering carried the numbers 1 to 10
    items = only((ol for ol in ch[5].all("ol") if text(ol).startswith("is a gun. 11 is penny-one")), "peg list")
    lis = [li for li in items if local(li) == "li"]
    assert len(lis) == 10
    for k, li in enumerate(lis, 1):
        assert li.text.startswith("is ") and f" {k + 10} is penny-" in li.text, li.text
        li.text = f"{k} {li.text}"
    items.tag = H + "ul"

    # footnote number set as a superscript
    sup = only(ch[12].all("sup"), "sup")
    assert text(sup) == "18"
    remove(sup)

    # ---------- Joins, text, headings ----------
    for i, end, start in JOINS:
        join(ch[i], end, start)
    bad = []
    for pat, rep, cnt in TEXT:
        got = sum(sub(pg.body(), ws(pat), rep) for pg in ch.values())
        if got != cnt:
            bad.append(f"{pat!r}: expected {cnt}, found {got}")
    assert not bad, "\n".join(bad)
    for i, old, new in REWRITE:
        set_text(exact(ch[i], old), new)
    for i, old, new in HEADINGS:
        h = only((e for e in ch[i].xpath("//h:h2|//h:h3|//h:h4|//h:h5|//h:h6|//h:p") if text(e) == old), f"ch{i} {old!r}")
        set_text(h, new)

    book.set_meta(title="Cognitive Psychology", author="Mehgan Andrade and Neil Walker")
