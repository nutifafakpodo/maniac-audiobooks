"""Small toolkit for cleaning EPUB text before it is narrated.

A book module (books/<id>.py) defines   def fix(book): ...   and uses these helpers.
Everything works on the XHTML with lxml, so fixes stay precise: delete a footnote
element, unwrap a span, rewrite a paragraph, retitle a chapter in the table of
contents. The narrator (Maniac) then reads the cleaned EPUB.
"""
import os, re, shutil, tempfile, zipfile
from lxml import etree

XHTML = "http://www.w3.org/1999/xhtml"
NS = {"h": XHTML, "opf": "http://www.idpf.org/2007/opf", "dc": "http://purl.org/dc/elements/1.1/",
      "ncx": "http://www.daisy.org/z3986/2005/ncx/", "epub": "http://www.idpf.org/2007/ops"}
BLOCKS = {"p", "div", "h1", "h2", "h3", "h4", "h5", "h6", "li", "td", "th", "blockquote", "pre", "dt", "dd", "caption"}


def local(el):
    return etree.QName(el).localname if isinstance(el.tag, str) else ""


def classes(el):
    return (el.get("class") or "").split()


def has_class(el, *names):
    c = classes(el)
    return any(n in c for n in names)


def text(el):
    """All text inside an element, whitespace collapsed."""
    return re.sub(r"\s+", " ", "".join(el.itertext())).strip()


def remove(el):
    """Delete an element but keep the text that follows it (its tail)."""
    parent = el.getparent()
    if parent is None:
        return
    tail = el.tail
    prev = el.getprevious()
    if tail:
        if prev is not None:
            prev.tail = (prev.tail or "") + tail
        else:
            parent.text = (parent.text or "") + tail
    parent.remove(el)


def unwrap(el):
    """Replace an element with its own contents (keeps the text, drops the tag)."""
    parent = el.getparent()
    if parent is None:
        return
    idx = parent.index(el)
    prev = el.getprevious()
    lead = el.text or ""
    if prev is not None:
        prev.tail = (prev.tail or "") + lead
    else:
        parent.text = (parent.text or "") + lead
    children = list(el)
    for i, c in enumerate(children):
        parent.insert(idx + i, c)
    last = children[-1] if children else (parent[idx - 1] if idx > 0 else None)
    if el.tail:
        if last is not None:
            last.tail = (last.tail or "") + el.tail
        else:
            parent.text = (parent.text or "") + el.tail
    parent.remove(el)


def set_text(el, s):
    """Replace everything inside an element with plain text."""
    for c in list(el):
        el.remove(c)
    el.text = s


def sub(el, pattern, repl, flags=0):
    """Regex-replace inside every text node under el (matches cannot span tags). Returns count."""
    rx = re.compile(pattern, flags)
    n = 0
    for node in el.iter():
        if not isinstance(node.tag, str):
            continue
        if node.text:
            node.text, k = rx.subn(repl, node.text); n += k
        if node is not el and node.tail:
            node.tail, k = rx.subn(repl, node.tail); n += k
    return n


def titlecase(s):
    """'BOOK II. THE SECOND BOOK, CALLED EUTERPE' -> 'Book II. The Second Book, Called Euterpe' (roman numerals kept)."""
    small = {"a", "an", "and", "as", "at", "but", "by", "for", "in", "of", "on", "or", "the", "to", "with", "from", "into", "upon"}
    state = {"first": True}
    def word(m):
        w = m.group(0)
        before = m.string[:m.start()].rstrip()
        first = state["first"] or before.endswith((".", ":", "—", "-", "(", "“", '"'))
        state["first"] = False
        if re.fullmatch(r"[IVXLCDM]+", w):
            return w
        lw = w.lower()
        if not first and lw in small:
            return lw
        return lw[:1].upper() + lw[1:]
    return re.sub(r"[A-Za-zÀ-ÖØ-öø-ÿŒœÆæ]+(?:[’'][A-Za-z]+)?", word, s)


class Page:
    def __init__(self, path, name):
        self.path, self.name = path, name
        parser = etree.XMLParser(resolve_entities=False, strip_cdata=False, recover=False)
        self.tree = etree.parse(path, parser)
        self.root = self.tree.getroot()
        self.dirty = False

    def xpath(self, q):
        return self.root.xpath(q, namespaces=NS)

    def all(self, tag=None, cls=None, id_prefix=None):
        """Elements by tag (local name), class and/or id prefix."""
        q = f"//h:{tag}" if tag else "//*"
        out = []
        for el in self.xpath(q):
            if cls and not has_class(el, *([cls] if isinstance(cls, str) else cls)):
                continue
            if id_prefix and not (el.get("id") or "").startswith(id_prefix):
                continue
            out.append(el)
        return out

    def blocks(self):
        """Leaf-ish block elements (paragraph-like), in document order."""
        res = []
        for el in self.root.iter():
            if local(el) in BLOCKS and not any(local(c) in BLOCKS for c in el.iterdescendants()):
                res.append(el)
        return res

    def body(self):
        b = self.xpath("//h:body")
        return b[0] if b else self.root

    def save(self):
        self.tree.write(self.path, xml_declaration=True, encoding="utf-8")


