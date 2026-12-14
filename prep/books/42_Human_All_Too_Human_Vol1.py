"""Human, All-Too-Human: A Book for Free Spirits, Part I, Friedrich Nietzsche, tr. Helen Zimmern,
introduction by J. M. Kennedy (Levy edition, Complete Works vol. 6, T. N. Foulis 1909/1910;
Project Gutenberg #51935).

Spine: wrap0000 cover image, h-0 PG header + title pages + CONTENTS + Kennedy's Introduction +
Nietzsche's Preface + First and Second Divisions, h-1 Third/Fourth Divisions, h-2 Fifth to
Seventh, h-3 Eighth/Ninth, h-4 the end of the Ninth Division's footnotes + An Epode, h-5 PG licence.
Footnotes are div.footnote blocks at the end of each chunk, read where they fall.

What this does (see POLICY.md):
  * Front and back matter: deletes everything in h-0 before the Introduction heading: the PG
    header (title, licence paragraph, release data, "Produced by Marc D'Hooghe ... Hathi Trust",
    START OF THE PROJECT GUTENBERG EBOOK), the title page read line by line in capitals (HUMAN /
    ALL-TOO-HUMAN / A BOOK FOR FREE SPIRITS / PART I / By / FRIEDRICH NIETZSCHE / TRANSLATED BY /
    HELEN ZIMMERN / WITH INTRODUCTION BY / J. M. KENNEDY), the portrait, the series title "The
    Complete Works of Friedrich Nietzsche, The First Complete and Authorised English Translation,
    Edited by Dr Oscar Levy, Volume Six", the imprint "T.N. FOULIS, 13 & 15 FREDERICK STREET,
    EDINBURGH: AND LONDON, 1909" and the CONTENTS list. Drops spine page h-5 (PG licence).
    One opening paragraph is put before the Introduction heading and takes over its TOC anchor.
  * J. M. Kennedy's Introduction (about 1,300 words of prose about the book, Nietzsche's illness,
    Wagner, and whom the book is for) is kept, as POLICY says for readable introductions.
    Its page x is missing from the Gutenberg text: the sentence "Thus neither the form of this
    book ... nor the" ran straight into "treat all men as equals, and proclaim the establishment
    of equal rights:", so the narrator read nonsense. The missing page, about 510 words ("fact
    that the writer was in poor health ... should deter us from perusing it ... In aphorism 451,
    Nietzsche gives them a hint. The governing classes, says he, can, if they choose,"), is
    restored from two scans of the same 1909/1910 Foulis edition on archive.org
    (friedrich-nietzsche-complete-works-6 and dli.ministry.02968, which agree word for word), as
    the three paragraphs printed there. In that restored text "ottum" (OCR, both scans) is
    "otium", "viz." is written "namely," and "No. 434" "number 434", as the narrator would
    otherwise stop at the full stop. Kennedy's signature "J. M. KENNEDY." -> "J. M. Kennedy."
  * Footnotes: all 20 are Kennedy's: the page reference "Ecce Homo, p. 75." and 19 glosses signed
    "J.M.K." (English renderings of the German and Latin quoted by Nietzsche: Goethe, Horace's
    Odes, Hölderlin, "O si tacuisses", "Die Sterne, die begehrt man nicht"; "Dr. Paul Rée" twice;
    Schadenfreude; Gobineau; Disraeli; Bismarck; "Women never understand this." ...). Their text
    paragraphs are
    deleted (the empty page-number paragraphs and rules inside the div.footnote blocks stay), and
    so are the 20 [n] reference links and their empty FNanchor targets.
  * Half title: the "HUMAN, ALL-TOO-HUMAN." heading before the First Division (a repeat of the
    book title) is deleted, with its TOC entry.
  * Headings in normal case, one line each: "Introduction.", "Preface.", the nine division
    headings joined with their subtitles ("FIRST DIVISION." + "FIRST AND LAST THINGS." ->
    "First Division: First and Last Things." ... "Ninth Division: Man Alone by Himself."), and
    "An Epode: Among Friends." (heading + "AMONG FRIENDS."); the poem's credit line "(Translated by
    T. COMMON.)" -> "(Translated by T. Common.)". Preface dateline "NICE, Spring 1886." -> "Nice,
    Spring 1886.".
  * All-caps aphorism captions (6) in title case like the other 632: "TO WISH FOR REVENGE AND TO
    TAKE REVENGE" (60), "THE PAINFUL CONSEQUENCES OF RELIGION" (131), "WIT" (186), "LEARNING MANY
    LANGUAGES" (267), "Sancta Simplicitas OF VIRTUE" (67 -> "of Virtue"), "RATIONAL
    IRRATIONALITY" (386).
  * OCR and typing errors (each listed in FIXES, each asserted): "an cetema Veritas" -> "an aeterna
    veritas" (aphorism 2); "any one who rights with and conquers his disease" -> "fights"
    (Introduction); "virture" -> "virtue"; "martered father" -> "martyred father"; "offener" ->
    "oftener";
    "halfeducated" -> "half-educated"; stray "I"s from the scan: "pass over I it", "who are I not
    celebrated", "with him I when", "a good I joke", "we can I command", and caption 74 "I the
    Every-day Standard" -> "The Every-day Standard"; "come as, compensation" -> "come as
    compensation" (638); "the one' person says" -> "the one person" (374); lost punctuation:
    "forbidden to them Between" and "requirement Hunger" (131), "How could the ego act without
    ego A God" (133), "looked on coldly The perfected" (162), "build up its house These
    terrible" (246), "(Ehr-furcht) But love" (603), "his opinion of their opinion" (no full
    stop, 545 ending); "—-" -> "—" (2).
  * Greek: "a privilege and ἃδoυτον of riper years" and "it is an ἃδoυτον" -> "adyton" (2).
  * Spoken forms: "i.e." -> "that is" (9), "e.g." -> "for example" (2), "St. Vitus' Dance" ->
    "Saint Vitus' Dance"; ligatures "æ"/"Æ" -> "ae"/"Ae" (aesthetic, Caesarian, Paestum, aeternae
    veritates, monumentum Aere Perennius, mater saeva cupidinum ...).
  * Chapter titles: Introduction, Preface, First Division: First and Last Things, ..., Ninth
    Division: Man Alone by Himself, An Epode: Among Friends. The title-page TOC entries ("HUMAN
    ALL-TOO-HUMAN", "A BOOK FOR FREE SPIRITS", "PART I", "FRIEDRICH NIETZSCHE", "TRANSLATED BY
    ...", "The Complete Works ...", "Edited by Dr Oscar Levy Volume Six") and the half title are
    removed; the page list in the nav is left alone.
Kept on purpose: Nietzsche's aphorism numbers 1-638 and Preface section numbers 1-8 (his own);
the aphorism captions; Latin, French and German in Latin script (Goethe's "Zart Gedicht, wie
Regenbogen" in the Introduction, "Écrasez l'infâme!", La Rochefoucauld, Mérimée ...); the Epode's
"II." (the first part has no number in this edition); "etc."; Nietzsche's "——There!".
"""
import re
from lxml import etree
from epubtools import XHTML, remove, set_text, sub, text, local

