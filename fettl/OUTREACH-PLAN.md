# Fettl: 100-company outreach test

A plan for a four-week test of cold outreach to 100 UK food and drink sites. The goal is to find out whether outreach gets meetings, at a small cost, before Fettl spends more on it.

Text in [brackets] needs a real fact from Fettl before anything is sent.

## 1. Rules before you start

**Do not use Zevero's systems for this.** That means no Zevero HubSpot, Apollo, Clay, ZoomInfo, mailboxes or domains. Those tools are paid for by Zevero, and Zevero is responsible for the contact data in them. The licences cover Zevero's own sales. If a Fettl email goes from a Zevero domain and people mark it as spam, Zevero's own email delivery suffers. Fettl must use its own accounts (section 4).

**Fettl sends, as Fettl.** The emails go out from Chris Lewington's name on a Fettl domain, and Chris or Will answers the replies. George can build the list, write the copy and set up the tools, but only with Chris's agreement to send in his name.

**UK law (PECR and UK GDPR):**
- You can email a limited company or an LLP at a work address without consent. You must say who you are and give a way to opt out.
- Sole traders and partnerships need consent. Remove them from the list. Most small breweries are limited companies, but check each one on Companies House.
- Use legitimate interest as the lawful basis. Write a one-page legitimate interests assessment, and record the source and date for each contact.
- Before you phone anyone, check the number against the Corporate Telephone Preference Service (CTPS).
- Each email must have an opt-out line and Fettl's postal address.

This is a working guide, not legal advice.

## 2. Who to contact

**The companies (100 in total):** UK food and drink manufacturers that run heavy cooling, compressed air or process heat, with about 50 to 500 staff or a turnover above about £10M.

| Segment | How many | Where to find them |
|---|---|---|
| Breweries and cideries | 40 | Companies House, SIC code 11050 (manufacture of beer); SIBA member list; brewery news |
| Meat and poultry | 20 | FSA list of approved establishments; SIC 10110, 10120, 10130 |
| Dairy | 20 | FSA list of approved establishments; SIC 10511, 10512 |
| Cold storage and chilled food | 20 | Companies House search for "cold store"; Cold Chain Federation members |

Remove the current customers and named references: Left Handed Giant, Northern Monk, Siren, Vault City and Kirkstall.

**The people (about 2 at each company, so about 200 contacts):**
1. **First contact:** Engineering Manager, Facilities Manager, Head of Engineering, or Site/Plant Manager.
2. **Second contact:** Operations Director or Finance Director. They get a shorter version (section 5).

**Two tiers:**
- **Tier 1 (20 companies):** sites near the case-study breweries, or sites with a news signal such as a new line, an expansion, an energy contract renewal or a sustainability report. Research each one by hand. They get email, LinkedIn and one phone call.
- **Tier 2 (80 companies):** email only. They get one personal line, written by segment.

## 3. Numbers to expect

From the benchmarks in `skills/cold-email/references/benchmarks.md`: manufacturing gets about 6% replies, and a list that is not based on signals needs about 100 to 200 contacts for each meeting.

| Step | Estimate for 200 contacts |
|---|---|
| Replies | 8 to 14 |
| Positive replies | 3 to 6 |
| Meetings | 1 to 3 |

**Decide at the end of week 4:**
- **Continue and grow:** 5% replies or more, and 2 or more meetings.
- **Change the copy or the list, then test again:** 2% to 5% replies, or 1 meeting.
- **Stop email and use events, referrals and LinkedIn:** below 2% replies and no meetings.

Do not measure opens. Turn open tracking off.

## 4. Tools (Fettl's own accounts)

