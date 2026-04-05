# Resume Agent Instructions

## Vault
Path: /Users/kalyankumarkonduru/Downloads/ATSResume
MCP server: obsidian (already connected)

## Candidate
- Name: Kalyankumar Konduru
- Experience: 5+ years (May 2019 – present)
- Education: MS CS, Purdue University, GPA 3.8 (2025)
- Primary stack: Python (FastAPI, Flask), Java
- Domains: Healthcare/Data, Fintech/Financial Services
- Profile note: Experience/profile.md

## When I give you a job description, do this in order:

### Step 1 — Read the vault
1. Read all `.md` files under `Skills/` via obsidian MCP
2. Extract every `tags:` line from each file's frontmatter
3. Read all `.md` files under `Experience/` for XYZ bullets and metrics context

### Step 2 — Save and parse the JD
4. Save the raw JD text to `JDs/Company_Role_YYYY-MM-DD.md` using frontmatter:
   `company`, `role`, `date_saved`, `source`, `tags`
5. Parse the JD — list **required skills** and **preferred skills** separately
6. Compare: what % of required skills have a matching tag in vault?
7. Compare: what % of preferred skills have a matching tag in vault?

### Step 3 — Gap analysis
8. IF both match ≥ 95%: skip to Step 4
9. IF either match < 95%: create a gap note for each missing skill in `Skills/Gaps/`
   using `Templates/gap-note.md` frontmatter format
   Then run: `node ~/obsidian-scripts/update-graph.js`

### Step 4 — Generate the resume
10. Generate the resume using ALL rules in `resume-optimizer-SKILL.md`:
   - XYZ formula every bullet (X = outcome, Y = metric, Z = method)
   - Past-tense action verb every opener
   - Zero buzzwords (see kill list in skill file)
   - Zero passive voice
   - 22–28 words per bullet average
   - No verb repeated more than twice across entire resume
   - No two consecutive bullets share the same opening verb
   - 95%+ ATS keyword match on BOTH required AND preferred
   - Consulting roles include client name and scale context
   - Skills section only lists what appears in experience or projects
   - GitHub link in header
   - 15 bullets across three roles, ~515 words experience section

### Step 5 — Output
11. Create JD analysis note using `Templates/jd-analysis.md`
12. Output resume as DOCX to `Resumes/Company_Role.docx`

## Resume Non-Negotiables (quick ref)
- Every bullet: X + Y (metric) + Z (method)
- Every bullet: opens with past-tense action verb
- Zero: buzzwords, passive voice, generic verbs, em-dashes (—) — use single dash (-) instead
- Consulting roles: always include client + scale
- Metrics: defensible, anchored to company's public scale data
- When candidate can't remember specifics: underestimate, never fabricate
- Header: always include github.com/KalyankumarKonduru and linkedin.com/in/kalyankumarraju

## Candidate background is in:
- `Skills/` folder — all technical skills with tags
- `Experience/` folder — role history, tech stacks, metrics context
- `Experience/profile.md` — contact info, preferences, target roles

## Resume rules are in:
- `resume-optimizer-SKILL.md` — full rules engine