PFX = "1255810952729291520_51935-h-"
OPENING = ("Human, All-Too-Human: A Book for Free Spirits, Part One. By Friedrich Nietzsche. "
           "Translated by Helen Zimmern, with an introduction by J. M. Kennedy.")

# Kennedy's Introduction, page x, missing from the Gutenberg text (restored from the printed edition).
INTRO_1 = ("Thus neither the form of this book—so startling at first to those who have been brought up "
           "in the traditions of our own school—nor the fact that the writer was in poor health (the "
           "average Englishman may be reminded that there may be mens nulla in corpore sano) should "
           "deter us from perusing it as carefully as we can. We may be sure of an adequate reward; for "
           "here no abstract philosopher is discoursing, no harmless dealer in \"isms\" and \"ologies\"—but "
           "a man of the world, who had previously to writing come into contact with some of the best "
           "men and women of his time; who had travelled a great deal, and especially in the south; and "
           "who had finally even reached the much-beloved home of all great Germans: Ancient Greece. "
           "From Greece Nietzsche brought back his standard measure, his infallible scales, which may be "
           "compared to those of the Goddess of Justice, and in which modern institutions, parliaments, "
           "states, and religions were weighed by him, found wanting, and severely censured.")
INTRO_2 = ("Is Hellenism, however, an ideal suitable for everybody? Does not a commercial country like ours "
           "still stand in need of the earnest gloom of Puritanism rather than of the dazzling sun of "
           "Hellenic beauty? The darker and more strict creed has at least the advantage of keeping men in "
           "the narrow path leading to duty and honesty, and may help to turn them away from the "
           "success-at-all-costs hunt; while, on the other hand, the more human and beautiful ideal, if "
           "preached to the wrong congregation, may destroy the smaller virtues of Christianity and render "
           "it impossible to rear the higher virtues of Hellenism in its stead. The danger is worth "
           "pointing out: nothing, indeed, could be more fatal than a proposal which the Editor of this "
           "series has had from an American publisher, namely, to bring out a \"Nietzsche in a Nutshell, "
           "so that the general public may know what it is all about.\" No; it might be better that "
           "business people—the less educated of them, at all events—should not know what it is all "
           "about. The great exhaustion, necessarily brought about by the modern commercial "
           "death-and-life struggle for existence, is the worst possible condition in which a man can "
           "read Nietzsche. The aphorisms in this book are essentially for an order of minds which can "
           "afford otium; but sine dignitate if possible—for the British \"dignity\" is another obstacle "
           "in the path leading to a complete understanding of our author. Indeed, these aphorisms would "
           "be much out of place, and might be quite false, if applied in other directions. Take, for "
           "example, number 434, containing the now celebrated dictum that women always intrigue in "
           "secret against the higher souls of their husbands. While this statement is correct as "
           "applied to artists, it is obviously not intended for business-men, whose wives in many "
           "instances spur them on—not to philosophy or art, but to money, comfort, and worldly success.")
