#!/usr/bin/env python3
"""Scan the site's visible copy for AI tells.

The patterns follow the ai-tells list. Literal entries are matched as
words; constructional entries are matched as rough shapes, so read every
hit in context before you change it.

Run: python3 fettl/scan_tells.py            (all pages)
     python3 fettl/scan_tells.py pricing    (pages whose name contains "pricing")
"""
import html
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent
FILES = [ROOT / "src" / "home.html"] + sorted((ROOT / "src" / "pages").glob("*.html"))

PATTERNS = [
    ("Punctuation: em dash", r"—"),
    ("Filler affirmation", r"\b(genuine(ly)?|honest(ly)?|truly)\b"),
    ("Performative availability", r"\b(quick one|happy to jump|no pressure|no (problem|worries) at all)\b"),
    ("Performed emotion: land/matter", r"\b(lands?|landing|landed)\b|\bmatters?\b|\bwe care\b"),
    ("Unnamed transformation", r"\bsomething (shifts|changes|happens)\b|\bfrom the moment\b"),
    ("The kind of X that makes you Y", r"\bthe kind of\b|\bmakes you (pay attention|sit up|rethink)"),
    ("Stock specifics", r"\btuesday\b|\bin real time\b"),
    ("Atmospheric adjective", r"\bquiet(ly)?\b|\bgentl(e|y)\b"),
    ("Moments framing", r"\bmoments?\b"),
    ("Unearned insider claim", r"\b(no ?one|nobody) (watches|knows|notices|thinks|realises|looks)\b|\bmost \w+ (miss|skip|haven't)\b|\bhaven't noticed\b|\bthe part most\b"),
    ("Self-labelling quality", r"\b(simple|clear|honest|calm|practical|straight) (guide|answer|framework|version|piece|read)\b|\bput (simply|concretely|plainly)\b|\bstated plainly\b|\bproperly\b|\bin plain (words|english)\b"),
    ("Announcing force", r"\b(powerful line|killer stat|strongest argument)\b"),
    ("Cliché", r"\bhiding in plain sight\b|\b(entire|whole) (game|ballgame|thing)\b|\bwearing\b|\bdressed up\b|\bin disguise\b|\bheavy lifting\b|\blives in\b"),
    ("Comparative swagger", r"\b(other|\w+) (can't|cannot|doesn't|don't) (touch|reach)\b|\bonly promises\b|\bsolves what\b"),
    ("Faux-reflective signpost", r"\bworth knowing\b|\bkeep coming back\b"),
    ("Vague evaluative filler", r"\bsomething real\b|\ba real (step|reply|difference)\b|\bdoing real work\b"),
    ("Epigram closer", r"\bwhich is why\b"),
    ("Coaching closer", r"\bthe spine\b|\bfair hit\b|\bsharpen\b|\bsay the word\b|\bthe arc\b|\bcaveat\b"),
    ("Antithesis formula", r"\bnot just\b|\bisn't just\b|\bnot only\b.*\bbut\b|\bdoesn't mean\b"),
]


def visible_text(raw):
    raw = re.sub(r"<!--.*?-->", " ", raw, flags=re.S)
    raw = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", raw, flags=re.S | re.I)
    raw = re.sub(r"<br\s*/?>", " ", raw)
    raw = re.sub(r"</(p|h\d|li|div|td|th|summary|dd|dt|span class=\"more\")>", "\n", raw)
    text = html.unescape(re.sub(r"<[^>]+>", " ", raw))
    return [re.sub(r"\s+", " ", l).strip() for l in text.split("\n") if l.strip()]


def main():
    only = sys.argv[1] if len(sys.argv) > 1 else ""
    total = 0
    for f in FILES:
        if only and only not in f.name:
            continue
        lines = visible_text(f.read_text())
        hits = []
        for line in lines:
            for name, pat in PATTERNS:
                for m in re.finditer(pat, line, re.I):
                    s = max(0, m.start() - 50)
                    hits.append(f"  [{name}] ...{line[s:m.end() + 50]}...")
        if hits:
            print(f"\n{f.name}: {len(hits)}")
            print("\n".join(hits))
            total += len(hits)
    print(f"\nTotal hits: {total}")


if __name__ == "__main__":
    main()
