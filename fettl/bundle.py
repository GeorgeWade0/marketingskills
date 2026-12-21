#!/usr/bin/env python3
"""Pack the built site into one HTML file that opens with a double-click.

Each page is stored in the file and shown in a full-window frame. Links
between pages switch the frame, and the browser's back button works.

Run after build.py:  python3 fettl/bundle.py
Writes:              fettl/fettl-site-concept.html
"""
import json
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent
SITE = ROOT / "site"
OUT = ROOT / "fettl-site-concept.html"

css = (SITE / "assets" / "site.css").read_text()
js = (SITE / "assets" / "site.js").read_text()

LINKER = """<script>
document.addEventListener('click', function (e) {
  var a = e.target.closest && e.target.closest('a');
  if (!a) return;
  var h = a.getAttribute('href') || '';
  if (/^[a-z0-9-]+\\.html(#.*)?$/.test(h)) { e.preventDefault(); parent.postMessage({ fettlGo: h }, '*'); }
  else if (h.charAt(0) === '#' && h.length > 1) {
    var t = document.getElementById(h.slice(1));
    if (t) { e.preventDefault(); t.scrollIntoView({ behavior: 'smooth' }); }
  }
}, true);
</script>"""

pages = {}
for p in sorted(SITE.glob("*.html")):
    html = p.read_text()
    html = html.replace('<link rel="stylesheet" href="assets/site.css">', "<style>\n" + css + "\n</style>")
    html = html.replace('<script src="assets/site.js"></script>', "<script>\n" + js + "\n</script>")
    html = re.sub(r"</body>", LINKER + "\n</body>", html, count=1)
    pages[p.name] = html

data = json.dumps(pages).replace("</", "<\\/")

shell = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>Fettl site concept</title>
<style>html,body{{margin:0;height:100%;background:#EFEDE8}}iframe{{border:0;width:100%;height:100%;display:block}}</style>
</head>
<body>
<iframe id="f" title="Fettl site concept"></iframe>
<script>
var PAGES = {data};
var f = document.getElementById('f');
function show(name) {{
  var parts = name.split('#');
  var page = PAGES[parts[0]] ? parts[0] : '404.html';
  f.srcdoc = PAGES[page];
  f.onload = function () {{
    var doc = f.contentDocument;
    var title = doc && doc.querySelector('title');
    document.title = title ? title.textContent : 'Fettl site concept';
    if (parts[1] && doc) {{ var t = doc.getElementById(parts[1]); if (t) t.scrollIntoView(); }}
  }};
}}
function current() {{ return decodeURIComponent(location.hash.slice(1)) || 'index.html'; }}
window.addEventListener('message', function (e) {{
  if (e.data && e.data.fettlGo) {{
    if (current() === e.data.fettlGo) show(e.data.fettlGo); else location.hash = e.data.fettlGo;
  }}
}});
window.addEventListener('hashchange', function () {{ show(current()); }});
show(current());
</script>
</body>
</html>
"""
OUT.write_text(shell)
print(f"Wrote {OUT} ({OUT.stat().st_size // 1024} KB, {len(pages)} pages)")
