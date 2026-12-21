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

## Deploy as a separate site (Cloudflare Pages)

Use a Cloudflare account that has nothing to do with Zevero, or at least a new project name that no Zevero site uses.

1. Get the files on your computer:

   ```bash
   git clone https://github.com/GeorgeWade0/marketingskills.git
   cd marketingskills
   git checkout claude/rebuild-fettl-tech-970e6a-xbissx
   ```

   (Already cloned? Run `git fetch origin claude/rebuild-fettl-tech-970e6a-xbissx` and then `git checkout claude/rebuild-fettl-tech-970e6a-xbissx`.)

2. Deploy (needs Node.js 18 or later):

   ```bash
   npx wrangler login
   npx wrangler pages deploy fettl/site --project-name fettl-concept --branch main
   ```

   `wrangler login` opens your browser: sign in to the Cloudflare account you want to use. If wrangler asks which account, pick the non-Zevero one. The deploy prints a link such as `https://fettl-concept.pages.dev`.

3. Lock it to the people you choose:
   - Cloudflare dashboard → **Zero Trust → Access → Applications → Add an application → Self-hosted**.
   - Application domain: `fettl-concept.pages.dev`. Also add `*.fettl-concept.pages.dev` so preview links are locked too.
   - Add a policy: Action **Allow**, Include **Emails**, and list the addresses.
   - People who open the link enter their email and get a one-time code. Free for up to 50 users.

4. To update later: change files in `fettl/src/`, run `python3 fettl/build.py`, then run the deploy command again.

Every page has a `noindex` tag, so search engines do not list it.
