#!/usr/bin/env python3
"""Make colour variants of the homepage only.

build.py calls make(OUT) after it writes index.html. Each variant is a copy of
index.html with its colours swapped, saved as home-<name>.html. A small
switcher in the bottom-left corner of each version links them together.
The other pages keep the original green.
"""
import re

# Original colour -> role. Each palette below gives a colour for each role.
ROLES = {
    # accents
    "#157A3C": "acc", "#1F8A4C": "acc2", "#2F8F57": "acc3", "#14532D": "accdk",
    "#6EE7A0": "bright", "#EAF2EC": "tint", "#DDF3E4": "tint2", "#A7DDB9": "tint3",
    # warning (problem section, waste chips)
    "#FB923C": "warn", "#FDE7D3": "warnbg", "#9A3412": "warnfg",
    # darks
    "#121512": "ink", "#141614": "ink2", "#0F1F17": "deep", "#22332A": "deep2",
    "#2A3A31": "deep3", "#3A4A41": "deep4", "#4A5A51": "deep5",
    "#1E2420": "dg1", "#2A332E": "dg2", "#2D302C": "dg3", "#3E433D": "dg4",
    # muted text
    "#5B605A": "mut", "#9EA29A": "mut2", "#8FA197": "mut3", "#B6C2BA": "mut4",
    "#B9BCB5": "mut5", "#C8D5CC": "mut6",
    # paper and lines
    "#F6F5F1": "p1", "#EFEDE8": "p2", "#ECE9E2": "p3", "#ECEDE9": "p4",
    "#E4E1DA": "p5", "#E4E1D9": "p6", "#DAD7CF": "line", "#D3CFC6": "line2",
    "#C9C5BB": "line3", "#B8B4AA": "line4", "#B9B5AB": "line5",
}
RGBA = {"31,138,76": "acc2", "110,231,160": "bright", "18,21,18": "ink"}

PALETTES = {
    "navy": ("Navy and amber", {
        "acc": "#B45309", "acc2": "#C2570C", "acc3": "#D06A1C", "accdk": "#7C2D12",
        "bright": "#FBBF24", "tint": "#FEF3E2", "tint2": "#FDE9CC", "tint3": "#F8CF94",
        "warn": "#F87171", "warnbg": "#FEE2E2", "warnfg": "#991B1B",
        "ink": "#0B1220", "ink2": "#0E1524", "deep": "#0C1A2E", "deep2": "#1A2A40",
        "deep3": "#22344D", "deep4": "#34465F", "deep5": "#46586F",
        "dg1": "#1C2230", "dg2": "#283041", "dg3": "#2A2F3A", "dg4": "#3B4150",
        "mut": "#556070", "mut2": "#98A0AC", "mut3": "#8A9AAE", "mut4": "#B4C0CF",
        "mut5": "#B6BCC6", "mut6": "#C5D0DC",
        "p1": "#F5F6F8", "p2": "#ECEEF2", "p3": "#E9ECF0", "p4": "#ECEEF1",
        "p5": "#E1E5EB", "p6": "#E1E4EA", "line": "#D6DBE3", "line2": "#CDD3DC",
        "line3": "#C3CAD4", "line4": "#B3BBC6", "line5": "#B4BBC5",
    }),
    "teal": ("Slate and teal", {
        "acc": "#0E7490", "acc2": "#0F829F", "acc3": "#1A93B0", "accdk": "#164E63",
        "bright": "#67E8F9", "tint": "#E6F4F7", "tint2": "#D3EEF4", "tint3": "#9DDCEA",
        "warn": "#FB923C", "warnbg": "#FDE7D3", "warnfg": "#9A3412",
        "ink": "#111418", "ink2": "#13161A", "deep": "#0B2027", "deep2": "#17323A",
        "deep3": "#1F3D45", "deep4": "#2E4E57", "deep5": "#3E5F68",
        "dg1": "#1D2226", "dg2": "#282E33", "dg3": "#2B3035", "dg4": "#3B4248",
        "mut": "#57606A", "mut2": "#9AA1A9", "mut3": "#86A0A8", "mut4": "#B0C4CA",
        "mut5": "#B5BBC1", "mut6": "#C2D3D8",
        "p1": "#F4F6F7", "p2": "#EBEEF0", "p3": "#E7EBED", "p4": "#EBEEF0",
        "p5": "#DFE4E7", "p6": "#DFE3E6", "line": "#D3DADE", "line2": "#CAD2D6",
        "line3": "#C0C9CE", "line4": "#AFB9BF", "line5": "#B0BAC0",
    }),
    "brick": ("Charcoal and brick", {
        "acc": "#A63A1F", "acc2": "#B4441F", "acc3": "#C2552E", "accdk": "#6B2412",
        "bright": "#FDBA8C", "tint": "#FBEDE7", "tint2": "#F8E0D6", "tint3": "#EFB9A3",
        "warn": "#FACC15", "warnbg": "#FEF9C3", "warnfg": "#854D0E",
        "ink": "#181614", "ink2": "#1A1816", "deep": "#221A16", "deep2": "#332822",
        "deep3": "#3C302A", "deep4": "#4C3F38", "deep5": "#5C4F47",
        "dg1": "#221F1C", "dg2": "#2E2A26", "dg3": "#2F2C29", "dg4": "#423E3A",
        "mut": "#615B56", "mut2": "#A39D97", "mut3": "#A39286", "mut4": "#C7BAB0",
        "mut5": "#BDB7B1", "mut6": "#D6C8BE",
        "p1": "#F7F4EF", "p2": "#F0ECE5", "p3": "#ECE7DF", "p4": "#EEEBE6",
        "p5": "#E6E0D6", "p6": "#E6DFD5", "line": "#DCD5CA", "line2": "#D4CCC0",
        "line3": "#CBC2B5", "line4": "#BAB0A3", "line5": "#BBB1A4",
    }),
}

