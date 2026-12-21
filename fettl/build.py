#!/usr/bin/env python3
"""Build the Fettl concept site.

Each file in src/pages/ starts with a header comment:

    <!--
    title: Page title
    description: Meta description
    nav: how | pricing | results | sectors | about | faq | (blank)
    cta: none            (optional: leave out the shared CTA band)
    -->

The rest of the file is the page body. The build wraps it in the shared
head, nav, CTA band and footer, and writes it to site/<name>.html.
The homepage (src/home.html) is the v2 homepage, copied with its nav and
footer links pointed at the other pages.

Run: python3 fettl/build.py
"""
import os
import pathlib
import re
import shutil

ROOT = pathlib.Path(__file__).resolve().parent
SRC = ROOT / "src"
OUT = pathlib.Path(os.environ.get("FETTL_OUT", ROOT / "site"))

NAV = [
    ("how", "how-it-works.html", "How it works"),
    ("pricing", "pricing.html", "Pricing"),
    ("results", "results.html", "Results"),
    ("sectors", "sectors.html", "Sectors"),
    ("about", "about.html", "About"),
    ("faq", "faq.html", "FAQ"),
]

FONTS = (
    '<link rel="preconnect" href="https://fonts.googleapis.com">\n'
    '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
    '<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,500..900'
    '&amp;family=Inter:wght@400;500;600&amp;family=JetBrains+Mono:wght@400;500&amp;display=swap" rel="stylesheet">'
)

CONCEPT = (
    '<div class="concept"><b>CONCEPT</b> · A redesign idea for fettl.tech, not the live site. '
    'Text in <span class="ph">[brackets]</span> needs real figures.</div>'
)


def nav(active):
    links = "\n".join(
        f'<a href="{href}"{" aria-current=page" if key == active else ""}>{label}</a>'
        for key, href, label in NAV
    )
    return f"""<nav class="nav" aria-label="Main">
<a href="index.html" class="logo">fettl</a>
<div class="links">
{links}
</div>
<a href="contact.html" class="cta-s">Check your site →</a>
</nav>"""


CTA = """<section class="cta">
<div class="cta-box" data-reveal>
<div>
<h2 class="disp h2">See what your site <span class="hl">would save</span></h2>
<p>Tell us your sector and electricity spend. Chris replies within one working day with an estimate.</p>
</div>
<div class="btns" style="margin-top:0">
<a class="btn btn-dark" href="contact.html">Check if your site qualifies</a>
<a class="btn btn-light" href="pricing.html">How the 50/50 works</a>
</div>
</div>
</section>"""

FOOTER = """<footer class="foot">
<div class="foot-grid">
<div><div class="logo">fettl</div><p class="mt16 small">Energy monitoring that pays for itself. You pay nothing up front, and half the verified saving after it's made.</p></div>
<div><h4>Fettl</h4><ul>
<li><a href="how-it-works.html">How it works</a></li>
<li><a href="pricing.html">Pricing</a></li>
<li><a href="results.html">Results</a></li>
<li><a href="faq.html">FAQ</a></li>
</ul></div>
<div><h4>What we monitor</h4><ul>
<li><a href="refrigeration.html">Refrigeration</a></li>
<li><a href="compressed-air.html">Compressed air</a></li>
<li><a href="heating.html">Heating</a></li>
</ul></div>
<div><h4>Sectors</h4><ul>
<li><a href="brewing.html">Brewing and drinks</a></li>
<li><a href="cold-storage.html">Cold storage</a></li>
<li><a href="meat-and-poultry.html">Meat and poultry</a></li>
<li><a href="food-and-dairy.html">Food and dairy</a></li>
</ul></div>
<div><h4>Company</h4><ul>
<li><a href="about.html">About</a></li>
<li><a href="contact.html">Contact</a></li>
<li><a href="mailto:sales@fettl.tech">sales@fettl.tech</a></li>
</ul></div>
</div>
<div class="foot-base">
<span>Fettl Tech Ltd, Worthing, West Sussex</span>
<a href="#">Privacy and cookies</a>
<a href="#">Website terms</a>
</div>
</footer>"""


