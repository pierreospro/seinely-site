#!/usr/bin/env python3
"""Static site generator for seinely.com — no dependencies, no framework.

Outputs: dist/*.html (FR at root), dist/en/*.html (EN), assets, sitemap, robots.
Run:  python3 build.py
"""

import datetime
import html
import os
import shutil

ROOT = os.path.dirname(os.path.abspath(__file__))
DIST = os.path.join(ROOT, "dist")
SITE = "https://seinely.com"
EMAIL = "contact@seinely.com"
YEAR = 2026

# slug: (fr_path, en_path)
ROUTES = {
    "home":     ("", "en/"),
    "products": ("produits.html", "en/products.html"),
    "studio":   ("studio.html", "en/studio.html"),
    "contact":  ("contact.html", "en/contact.html"),
    "legal":    ("mentions-legales.html", "en/legal-notice.html"),
    "privacy":  ("confidentialite.html", "en/privacy.html"),
}

NAV_LABEL = {
    "fr": {"products": "Produits", "studio": "Studio", "contact": "Contact"},
    "en": {"products": "Products", "studio": "Studio", "contact": "Contact"},
}

SKIP = {"fr": "Aller au contenu", "en": "Skip to content"}
MENU = {"fr": "Menu", "en": "Menu"}

RIVER = (
    '<svg class="river" width="560" height="320" viewBox="0 0 560 320" aria-hidden="true" '
    'style="right:-40px;top:120px">'
    '<path d="M-20 250 C 80 250, 90 150, 180 150 S 280 250, 360 210 S 470 90, 580 110" '
    'stroke-dasharray="900" stroke-dashoffset="900">'
    '<animate attributeName="stroke-dashoffset" from="900" to="0" dur="2.4s" fill="freeze" '
    'begin="0.3s" calcMode="spline" keySplines="0.22 0.61 0.36 1" keyTimes="0;1"/></path>'
    "</svg>"
)


def url(lang, key):
    return "/" + ROUTES[key][0 if lang == "fr" else 1]


def link(lang, key, text, cls=""):
    c = f' class="{cls}"' if cls else ""
    return f'<a href="{url(lang, key)}"{c}>{text}</a>'


def head(lang, key, title, desc, body_class=""):
    fr_p, en_p = ROUTES[key]
    alt = "en" if lang == "fr" else "fr"
    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{SITE}{url(lang, key)}">
<link rel="alternate" hreflang="fr" href="{SITE}/{fr_p}">
<link rel="alternate" hreflang="en" href="{SITE}/{en_p}">
<link rel="alternate" hreflang="x-default" href="{SITE}/{fr_p}">
<meta name="theme-color" content="#F2EEE4">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Seinely">
<meta property="og:locale" content="{'fr_FR' if lang == 'fr' else 'en_GB'}">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{SITE}{url(lang, key)}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/assets/favicon.svg">
<link rel="stylesheet" href="/assets/style.css">
<script type="application/ld+json">
{{"@context":"https://schema.org","@type":"Organization","name":"Seinely",
"url":"{SITE}","email":"{EMAIL}",
"description":"{html.escape(desc)}","areaServed":"FR"}}
</script>
</head>
<body{(' class=' + chr(34) + body_class + chr(34)) if body_class else ''}>
<a class="skip" href="#main">{SKIP[lang]}</a>
"""


def header(lang, key):
    nav = NAV_LABEL[lang]
    other = "en" if lang == "fr" else "fr"
    items = ""
    for k in ("products", "studio", "contact"):
        cur = ' aria-current="page"' if k == key else ""
        items += f'<a href="{url(lang, k)}"{cur}>{nav[k]}</a>'
    mob = ""
    for k in ("products", "studio", "contact"):
        mob += f'<li><a href="{url(lang, k)}">{nav[k]}</a></li>'
    return f"""<header class="head">
  <div class="wrap head__in">
    <a class="brand" href="{url(lang, 'home')}" aria-label="Seinely — home">
      Seinely<span class="brand__dot" aria-hidden="true"></span>
      <span class="brand__tag">{'studio' if lang == 'fr' else 'studio'}</span>
    </a>
    <nav class="nav" aria-label="{'Navigation principale' if lang == 'fr' else 'Main'}">{items}</nav>
    <div class="lang" role="group" aria-label="Langue">
      <a href="{url('fr', key)}" hreflang="fr" lang="fr" aria-current="{'true' if lang == 'fr' else 'false'}">FR</a>
      <a href="{url('en', key)}" hreflang="en" lang="en" aria-current="{'true' if lang == 'en' else 'false'}">EN</a>
    </div>
    <button class="burger" type="button" aria-expanded="false" aria-controls="mobile-nav" aria-label="{MENU[lang]}">
      <span></span>
    </button>
  </div>
</header>
<nav class="mobile" id="mobile-nav" aria-label="{'Menu' if lang == 'fr' else 'Menu'}">
  <div class="wrap"><ul>{mob}<li><a href="mailto:{EMAIL}">{EMAIL}</a></li></ul></div>