| Job | Tool | Cost |
|---|---|---|
| Company list | Companies House advanced search (free), FSA list (free) | £0 |
| Find people | LinkedIn Sales Navigator free trial, or Apollo free plan on a Fettl login | £0 to about £80 |
| Find and check emails | Hunter or Apollo, then check each address with a verifier (Truelist or similar) | About £30 to £50 |
| Send the sequence | Instantly or lemlist, one month | About £30 to £60 |
| Sending domains | 2 new domains, for example getfettl.co.uk and fettlenergy.co.uk, each sending to fettl.tech | About £20 |
| Mailboxes | 2 Google Workspace mailboxes on each domain, 4 in total | About £25 a month |
| Track contacts and replies | One Google Sheet, or HubSpot free CRM on a Fettl account | £0 |

**Sending setup (from `skills/cold-email/references/deliverability.md`):**
- Never send from fettl.tech. Use the new domains only.
- Set up SPF, DKIM and DMARC on each domain.
- Warm up the mailboxes for 3 weeks before the first cold email.
- Send no more than 20 emails a day from each mailbox. Four mailboxes give 80 a day, which is enough for 200 contacts and their follow-ups.
- Write the emails in plain text: no images, and no link in the first email.
- Stop a campaign if more than 2% of emails bounce.

**Timeline:**
- **Now to 10 January:** buy the domains, set up the mailboxes, start the warm-up, and build the list.
- **13 January (Wednesday):** first emails go out to tier 2 (Tuesday to Thursday, 9 to 11am).
- **14 January:** tier 1 starts.
- **10 February:** review the results.

## 5. The sequence

Send from Chris. Every email is plain text and under 100 words. Reply to the same thread each time, so each follow-up has the same subject line.

**Signature for every email:**
> Chris Lewington, co-founder, Fettl
> [Postal address]
> We found your details on [source]. Reply "no" and I won't email you again.

### Email 1 (day 1). Subject: energy at {{site}}

> Hi {{first_name}},
>
> {{personal line, for example: Saw that {{company}} added a second canning line this year.}} More plant usually means more chillers and compressors that keep running when production stops.
>
> We fit sensors to each big machine at no cost to you, and our software tells your team when one wastes energy. Left Handed Giant in Bristol cut whole-site electricity by 27%.
>
> We invoice half of the saving, after it shows on the meters. You pay nothing if the meters show no saving.
>
> Worth a look for {{site}}?

**Personal lines by segment, for tier 2:**
- **Brewery:** "Glycol chillers at most breweries run colder than the tanks need."
- **Meat and poultry:** "Chillers and blast freezers at meat plants often run at full load after the shift ends."
- **Dairy:** "Cooling and CIP heating are usually the largest energy users at a dairy site."
- **Cold storage:** "At most cold stores, the defrost schedule hasn't changed since commissioning."

Before you use these lines, ask Chris to confirm that each one matches what Fettl sees on site.

### Email 2 (day 4). The risk questions

> Hi {{first_name}},
>
> The first thing engineering managers ask me is whether fitting the sensors stops production. It doesn't. We fit them while the plant runs, on any make of machine. They use their own connection, off your IT network, and we don't change any settings. Your team or your contractor makes each change.
>
> Is energy your area, or should I talk to someone else at {{company}}?

### Email 3 (day 9). An example prompt

> Hi {{first_name}},
>
> Here is an example of a prompt our software sends to your team by WhatsApp or email:
>
> "Compressor 2 ran unloaded from 22:00 to 04:00. Set it to shut down outside packaging hours."
>
> Many fixes like this fit into contractor visits you already pay for. With prompts like these, Northern Monk cut whole-site electricity by 12% and Siren by 11%.
>
> Shall I send you the Left Handed Giant case study?

### Email 4 (day 17). Last email

> Hi {{first_name}},
>
> This is my last email. If energy cost is on your list for this year, reply with your rough annual electricity spend. I'll send back an estimate of the saving and what our invoice would be.
>
> If someone else at {{company}} looks after energy, a name would help.

### Email for the second contact (Operations or Finance Director, day 3)

> Hi {{first_name}},
>
> I have written to {{engineering contact}} about energy at {{site}}. In short: we fit sensors to your chillers, compressors and heaters at no cost, and we invoice half of the measured saving after it happens. You spend no capital, and there is no invoice without a saving. Left Handed Giant cut whole-site electricity by 27%.
>
> Would it help if I sent a one-page estimate for {{site}}?