class Book:
    """An unzipped EPUB. Use book.pages() / book.page('h-12') and the helpers above."""

    def __init__(self, folder):
        self.folder = folder
        container = etree.parse(os.path.join(folder, "META-INF/container.xml"))
        opf_rel = container.getroot().xpath("//*[local-name()='rootfile']/@full-path")[0]
        self.opf_path = os.path.join(folder, opf_rel)
        self.opf_dir = os.path.dirname(self.opf_path)
        self.opf = etree.parse(self.opf_path)
        manifest = {i.get("id"): i for i in self.opf.getroot().xpath("//opf:manifest/opf:item", namespaces=NS)}
        self.spine = [manifest[r.get("idref")].get("href")
                      for r in self.opf.getroot().xpath("//opf:spine/opf:itemref", namespaces=NS)]
        self.nav = [os.path.join(self.opf_dir, i.get("href")) for i in manifest.values()
                    if "nav" in (i.get("properties") or "").split()]
        self.ncx = [os.path.join(self.opf_dir, i.get("href")) for i in manifest.values()
                    if i.get("media-type") == "application/x-dtbncx+xml"]
        self._pages = {}
        self.log = []

    def pages(self):
        """Spine pages in reading order."""
        return [self._page(h) for h in self.spine]

    def _page(self, href):
        if href not in self._pages:
            self._pages[href] = Page(os.path.join(self.opf_dir, href), href)
        return self._pages[href]

    def page(self, fragment):
        """The one spine page whose file name contains fragment."""
        hits = [h for h in self.spine if fragment in h]
        if len(hits) != 1:
            raise KeyError(f"page {fragment!r} matches {hits}")
        return self._page(hits[0])

    def drop_page(self, fragment):
        """Remove a whole page from the spine (and its TOC entries)."""
        hits = [h for h in self.spine if fragment in h]
        if len(hits) != 1:
            raise KeyError(f"page {fragment!r} matches {hits}")
        href = hits[0]
        root = self.opf.getroot()
        man = {i.get("href"): i.get("id") for i in root.xpath("//opf:manifest/opf:item", namespaces=NS)}
        for r in root.xpath("//opf:spine/opf:itemref", namespaces=NS):
            if r.get("idref") == man.get(href):
                r.getparent().remove(r)
        self.spine.remove(href)
        base = os.path.basename(href)
        self._edit_toc(lambda src, title: None if os.path.basename(src.split("#")[0]) == base else title)

    def set_meta(self, title=None, author=None):
        root = self.opf.getroot()
        if title:
            for e in root.xpath("//dc:title", namespaces=NS): e.text = title
        if author:
            for e in root.xpath("//dc:creator", namespaces=NS): e.text = author

    def toc_titles(self):
        """[(href, title)] from the nav (or NCX) table of contents, in order."""
        out = []
        for path in self.nav:
            t = etree.parse(path)
            for a in t.getroot().xpath("//h:nav[@*[local-name()='type']='toc']//h:a", namespaces=NS):
                out.append((a.get("href"), text(a)))
            if out:
                return out
        for path in self.ncx:
            t = etree.parse(path)
            for np in t.getroot().xpath("//ncx:navPoint", namespaces=NS):
                lab = np.xpath("./ncx:navLabel/ncx:text", namespaces=NS)
                src = np.xpath("./ncx:content/@src", namespaces=NS)
                out.append((src[0] if src else "", lab[0].text if lab else ""))
        return out

    def retitle(self, mapping):
        """Rename chapters in both nav and NCX. mapping: {old title or regex: new title}, or a function(title)->title.
        A function may return None to delete the TOC entry (the page then continues the previous chapter)."""
        if callable(mapping):
            fn = lambda src, t: mapping(t)
        else:
            def fn(src, t):
                for k, v in mapping.items():
                    if t == k or re.fullmatch(k, t or ""):
                        return re.sub(k, v, t) if t != k else v
                return t
        self._edit_toc(fn)

    def _edit_toc(self, fn):
        for path in self.nav:
            t = etree.parse(path)
            for a in t.getroot().xpath("//h:nav//h:a", namespaces=NS):
                new = fn(a.get("href") or "", text(a))
                if new is None:
                    li = a.getparent()
                    if local(li) == "li":
                        kids = li.xpath("./h:ol", namespaces=NS)
                        parent = li.getparent()
                        idx = parent.index(li)
                        for ol in kids:
                            for sub_li in list(ol):
                                parent.insert(idx, sub_li); idx += 1
                        parent.remove(li)
                elif new != text(a):
                    set_text(a, new)
            t.write(path, xml_declaration=True, encoding="utf-8")
        for path in self.ncx:
            t = etree.parse(path)
            for np in t.getroot().xpath("//ncx:navPoint", namespaces=NS):
                lab = np.xpath("./ncx:navLabel/ncx:text", namespaces=NS)
                src = np.xpath("./ncx:content/@src", namespaces=NS)
                if not lab:
                    continue
                new = fn(src[0] if src else "", lab[0].text or "")
                if new is None:
                    parent = np.getparent()
                    idx = parent.index(np)
                    for child in np.xpath("./ncx:navPoint", namespaces=NS):
                        parent.insert(idx, child); idx += 1
                    parent.remove(np)
                else:
                    lab[0].text = new
            t.write(path, xml_declaration=True, encoding="utf-8")

    def save(self):
        for p in self._pages.values():
            p.save()
        self.opf.write(self.opf_path, xml_declaration=True, encoding="utf-8")


def unpack(src):
    d = tempfile.mkdtemp(prefix="epubprep-")
    with zipfile.ZipFile(src) as z:
        z.extractall(d)
    return d


def pack(folder, out):
    tmp = out + ".tmp"
    with zipfile.ZipFile(tmp, "w") as z:
        z.write(os.path.join(folder, "mimetype"), "mimetype", compress_type=zipfile.ZIP_STORED)
        for base, _, files in os.walk(folder):
            for f in sorted(files):
                full = os.path.join(base, f)
                rel = os.path.relpath(full, folder)
                if rel != "mimetype":
                    z.write(full, rel, compress_type=zipfile.ZIP_DEFLATED)
    os.replace(tmp, out)
    shutil.rmtree(folder, ignore_errors=True)
