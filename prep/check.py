#!/usr/bin/env python3
"""Run one book through prep and show what the narrator will now read, compared with before.

    check.py <book-id> [work dir]

Writes into <work dir> (default /tmp/epubprep-check/<book-id>):
  before.txt   narration text of the untouched source EPUB (cached)
  after.txt    narration text of the cleaned EPUB
  removed.txt  paragraphs that disappeared or changed (old form), with chapter
  added.txt    paragraphs that are new or changed (new form), with chapter
  book.epub    the cleaned EPUB
and prints word counts plus chapter titles after cleaning.
"""
import difflib, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))          # ~/Maniac-Classics
MANIAC = "/Users/mofafa/Projects/Maniac/.build-app/release/Maniac"
sys.path.insert(0, HERE)
import prep


def dump(epub):
    r = subprocess.run([MANIAC, "--dump", epub, "all"], stdin=subprocess.DEVNULL,
                       stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True)
    if r.returncode != 0:
        sys.exit(f"Maniac could not parse {epub}")
    return r.stdout


def paras(text):
    out, ch = [], ""
    for line in text.splitlines():
        if line.startswith("#### CHAPTER"):
            ch = line[5:]
            out.append(("", line))
        elif line.startswith("¶ "):
            out.append((ch, line[2:]))
    return out


def main():
    book_id = sys.argv[1].removesuffix(".epub")
    work = sys.argv[2] if len(sys.argv) > 2 else f"/tmp/epubprep-check/{book_id}"
    os.makedirs(work, exist_ok=True)
    src = os.path.join(ROOT, "ebooks-src", book_id + ".epub")
    before_path = os.path.join(work, "before.txt")
    if not os.path.exists(before_path) or os.path.getmtime(before_path) < os.path.getmtime(src):
        open(before_path, "w").write(dump(src))
    out = os.path.join(work, "book.epub")
    prep.prep(src, out)
    after = dump(out)
    open(os.path.join(work, "after.txt"), "w").write(after)
    before = open(before_path).read()
    b, a = paras(before), paras(after)
    sm = difflib.SequenceMatcher(None, [x[1] for x in b], [x[1] for x in a], autojunk=False)
    rem, add = [], []
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op == "equal":
            continue
        for ch, p in b[i1:i2]:
            rem.append(f"[{ch}] {p}" if ch else p)
        for ch, p in a[j1:j2]:
            add.append(f"[{ch}] {p}" if ch else p)
    open(os.path.join(work, "removed.txt"), "w").write("\n".join(rem) + "\n")
    open(os.path.join(work, "added.txt"), "w").write("\n".join(add) + "\n")
    wc = lambda t: len(re.findall(r"\S+", "\n".join(p for c, p in paras(t) if c)))
    print(f"{book_id}: {wc(before):,} words before → {wc(after):,} after; "
          f"{len(rem)} paragraphs removed/changed, {len(add)} added/changed")
    print(f"files in {work}")
    print("chapters now:")
    for line in after.splitlines():
        if line.startswith("#### CHAPTER"):
            print("  " + line[5:])


if __name__ == "__main__":
    main()