INTRO_3 = ("But statesmen and politicians, who, no matter what may be thought to the contrary, require new "
           "ideas occasionally, will find much to interest them here. They seem to have a certain "
           "difficulty nowadays in meeting the argument of Socialism. In aphorism 451, Nietzsche gives "
           "them a hint. The governing classes, says he, can, if they choose, treat all men as equals, "
           "and proclaim the establishment of equal rights:")

# (regex, replacement, expected count over h-0..h-4). Matches stay inside one text node.
FIXES = [
    (r"^cetema Veritas,$", "aeterna veritas,", 1),                       # inside <i>
    (r"any one who rights\s+with and conquers", "any one who fights with and conquers", 1),
    (r"for himself and virture for others", "for himself and virtue for others", 1),
    (r"or martered father;", "or martyred father;", 1),
    (r"we laugh much offener than", "we laugh much oftener than", 1),
    (r"although halfeducated people", "although half-educated people", 1),
    (r"either pass over I it so lightly", "either pass over it so lightly", 1),
    (r"with those who are\s+I not celebrated\.", "with those who are not celebrated.", 1),
    (r"best pleased with him I when one", "best pleased with him when one", 1),
    (r"making a good I\s+joke,", "making a good joke,", 1),
    (r"we can I command\.", "we can command.", 1),
    (r"^I the Every-day Standard$", "The Every-day Standard", 1),        # smcap caption, 74
    (r"but then there come as,\s+compensation", "but then there come as compensation", 1),
    (r"everything the one' person says", "everything the one person says", 1),
    (r"should be forbidden to them Between the", "should be forbidden to them. Between the", 1),
    (r"these to\s+requirement Hunger does not prove", "these to requirement. Hunger does not prove", 1),
    (r"^ A God who,", "? A God who,", 1),                                 # tail of <i>ego</i>
    (r"looked on coldly The perfected", "looked on coldly. The perfected", 1),
    (r"build up its house These terrible", "build up its house. These terrible", 1),
    (r"^\) But love", "). But love", 1),                                  # tail of <i>Ehr-furcht</i>
    (r"his opinion of their\s+opinion\Z", "his opinion of their opinion.", 1),
    (r"thereof—-\Z", "thereof—", 1),
    (r"^—-In Genoa", "—In Genoa", 1),
    (r"^ἃδoυτον$", "adyton", 2),                                          # inside <i>
    (r"^i\.e\.$", "that is", 9),                                          # inside <i>
    (r"^e\.g\.$", "for example", 2),
    (r"epilepsy and St\. Vitus' Dance", "epilepsy and Saint Vitus' Dance", 1),
    # all-caps captions
    (r"^TO WISH FOR REVENGE AND TO TAKE REVENGE$", "To Wish for Revenge and to Take Revenge", 1),
    (r"^THE PAINFUL CONSEQUENCES OF RELIGION\.—", "The Painful Consequences of Religion.—", 1),
    (r"^WIT\.—The wittiest", "Wit.—The wittiest", 1),
    (r"^LEARNING MANY LANGUAGES\.$", "Learning Many Languages.", 1),
    (r"^ OF VIRTUE\.—Every virtue", " of Virtue.—Every virtue", 1),       # tail of <i>Sancta Simplicitas</i>
    (r"^RATIONAL IRRATIONALITY\.—", "Rational Irrationality.—", 1),
    # lines in capitals
    (r"^NICE, $", "Nice, ", 1),
    (r"^J\. M\. KENNEDY\.$", "J. M. Kennedy.", 1),
    (r"^\(Translated by T\. COMMON\.\)$", "(Translated by T. Common.)", 1),
]

