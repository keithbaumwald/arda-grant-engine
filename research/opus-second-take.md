# ARDA grant plan: second take and red team

Checked 29 Dec 2026 against funder pages. Every odds figure here is my estimate unless a base rate is quoted. Items I could not confirm on the funder's own site are marked **unverified**.

## The short version

1. **The current 23-bet plan overstates 2027 by a lot.** Ten rows are closed, retired, ineligible, unverifiable or near-zero odds. They carry $74,780 of the $123,370 partnered expected value (61%) and $26,390 of the $42,770 solo value (62%).
2. **The most urgent new solo prize closes in two days.** ADF Design Award 2027: free entry, $10,000 grand prize plus two of $5,000, closes 31 Dec 2026 Japan time.
3. **The best new architecture money is the Ammodo Architecture Award.** Twelve awards of EUR 50,000 for built work completed Jan 2023 to Dec 2026. Entry is by invitation, February to April 2027, so January is for getting noticed by its ambassadors.
4. **The best new community-building money is Japan's Grassroots grant.** Up to JPY 25 million (about $140,000), open all year, and it pays for buildings. An Indonesian nonprofit must apply.
5. **The flagship school is a fee-paying international school.** [Grow in Kedungu](https://growinkedungu.com/) advertises a Cambridge and PYP curriculum and an August 2025 opening. That weakens every pitch that calls it a community or social-impact project (WRI, iF, World Habitat, Ashden).

### Recomputed totals

Same method as `scripts/portfolio.py`. "ARDA share" assumes ARDA keeps 15% of NGO-led grants and 40% of Dutch, UK or Japanese-led ones. Those two shares are my assumption, and Lucas should replace them with real splits.

| Portfolio | Expected value, partnered | Chance of $25k+ | Chance of $100k+ |
| --- | --- | --- | --- |
| Current dashboard, 23 bets | $123,370 | 81.9% | 42.9% |
| 13 surviving bets, corrected | $17,290 | 28.1% | 2.6% |
| 13 surviving plus 8 new, gross | $34,996 | 46.9% | 10.2% |
| Same 21 bets, ARDA share only | $13,608 | 18.8% | 1.2% |

Solo, the corrected 21-bet version is worth about $4,800 expected, with a 9.4% chance of $25,000 or more.

The dashboard counts the partner's whole grant as ARDA's money. Adding a `net` field to each row would fix that.

### Exchange rates used

EUR 1.0865 and GBP 1.27, from `BRIEF.md`. S$1M = $740,000, from the current plan. Yen at $5,600 per million, derived from two official pages: the Japanese embassy equates JPY 25M with about IDR 2.5 billion, and the Swiss embassy equates IDR 445M with $25,000. CAD at 0.72 is my assumption.

---

## Part 1: Red team of the existing 23 bets

### Verdict table

| # | Bet | Verdict | Ask: now, corrected | Solo / partnered: now | Corrected |
| --- | --- | --- | --- | --- | --- |
| 1 | Epic MegaGrants | Keep, cut odds | $50k, $25k | 8% / 11% | 3% / 4% |
| 2 | Liveability Challenge | Cut | $740k | 1% / 3% | 0.1% / 0.2% |
| 3 | Autodesk Foundation | Cut | $75k, minimum is $100k | 3% / 6% | under 0.5% |
| 4 | Global Innovation Fund | Closed, move to watch | $150k | 4% / 12% | 0 until it reopens |
| 5 | UK PACT Indonesia | No open call, move to watch | $120k | 2% / 12% | 0 until a buildings call opens |
| 6 | Rolex Awards | Date and amount unverified, move to watch | $112k | 1% / 2% | 0.2% |
| 7 | Ashden Awards | Keep as watch | $51k, about $32k | 3% / 6% | 0.5% / 2% |
| 8 | Lush Spring Prize | Wrong year, move to watch | $25k, $12.7k | 6% / 12% | 2% / 5% when open |
| 9 | Ray of Hope | Keep only with a prototype | $15k | 5% / 8% | 0.5% / 1% |
| 10 | WRI Prize for Cities | Skip this cycle | $250k | 1% / 2% | 0.1% / 0.2% |
| 11 | GEF SGP Indonesia | Keep, wrong agency and geography | $50k, up to $75k gross | 1% / 16% | 0 / 6% |
| 12 | CFH Foundation | Keep, wrong date | $35k | 1% / 12% | 0 / 4% |
| 13 | National Geographic Level I | Cut, program retired | $20k | 6% / 10% | 0 |
| 14 | iF Social Impact Prize | Keep, ask is 6x too high | $15k, $2.4k | 8% / 10% | 10% / 12% |
| 15 | World Habitat Awards | Cut, no eligible project | $13k | 4% / 8% | 0 |
| 16 | Toyota Foundation | Keep, odds 4x too high | $45k, up to $56k gross | 1% / 14% | 0 / 3% |
| 17 | NL Shifting Grounds | Keep, change pitch and amount | $27k, $19k phase 1 | 2% / 16% | 0 / 10% |
| 18 | NL Internationalisation | Keep, figures and process wrong | $22k, $32.6k typical | 2% / 18% | 0 / 8% |
| 19 | British Council CTC | Keep as watch, cap is lower | $15k, $12.7k | 2% / 16% | 0 / 6% |
| 20 | Wheelwright Prize | Blocked until degree date is confirmed | $100k | 3% / 4% | 1% or 0 |
| 21 | Loeb Fellowship | Keep only if Lucas can leave Bali | $58k | 4% / 5% | 1.5% |
| 22 | Rumos Itau Cultural | No open edital, move to watch | $30k, $17k cap | 5% / 8% | 0 until it reopens |
| 23 | Emergent Ventures | Keep, terms unverified | $25k | 4% / 5% | 2% |

Zeros in the solo column mean ARDA cannot apply alone. `portfolio.py` rejects a zero, so use 0.001 there.

### The thirteen you asked about

**WRI Ross Center Prize for Cities.** The 13 Jan 2027 deadline is right and businesses can apply. Three problems the plan misses:
- The [FAQ](https://prizeforcities.org/frequently-asked-questions) says "Ideas, concepts or proposed projects that have not yet been implemented are not eligible." Applicants must show measured change in people's lives plus effects beyond the site. A private school open since August 2025 has little of that.
- The [terms](https://prizeforcities.org/terms-and-conditions) say "An individual cannot be the recipient of the cash prize." It has to be ARDA the company.
- The jury meets in February 2028, so none of this is 2027 money.
- Base rate: more than 1,200 submissions over five past cycles, about 240 a cycle, for five finalists and one $250,000 winner. An average entry has a 0.4% chance of the $250k the plan books.

**Liveability Challenge 2027.** The 12 Feb 2027 deadline is right.
- Entries need Technology Readiness Level 6 and proof of concept already achieved ([FAQ](https://www.theliveabilitychallenge.org/faq/submission)). ARDA has no tested product.
- Decarbonisation and Cool Earth winners "are expected to undertake their pilot in Singapore."
- The prize is S$1M each for the top three solutions across all tracks. The 2026 edition drew 1,500 entries, which puts the base rate at 0.2%.
- If ARDA ever enters, the right track is [Cool Earth](https://www.theliveabilitychallenge.org/cool-earth), which names "passive cooling materials and surfaces". The plan points at Decarbonisation.
- This one row supplies 18% of the dashboard's partnered expected value.

**Epic MegaGrants.** The amount is right: $5,000 to $75,000 on average, up to $150,000.
- The [official page](https://www.unrealengine.com/megagrants) lists only 2026 windows: 12 Jan to 20 Mar, and 29 Jun to 4 Sep. No 2027 dates are posted. If the pattern repeats, cycle 1 could open in about two weeks.
- The page leads with indie games, Fortnite projects and engine switchers. Open-source tools sit under "Other projects". It never mentions architecture or Twinmotion, so the plan's claim that Epic "explicitly funds AEC tools" is unsupported on that page.
- A working demo should exist before applying.

**Lush Spring Prize.** The plan's September 2027 date doesn't fit the cycle.
- The prize is [biennial](https://springprize.org/about/). Applications for the 2025 prize ran [5 Aug to 27 Sep 2024](https://weare.lush.com/press-releases/spring-prize-2025-launches-applications/). The matching slot was autumn 2026, and the next is autumn 2028.
- The site still shows the 2025 prize, with no new call posted.
- Awards were up to GBP 10,000 for ideas and projects under a year old, and up to GBP 20,000 for groups aged one to five years. ARDA has no regenerative project in either group yet.

**GEF Small Grants Programme Indonesia.** Four corrections:
- The Indonesian program is now implemented by [FAO](https://www.fao.org/small-grants-program/where-we-are/SGP-indonesia/en) through Yayasan Bina Usaha Lingkungan. Replace the UNDP link with [sgp-indonesia.org](https://sgp-indonesia.org/en/grants/calls/).
- Regular applicants "must be based in one of the 5 landscapes" ([FAQ](https://sgp-indonesia.org/en/grants/faq/)). The nearby ones are Buleleng in north Bali and East Lombok. Canggu, Kedungu and the rest of south Bali are outside.
- The grant is up to $75,000 with 1:1 co-financing, which can be in kind. Indirect costs are capped at 10%.
- Two calls have closed (23 Nov and 21 Dec 2026), and neither was a regular grant. The regular call has not appeared, which is good timing. FAO expects to fund over 143 organizations.
- Action: find a nonprofit based in Buleleng or East Lombok before the first regular call.

**CFH Foundation.** The plan lists January and June cycles. The [real concept windows](https://cfhfoundation.grantsmanagement08.com/?page_id=6) are 15 Oct to 22 Dec and 1 May to 15 Jun. The winter one closed last week. Next: 15 Jun 2027, with awards on 1 Dec 2027. It "does not typically fund" buildings and capital improvements, so ARDA's role would be garden design and training only.

**National Geographic Level I.** Retired. The [grants page](https://www.nationalgeographic.org/explore/grants-investments) says the Society moved from open calls to specific RFPs and calls Level I and II "historical". It also says "We don't currently have any open opportunities." Remove the row and check the page each quarter.

**iF Social Impact Prize.** The prize is real and free, and design studios can enter. The money is small: [EUR 100,000 was split across 46 projects in 2026](https://ifdesign.com/en/if-social-impact-prize), an average of EUR 2,174 or about $2,360. The 2026 rounds closed on 20 May and 19 Aug, so the plan's March date is also wrong. The 2027 dates are not posted.

**World Habitat Awards.** The entry dates are right (19 Jan to 3 Mar 2027). The [FAQ](https://world-habitat.org/awards/faqs/) requires a housing project that is under way or finished, excludes "planned or future work", and says entries "cannot be a grant application". ARDA's pitch is a future housing prototype. Private villas won't carry it either.

**Toyota Foundation.** Two hard facts from the [2026 guidelines](https://www.toyotafound.or.jp/english/grant/international/data/2026TF_IGP_Guideline_en.pdf):
- "8 projects were approved out of 238 applications in 2025", a 3.4% win rate. The plan says 14%.
- The project representative "must have a contact address (home or office) in Japan", and work must happen in at least two eligible countries. Japan itself does not have to be one of them.
- The 2026 window ran 1 Apr to 30 May, so May 2027 is a fair estimate.

**Rolex Awards.** The plan's link, `rolex.org/rolex-awards`, returned a 404 in a normal browser. I found no official source for "17 Oct 2027 (confirmed)". The only 17 October deadline I found is from 2022, and the only CHF 100,000 figure is from the 2018 cycle. Rolex has made the awards annual, so a 2027 round is plausible. Change "confirmed" to "unverified" and take it out of the totals.

**Ashden Awards.** Entries [open 28 Jan 2027](https://ashden.org/awards/), which the plan should show. Categories and criteria appear that day. The only prize figure on the site is "up to GBP 25,000", in text left over from 2024. I found nothing supporting GBP 40,000. Past winners are operating programs with years of results, and ARDA was founded in 2025.

**Creative Industries Fund NL.** Both rows survive with changes.
- *Shifting Grounds* closes [25 Feb 2027](https://www.stimuleringsfonds.nl/en/grants/open-call-shifting-grounds-design-practices-in-contested-ideologies), and Southeast Asian islands are named. Phase 1 pays up to EUR 17,500 to at most ten projects. Phase 2 is EUR 50,000, open only to phase 1 winners.
- The theme is imposed ideologies, colonial history and governance on islands. A timber or resilience pitch would miss. Tourism land conversion against subak governance fits. Two in-person program weeks are mandatory (October 2027 and April 2029).
- *Internationalisation* pays [EUR 10,000 to 50,000](https://www.stimuleringsfonds.nl/en/grants/design-sector-internationalisation-grant-scheme) with at least 20% co-financing. The plan's EUR 7,500 and EUR 15,000 to 30,000 figures are wrong.
- A maximum of 40 applications per round get considered, and a [lottery](https://www.stimuleringsfonds.nl/en/news/main-changes-in-2027) decides if more arrive. The budget is EUR 300,000 per round. Round 1 runs 7 to 14 Jan, round 2 runs 11 to 18 Aug.

### The other ten

**Autodesk Foundation.** The [funding page](https://www.autodesk.org/funding) gives a range of $100,000 to $1,000,000. Nonprofits get grants. Startups get "seed or Series A" investment. A design studio fits neither, and the plan's $75,000 ask is below the minimum.

**Global Innovation Fund.** The [FAQ](https://www.globalinnovation.fund/frequently-asked-questions) says "GIF is not currently open for applications." The plan says "Rolling". The innovation must also serve people living on less than $5 a day.

**UK PACT Indonesia.** The [energy efficiency call](https://www.ukpact.co.uk/indonesia-uk-pact-call-for-proposals-energy-efficiency) closed in December 2024 and the [carbon pricing call](https://www.ukpact.co.uk/country-programme/indonesia) in July 2025. No buildings call is open. Grants were up to GBP 800,000 a year for technical assistance. Infrastructure and profit were both ineligible.

**Ray of Hope.** [Applications open in March 2027](https://biomimicry.org/innovation/accelerator/apply/). Most entrants have a working prototype and $250,000 to $5M raised. A founder must attend an in-person retreat in the US.

**British Council CTC.** The [Indonesia cap is GBP 10,000](https://arts.britishcouncil.org/connections-through-culture), about $12,700. The 2026 round closed on 12 Aug with a record number of applications. No 2027 round is announced.

**Wheelwright.** The 7 Feb deadline is right. The [rules](https://www.gsd.harvard.edu/architecture/fellowships-prizes-and-travel-programs/wheelwright-prize/) say "Graduates prior to February 2012 are ineligible" and describe an award for "early-career architects". Lucas has two professional-looking competition results from 2011. If he already had his degree then, he is out. Ask him today, before anyone drafts anything. One person wins worldwide.

**Loeb.** All facts check out: 5 Jan deadline, $57,500 stipend, eight years of experience, three letters due seven days later. It means an academic year in Cambridge, which stalls a studio founded in 2025.

**Rumos Itau Cultural.** The last edital I found is 2023-2024. It capped projects at BRL 100,000 (about $17,000) and took only artistic creation projects. The plan asks for $30,000 for a monograph. I could not confirm that Brazilians abroad qualify.

**Emergent Ventures.** The Mercatus page sits behind a bot check I could not pass. The 1,500-word limit and AI-writing ban appear only in a third-party guide, so both are unverified.

### Corrections to seeds, moves and calendar

- **P4G:** [full, not taking applications](https://p4gpartnerships.org/p4g-call-partnership-applications). Grants are $100,000 to $300,000, below the plan's $350,000. A 30% cash cost share is required. The sub-sectors are farming, food waste, water, zero-emission mobility and renewable energy. Buildings are not on the list.
- **Aga Khan Award:** the [16th-cycle rules](https://the.akdn/en/how-we-work/our-agencies/aga-khan-trust-culture/aga-khan-award-for-architecture/eligibility-criteria) required projects "designed for or used by Muslims, in part or in whole". The plan covers the architect's faith and misses the users. Check who attends the school. No 17th-cycle rules are posted.
- **Climate Change AI:** the [official page](https://www.climatechange.ai/innovation_grants) lists 2025 as its latest call. I found no sign of a 2026 round, so the plan's "closed Sep 2026" needs a source.
- **"One overseas co-applicant unlocks four 14% to 18% tracks":** realistic figures are 3% to 10%.
- **"100k+ odds past 45%":** the corrected figure is about 10% gross, or 1% counting ARDA's share.
- **"Claude can build 90%":** fine for Epic as far as its public page says. It rules out NLnet, which bans AI-written code and proposals.

---

## Part 2: What the plan missed

### Do this now

**ADF Design Award 2027 (Aoyama Design Forum, Tokyo).** Closes Thursday 31 Dec 2026, Japan time. Midnight in Tokyo is 11 pm in Bali.
- $10,000 grand prize and two $5,000 awards. Free entry, any nationality. ADF membership is required and free.
- There is an "Education & Sports" category, which suits Grow in Kedungu.
- Needs project images and text, plus a CV of up to five A4 landscape pages.
- The 2026 edition required work completed within three years. I did not see that line in the 2027 rules, and the school passes it either way.
- [Entry portal](https://11664.evalato.com/) and [deadline extension notice](https://www.adfwebmagazine.jp/en/design/adf-design-award-2027-extends-submission-deadline/)

### New bets, ranked

**1. Ammodo Architecture Award 2027.** EUR 50,000 (about $54,300) in the Social Engagement category, 12 awards. Also EUR 10,000 Local Scale (12 awards) and EUR 150,000 Social Architecture (2 awards).
- Window: [February to April 2027](https://www.ammodo-architecture.org/awards), selection May to June. It runs every two years, so the next one is 2029.
- Eligible work: self-initiated or commissioned buildings completed January 2023 to December 2026. The school opened August 2025, so it qualifies on date.
- The gate is an invitation. Ammodo's [ambassadors](https://www.ammodo-architecture.org/people/ambassadors) scout projects. Caroline Pidcock and Dan Hill are the two Australia-based names, and the award groups Southeast Asia with Oceania.
- The money must fund a new social or ecological project, which can be research, a pavilion or a publication. It can't cover past costs.
- Kampung Mrican in Yogyakarta is already among its [projects](https://www.ammodo-architecture.org/projects), so Indonesia is on the radar.
- Pitch: the open, fence-free school as proof, and the prize pays for a passive-cooled public classroom in a village school.
- Odds: 1% cold, 4% if an ambassador backs it. The private-school issue is the main weakness.

**2. Japan Grassroots Human Security Grant (GGP), Indonesia.** Up to [JPY 25 million](https://www.id.emb-japan.go.jp/itpr_id/odaprojects_grassroot_application.html), about $140,000. The cap rose from JPY 20 million in April 2026.
- Open all year. Bali and Lombok projects start with an online pre-registration to the embassy in Jakarta.
- It funds buildings, facilities and equipment.
- The applicant must be a registered nonprofit with more than two years of work, such as a foundation, school or clinic. Individuals and for-profits are excluded.
- Staff salaries, land, tax and permits are not covered. The rules don't say whether outside design fees are, so ask before assuming ARDA gets paid.
- Applications can't go through agents or paid intermediaries. The nonprofit files it, and ARDA appears as designer.
- Pitch: a naturally cooled classroom block or clinic for an underserved village school in Bali or Lombok.
- Odds: 6% partnered.

**3. NL Open Call Contemporary Use of Crafts #5.** [EUR 10,000 to 30,000](https://www.stimuleringsfonds.nl/en/grants/open-call-contemporary-use-of-crafts-5) from a EUR 400,000 budget. Closes 26 Jan 2027.
- Needs an equal team of at least one craftsperson and one designer or architect. The applicant must be registered with a Dutch chamber of commerce.
- Nothing I read bars a Balinese carpenter or ARDA as the partner. Confirm by email with the fund.
- Pitch: Balinese timber joinery redesigned for certified or salvaged wood.
- Odds: 7%. Only realistic if a Dutch designer says yes in the first week of January.

**4. NL Architecture Grant Scheme.** [EUR 10,000 to 50,000](https://www.stimuleringsfonds.nl/en/grants/architecture-grant-scheme) with partners, EUR 25,000 alone, at least 20% co-financing.
- Rounds: 13 to 22 Jan, 17 to 30 Mar, 9 to 19 Aug 2027. EUR 410,000 a round, with a lottery if oversubscribed.
- The applicant needs a Dutch chamber of commerce extract.
- March is the best Dutch target in the whole plan, because it leaves time to find a partner.
- Odds: 6%.

**5. German Embassy Jakarta, small-scale projects.** Up to [EUR 25,000](https://jakarta.diplo.de/id-en/small-scale-project-funds-2743162), about $27,000. Deadline is 31 January each year.
- For local organizations serving disadvantaged groups. Infrastructure and materials are fine, and commercial companies are excluded.
- No personnel, travel or meals. The project must finish by 31 Dec 2027.
- Pitch: shade structure, rainwater system or ventilation retrofit at a village school.
- Odds: 7%. This is the fastest NGO bid.

**6. Canada Fund for Local Initiatives, Indonesia.** [CAD 30,000 to 60,000 average, CAD 100,000 maximum](https://www.international.gc.ca/world-monde/funding-financement/cfli-fcil/indonisia-timor-leste-indonisie.aspx?lang=eng). About $32,000 for a mid-range grant.
- The 2026 call closed in April. Next is estimated for April 2027.
- Local nonprofits and academic institutions lead. Environment and climate action was a listed theme.
- Odds: 5%.

**7. Buildner Unbuilt Award 2027.** [EUR 50,000 fund](https://architecturecompetitions.com/unbuilt2027/), with EUR 10,000 each for the small, medium and large category winners.
- Open to all. Registration closes 15 Sep 2027, submissions 7 Dec 2027. The early fee is EUR 75 until 4 Feb.
- It takes existing unbuilt work, so an ARDA masterplan or school scheme can go in with little extra effort. The $10,900 prize would be 2028 money.
- Odds: 0.5%. Expected value roughly equals the fee, so enter only for the exposure.

### Seeds and conditional options

| Program | Amount | When | What has to be true |
| --- | --- | --- | --- |
| [Endangered Material Knowledge Programme](https://www.emkp.org/documentation-grants/), British Museum | GBP 20,000 small ($25,400), GBP 100,000 large ($127,000) | Est. Sep to 1 Dec 2027. The 2026/27 call closed 1 Dec 2026 | Any nationality, no degree rule. Needs a host institution such as a university, museum or relevant NGO. Architecture is named. Pitch: recording how Balinese master builders (undagi) work. Est. 2% / 10% |
| [NLnet GeoCommons](https://nlnet.nl/geocommons/) | EUR 5,000 to 50,000 | First call 3 Jan to 3 Mar 2027, then repeating | Individuals can apply and Indonesia is on the eligible-country list. [AI can't write the proposal or the software](https://nlnet.nl/geocommons/faq/). Needs a human open-source GIS developer. Est. 0.5% / 4% |
| [UNICEF Venture Fund](https://form.jotform.com/263164435118354) | Up to $100,000, no equity | 31 Jan 2027, rolling series | For-profit registered in Indonesia, open source, working AI prototype with test results that helps children. ARDA has no prototype. A classroom heat-risk tool is the natural 2028 bid |
| [re:arc institute](https://rearc.institute/en/about) | Not published | Partnerships start twice a year | No open call, but it invites people to "get in touch". Funds alternative materials and community-led design. Send a two-page letter once an NGO partner exists |
| [IKI Small Grants](https://iki-small-grants.de/funding/) | EUR 60,000 to 200,000 | Current call closes 8 Jan 2027 | Applicant must be at least three years old with EUR 60,000 to 500,000 average revenue. ARDA is too young. No consortia. Projects start Q2 2028. A qualifying Bali NGO could file the short eligibility check this week |
| [Swiss Embassy Jakarta](https://www.schweiz-indonesien.eda.admin.ch/en/call-for-small-project-proposals) | $25,000 | Est. 1 Nov 2027, for 2028 | Nonprofit lead, 20% co-funding. Access to school education is a priority |
| [Australian Consulate Bali, community grants](https://bali.indonesia.embassy.gov.au/files/blli/FAQ%20-%20Community%20Grants%20Program%20Ver%201.pdf) | IDR 150M, about $8,400 (cap seen in search results, not in the FAQ) | Est. Oct 2027 | Covers Bali, NTB and NTT. Local groups, or individuals acting for a community. No minimum track record |
| [Echoing Green Talent Platform](https://echoinggreen.org/fellowship/talent-platform/) | $100,000 over 18 months | Request to join by 31 Mar 2027 | Three short answers, 10 to 20% admitted, then a separate fellowship round. Companies get a recoverable grant. Needs a social venture that has already started. Villas won't do |
| [FreeCAD Association grants](https://fpa.freecad.org/handbook/process/grant-program-rules) | EUR 10,000 budget per quarter in 2026; one BIM project got EUR 4,000 | Quarterly in 2026, 2027 budget not posted | Good first credential for an open-source building tool |

**One free credential:** the [Global Award for Sustainable Architecture](https://globalawardforsustainablearchitecture.com/how-to-apply/) closes 29 Jan 2027 on the theme "Architecture Is Circularity". It pays no cash, so keep it out of the totals. It judges a whole career, which makes 2027 early for Lucas.

### Ready to merge: `bets`

`ask` is the gross award, as in the current file. `net_note` marks where ARDA would receive only part of it.

```json
[
  {"id": "adf-design-award-2027", "n": "ADF Design Award 2027 (Aoyama Design Forum)", "url": "https://11664.evalato.com/", "v": "Community & Gardens", "pitch": "Grow in Kedungu School in the Education & Sports category", "ask": 5000, "p": 0.02, "pp": 0.02, "when": "31 Dec 2026, Japan time (confirmed)", "st": "urgent", "note": "$10k grand prize plus two $5k awards. Free entry, any nationality, free ADF membership required. CV up to five A4 landscape pages."},
  {"id": "ammodo-2027", "n": "Ammodo Architecture Award 2027 (Social Engagement)", "url": "https://www.ammodo-architecture.org/awards", "v": "Community & Gardens", "pitch": "Fence-free tropical school as proof, with the prize funding a passive-cooled public classroom", "ask": 54300, "p": 0.01, "pp": 0.04, "when": "Feb to Apr 2027, by invitation (confirmed)", "st": "urgent", "note": "12 awards of EUR 50k for buildings completed Jan 2023 to Dec 2026. Ambassadors scout and Ammodo invites. Prize must fund a new social or ecological project. Next edition 2029."},
  {"id": "japan-ggp-indonesia", "n": "Japan Grassroots Human Security Grant (Indonesia)", "url": "https://www.id.emb-japan.go.jp/itpr_id/odaprojects_grassroot_application.html", "v": "Community & Gardens", "pitch": "Naturally cooled classroom block for an underserved village school in Bali or Lombok", "ask": 140000, "p": 0.001, "pp": 0.06, "when": "Open all year (confirmed)", "st": "partner", "note": "Up to JPY 25M. Funds buildings and facilities. Registered Indonesian nonprofit with 2+ years of work must apply. No salaries, land, tax or permits.", "net_note": "ARDA is designer only. Confirm that design fees are fundable."},
  {"id": "nl-crafts-5", "n": "Creative Industries Fund NL: Contemporary Use of Crafts #5", "url": "https://www.stimuleringsfonds.nl/en/grants/open-call-contemporary-use-of-crafts-5", "v": "Bilateral Asia & Europe", "pitch": "Balinese timber joinery redesigned for certified and salvaged wood", "ask": 21700, "p": 0.001, "pp": 0.07, "when": "26 Jan 2027 (confirmed)", "st": "partner", "note": "EUR 10k to 30k from a EUR 400k budget. Equal team of craftsperson and designer. Applicant must be registered with a Dutch chamber of commerce.", "net_note": "Shared with the Dutch lead."},
  {"id": "nl-architecture-scheme", "n": "Creative Industries Fund NL: Architecture Grant Scheme", "url": "https://www.stimuleringsfonds.nl/en/grants/architecture-grant-scheme", "v": "Bilateral Asia & Europe", "pitch": "Open design research on passive-cooled tropical schools", "ask": 32600, "p": 0.001, "pp": 0.06, "when": "17 to 30 Mar 2027, also 13 to 22 Jan and 9 to 19 Aug (confirmed)", "st": "partner", "note": "EUR 10k to 50k with partners, EUR 25k alone. 20% co-financing. Lottery if oversubscribed. Dutch-registered applicant.", "net_note": "Shared with the Dutch lead."},
  {"id": "german-embassy-jakarta", "n": "German Embassy Jakarta Small-Scale Projects", "url": "https://jakarta.diplo.de/id-en/small-scale-project-funds-2743162", "v": "Community & Gardens", "pitch": "Shade, rainwater and ventilation retrofit at a village school", "ask": 27200, "p": 0.001, "pp": 0.07, "when": "31 Jan 2027 (annual deadline)", "st": "partner", "note": "Up to EUR 25k for local organizations serving disadvantaged groups. Infrastructure and materials allowed. No personnel or travel. Finish by 31 Dec 2027.", "net_note": "Mostly materials. Little or no ARDA fee."},
  {"id": "cfli-indonesia", "n": "Canada Fund for Local Initiatives (Indonesia)", "url": "https://www.international.gc.ca/world-monde/funding-financement/cfli-fcil/indonisia-timor-leste-indonisie.aspx?lang=eng", "v": "Community & Gardens", "pitch": "Community climate shelter and native garden with a local NGO", "ask": 32000, "p": 0.001, "pp": 0.05, "when": "Est. Apr 2027", "st": "watch", "note": "Average CAD 30k to 60k, maximum CAD 100k. Local nonprofits and academic institutions lead. The 2026 call is closed.", "net_note": "NGO-led."},
  {"id": "buildner-unbuilt-2027", "n": "Buildner Unbuilt Award 2027", "url": "https://architecturecompetitions.com/unbuilt2027/", "v": "Individual & Brazil", "pitch": "One existing unbuilt ARDA masterplan or school scheme", "ask": 10900, "p": 0.005, "pp": 0.005, "when": "Register by 15 Sep, submit by 7 Dec 2027 (confirmed)", "st": "go", "note": "EUR 10k per category winner. Entry fee EUR 75 until 4 Feb 2027, then higher. Paid in 2028."}
]
```

### Ready to merge: `seeds`

```json
[
  ["Endangered Material Knowledge Programme (British Museum)", "GBP 20k small, GBP 100k large ($25k / $127k)", "Est. Sep to 1 Dec 2027. Any nationality, with a host institution. Architecture and building knowledge are named. Pitch: recording how Balinese master builders work."],
  ["NLnet GeoCommons Fund", "EUR 5k to 50k ($5k to $54k)", "First call closes 3 Mar 2027, then repeats. Indonesia is an eligible country. AI may not write the proposal or the code, so it needs a human GIS developer."],
  ["UNICEF Venture Fund", "Up to $100k, equity-free", "Current call closes 31 Jan 2027. Needs a working open-source AI prototype with test results. Build a classroom heat tool first and bid in 2028."],
  ["re:arc institute", "Amount not published", "Invitation only. Starts partnerships twice a year and welcomes direct contact. Funds alternative materials and community-led design."],
  ["IKI Small Grants", "EUR 60k to 200k ($65k to $217k)", "Call 8 closes 8 Jan 2027. Applicant needs three years of operation and EUR 60k to 500k average revenue, so an NGO must lead."],
  ["Lush Spring Prize", "Up to GBP 10k or GBP 20k", "Biennial. The last call ran Aug to Sep 2024, so the next slot on that pattern is autumn 2028. No new call is posted."]
]
```

### Field changes for existing rows

| id | Change |
| --- | --- |
| `epic-megagrants` | ask 25000, p 0.03, pp 0.04, when "2027 dates not posted; 2026 cycle 1 ran 12 Jan to 20 Mar" |
| `ashden-awards` | ask 32000, p 0.005, pp 0.02, when "Entries open 28 Jan 2027 (confirmed)" |
| `ray-of-hope` | p 0.005, pp 0.01, when "Opens Mar 2027 (confirmed)" |
| `gef-sgp-indonesia` | url sgp-indonesia.org, ask 75000, p 0.001, pp 0.06, partner must be in Buleleng or East Lombok |
| `cfh-foundation` | p 0.001, pp 0.04, when "1 May to 15 Jun 2027 (confirmed)" |
| `if-social-impact` | ask 2400, p 0.10, pp 0.12, when "2027 dates not posted; 2026 rounds closed 20 May and 19 Aug" |
| `toyota-foundation` | ask 56000, p 0.001, pp 0.03, when "Est. 1 Apr to 30 May 2027" |
| `nl-shifting-grounds` | ask 19000, p 0.001, pp 0.10, pitch "Tourism land conversion and subak governance on Bali and Lombok" |
| `nl-internationalisation` | ask 32600, p 0.001, pp 0.08, note the lottery, 20% co-financing and EUR 10k to 50k range |
| `british-council-ctc` | ask 12700, p 0.001, pp 0.06, when "2027 round not announced" |
| `wheelwright-2027` | p 0.01, pp 0.01, hold until the degree date is confirmed |
| `loeb-2027` | ask 57500, p 0.015, pp 0.015 |
| `emergent-ventures` | p 0.02, pp 0.02 |
| Remove from `bets` | `liveability-challenge`, `autodesk-foundation`, `gif-pilot`, `uk-pact-id`, `rolex-awards`, `lush-spring-prize`, `wri-cities-prize`, `natgeo-level1`, `world-habitat`, `rumos-itau` |

### January order of work

1. By 31 Dec: ADF entry for the school.
2. First week: Lucas confirms his graduation month. If it is before February 2012, drop Wheelwright.
3. First two weeks: short notes to two or three Ammodo ambassadors with the school's photos and numbers.
4. Same two weeks: find one established nonprofit, ideally in Buleleng or East Lombok. That one partner opens GEF SGP, the Japan grant, the German embassy and the Canada fund.
5. By 31 Jan: German embassy application, if the nonprofit is on board.
6. By mid-February: find a Dutch designer for Shifting Grounds (25 Feb) and the Architecture scheme (March).

---

## Part 3: Additions for `rejects.md`

```markdown
| National Geographic Level I / Level II | Tiers retired. The Society now funds only through specific RFPs, and none was open on 2026-12-29. |
| Autodesk Foundation | Grants go to nonprofits. Startups get seed or Series A investment. Range is $100k to $1M. |
| Global Innovation Fund (current) | FAQ says it is not open for applications. Must serve people on under $5 a day. Recheck quarterly. |
| UK PACT Indonesia (current) | Energy efficiency call closed Dec 2024 and carbon pricing Jul 2025. No infrastructure, no profit. Recheck quarterly. |
| World Habitat Awards (2028 edition) | Needs a real housing project already under way. ARDA has none. |
| WRI Prize for Cities (2027-2028) | Needs proven city-scale impact. The flagship school opened Aug 2025. Reconsider in a later cycle. |
| Liveability Challenge 2027 | Needs TRL 6 and a Singapore pilot. Three winners against 1,500 entries in 2026. |
| CapitaLand Sustainability X Challenge (31 Jan 2027) | Terms require TRL 8 minimum, a market-ready product. S$675k shared by up to five pilots. |
| DBS Foundation Grant | Last call closed Aug 2024. Needs two years of measured impact with vulnerable groups. |
| Holcim Research in Practice Grants | Link redirects to a homepage with no grant program. The Foundation now works on city reuse and urban mining. |
| Endangered Wooden Architecture Programme | Final grant round completed. Not accepting applications. Use EMKP instead. |
| NLnet NGI Zero Commons Fund | Thirteenth and final call closed 1 Jun 2026. Replaced by Restack, CodeSupply and GeoCommons. |
| Japan Foundation Fellowship for Arts and Culture in Asia | Needs citizenship or permanent residency in Japan or ASEAN, as well as residence. |
| RIBA Research Fund | Applicants should be primarily based in the UK. |
| Australia-Indonesia Institute Grants 2026-27 | Round limited to Indonesian language and capability in Australia. Closed Oct 2026 (search result, unverified on DFAT). |
| ITTO Fellowship | Up to $10k for nationals of member countries, but it pays for training and study tours. No open cycle confirmed. |
| Built by Nature Prize | Latest edition shown is 2025, for completed timber buildings worldwide. The page I read offers exposure and names no cash. Recheck for the next edition. |
| Kaira Looro 2027 | Open to teams, EUR 6k first prize, but the brief is a health center in Senegal and there is an entry fee. |
| Buildner Microhome 2027 | No direct cash. Winners are invited to compete for a separate EUR 50k medal pool. |
| Venice Biennale College Architettura 2027 | Under 30s only. Closed Jun 2026. |
| World's Best School Prizes 2027 | Only school staff can apply, and the rules I read name no cash. The school could enter by 5 Mar 2027. |
| Prince Claus Building Beyond | African countries only. |
| NL International Vouchers | Pays Dutch designers up to EUR 2,500 to travel. ARDA could only be the inviting host. |
```

Also edit the existing Built by Nature line. It says there is no Indonesia track, which is true of the regional networks. The prize itself was open to completed bio-based buildings anywhere.

## Not confirmed

- Rolex Awards: 2027 dates and amount.
- Emergent Ventures: all current terms.
- Ashden: 2027 prize amount.
- Lucas's graduation month and nationality mix of the school's pupils.
- Whether the 2027 ADF rules keep the three-year completion limit.
- OBEL, Graham, MIT Solve and Zayed seed dates: I did not find 2027-2028 dates on the funders' pages.
- Brazil: I searched MinC, Funarte, CAU/BR, IAB and the Ibero-American biennial and found no open 2027 cash call that fits an architect living abroad.
