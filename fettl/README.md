# Fettl site concept

A redesign concept for fettl.tech. It is an exploration, not the live site. Text in `[brackets]` needs real figures from Fettl before anyone outside sees it as finished.

- `src/home.html`: the v2 homepage (interactive plant view, calculator, timeline).
- `src/pages/*.html`: the other pages, as body content with a short header. See `BRIEF.md` for the facts, voice rules and building blocks.
- `src/assets/`: shared styles and script.
- `build.py`: wraps each page in the shared nav, CTA and footer and writes the site to `site/`.

## Build

```bash
python3 fettl/build.py
```

Open `fettl/site/index.html` in a browser. The pages link to each other with relative links, so the folder works from disk. Fonts load from Google Fonts, so you need internet.

## Share as a link (for WhatsApp)

From a computer with Node.js:

```bash
python3 fettl/build.py
npx wrangler pages deploy fettl/site --project-name fettl-concept
```

The first run asks you to log in to Cloudflare. The command prints a public link such as `https://fettl-concept.pages.dev`. Anyone with the link can open it.
