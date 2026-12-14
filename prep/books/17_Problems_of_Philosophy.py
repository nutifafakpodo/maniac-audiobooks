"""The Problems of Philosophy — Bertrand Russell, 1912 (Project Gutenberg #5827) — cleaning rules.

What this does (see POLICY.md):
  * Opening: deletes the title page (h1 "THE PROBLEMS OF PHILOSOPHY", h2 "By Bertrand Russell")
    and the "Contents" heading with its table, drops their two TOC entries, and puts one clean
    opening paragraph at the top of the Preface chapter (the Preface's TOC anchor moves onto it).
  * Footnotes (the book has two, both Russell's, printed as "(1) ..." paragraphs):
      - Ch. VII: the marker "(1)" after "becomes unnecessary." and its body, a bare reference
        ("Cf. A. N. Whitehead, Introduction to Mathematics (Home University Library).") are deleted.
      - Ch. VIII: the marker "(1)" after "'thing in itself'," is deleted; the body is Russell's own
        explanatory prose about Kant's thing in itself, so it is kept as a plain paragraph (only the
        "(1) " label goes). It already follows the paragraph it annotates.
  * Text fixes, each checked against the Wikisource transcription of the 1912 text:
      - Ch. V:  "any better than I did before so far as concerns" -> "before: so far as concerns"
                (colon lost; without it the sentence runs on).
      - Ch. VI: "b) Under the same circumstances" -> "(b) Under ..." (opening parenthesis lost).
      - Ch. VI: "the beliefs of daily life All such" -> "daily life. All such" (full stop lost).
      - Ch. XV: "beleagured" -> "beleaguered".
    Russell's own spelling "Struldbugs" (for Swift's Struldbrugs) is kept, as in the 1912 text.
  * Chapter titles (TOC and in-text headings, which were ALL CAPS with trailing full stops):
    Preface, Chapter I: Appearance and Reality ... Chapter XV: The Value of Philosophy,
    Bibliographical Note.
  * Kept: the Preface with its date "1912"; Russell's own enumerations (1), (2), (a), (b);
    the Bibliographical Note (Russell's own short reading list of seven classic works).
"""
import re
from lxml import etree
from epubtools import XHTML, remove, set_text, sub, text, titlecase

OPENING = "The Problems of Philosophy. By Bertrand Russell."
PAGE = "2067024807984969966_5827-h-{}.htm"

TITLES = {
    "PREFACE": "Preface",
    "CHAPTER I. APPEARANCE AND REALITY": "Chapter I: Appearance and Reality",
    "CHAPTER II. THE EXISTENCE OF MATTER": "Chapter II: The Existence of Matter",
    "CHAPTER III. THE NATURE OF MATTER": "Chapter III: The Nature of Matter",
    "CHAPTER IV. IDEALISM": "Chapter IV: Idealism",
    "CHAPTER V. KNOWLEDGE BY ACQUAINTANCE AND KNOWLEDGE BY DESCRIPTION":
        "Chapter V: Knowledge by Acquaintance and Knowledge by Description",
    "CHAPTER VI. ON INDUCTION": "Chapter VI: On Induction",
    "CHAPTER VII. ON OUR KNOWLEDGE OF GENERAL PRINCIPLES": "Chapter VII: On Our Knowledge of General Principles",
    "CHAPTER VIII. HOW A PRIORI KNOWLEDGE IS POSSIBLE": "Chapter VIII: How A Priori Knowledge Is Possible",
    "CHAPTER IX. THE WORLD OF UNIVERSALS": "Chapter IX: The World of Universals",
    "CHAPTER X. ON OUR KNOWLEDGE OF UNIVERSALS": "Chapter X: On Our Knowledge of Universals",
    "CHAPTER XI. ON INTUITIVE KNOWLEDGE": "Chapter XI: On Intuitive Knowledge",
    "CHAPTER XII. TRUTH AND FALSEHOOD": "Chapter XII: Truth and Falsehood",
    "CHAPTER XIII. KNOWLEDGE, ERROR, AND PROBABLE OPINION": "Chapter XIII: Knowledge, Error, and Probable Opinion",
    "CHAPTER XIV. THE LIMITS OF PHILOSOPHICAL KNOWLEDGE": "Chapter XIV: The Limits of Philosophical Knowledge",
    "CHAPTER XV. THE VALUE OF PHILOSOPHY": "Chapter XV: The Value of Philosophy",
    "BIBLIOGRAPHICAL NOTE": "Bibliographical Note",
}


