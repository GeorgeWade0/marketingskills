# Fettl: 100-company outreach test

A plan for a four-week test of cold outreach to 100 UK food and drink sites. The goal is to find out whether outreach gets meetings, at a small cost, before Fettl spends more on it.

Text in [brackets] needs a real fact from Fettl before anything is sent.

## 1. Rules before you start

**Fettl sends, as Fettl.** The emails go out from Chris Lewington's name on a Fettl domain, and Chris or Will answers the replies. Others can help build the list and set up the tools, but nothing goes out in Chris's name until he has agreed the words.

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

**Sending setup:**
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

Ten steps over 21 days: four emails, three LinkedIn steps and three calls. Chris writes the words himself, using one template for each step. The templates are in `2-SEQUENCE-TEMPLATES.md`, and the same content is in `outreach-sequence.html`, which has boxes to write in.

| Day | Channel | Step |
|---|---|---|
| 1 | Email | Email 1: the opener |
| 3 | LinkedIn | Connection request |
| 5 | Email | Email 2: answer the worry (production, BMS, IT network) |
| 7 | Phone | Call 1, with a voicemail and a short recap email |
| 9 | LinkedIn | First message, only if they accepted |
| 12 | Email | Email 3: a short story from a similar site |
| 14 | Phone | Call 2, at a different time of day |
| 16 | LinkedIn | Second message or a voice note |
| 19 | Email | Email 4: the last email, with a saving estimate |
| 21 | Phone | Call 3, then pause for three months |

The second contact at each company (finance or operations) gets one email on day 3. Tier 2 companies can get the email steps only, if time is short. Check every phone number against the CTPS before a call.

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

Use an Apollo account in Fettl's name, on a Fettl email address.

1. **Prepare the list.** Make a CSV with one row for each company and these columns: `company_name, website_domain, segment, tier`. The domain matters most, because Apollo matches on the domain more reliably than on the name.
2. **Import the companies.** In Apollo, go to Companies (Accounts), import the CSV, and save the companies as a list called "Fettl test 1".
3. **Find the people.** In People search, filter by Company lists = "Fettl test 1", Location = United Kingdom, and these job titles: Engineering Manager, Head of Engineering, Facilities Manager, Maintenance Manager, Site Manager, Plant Manager, Operations Director, Operations Manager, Technical Director, Finance Director.
4. **Choose 1 or 2 people at each company.** Take the best engineering or facilities contact first, then one operations or finance contact. Save them to a people list.
5. **Get and check the emails.** Reveal the work emails, which uses credits. Run the export through a separate verifier, and remove any address that is not "valid". Remove personal addresses (Gmail, Hotmail and similar).
6. **Check the entity type.** Look up each company on Companies House. Remove sole traders and partnerships.
7. **Send.** Either connect the Fettl sending mailboxes to Apollo and build the sequence in Apollo (emails, plus LinkedIn and call tasks), or export the CSV to Instantly. In both cases, turn off open and click tracking and keep each mailbox to 20 sends a day.
8. **Log replies** in the tracking sheet, or in Apollo if Fettl uses it as its CRM.

Check the credits on Fettl's Apollo plan before step 5. About 200 contacts need about 200 email reveals, and the free plan may not have enough.

## 7. Tracking sheet

Use one row for each contact, with these columns:

`company, segment, tier, site_town, sic_code, entity_type, first_name, last_name, role, email, email_verified, linkedin_url, phone, ctps_checked, source, source_date, personal_line, email1_date, email2_date, email3_date, email4_date, linkedin_status, call_date, reply_date, reply_type, meeting_date, notes`

A blank copy is in `outreach-list-template.csv`. The columns now also include `secr_kwh` and `secr_source`.

## 8. What Fettl must confirm first

1. Chris agrees to send in his name, from Fettl domains.
2. Fettl's postal address for the signature.
3. That each segment line matches what Fettl sees on site.
4. The contract term and exit terms (for the "What's the catch?" reply).
5. Typical team hours a month, if a prospect asks.
6. That Left Handed Giant, Northern Monk and Siren agree to be named in cold email.
