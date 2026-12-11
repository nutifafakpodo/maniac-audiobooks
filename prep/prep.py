#!/usr/bin/env python3
"""Clean an EPUB for narration.

    prep.py <source.epub> <out.epub>          # uses books/<source file name without .epub>.py if present
    prep.py --all <source folder> <out folder>

Order: generic fixes for every book, then the book's own fix(book).
"""
import importlib.util, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from epubtools import Book, unpack, pack, sub, local

HERE = os.path.dirname(os.path.abspath(__file__))


def generic(book):
    """Spoken-English normalisations that are right for any book."""
    for page in book.pages():
        body = page.body()
        sub(body, r"&c\.(?=\s*[,;:)\]—]|\s+[a-z])", "et cetera")   # mid-sentence
        sub(body, r"&c\.", "et cetera.")                    # the full stop also ended the sentence
        sub(body, r"\bviz\.,?\s", "namely, ")
        sub(body, r"Œ", "Oe")
        sub(body, r"œ", "oe")
        sub(body, r"\u0097", "—")      # cp1252 em dash decoded as a control character


def load_rules(book_id):
    path = os.path.join(HERE, "books", book_id.replace("-", "_") + ".py")
    if not os.path.exists(path):
        return None
    spec = importlib.util.spec_from_file_location("rules_" + book_id.replace("-", "_"), path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def prep(src, out):
    book_id = os.path.basename(src)[:-5]
    folder = unpack(src)
    book = Book(folder)
    generic(book)
    rules = load_rules(book_id)
    if rules:
        rules.fix(book)
    book.save()
    pack(folder, out)
    return book_id, bool(rules)


if __name__ == "__main__":
    a = sys.argv[1:]
    if a and a[0] == "--all":
        src_dir, out_dir = a[1], a[2]
        os.makedirs(out_dir, exist_ok=True)
        for f in sorted(os.listdir(src_dir)):
            if f.endswith(".epub"):
                bid, had = prep(os.path.join(src_dir, f), os.path.join(out_dir, f))
                print(f"{'✓' if had else '·'} {bid}")
    elif len(a) == 2:
        bid, had = prep(a[0], a[1])
        print(f"{'✓' if had else '·'} {bid}")
    else:
        sys.exit(__doc__)