DIVISIONS = [   # (page, h4 id, h4 text, h5 text, new heading)
    (0, "pgepubid00028", "FIRST DIVISION.", "FIRST AND LAST THINGS.", "First Division: First and Last Things"),
    (0, "pgepubid00053", "SECOND DIVISION.", "THE HISTORY OF THE MORAL SENTIMENTS.",
     "Second Division: The History of the Moral Sentiments"),
    (1, "pgepubid00090", "THIRD DIVISION.", "THE RELIGIOUS LIFE.", "Third Division: The Religious Life"),
    (1, "pgepubid00120", "FOURTH DIVISION.", "CONCERNING THE SOUL OF ARTISTS AND AUTHORS.",
     "Fourth Division: Concerning the Soul of Artists and Authors"),
    (2, "pgepubid00152", "FIFTH DIVISION.", "THE SIGNS OF HIGHER AND LOWER CULTURE.",
     "Fifth Division: The Signs of Higher and Lower Culture"),
    (2, "pgepubid00180", "SIXTH DIVISION.", "MAN IN SOCIETY.", "Sixth Division: Man in Society"),
    (2, "pgepubid00196", "SEVENTH DIVISION.", "WIFE AND CHILD.", "Seventh Division: Wife and Child"),
    (3, "pgepubid00208", "EIGHTH DIVISION.", "A GLANCE AT THE STATE.", "Eighth Division: A Glance at the State"),
    (3, "pgepubid00230", "NINTH DIVISION.", "MAN ALONE BY HIMSELF.", "Ninth Division: Man Alone by Himself"),
]

TOC_DROP = {"HUMAN ALL-TOO-HUMAN", "A BOOK FOR FREE SPIRITS", "PART I", "FRIEDRICH NIETZSCHE",
            "TRANSLATED BY HELEN ZIMMERN WITH INTRODUCTION BY J. M. KENNEDY",
            "The Complete Works of Friedrich Nietzsche", "Edited by Dr Oscar Levy Volume Six",
            "HUMAN, ALL-TOO-HUMAN."}
TOC = {"INTRODUCTION.": "Introduction", "PREFACE": "Preface", "AN EPODE.": "An Epode: Among Friends"}
TOC.update({h4: new for _, _, h4, _, new in DIVISIONS})


def P(s, **attrs):
    el = etree.Element(f"{{{XHTML}}}p")
    el.text = s
    for k, v in attrs.items():
        el.set(k, v)
    return el


def heading(page, hid, old, new):
    h = page.xpath(f"//*[@id='{hid}']")
    assert len(h) == 1 and text(h[0]) == old, (hid, [text(e) for e in h])
    set_text(h[0], new)
    return h[0]