def parse(path):
    text = path.read_text()
    m = re.match(r"\s*<!--(.*?)-->\s*", text, re.S)
    if not m:
        raise SystemExit(f"{path.name}: missing header comment")
    meta = {}
    for line in m.group(1).strip().splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            meta[k.strip()] = v.strip()
    for key in ("title", "description"):
        if not meta.get(key):
            raise SystemExit(f"{path.name}: header needs {key}")
    return meta, text[m.end():]


def page(meta, body):
    cta = "" if meta.get("cta") == "none" else CTA
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>{meta['title']}</title>
<meta name="description" content="{meta['description']}">
<meta property="og:title" content="{meta['title']}">
<meta property="og:description" content="{meta['description']}">
{FONTS}
<link rel="stylesheet" href="assets/site.css">
</head>
<body>
{CONCEPT}
<div class="wrap">
{nav(meta.get('nav', ''))}
<main>
{body.strip()}
</main>
{cta}
{FOOTER}
</div>
<script src="assets/site.js"></script>
</body>
</html>
"""


def home():
    """Copy the v2 homepage and point its links at the site's pages."""
    src = (SRC / "home.html").read_text()
    links = "\n".join(f'<a href="{href}" style="text-decoration: none; white-space: nowrap">{label}</a>' for _, href, label in NAV)
    src = re.sub(
        r'(<div class="hide-sm"[^>]*>)(.*?)(</div>)',
        lambda m: '<div class="navlinks" style="display: flex; gap: 26px; font-size: 15px; color: #5B605A; flex-grow: 1; justify-content: center">\n'
        + links + "\n</div>",
        src, count=1, flags=re.S,
    )
    src = src.replace(
        '<a href="#qualify" style="margin-left: auto; background: #121512;',
        '<a href="contact.html" style="margin-left: auto; background: #121512;', 1)
    src = src.replace(
        "@media (max-width:760px){.f2 .hide-sm{display:none!important}}",
        "@media (max-width:760px){.f2 .hide-sm{display:none!important}}\n"
        "@media (max-width:900px){.f2 .navlinks{order:3;flex-basis:100%;justify-content:flex-start!important;"
        "overflow-x:auto;gap:22px!important;scrollbar-width:none}.f2 .navlinks::-webkit-scrollbar{display:none}.f2 .navlinks{-webkit-mask-image:linear-gradient(90deg,#000 85%,transparent);mask-image:linear-gradient(90deg,#000 85%,transparent)}"
        ".f2 nav{gap:10px 16px!important}}", 1)
    # Footer: add the page links.
    src = src.replace(
        '<a href="#">Privacy and cookies</a>',
        '<a href="results.html">Results</a>\n<a href="sectors.html">Sectors</a>\n<a href="about.html">About</a>\n'
        '<a href="faq.html">FAQ</a>\n<a href="#">Privacy and cookies</a>', 1)
    src = src.replace("<body>", "<body>\n" + CONCEPT.replace('class="ph"', 'style="background:#FEF3C7;color:#6B5200;padding:0 4px;border-radius:4px"')
                      .replace('class="concept"', 'style="background:#121512;color:#B6C2BA;font-size:12px;text-align:center;padding:8px 16px;font-family:\'JetBrains Mono\',monospace"')
                      .replace("<b>", '<b style="color:#6EE7A0;font-weight:500">'), 1)
    src = src.replace("<head>", '<head>\n<meta name="robots" content="noindex, nofollow">', 1)
    return src


def main():
    if OUT.exists():
        shutil.rmtree(OUT)
    (OUT / "assets").mkdir(parents=True)
    for f in (SRC / "assets").iterdir():
        shutil.copy(f, OUT / "assets" / f.name)
    names = []
    for p in sorted((SRC / "pages").glob("*.html")):
        meta, body = parse(p)
        (OUT / p.name).write_text(page(meta, body))
        names.append(p.name)
    (OUT / "index.html").write_text(home())
    names.append("index.html")
    import variants
    names += variants.make(OUT)
    # Check that every local link points at a page that exists.
    missing = set()
    for n in names:
        for href in re.findall(r'href="([^"#:]+\.html)', (OUT / n).read_text()):
            if not (OUT / href).exists():
                missing.add(f"{n} -> {href}")
    print(f"Built {len(names)} pages in {OUT}")
    if missing:
        print("Broken links:\n  " + "\n  ".join(sorted(missing)))


if __name__ == "__main__":
    main()
