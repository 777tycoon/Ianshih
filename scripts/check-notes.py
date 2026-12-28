"""Check published note references in Hugo's rendered HTML."""
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin, urlsplit


class Page(HTMLParser):
    def __init__(self, path, url):
        super().__init__()
        self.url = url
        self.body = self.backlinks = self.code = False
        self.has_body = False
        self.references = {}
        self.incoming = set()
        self.description = ""
        self.script = ""
        self.feed(path.read_text(encoding="utf-8"))

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "code":
            self.code = True
        if tag == "section":
            self.body = "article-content" in attrs.get("class", "").split()
            self.has_body |= self.body
        if tag == "aside":
            self.backlinks = attrs.get("aria-label") == "反向連結"
        if tag == "meta" and attrs.get("name") == "description":
            self.description = attrs.get("content", "")
        if tag == "script" and "note-preview." in attrs.get("src", ""):
            self.script = attrs["src"]
        if tag != "a" or not (self.body or self.backlinks):
            return
        href = attrs.get("href", "")
        if urlsplit(href).netloc or urlsplit(href).scheme:
            return
        target = urlsplit(urljoin(self.url, href)).path
        if self.backlinks:
            self.incoming.add(target)
        elif target.startswith("/notes/") and target != "/notes/":
            self.references.setdefault(target, []).append(attrs.get("data-preview"))

    def handle_endtag(self, tag):
        if tag == "code":
            self.code = False
        if tag == "section":
            self.body = False
        if tag == "aside":
            self.backlinks = False

    def handle_data(self, data):
        if self.body and not self.code and self.url.startswith("/notes/") and "[[" in data:
            errors.append(f"{self.url}: unresolved WikiLink: {data[:100]}")


root = Path(sys.argv[1])
errors = []
pages = {}
for section in ("notes", "p"):
    for path in (root / section).rglob("index.html"):
        url = "/" + path.parent.relative_to(root).as_posix() + "/"
        pages[url] = Page(path, url)

expected = {url: set() for url, page in pages.items() if url.startswith("/notes/") and page.has_body}
for source, page in pages.items():
    for target, summaries in page.references.items():
        if target not in expected:
            errors.append(f"{source}: missing {target}")
            continue
        if source != target:
            expected[target].add(source)
        for summary in summaries:
            if not summary or summary != pages[target].description:
                errors.append(f"{source}: incorrect preview for {target}")
        if not page.script or not (root / page.script.lstrip("/")).is_file():
            errors.append(f"{source}: missing preview script")

for url, incoming in expected.items():
    if incoming != pages[url].incoming:
        errors.append(f"{url}: expected {incoming}, got {pages[url].incoming}")
    print(f"{url}: {len(incoming)} backlinks")
if errors:
    sys.exit("\n".join(errors))