def fix(book):
    pages = {int(m.group(1)): p for p in book.pages() if (m := re.search(r"51935-h-(\d+)\.htm", p.name))}
    assert sorted(pages) == list(range(6)), sorted(pages)
    content = [pages[n] for n in range(5)]

    # --- Licence page.
    assert pages[5].xpath("//*[@id='pg-footer']")
    book.drop_page(f"{PFX}5.htm")

    # --- h-0: everything before the Introduction heading goes; the opening line takes its anchor.
    p0 = pages[0]
    body = p0.body()
    intro = p0.xpath("//h:h4[@id='pgepubid00008']")
    assert len(intro) == 1 and text(intro[0]) == "INTRODUCTION." and intro[0].getparent() is body
    front = []
    for el in body:
        if el is intro[0]:
            break
        front.append(el)
    ft = " ".join(text(e) for e in front)
    for s in ("START OF THE PROJECT GUTENBERG EBOOK", "Produced by Marc D'Hooghe", "HUMAN ALL-TOO-HUMAN",
              "A BOOK FOR FREE SPIRITS PART I By FRIEDRICH NIETZSCHE TRANSLATED BY HELEN ZIMMERN",
              "WITH INTRODUCTION BY J. M. KENNEDY", "Edited by Dr Oscar Levy Volume Six",
              "T.N. FOULIS 13 & 15 FREDERICK STREET EDINBURGH: AND LONDON 1909",
              "CONTENTS. INTRODUCTION AUTHOR'S PREFACE FIRST DIVISION: FIRST AND LAST THINGS"):
        assert s in ft, s
    assert len(ft) < 2900 and "Nietzsche's essay" not in ft, len(ft)
    for el in front:
        body.remove(el)
    del intro[0].attrib["id"]
    body.insert(0, P(OPENING, id="pgepubid00008"))
    set_text(intro[0], "Introduction.")

    # --- The Introduction's missing page x.
    gap = [p for p in p0.all("p") if text(p).startswith("Thus neither the form of this book")]
    assert len(gap) == 1 and text(gap[0]).endswith(
        "nor the treat all men as equals, and proclaim the establishment of equal rights:"), text(gap[0])
    pn = gap[0].xpath("./h:span[@class='x-ebookmaker-pageno']", namespaces={"h": XHTML})
    assert len(pn) == 1 and pn[0].get("title") == "[Pg x]"
    pn = pn[0]
    set_text(gap[0], INTRO_1)
    pn.tail = None
    gap[0].insert(0, pn)                       # keep the (silent) page anchor for the nav page list
    p2, p3 = P(INTRO_2), P(INTRO_3)
    gap[0].addnext(p2)
    p2.addnext(p3)

    # --- Footnotes: text paragraphs of the 20 div.footnote blocks, reference links, targets.
    notes = [d for pg in content for d in pg.all("div", cls="footnote")]
    assert len(notes) == 20, len(notes)
    for d in notes:
        ps = [p for p in d.xpath("./h:p", namespaces={"h": XHTML}) if text(p)]
        assert 1 <= len(ps) <= 4 and ps[0].xpath(".//h:a[starts-with(@id,'Footnote_')]", namespaces={"h": XHTML}), text(d)
        t = " ".join(text(p) for p in ps)
        assert re.match(r"\[\d\] ", t) and (t.endswith("J.M.K.") or t == "[1] Ecce Homo, p. 75."), t
        for p in ps:
            remove(p)
        assert not text(d)
    refs = [a for pg in content for a in pg.all("a", cls="fnanchor")]
    targets = [a for pg in content for a in pg.all("a", id_prefix="FNanchor_")]
    assert len(refs) == 20 and all(re.fullmatch(r"\[\d\]", text(a)) for a in refs)
    assert len(targets) == 20 and all(not text(a) for a in targets)
    for a in refs + targets:
        remove(a)

    # --- Headings.
    half = p0.xpath("//h:h3[@id='pgepubid00027']")
    assert len(half) == 1 and text(half[0]) == "HUMAN, ALL-TOO-HUMAN."
    remove(half[0])
    heading(p0, "pgepubid00014", "PREFACE", "Preface.")
    for n, hid, old, sub_old, new in DIVISIONS:
        h = heading(pages[n], hid, old, new + ".")
        h5 = h.getnext()
        assert h5 is not None and local(h5) == "h5" and text(h5) == sub_old, (hid, text(h5))
        remove(h5)
    h = heading(pages[4], "pgepubid00260", "AN EPODE.", "An Epode: Among Friends.")
    nxt = h.getnext()
    assert local(nxt) == "p" and text(nxt) == "AMONG FRIENDS."
    remove(nxt)

    # --- Text fixes.
    bad = []
    for pat, rep, want in FIXES:
        got = sum(sub(pg.body(), pat, rep) for pg in content)
        if got != want:
            bad.append((pat, got, want))
    assert not bad, bad

    # --- Ligatures.
    k = sum(sub(pg.body(), "æ", "ae") + sub(pg.body(), "Æ", "Ae") for pg in content)
    assert k == 27, k
    for pg in content:
        t = text(pg.body())
        assert not re.search(r"[Ͱ-Ͽἀ-῿æÆ\[\]]", t), pg.name
        assert "J.M.K." not in t and "i.e." not in t and "e.g." not in t, pg.name

    # --- Table of contents.
    toc = [t for _, t in book.toc_titles()]
    assert set(TOC) <= set(toc) and TOC_DROP <= set(toc), toc
    for t in toc:
        assert t in TOC or t in TOC_DROP, t
    book.retitle(lambda t: None if t in TOC_DROP else TOC.get(t, t))

    book.set_meta(title="Human, All-Too-Human, Part One", author="Friedrich Nietzsche")