def new_title(t):
    t = re.sub(r"\s+", " ", t or "").strip()
    if t in ("THE PROBLEMS OF PHILOSOPHY", "Contents"):
        return None                                    # title page and contents table are deleted
    if t in TITLES:
        return TITLES[t]
    if t == "THE FULL PROJECT GUTENBERG™ LICENSE":
        return t                                       # PG footer; Maniac already skips it
    raise AssertionError(f"unexpected TOC entry {t!r}")


def one(page, pattern, repl, what):
    n = sub(page.body(), pattern, repl)
    assert n == 1, f"{what}: expected 1 replacement, found {n}"


def fix(book):
    h0 = book.page(PAGE.format(0))
    h1 = book.page(PAGE.format(1))

    # ---------- Opening: title page + contents -> one paragraph at the top of the Preface ----------
    title = h0.xpath("//h:h1[@id='pgepubid00000']")
    assert len(title) == 1 and text(title[0]) == "THE PROBLEMS OF PHILOSOPHY", "title h1 missing"
    by = title[0].getnext().getnext()
    assert by is not None and text(by) == "By Bertrand Russell", "byline h2 missing"
    contents = h0.xpath("//h:h2[@id='pgepubid00001']")
    assert len(contents) == 1 and text(contents[0]) == "Contents", "Contents heading missing"
    table = contents[0].getnext()
    assert etree.QName(table).localname == "table" and text(table).startswith(". PREFACE CHAPTER I."), text(table)[:40]
    for el in (title[0], by, contents[0], table):
        remove(el)
    pref = h0.xpath("//h:h2[@id='pgepubid00002']")
    assert len(pref) == 1 and text(pref[0]) == "PREFACE", "Preface heading missing"
    p = etree.Element(f"{{{XHTML}}}p")
    p.text = OPENING
    p.tail = "\n    "
    del pref[0].attrib["id"]
    p.set("id", "pgepubid00002")                      # the Preface's TOC entry now starts here
    pref[0].addprevious(p)

    # ---------- Footnotes ----------
    # Ch. VII: marker + bare reference to Whitehead
    one(h0, r"becomes\s+unnecessary\.\(1\)", "becomes unnecessary.", "ch. VII footnote marker")
    note = [q for q in h0.all("p") if text(q).startswith("(1) Cf. A. N. Whitehead")]
    assert len(note) == 1 and text(note[0]) == \
        "(1) Cf. A. N. Whitehead, Introduction to Mathematics (Home University Library).", "ch. VII footnote body"
    remove(note[0])
    # Ch. VIII: marker goes; Russell's explanatory note stays as a plain paragraph
    one(h1, r"the 'thing in itself',\(1\)\s+he regards", "the 'thing in itself', he regards", "ch. VIII footnote marker")
    note = [q for q in h1.all("p") if text(q).startswith("(1) Kant's 'thing in itself'")]
    assert len(note) == 1 and note[0].text.lstrip().startswith("(1) Kant's"), "ch. VIII footnote body"
    note[0].text = re.sub(r"^\s*\(1\) ", "", note[0].text, count=1)
    left = [q for pg in (h0, h1) for q in pg.all("p") if re.search(r"\(1\)\s*$|^\(1\) [A-Z][a-z]+'", text(q))]
    assert not left, [text(q)[:60] for q in left]

    # ---------- Text fixes (checked against the 1912 text on Wikisource) ----------
    one(h0, r"I did before\s+so far\s+as concerns", "I did before: so far as concerns",
        "ch. V lost colon")
    one(h0, r"^(\s*)b\) Under the same circumstances", r"\1(b) Under the same circumstances", "ch. VI '(b)'")
    one(h0, r"the beliefs of daily life\s+All such", "the beliefs of daily life. All such", "ch. VI lost full stop")
    one(h1, r"\bbeleagured\b", "beleaguered", "ch. XV 'beleagured'")

    # ---------- Headings: in-text h2s and the table of contents ----------
    seen = 0
    for page in (h0, h1):
        for h in page.all("h2"):
            t = text(h)
            if t in TITLES:
                set_text(h, TITLES[t]); seen += 1
    assert seen == len(TITLES), f"expected {len(TITLES)} headings rewritten, got {seen}"
    book.retitle(new_title)
    book.set_meta(title="The Problems of Philosophy", author="Bertrand Russell")
