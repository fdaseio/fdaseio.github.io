"""Add native lazy loading to generated images after each Quarto render."""

import os
from html.parser import HTMLParser
from pathlib import Path


class ImageLoading(HTMLParser):
    def __init__(self, html):
        super().__init__(convert_charrefs=False)
        self.changes = []
        self.line_offsets = [0]
        for line in html.splitlines(keepends=True):
            self.line_offsets.append(self.line_offsets[-1] + len(line))

    def handle_starttag(self, tag, attrs):
        if tag != "img":
            return
        attrs = dict(attrs)
        additions = []
        if "loading" not in attrs:
            loading = "eager" if "navbar-logo" in attrs.get("class", "").split() else "lazy"
            additions.append(f'loading="{loading}"')
        if "decoding" not in attrs:
            additions.append('decoding="async"')
        if additions:
            original = self.get_starttag_text()
            closing = "/>" if original.endswith("/>") else ">"
            updated = original[:-len(closing)].rstrip() + " " + " ".join(additions) + closing
            line, column = self.getpos()
            start = self.line_offsets[line - 1] + column
            self.changes.append((start, start + len(original), updated))

    handle_startendtag = handle_starttag


def optimize(html):
    parser = ImageLoading(html)
    parser.feed(html)
    for start, end, updated in reversed(parser.changes):
        html = html[:start] + updated + html[end:]
    return html


if __name__ == "__main__":
    output = Path(os.environ.get("QUARTO_PROJECT_OUTPUT_DIR", "docs"))
    for page in output.rglob("*.html"):
        original = page.read_text(encoding="utf-8")
        updated = optimize(original)
        if updated != original:
            page.write_text(updated, encoding="utf-8", newline="\n")
