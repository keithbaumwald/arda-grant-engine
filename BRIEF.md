# Shared Brief: ARDA Architecture Grant Hunt (2027 to 2028)

Every research lane reads this file first before scouting opportunities.

## 1. Who Is Applying

- **Individual:** Lucas Issey, Brazilian citizen, licensed architect, based in Bali since 2023. Track record includes award-winning public/institutional competitions in Brazil (UFPR 2011, Santana do Livramento Campus 2011, Passagens sob o Eixao Brasilia 2012, Haus Prize 2018 & 2021) and built residential, commercial, hospitality, and school projects in Indonesia.
- **Studio / Company:** ARDA Design Studio (`ardabali.com`), founded 2025 in Canggu, Bali, Indonesia. Works across residential villas, hospitality and resorts, wellness, F&B, open-plan schools (*Grow in Kedungu School*), timber retail/coworking (*Kedungu Plaza*), and masterplanning across Bali, Lombok, and Jakarta.
- **Possible application vehicles:**
  1. Lucas as an individual architect (worldwide open calls, fellowships, research grants, microgrants).
  2. ARDA Bali as a for-profit Indonesia-registered company (climate adaptation, sustainable construction, impact pilot grants).
  3. Co-applicant / consortium partner with an Indonesian NGO, an accredited university, or a Dutch/UK/European studio (unlocks bilateral funds and teaching fellowships).
  4. Brazilian citizen track (cultural and architectural funds open to Brazilians abroad).

## 2. What ARDA Can Pitch (Non-Commercial / R&D Angles)

Commercial private villas and resorts rarely qualify for grants directly. Frame proposals around real studio strengths packaged as R&D, open-source toolkits, or public benefit:

- **Open-Plan Tropical School Architecture:** built off *Grow in Kedungu School* (fence-free, passive-cooled tropical learning environments for Southeast Asia and Latin America).
- **Low-Carbon Timber & Bio-Material Assemblies:** built off *Kedungu Plaza* and Balinese craft methods (standardized low-carbon joinery, local timber/bamboo, passive thermal performance).
- **Coastal & Extreme-Heat Resilient Housing:** climate-adaptive passive cooling, stormwater infiltration, and resilient community typologies for Indonesia's vulnerable coastal zones.
- **Brazil-to-Indonesia Tropical Craft Research:** comparative field research linking Brazilian modernist/tropical tectonics with Balinese vernacular construction.

## 3. Six Research Lanes

Run these six lanes in parallel so coverage is broad with minimal overlap:

1. `global-individual.json`: International architecture fellowships, travel research prizes, residencies, and microgrants open worldwide (Harvard GSD, Graham Foundation, OBEL, Emergent Ventures, AIA/RIBA/UIA international tracks, etc.).
2. `sea-bilateral.json`: Indonesia, ASEAN, and bilateral cultural/design funds where Indonesia is a partner country (Creative Industries Fund NL, British Council, Japan Foundation, Goethe-Institut, Australia-Indonesia, ASEF).
3. `climate-built-env.json`: For-profit and consortium climate adaptation, decarbonization, sustainable cities, circular materials, and resilient housing grants active in Indonesia / Global South (Global Innovation Fund, UK PACT, P4G, Autodesk Foundation, ADB Ventures, IFC/EDGE advisory, GCF/GEF small grants).
4. `brazil-ibero.json`: Brazilian and Ibero-American architecture, urbanism, and cultural grants open to Brazilian citizens living abroad (Rumos Itau Cultural, Funarte, Iberarquitectura, IberCultura, regional biennales and prizes).
5. `aec-tech-prizes.json`: Global architectural software, generative/climate design, open building data, and AEC innovation prizes open to small studios or individuals.
6. `education-public-space.json`: Grants, awards, and university-hosted fellowships focused on schools, civic space, inclusive communities, and built-work recognition (Aga Khan Award for Architecture, university teaching fellowships, civic design funds).

## 4. Required JSON Schema (Per Opportunity Row)

Every kept row in `research/<lane>.json` must include all 23 fields:

```json
{
  "id": "short-kebab-slug",
  "programme": "Official name of grant or prize",
  "funder": "Funding organization",
  "region": "Global | Indonesia / SEA | Brazil / LatAm | Bilateral NL-ID | Bilateral UK-ID",
  "instrument_type": "fixed-price contract | lump-sum grant | cost-reimbursement grant | prize | fellowship | voucher | residency",
  "amount_usd_typical": 50000,
  "amount_usd_max": 100000,
  "funding_rate_pct": 100,
  "payment_basis": "deliverables | lump sum | prize | stipend | audited actual costs",
  "next_deadline": "2027-02-07",
  "deadline_status": "confirmed | estimated | rolling | unpublished",
  "other_dates_2027": "Optional additional windows in 2027",
  "who_can_apply": "Exact entity type, nationality, degree/career-stage, and geography rule",
  "vehicle": "Individual | ARDA Bali | Partnered (NGO / Uni / Dutch studio) | Brazil track",
  "consortium_needed": "none | optional | required (specify partner type)",
  "team_proof_needed": "Portfolio, CVs, built work, references, or partner letters scored",
  "application_effort": "Pages/characters, stages, hours estimate, language",
  "success_rate": "Published win rate + source, or unknown",
  "months_to_first_money": 6,
  "fit": "strong | medium | weak: one sentence naming which ARDA project or concept fits",
  "source_url": "Direct official funder URL (never an aggregator)",
  "source_quote": "Short verbatim quote from source_url covering amount, deadline, or eligibility",
  "checked": "2026-12-29"
}
```

## 5. Research Rules

- **Dates:** focus on deadlines or open windows between `2027-01-01` and `2028-06-30`, plus rolling programs. Mark every date `confirmed`, `estimated`, `rolling`, or `unpublished`.
- **Primary sources only:** aggregators may be used only to discover program names. Every kept row must link directly to the funder's own site with a verifiable `source_quote`.
- **Currency:** convert all amounts to US dollars at `1 EUR = 1.0865 USD`, `1 GBP = 1.27 USD`, `1 BRL = 0.17 USD` (update rates at top of file if they move meaningfully).
- **Honest rejections:** write every rejected or retired program into `research/rejects.md` with one plain sentence explaining why it is out (retired, wrong region, career-stage cap, audited payroll trap, or sub-2% odds).
- **No em dashes.** Plain, direct English.
- **No filler caveats:** report factual eligibility rules clearly; never pad reports with generic legal or tax disclaimers.
