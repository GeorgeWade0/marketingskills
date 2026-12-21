# Fettl site concept: content and build brief

A redesign concept for fettl.tech (a UK energy-monitoring company). It is an exploration, not the live site. Every page uses the same look as the v2 homepage (`src/home.html`) and the shared styles in `src/assets/site.css`.

## The offer (confirmed by the client)

- Fettl fits sensors to a site's big machines (chillers, compressors, heaters) **at no cost**. Any make. Fitted without stopping production. Own connection, off the customer's IT network.
- An **energy monitoring agent** reads every machine **every 30 seconds**, finds waste, and sends **prompts** to the person who can act: on the **web dashboard/app**, by **email** or on **WhatsApp**.
- Fixes are made by the customer's own staff or their existing contractors, often in **visits they already pay for**, so they get more from existing refrigeration contracts at no extra cost.
- Fettl measures each saving against a **baseline on its own meters**.
- **Payment: nothing up front. 50/50 split of the verified saving, invoiced after the saving.** Example: save £100k, Fettl invoices £50k, after. "No saving, no invoice."
- Dashboard has unlimited users. Fettl engineers check what the agent finds.

## Facts you may use

- Founders: **Chris Lewington**, co-founder, former head brewer, 13 years in brewing and plant-room engineering, built the Fettl platform. **Will Todd**, co-founder, 28 years in plant-room and energy engineering.
- Company: Fettl Tech Ltd, Worthing, West Sussex. Email sales@fettl.tech. Chris replies to enquiries within one working day.
- Customers saving with Fettl: Northern Monk, Siren Craft Brew, Left Handed Giant, Vault City, Kirkstall Brewery.
- Whole-site electricity cuts: **Left Handed Giant, Bristol, 27%**. **Northern Monk, Leeds, 12%**. **Siren, Reading, 11%**. Average across sites: **11%** (sample size and period unknown: always add `[N] sites, [PERIOD]` placeholder next to the average).
- Saving on the machines changed: **electric heating elements 46%, refrigeration 30%, compressed air 19%** (add `[N] sites, [PERIOD]` placeholder).
- Share of site electricity used for refrigeration: frozen food 60%, chilled ready meals 50%, confectionery 40%, breweries 35%, liquid milk processing 25%. Source: Carbon Trust Networks Project (2007); European Commission Joint Research Centre, best environmental management practice for the food and beverage sector. Always cite the source when you use these.
- Chiller physics (general knowledge, fine to use): COP = cooling delivered ÷ electricity used. 100 kW of cooling at COP 3 draws about 33 kW. Raising COP from 2.5 to 3.5 on a 100 kW year-round load saves about 100 MWh a year.
- Typical waste: plant running with no load (nights, weekends, between runs); set points colder/hotter than the product needs; poor part-load running; short-cycling and machines fighting each other; defrosts and controls left at commissioning settings; wear and fouling (dirty condensers, air leaks, refrigerant loss); compressors running unloaded; HLT/hot water reheated before it's needed.

## Do not invent

No other customer names, quotes, numbers, prices, certifications, awards, contract terms, years in business, team members or partners. Where a page needs one, put a placeholder: `<span class="ph">[What is needed]</span>`. Example prompts and machine findings may be shown only if labelled **ILLUSTRATIVE**. Open items that must stay placeholders: contract term and exit terms; how the baseline is normalised for output and weather; the sample behind the 11%; customer quotes; monthly or annual billing; per-site details of every case study; energy-price statistics.

## Voice

UK English. Plain, short sentences. Second person. Concrete over clever. Headlines are short and in the display style (they are upper-cased by CSS; write them in sentence case).
Banned: em dashes (—, use commas, colons or full stops; the arrow → in links is fine); "genuinely", "honestly", "seamless", "unlock", "leverage", "game-changer", "robust", "cutting-edge", "in real time", "quietly", "moments", "matters" as a closer, "not just X but Y", "the kind of X that makes you Y", calling your own copy "simple" or "clear", claims that "most people miss" something.

## Page file format

Each page is `src/pages/<name>.html`. Start with:

