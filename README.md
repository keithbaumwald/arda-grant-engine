# ARDA Grant Engine

A starter grant strategy, interactive ARDA-branded dashboard, and Claude playbook built for **Lucas Issey** and **ARDA Design Studio** (`ardabali.com`).

It adapts the exact grant-hunting system Keith runs for his Space and AI software ventures into a repeatable workflow for **architecture, tropical sustainability, materials R&D, public/educational spaces, and design technology**.

## Live Dashboard

- **ARDA Grant Plan 2027:** https://arda-grants.thi-app.workers.dev

## What Is Inside

- [CLAUDE.md](CLAUDE.md): Instructions your Claude reads automatically so it knows your profile, our 6-stage Space grant workflow, and how to run it for architecture.
- [PLAYBOOK.md](PLAYBOOK.md): Plain-English walkthrough of what we do for Space grants and how every step maps to ARDA.
- [BRIEF.md](BRIEF.md): Shared brief, 6 research lanes, and the 23-field JSON schema for scouting new opportunities.
- [data/plan-data.json](data/plan-data.json): Single source of truth for the starter 2027 bets, solo vs partnered odds, 2028 seeds, calendar, and skipped programs.
- [scripts/portfolio.py](scripts/portfolio.py): Computes exact win-probability distributions (10th / 50th / 90th percentiles) and injects updated data into `site/public/index.html`.
- [scripts/check_quotes.py](scripts/check_quotes.py): Verifies every `source_quote` in a research JSON file against the live funder webpage.
- [site/public/index.html](site/public/index.html): The interactive ARDA-branded dashboard (monochrome `#010101` / `#FFFFFF`, Poppins, adaptive header, live toggleable bet simulator).

## How to Use This With Your Claude

Clone this repo and open it in Claude Code (or point your Claude session to this GitHub repo). Then paste any of these prompts:

1. **Deepen the research across all 6 architecture lanes:**
   > Read `CLAUDE.md`, `PLAYBOOK.md`, and `BRIEF.md`. Run a 6-lane architecture grant hunt for 2027-2028 covering global individual fellowships, Indonesia/ASEAN bilateral funds, sustainable building/climate grants, Brazil/Ibero-America, AEC tech, and university/NGO collaborations. Verify quotes with `scripts/check_quotes.py`, run a skeptical review to cut weak odds, update `data/plan-data.json`, and rebuild the dashboard with `python3 scripts/portfolio.py --page`.

2. **Tailor the plan to your real priorities:**
   > Read `CLAUDE.md` and `data/plan-data.json`. My exact graduation year is [YEAR], my strongest partner contacts are [PARTNERS], and I most want to fund [PROJECT IDEA]. Recalibrate the bets, drop anything I do not qualify for, and rebuild the dashboard.

3. **Draft a real submission:**
   > Read `CLAUDE.md`. Build a complete application package for the 2027 Wheelwright Prize (deadline Feb 7, 2027) in `applications/wheelwright-2027/` built around cross-continental tropical craft and open-plan architecture between Brazil and Indonesia. Show me the exact 6,000-character research proposal draft, portfolio plate list, and the steps only I need to complete.

## Rebuilding the Dashboard Locally

```bash
python3 scripts/portfolio.py          # print exact solo vs partnered numbers and run self-checks
python3 scripts/portfolio.py --page   # update site/public/index.html from data/plan-data.json
```

To deploy your own copy on Cloudflare Workers:

```bash
cd site
npx wrangler deploy
```
