# The Playbook: From Space Grants to Architecture Grants

This document explains **what Keith built for Space grants** and **how your Claude runs the exact same system for ARDA Design Studio**.

---

## Why Most Grant Searches Fail

Most people search Google for "architecture grants 2027", bookmark 25 blog posts, apply to two famous competitions with 1% odds, and give up.

When we built our Space grant pipeline, we hit the exact same failure modes until we engineered around them:
- Aggregator blogs list dead or retired awards alongside live ones.
- Headline budgets lie: a "$300k grant" that refunds 50% of audited local payroll pays almost nothing to a lean, high-leverage team.
- Optimistic win rates hide reality: ten 5% shots feel like a sure thing until you run the math.
- Forcing one commercial product into every call makes evaluators reject you for poor fit.

---

## The Six-Stage System (Space -> Architecture)

| Stage | What We Do for Space | How Your Claude Does It for ARDA |
| --- | --- | --- |
| **1. Shared Brief & Schema** | One `BRIEF.md` defines the team, legal vehicles, products, and a strict 23-field JSON row. Every agent follows the same rules. | `BRIEF.md` locks in Lucas's 3 eligibility stacks (Global Individual, ARDA Bali, Brazil) and 4 pitchable studio themes (*Grow in Kedungu School*, *Kedungu Plaza* timber, coastal resilience, Brazil-Bali craft). |
| **2. Parallel 6-Lane Scouting** | Six parallel research agents cover EU, national agencies, US federal prizes, foundations, software challenges, and niche tenders, screening 200+ programs in one afternoon. | Six architecture lanes cover Global Individual, SEA/Bilateral (NL/UK/JP), Climate/Built Environment, Brazil/Ibero-America, AEC Tech Prizes, and Public/School Awards. |
| **3. Automated Quote Verification** | `check_quotes.py` fetches every official funder URL and verifies that the recorded amount, deadline, and eligibility quote actually exists on the live page. | Same script (`scripts/check_quotes.py`). Immediately catches retired programs (e.g., Holcim Awards ended in late 2025) and paused intakes (e.g., P4G currently at capacity). |
| **4. Hostile Adversarial Review** | A separate skeptical pass attacks the first draft: cuts inflated odds to base rates, moves next-year payouts out of this year's totals, flags hidden payroll/residency traps, and subtracts partner fees. | Same hostile audit before any bet enters `plan-data.json`. Catches early-career caps (Prince Claus Seed = 1 to 5 yrs), AI-writing bans (Emergent Ventures), and partner-led submission rules (Dutch partner submits for Stimuleringsfonds). |
| **5. Exact Probability Math + Live Dashboard** | `portfolio.py` computes the exact discrete win distribution across all bets (10th / 50th / 90th percentiles and threshold odds) and injects it into a single interactive HTML dashboard. | `scripts/portfolio.py --page` computes **Solo / ARDA alone** vs **With Partner (NGO / University / Dutch Studio)** and updates the ARDA-branded dashboard on Cloudflare. |
| **6. Custom Pitch, Evergreen Showcase, Bottom-Up Leverage** | Instead of pitching one product everywhere, we build small, verifiable, tailored prototypes per funder, host clean evergreen showcase pages (no funder names/budgets/deadlines on public sites), and scan adjacent fields for non-overlapping extensions. | Turn existing ARDA work into standalone R&D or public-good assets (e.g., an open-source Tropical School Passive-Cooling Manual, or a Low-Carbon Balinese Timber Joinery System) with clean evergreen pages that support multiple grants cleanly. |

---

## Five Core Lessons Ported Directly From Space

### 1. Follow Deliverable-Paid Money, Not Audited Payroll Refunds
In Space, classic R&D grants refund a fraction of audited local engineering payroll. For a small studio using AI and lean teams, those grants create huge accounting overhead for tiny payouts. Fixed prizes, fellowships, lump-sum grants, stipends, and milestone contracts pay for the **output**, not the timesheet.

### 2. Separate "Signed This Year" From "Planted for Next Year"
A common mistake is mixing fast 2027 payouts with multi-year cycles that cannot pay until 2028 (like the Aga Khan Award 2026-2028 cycle, Graham Foundation Sep 2027 -> May 2028, or OBEL Aug 2027 -> 2028 courses). Keep them in a dedicated **Planted in 2027, Paid in 2028** table so your current-year expectations stay honest.

### 3. Model the Partner Multiplier Explicitly
In Space, standing beside an established operating partner roughly doubles win odds on major bids. In Architecture from Bali, the exact same multiplier exists:
- **Indonesian NGO partner** unlocks Global Innovation Fund, UK PACT Indonesia, and future P4G cycles.
- **Dutch design/architecture partner** unlocks Creative Industries Fund NL (Internationalisation & Vouchers, where Indonesia is a priority country).
- **Accredited university partner** unlocks OBEL Teaching Fellowships (up to €75,000 / ~$81.5k).

That is why the ARDA dashboard plots **two curves**: **Solo / ARDA alone** vs **With a Partner**.

### 4. Keep a "Skipped, and Why" Log
Every dead program you document once saves 10 hours later. Never delete rejected grants silently; log them in `research/rejects.md` and the dashboard's **Skipped** table with the exact reason.

### 5. Clear Split Between Founder Work and Claude Work
Grants fail when founders burn out on paperwork. Keep a strict split:
- **Claude owns (90% of hours):** scouting, primary-source quote verification, rubric teardown, past-winner analysis, portfolio math, proposal/budget drafting, diagram/page production, and deadline tracking.
- **Lucas owns (1 to 2 hours per bid):** confirming eligibility facts, choosing the architectural thesis, curating drawings/photos, making partner warm intros, rewriting AI-restricted essays in his own voice, and clicking submit.