```html
<!--
title: Page title (shows in the browser tab and link previews)
description: One or two sentences for search and link previews.
nav: how | pricing | results | sectors | about | faq   (or leave blank)
cta: none   (only if the page has its own form; otherwise leave this line out)
-->
```

Then the body: a sequence of `<section>` elements. The build adds the concept banner, nav, a closing CTA band ("See what your site would save") and the footer, so do not write those. Links are flat and relative: `pricing.html`, `case-left-handed-giant.html`.

All pages: `index.html` (home), `how-it-works.html`, `pricing.html`, `results.html`, `sectors.html`, `about.html`, `faq.html`, `contact.html`, `404.html`, `case-left-handed-giant.html`, `case-northern-monk.html`, `case-siren.html`, `refrigeration.html`, `compressed-air.html`, `heating.html`, `brewing.html`, `cold-storage.html`, `meat-and-poultry.html`, `food-and-dairy.html`.

## Building blocks (see `src/pages/how-it-works.html` for a full example)

- Page hero: `<section class="hero grain dots">` with `.crumbs` breadcrumb, `h1.disp.h1`, `p.lead`, `.btns` of `a.btn.btn-dark` / `a.btn.btn-light`. Two-column hero: wrap in `.hero-split`.
- Sections: `section.sec`. Variants: `.grain.dk.tech` (near-black, grid), `.grain.pine` (dark green, dots), `.paper.band` (off-white with borders), `.blueprint` (engineering grid paper). Alternate light and dark sections so pages have rhythm.
- Headings: `p.eyebrow` then `h2.disp.h2`. Highlight words with `<span class="hl">` (green block), `.green-t`, `.mint-t` (on dark), `.orange-t` (problem/cost).
- Layout: `.cols` (two columns, `.wide-left` option), `.grid` (auto cards; `.g2`, `.g4`, `.gap0` for joined tiles).
- Cards: `.card` (`.paper`, `.dark`, `.green`, `.mint`). Make a whole card a link with `a.card` plus `<span class="more">Read it →</span>`.
- Big numbers: `.num`. Tags: `.tag` (`.rust`, `.amber`, `.dark`).
- Steps: `.steps > .step` with `.disp` number, `h3`, `p`. Vertical timeline: `ol.tl > li(.on)` with `.when`, `h3`, `p`.
- Table: `.tbl-wrap > table.tbl`; highlight the Fettl column with `class="us"`. Use `td.r` for right-aligned numbers.
- Bars: `.bar-row` > `.lbl` (two spans) + `.bar > i[data-w="46%"]` (animates in).
- At-a-glance facts: `dl.facts > div > dt + dd`.
- FAQ: `.faq > details > summary + div`. Group with `.faq-group > h2.disp`.
- Quote: `p.quote` + `p.who`. Placeholder photo: `<div class="photo">Photo: brewhouse plant room</div>`.
- Chat prompt bubbles: `.prompt` (dark) or `.prompt.light`, with `.mono` header line and `p`.
- Forms: `form.form[data-demo="doneId"]` with `label` > `input/select`, `.full` for full width, a `button`, and `<div class="form-done" id="doneId">…</div>` (forms do not send; this is a concept).
- Calculators: `input[type=range]`, `.readout`, `.seg[data-seg]` buttons with `aria-pressed` (fires a `segchange` event). Page-specific JS goes in a `<script>` at the end of the page body; `window.fettlMoney(n)` formats £.
- Add `data-reveal` to blocks that should fade in on scroll (not to the hero).
- Spacing helpers: `.mt8 .mt16 .mt24 .mt32 .mt48 .mt64`, `.center`, `.narrow`, `.mx`, `.muted`, `.small`, `.prose`.

Do not edit `site.css`, `site.js` or `build.py`. If you need a one-off style, add a small `<style>` block at the top of your page body with selectors scoped to a class unique to the page.

## Check your work

```bash
FETTL_OUT=/tmp/<your-dir>/site python3 fettl/build.py
```

Ignore "broken links" for pages other agents are writing. Then render each page you wrote at 390 px (iPhone 13) and 1440 px with Playwright (`require('playwright')` works; Chromium is installed) and look at the screenshots: no sideways scroll, nothing clipped, no overlapping text. Scan your copy for the banned words and for "—".
