#!/usr/bin/env python3
"""Build a single self-contained HTML file of the homepage for in-chat preview."""
import base64
import os
import re

ROOT = os.path.dirname(os.path.abspath(__file__))
DIST = os.path.join(ROOT, "dist")
OUT = os.path.join(ROOT, "preview.html")


def data_uri(name):
    path = os.path.join(DIST, "assets", "fonts", name)
    with open(path, "rb") as fh:
        return "data:font/woff2;base64," + base64.b64encode(fh.read()).decode()


def main():
    css = open(os.path.join(DIST, "assets", "style.css"), encoding="utf-8").read()
    js = open(os.path.join(DIST, "assets", "app.js"), encoding="utf-8").read()
    doc = open(os.path.join(DIST, "index.html"), encoding="utf-8").read()

    # Drop latin-ext faces (not needed for FR/EN copy) then inline the rest.
    css = re.sub(r"@font-face\{[^}]*latin-ext[^}]*\}", "", css)
    css = re.sub(r"url\(fonts/([a-zA-Z0-9\-\.]+\.woff2)\)",
                 lambda m: "url(%s)" % data_uri(m.group(1)), css)

    doc = doc.replace('<link rel="stylesheet" href="/assets/style.css">',
                      "<style>\n" + css + "\n</style>")
    doc = re.sub(r'<script src="/assets/app.js" defer></script>',
                 "<script>\n" + js + "\n</script>", doc)
    doc = doc.replace('<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">', "")
    doc = doc.replace('<link rel="apple-touch-icon" href="/assets/favicon.svg">', "")
    doc = re.sub(r'<link rel="canonical"[^>]*>', "", doc)
    doc = re.sub(r'<link rel="alternate"[^>]*>', "", doc)
    # Preview-only: keep internal links inert so the frame does not 404.
    doc = re.sub(r'href="/(?:en/)?[a-z\-]*\.html(#[^"]*)?"', 'href="#"', doc)
    doc = doc.replace('href="/en/"', 'href="#"').replace('href="/"', 'href="#"')

    with open(OUT, "w", encoding="utf-8") as fh:
        fh.write(doc)
    print("wrote", OUT, round(os.path.getsize(OUT) / 1024), "KB")


if __name__ == "__main__":
    main()