</nav>
"""


def footer(lang):
    if lang == "fr":
        cols = [
            ("Pages", [("products", "Produits"), ("studio", "Studio"), ("contact", "Contact")]),
            ("Informations", [("legal", "Mentions légales"), ("privacy", "Confidentialité")]),
        ]
        tag = "Studio de produits numériques<br>France"
        rights = "Tous droits réservés"
        made = "Aucun cookie · Aucun traceur · Polices auto-hébergées"
        links = ""
        for title, items in cols:
            links += f"<div><h4>{title}</h4><ul>" + "".join(
                f'<li><a href="{url(lang, k)}">{t}</a></li>' for k, t in items) + "</ul></div>"
        return f"""<footer class="foot">
  <div class="wrap">
    <div class="foot__top">
      <div class="foot__brand">Seinely.<small>{tag}</small></div>
      {links}
      <div><h4>Contact</h4><ul><li><a href="mailto:{EMAIL}" class="link">{EMAIL}</a></li></ul></div>
    </div>
    <div class="foot__bottom">
      <span>© <span data-year>{YEAR}</span> Seinely — {rights}</span>
      <span>{made}</span>
    </div>
  </div>
</footer>
<script src="/assets/app.js" defer></script>
</body>
</html>
"""
    cols = [
        ("Pages", [("products", "Products"), ("studio", "Studio"), ("contact", "Contact")]),
        ("Information", [("legal", "Legal notice"), ("privacy", "Privacy")]),
    ]
    links = ""
    for title, items in cols:
        links += f"<div><h4>{title}</h4><ul>" + "".join(
            f'<li><a href="{url(lang, k)}">{t}</a></li>' for k, t in items) + "</ul></div>"
    return f"""<footer class="foot">
  <div class="wrap">
    <div class="foot__top">
      <div class="foot__brand">Seinely.<small>Independent software studio<br>France</small></div>
      {links}
      <div><h4>Contact</h4><ul><li><a href="mailto:{EMAIL}" class="link">{EMAIL}</a></li></ul></div>
    </div>
    <div class="foot__bottom">
      <span>© <span data-year>{YEAR}</span> Seinely — All rights reserved</span>
      <span>No cookies · No trackers · Self-hosted fonts</span>
    </div>
  </div>
</footer>
<script src="/assets/app.js" defer></script>
</body>
</html>
"""


def build():
    import content_fr
    import content_en

    if os.path.isdir(DIST):
        shutil.rmtree(DIST)
    os.makedirs(os.path.join(DIST, "en"), exist_ok=True)
    os.makedirs(os.path.join(DIST, "assets", "fonts"), exist_ok=True)

    shutil.copy(os.path.join(ROOT, "src", "style.css"), os.path.join(DIST, "assets", "style.css"))
    shutil.copy(os.path.join(ROOT, "src", "app.js"), os.path.join(DIST, "assets", "app.js"))
    shutil.copy(os.path.join(ROOT, "src", "favicon.svg"), os.path.join(DIST, "assets", "favicon.svg"))
    src_fonts = os.path.join(ROOT, "src", "fonts")
    for f in os.listdir(src_fonts):
        if f.endswith(".woff2"):
            shutil.copy(os.path.join(src_fonts, f), os.path.join(DIST, "assets", "fonts", f))

    written = []
    for mod, lang in ((content_fr, "fr"), (content_en, "en")):
        for page in mod.PAGES:
            rel = ROUTES[page["key"]][0 if lang == "fr" else 1]
            path = os.path.join(DIST, rel)
            if rel == "" or rel.endswith("/"):
                path = os.path.join(path, "index.html")
            os.makedirs(os.path.dirname(path) or DIST, exist_ok=True)
            doc = (head(lang, page["key"], page["title"], page["desc"]) +
                   header(lang, page["key"]) +
                   "<main id=\"main\">\n" + page["body"] + "\n</main>\n" +
                   footer(lang))
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(doc)
            written.append(os.path.relpath(path, DIST))

    # robots + sitemap
    with open(os.path.join(DIST, "robots.txt"), "w", encoding="utf-8") as fh:
        fh.write("User-agent: *\nAllow: /\n\nSitemap: %s/sitemap.xml\n" % SITE)
    today = datetime.date(2026, 12, 3).isoformat()
    urls = []
    for k, (frp, enp) in ROUTES.items():
        for p in (frp, enp):
            urls.append(f"  <url><loc>{SITE}/{p}</loc><lastmod>{today}</lastmod>"
                        f"<changefreq>monthly</changefreq><priority>{'1.0' if not p or p=='en/' else '0.7'}</priority></url>")
    with open(os.path.join(DIST, "sitemap.xml"), "w", encoding="utf-8") as fh:
        fh.write('<?xml version="1.0" encoding="UTF-8"?>\n'
                 '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                 + "\n".join(urls) + "\n</urlset>\n")

    print("built %d pages" % len(written))
    for w in written:
        print("  ", w)


if __name__ == "__main__":
    build()