FILES = [("index.html", "Green (current)", "#1F8A4C")] + [
    (f"home-{k}.html", name, pal["acc2"]) for k, (name, pal) in PALETTES.items()]


def switcher(current):
    links = "".join(
        f'<a href="{f}" title="{n}" style="display:flex;align-items:center;gap:6px;'
        f'padding:5px 9px;border-radius:999px;text-decoration:none;color:#fff;font-size:12px;'
        f'{"background:rgba(255,255,255,.16);" if f == current else ""}">'
        f'<span style="width:12px;height:12px;border-radius:50%;background:{c};'
        f'box-shadow:0 0 0 1px rgba(255,255,255,.5)"></span><span class="fsw-l">{n}</span></a>'
        for f, n, c in FILES)
    return ('<style>@media(max-width:700px){.fsw .fsw-l{display:none}}</style>'
            '<div class="fsw" style="position:fixed;left:12px;bottom:12px;z-index:9999;display:flex;'
            'flex-wrap:wrap;gap:2px;max-width:calc(100vw - 24px);background:rgba(0,0,0,.82);'
            'padding:4px;border-radius:999px;font-family:Inter,sans-serif">'
            '<span class="fsw-l" style="color:#aaa;font-size:11px;padding:6px 6px 6px 9px">Colours</span>'
            + links + '</div>')


def recolour(html, pal):
    def hexsub(m):
        role = ROLES.get(m.group(0).upper())
        return pal[role] if role else m.group(0)
    html = re.sub(r"#[0-9A-Fa-f]{6}\b", hexsub, html)

    def rgbasub(m):
        role = RGBA.get(m.group(1).replace(" ", ""))
        if not role:
            return m.group(0)
        h = pal[role].lstrip("#")
        r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
        return f"rgba({r},{g},{b},{m.group(2)})"
    return re.sub(r"rgba\(([\d ,]+?),\s*([\d.]+)\)", rgbasub, html)


def make(out):
    base = (out / "index.html").read_text()
    for key, (_, pal) in PALETTES.items():
        f = f"home-{key}.html"
        html = recolour(base, pal).replace("</body>", switcher(f) + "\n</body>", 1)
        (out / f).write_text(html)
    (out / "index.html").write_text(base.replace("</body>", switcher("index.html") + "\n</body>", 1))
    return [f for f, _, _ in FILES[1:]]
