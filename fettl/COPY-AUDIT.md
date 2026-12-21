# Copy audit: AI tells and facilities-manager rewrite

Scope: all 20 pages of the Fettl site concept (home plus 19 pages).
Method: a literal scan against the ai-tells list (`python3 fettl/scan_tells.py`), then a read of every page and heading against the full list for the constructional tells a script cannot catch. After the rewrite the scanner finds 0 hits and there are no em dashes.

## AI tells found and fixed

### Mechanical (found by the scanner: 24 hits before, 0 after)

- **Stock specifics:** "the next brew is Tuesday" on 6 pages, plus "Tuesday's visit". The same day in every example reads as a default. Now each example uses a different day.
- **Performed emotion:** "the bill lands every month" and "The saving lands first. The invoice follows." (home and pricing). Now "the bill comes in every month" and "You see the saving first. The invoice comes after."
- **Filler affirmation:** "That keeps us honest about which sites we take on" (pricing). Cut.
- **Unearned insider claim:** "the one nobody watches until it breaks" (refrigeration, sectors). Replaced with what the BMS does and what Fettl measures.
- **Antithesis slogan:** "Holding temperature doesn't mean running well". Now "A chiller in range can still waste electricity".
- **Atmospheric adjective:** "when the site is quiet", "a quiet month". Now a shutdown, and "a month with less production".
- **Cliché:** "Four systems do the heavy lifting". Now "Four systems the agent checks first".
- **Comparative jab:** "everything we don't touch". Now "other loads with no Fettl sensors on them".
- **Self-labelling:** "From this form to a straight answer", "A straight answer". Now "Four steps to a yes or no".
- **Em dash:** the "before — now" chart legend. Now "Dashed: before / Solid: now".

### Constructional (found by reading)

- **Fragment drum beats and mirrored slogan pairs:** "Fit. Find. Prompt. Prove.", "One action. The right person.", "Your team acts. We do the rest.", "Sensors on. Production running.", "Nothing now. Half, later.", "Chillers, freezers, hot water. All night.", "Three breweries, three baselines", "Built by a brewer, for the brewhouse", "Your alarms catch breakdowns. We catch the waste.", "Sensors on your plant. Fixes sent to your team.", "We run the monitoring. You make the changes." Replaced with headings that name the topic.
- **The same line on five pages:** "No capital spend. Half the saving, after." Now each page has its own plain heading.
- **Epigram closers:** "A dashboard nobody opens saves nothing.", "A datasheet tells you what a chiller can do. Measuring tells you what it's doing.", "So the measurement comes first, before anyone changes a thing." Cut, or turned into a plain statement.
- **Personification:** "Fans that never rest", "machines that never clock off". Now literal descriptions.
- **Insider "most":** "Most can run for years before anyone notices", "Most plant is commissioned for peak production". Now stated without the claim about other people.
- **Unconfirmed claim:** "follows up until the data shows it's done". Removed.

## Rewrite for facilities managers

The copy now answers a facilities manager's first questions on every page, near the top:

- **Production:** sensors fitted while the plant runs, any make.
- **IT, BMS and controls:** the sensors use their own connection, off the IT network. The BMS stays as it is. Fettl does not change settings; the site team or contractor makes each change.
- **Contractors:** many fixes fit into service (PPM) visits the site already pays for.
- **Workload:** each prompt is one job for one person, written like a work order (machine, fault, action, who, when).
- **Approval:** nothing to buy and no capital request. Pricing has an "Answers for your MD and finance" block with an "Email this to finance" button.
- **Proof:** "baseline" is explained as how much each machine used before any change, measured on Fettl's meters.

Other changes:
- The FAQ is reordered: production and fitting, contractors and your team, and BMS/controls/IT come first, then money.
- Case studies are told from the plant room: who handled the prompts, which fixes were made at existing visits, and what was shown to the MD.
- There is one main action everywhere, "Check if your site qualifies", and one secondary action, "How the 50/50 works".
- The homepage problem statement keeps "Millions on energy. Prices you can't control. No time to fix it." and now says it from the facilities manager's side: "When the bill goes up, finance asks you why."

## Facts Fettl must confirm

The rewrite added these placeholders, because facilities managers will ask:

- How long fitting takes (per site and per machine)
- RAMS, insurance, site induction and hygiene rules for fitters
- Whether any isolation or electrical work is needed
- Typical hours a month a site team spends on prompts
- Energy report format and how often it is sent
- Whether Fettl can use existing sub-meter data, or export data to a BMS or reporting tools
- How prompts take account of Legionella controls (heating page)
- What data is needed for the first look (bills, half-hourly data, plant list)
- The survey format (on site or remote)

These were already placeholders and still are: contract term and exit terms, baseline normalisation for output and weather, monthly or annual billing, the sample behind the 11% average, customer quotes, and the per-site details in each case study.

## Statements to check with Fettl

These follow from the confirmed model (prompts to people, sensors on their own connection), but Fettl has not stated them in these words:

- "Fettl does not change any settings: your team or your contractor makes each change."
- "Your BMS stays as it is."
- "Fettl's engineers check what the agent finds before a prompt goes out."
- The heating FAQ on Legionella is general guidance, with a placeholder for Fettl's own process.