### Extra steps for tier 1

| Day | Step |
|---|---|
| 2 | Look at their LinkedIn profile. Send a connection request with no note, or with a short one: "Hi {{first_name}}, I work with breweries and food sites on plant energy. Happy to connect." |
| 6 | Phone the site (check the CTPS first). Ask for the engineering manager. If you get voicemail: "Hi {{first_name}}, Chris from Fettl. I emailed about energy at {{site}}. My number is [number]. Thanks." |
| 11 | If they accepted on LinkedIn, send one message: "Thanks for connecting. Did my email about {{site}} reach you? Happy to send the Left Handed Giant numbers if they're useful." |

**When anyone replies on any channel, stop all the other steps for that person at once.**

## 6. Replies

- Answer positive replies within one hour on working days. Offer two times for a call, plus a booking link.
- Sort each reply into one of these: interested, wants information, objection, not now, wrong person, out of office, or remove me.
- "Remove me" or "no": stop at once, delete the contact, and never email them again.
- "Wrong person": thank them and email the person they name. Say who sent you.
- "Not now": ask when to come back, and put the date in the sheet.

**Answers to the common objections:**
- **"We already have a BMS."** "We don't replace it. The sensors add a meter to each big machine, so you can see which one uses the energy."
- **"We have an energy broker."** "Your broker sets the price per unit. We cut the units. The two work together."
- **"What's the catch?"** "We only get paid from a saving we can measure on our meters. [Contract term and exit terms.]"

## 6a. Using Apollo with Chris's company list

Use an Apollo account in Fettl's name, on a Fettl email address. Do not use a Zevero Apollo seat.

1. **Prepare the list.** Make a CSV with one row for each company and these columns: `company_name, website_domain, segment, tier`. The domain matters most, because Apollo matches on the domain more reliably than on the name.
2. **Import the companies.** In Apollo, go to Companies (Accounts), import the CSV, and save the companies as a list called "Fettl test 1".
3. **Find the people.** In People search, filter by Company lists = "Fettl test 1", Location = United Kingdom, and these job titles: Engineering Manager, Head of Engineering, Facilities Manager, Maintenance Manager, Site Manager, Plant Manager, Operations Director, Operations Manager, Technical Director, Finance Director.
4. **Choose 1 or 2 people at each company.** Take the best engineering or facilities contact first, then one operations or finance contact. Save them to a people list.
5. **Get and check the emails.** Reveal the work emails, which uses credits. Run the export through a separate verifier, and remove any address that is not "valid". Remove personal addresses (Gmail, Hotmail and similar).
6. **Check the entity type.** Look up each company on Companies House. Remove sole traders and partnerships.
7. **Send.** Either connect the Fettl sending mailboxes to Apollo and build the four emails as an Apollo sequence, or export the CSV to Instantly. In both cases, turn off open and click tracking and keep each mailbox to 20 sends a day.
8. **Log replies** in the tracking sheet, or in Apollo if Fettl uses it as its CRM.

Check the credits on Fettl's Apollo plan before step 5. About 200 contacts need about 200 email reveals, and the free plan may not have enough.

## 7. Tracking sheet

Use one row for each contact, with these columns:

`company, segment, tier, site_town, sic_code, entity_type, first_name, last_name, role, email, email_verified, linkedin_url, phone, ctps_checked, source, source_date, personal_line, email1_date, email2_date, email3_date, email4_date, linkedin_status, call_date, reply_date, reply_type, meeting_date, notes`

A blank copy is in `fettl/outreach-list-template.csv`.

## 8. What Fettl must confirm first

1. Chris agrees to send in his name, from Fettl domains.
2. Fettl's postal address for the signature.
3. That each segment line matches what Fettl sees on site.
4. The contract term and exit terms (for the "What's the catch?" reply).
5. Typical team hours a month, if a prospect asks.
6. That Left Handed Giant, Northern Monk and Siren agree to be named in cold email.
