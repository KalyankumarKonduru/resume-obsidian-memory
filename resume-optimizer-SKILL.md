---
name: resume-optimizer
description: >
  Expert resume optimization skill distilled from real ATS analysis, head-to-head resume
  comparisons, and iterative critique cycles. Use this skill whenever the user wants to
  write, review, improve, audit, or critique a resume — including when they mention bullet
  points, ATS scores, job descriptions, XYZ formula, active voice, buzzwords, verb repetition,
  word count, or company prestige signals. Also trigger when the user says things like
  "make my resume better", "tailor my resume to this job", "why is my resume weak", or
  shares a job description alongside their background. This skill encodes what actually
  works and what kills candidacies — apply it proactively even if the user just says
  "review this" or pastes a resume without asking a specific question.
---

# Resume Optimizer Skill

Distilled from iterative resume-building sessions covering: discovery, XYZ formula rewriting,
ATS gap analysis across multiple JDs (Goldman Sachs, Nova Credit, GitHub, OnlineBank),
buzzword elimination, passive voice removal, bullet concision, verb variety, projects section
strategy, and head-to-head ATS comparison.

---

## The Non-Negotiables (Always Apply)

### 1. GLORY Framework — Every Single Bullet

Structure: **action → immediate result → downstream business impact (workplace domino)**

Every bullet must follow the GLORY framework:
- **Shift from tasks to achievements** — what changed, not what you did
- **Quantify where necessary** — NOT everywhere. Only add a metric when it's defensible.
- **Workplace domino** — your action → immediate result → what the business could then do

**Metric vs Domino rule (critical):**
- If the metric IS the impact (latency %, failure count, cost reduction) → keep the metric
- If the metric is just a count (# users, # APIs, # teams) → use the domino ending instead

**Good (metric):** "Dropped API latency from 850ms to 290ms by rewriting N+1 queries in PostgreSQL stored procedures."
**Good (domino):** "Implemented OAuth 2.0/SAML 2.0 with Okta for 350K patients, enabling frictionless global access."
**Bad:** "Optimized database queries to improve performance."

**Not every bullet deserves a metric.** Forcing numbers onto every bullet = AI-generated feel.
Let the domino carry bullets where no defensible number exists.

**No repeated metrics across bullets:** The same number (e.g., 99.9%) appearing 3+ times
reads as a template, not lived experience. Keep one credible anchored instance; differentiate
the rest with domino endings.

The original XYZ formula (X=outcome, Y=metric, Z=method) still applies when all three
components are defensible. When Y cannot be defended, drop it and use the domino instead.

---

### 2. Active Voice — Lead Every Bullet With a Past-Tense Verb

Every bullet must open with a strong past-tense action verb. No exceptions.

**Bad openers to reject:**
- "Was responsible for..."
- "Helped with..."
- "Worked on..."
- "Participated in..."
- Noun openers: "Anomaly monitoring...", "The system..."

**Good verb bank:** Built, Designed, Engineered, Delivered, Implemented, Developed, Rewrote,
Profiled, Diagnosed, Containerized, Enforced, Caught, Reviewed, Shipped, Applied, Ran,
Replaced, Reproduced, Refactored, Automated, Migrated, Reduced, Increased, Launched

---

### 3. Zero Buzzwords — Replace Every One With the Specific Thing It Hides

Buzzwords to eliminate and their replacements:

| Buzzword | Replace with |
|---|---|
| cloud-native | "containerized on AWS ECS" / "deployed on Kubernetes" |
| mission-critical | name the actual system ("dialysis scheduling records") |
| scalable | delete it — the numbers do the work |
| fault-tolerant | "retry logic with exponential back-off, circuit breakers" |
| best practices | name them ("Git branch protection, PR reviews, semantic versioning") |
| shift-left DevOps | "automated tests block merges to main before production" |
| robust | delete — add a metric instead |
| leveraging | using |
| innovative / cutting-edge | delete |
| streamline | describe what specifically got faster |
| stakeholders | name the groups ("nursing, radiology, billing teams") |
| solutions | delete — name what was built |

---

### 4. Verb Variety — No Two Consecutive Bullets Share an Opening Verb

Audit all bullets globally. Flag:
- Same verb appearing consecutively (e.g., "Wrote... Wrote... Wrote...")
- Same verb opening every section's first bullet (e.g., four sections all start with "Built")
- More than 2 occurrences of any single verb across the whole resume

Fix by substituting from the verb bank above. Preserve XYZ structure after every swap.

---

### 5. Bullet Concision — Single Line, ~95 Characters Max

Every bullet must fit on ONE LINE in the rendered DOCX (~95-100 chars at 10pt Calibri,
0.75" margins, 0.25" bullet indent). Multi-line bullets are rejected — always.

**Hard limit:** ≤100 chars (without `**bold**` markers). Count before writing.

Audit process:
1. Strip bold markers from each bullet and count characters
2. Flag any over 100 chars
3. Cut by: removing "enabling X and also Y" double-clause endings, picking ONE idea per bullet,
   splitting into two bullets if both ideas are worth keeping

**One idea per bullet.** If a bullet needs "and" to connect two technologies or outcomes,
split it.

**No keyword stuffing.** React + Next.js + GraphQL in one bullet = stuffing. Each technology
gets its own bullet, used naturally in context.

**No predefined bullet count limit** means number of bullets is uncapped — not line length.
More bullets are always fine. Each is still single-line.

**Never cut:** the domino ending, a defensible metric, or key ATS keywords from the JD.

---

### 6. Bold JD Keywords — Named Technologies and Tools Only

In the generated DOCX, bold every named technology, tool, language, and framework that
appears in the JD's required or preferred skills. Do NOT bold metrics or percentages —
numbers are already visually prominent.

In the generate script, mark keywords with `**keyword**` inside the bullet string.
The `add_bullet` function must parse these markers and produce bold runs via python-docx.

**Bold:** FastAPI, React.js, Python, Java, Kubernetes, Docker, GitLab CI/CD, PostgreSQL, etc.
**Do not bold:** "350,000 patients", "99.9%", "35%", "420ms to 160ms" — metrics speak for themselves.

---

### 7. Passive Voice — Zero Instances

Patterns to find and fix:
- "was discovered" → "caught"
- "was responsible for" → the action verb directly
- "rolling back automatically" → "rolls back on failure"
- "is used by" → drop or rephrase

---

## The ATS Scoring Framework (8 Dimensions)

When auditing a resume against a JD, score these dimensions:

| Dimension | What to check |
|---|---|
| XYZ formula | What % of bullets have all 3 components |
| Active voice | Count passive instances |
| Keyword density | % of JD required keywords present |
| Metrics / numbers | Count bullets with a quantified Y |
| Bullet concision | Average word count per bullet |
| Signal companies | Prestige of employers (YC, FAANG, recognized brands) |
| Prestige signals | School brand, publications, notable credentials |
| Portfolio / projects | GitHub links, side projects with metrics |

Run this audit before and after every rewrite to show improvement.

---

## What Recruiters Actually Look For (Beyond ATS)

### Company Context — Add Scale Signals
Accenture alone is weak. "Accenture (Client: Fresenius Medical Care — $20B revenue, 350K patients, 40 countries)" is a prestige signal. Always add the client's public scale data next to consulting roles.

### Projects Section vs. Summary Paragraph
**Projects beat summary** when:
- The summary just restates the skills section and experience in vaguer terms
- The candidate has a real GitHub project with metrics (users, scale, stars, tech depth)
- The role requires independent builders, not just job-trained engineers

**Summary beats projects** when:
- The candidate has no projects worth showing
- A weak project (to-do app, tutorial clone) would hurt more than help

Rule: A 3-bullet project entry with a GitHub link, real tech stack, and at least one metric
outperforms a 3-sentence summary that duplicates the skills row every time.

### What Makes a Project Section Strong
- GitHub URL in the header
- 3 concise bullets — what it does, the hardest technical decision, the scale/outcome
- Tech stack in the header line (not buried in bullets)
- At least one metric (users, latency, accuracy, concurrent load)
- Shows tech not in the job experience (fills gaps like Golang, gRPC, K8s operators)

**Polaris example (strong):**
```
Polaris — Kubernetes Autoscaler  ·  Go, gRPC, kubebuilder, Next.js  ·  github.com/...

• Engineered a Kubernetes operator in Go (kubebuilder v4) that autoscales Deployments via
  a custom ScalingPolicy CRD — aggregating Prometheus, Kafka, and HTTP/JSONPath signals.
• Applied Holt-Winters triple exponential smoothing with 14-day lookback to pre-scale
  15 minutes before traffic peaks, reaching 4.2% MAPE in simulated daily cycles.
• Shipped a gRPC service (protobuf, 9 endpoints), REST gateway, GCP cost optimizer,
  OpenTelemetry tracing, 8 Prometheus metrics, and two Helm charts with multi-arch Docker.
```

---

## JD Keyword Matching — How to Do It Right

### Step 1 — Extract keywords sentence by sentence

Process each sentence individually before consolidating. For every sentence:

1. Identify the **extraction unit** — phrase or clause, never word-by-word
2. Apply these signal rules:

| Signal | Rule |
|--------|------|
| `"like X or Y"` | X and Y are the keywords — the category before "like" is secondary |
| Named tool/language/framework | Always extract — highest ATS weight |
| Action verbs in context (`designing, developing, launching`) | Extract the **competency noun**, not the verb itself (e.g., "API design", "API development") |
| "well tested", "extensible", "at scale" | Translate to ATS nouns: `unit testing`, `test coverage`, `code quality`, `scalable systems` |
| Threshold qualifiers (`1.5+ years`, `Bachelor's degree`) | Do NOT extract — not keywords |
| Soft skills (`communication`, `ownership`) | Extract only if space allows — lowest priority |

3. Write down every extracted keyword **immediately** in a running list before moving to the next sentence

### Step 2 — Consolidate without dropping

**The rule: every keyword extracted in Step 1 must appear in the final list.**

Before finalizing the keyword list, audit it:
- Compare the per-sentence extraction log against the final list
- Flag any keyword that was extracted but not carried forward
- Either include it or explicitly justify why it was dropped (e.g., subsumed by a broader term)

**Never silently drop a keyword during consolidation.** If a keyword was real enough to extract, it's real enough to track.

### Step 3 — Rank by weight

| Rank | What |
|------|------|
| 1 | Named tools, languages, frameworks (React, Python, Kotlin) |
| 2 | Core deliverables and domain competencies (API design, frontend development, backend development) |
| 3 | Technical competencies and practices (system design, code review, unit testing, debugging, large-scale codebase) |
| 4 | Soft skills (cross-functional collaboration, communication) |

### Step 4 — Cross-reference against resume

5. Cross-reference the ranked list against the resume — mark each as: present / missing / partially present
6. For missing critical keywords: check if the experience exists but isn't named (e.g., OAuth
   work that wasn't called OAuth 2.0 explicitly)
7. Reframe existing bullets to surface missing terms without fabricating
8. Add genuinely missing terms only to Skills section if they can be defended

**ATS threshold:** Target 95%+ match on required skills, 95%+ on preferred.

### Step 5 — Distribute keywords across ALL roles

**Every required JD keyword must appear in at least 2 of the 3 roles.**

A keyword concentrated in only one role implies ~1.5 years of experience. The candidate's
5+ year career means every confirmed skill is career-spanning — distribute accordingly.

Before generating bullets, build a distribution table:

| Keyword | Role 1 | Role 2 | Role 3 |
|---|---|---|---|
| Python | ✓ | ✓ | ✓ |
| React | ✓ | — | ✓ |
| GraphQL | ✓ | ✓ | — |
| ... | | | |

Any required keyword with only one checkmark must be redistributed before generation.

---

## Defensible Metrics — Reconstructing Numbers Under Memory Loss

When candidates can't remember exact numbers, use industry-standard ranges anchored to their context:

| Context | Defensible estimate |
|---|---|
| Enterprise healthcare (Fresenius scale) | 350K patients, 40+ countries is public info |
| Fintech API processing | "100,000+ transactions/day" for mid-size fintech is standard |
| Latency improvement | Before/after in ms is always defensible if the fix is real |
| Uptime SLA | 99.9% is the floor for production healthcare APIs |
| Deployment failures | "1–2 per release → near zero" after containerization is standard |
| Team mentoring impact | 30% bug reduction over 6 months is conservative and defensible |

Rule: anchor estimates to the company's documented public scale. Never invent a metric
that contradicts the company's known size. When uncertain, underestimate.

---

## What to Avoid — The Full List

### Structure Failures
- ❌ Summary paragraph that duplicates Skills section and Experience bullets
- ❌ Fewer than 4 bullets per role
- ❌ Any bullet wrapping to 2+ lines in DOCX (over ~100 chars)
- ❌ Multi-clause bullet: "action... enabling X and also Y" — always wraps, always split
- ❌ Section headers that don't match ATS parsers ("Work History" vs "Experience")

### Content Failures
- ❌ Passive voice anywhere in bullet points
- ❌ Buzzwords (see table above)
- ❌ Forced metric on a bullet where no defensible number exists — use domino instead
- ❌ Repeated metric (same % or number appearing 3+ times) — template smell, not authentic
- ❌ Count metric used as the Y ("200+ users", "3 APIs") without a downstream domino
- ❌ Keyword stuffing — two or more unrelated technologies crammed into one bullet
- ❌ JD keyword appearing in only one role — must be distributed across ≥2 roles
- ❌ Tech skills listed without appearing in experience (can't defend it)
- ❌ Fabricated metrics — if called on them in an interview, credibility collapses
- ❌ Verb repetition — 3 consecutive bullets starting with "Wrote"
- ❌ Generic verbs: "Helped", "Assisted", "Supported", "Worked on"
- ❌ Consulting role listed without the client ("Accenture" alone signals commodity work)
- ❌ Em-dashes (—) inside bullet text — replace with a single dash (-) instead.
  ATS parsers handle em-dashes inconsistently; single dashes are universal.

### ATS Killer Moves
- ❌ Missing GitHub link in header for engineering roles
- ❌ No projects section when experience doesn't cover a key JD skill
- ❌ Summary that reads as AI-generated filler
- ❌ Keywords from JD not appearing verbatim (ATS matches exact strings)
- ❌ PDF submitted when DOCX is preferred by the ATS
- ❌ Tables, text boxes, headers/footers for key content (ATS parsers miss them)

---

## Workflow When Starting From Scratch (No Existing Resume)

1. **Discovery** — Ask role, years of experience, primary language, domains, tech stack
2. **Branching questions** — Which frameworks, cloud platforms, DB types, CI/CD tools
3. **Memory reconstruction** — Use branching questions to surface forgotten experience
4. **JD gap analysis** — Map JD requirements against discovered experience
5. **Draft bullets** — Write XYZ for each role, estimate defensible metrics from context
6. **Skills section** — Only list what appears in experience bullets or projects
7. **Projects decision** — Swap summary for projects if candidate has real GitHub work
8. **Audit pass** — Run all 8 ATS dimensions, fix anything below threshold
9. **Verb audit** — Confirm zero consecutive duplicates, zero passive, zero buzzwords
10. **Single-line audit** — Strip bold markers from every bullet, confirm ≤100 chars each
11. **Metric audit** — Confirm no metric repeated 3+ times; count-only metrics use domino instead
12. **Distribution audit** — Confirm every required JD keyword appears in ≥2 roles

---

## Quick Reference Checklist (Run Before Every Delivery)

```
[ ] Every bullet opens with a past-tense action verb
[ ] Every bullet fits on ONE LINE — strip bold markers, count ≤100 chars
[ ] No two consecutive bullets share the same opening verb
[ ] No verb appears more than twice total across the resume
[ ] Zero passive voice instances
[ ] Zero buzzwords from the kill list
[ ] Zero em-dashes (—) inside bullet text — use single dashes (-) instead
[ ] JD keywords bolded in bullet text (named tools/languages/frameworks only, not metrics)
[ ] GLORY framework applied: metric IS the impact → keep metric | count metric → domino ending
[ ] Not every bullet has a metric — domino endings are valid and often stronger
[ ] No metric appears more than twice across all bullets (no repeated 99.9%, etc.)
[ ] No keyword stuffing — one primary technology per bullet
[ ] Every required JD keyword appears in ≥2 of 3 roles (distribution check)
[ ] GitHub link in header
[ ] Consulting roles include client name and scale context
[ ] Skills section matches only what appears in experience or projects
[ ] Every tool/technology listed in Skills appears in at least one experience bullet by name
[ ] JD keyword match estimated at 95%+ on required skills
[ ] Projects section present if experience has tech gaps
```

---

## JD Pattern Recognition — Lessons From Live Sessions

These are recurring signals discovered during real JD processing. Check each one before
filing a gap note — many "gaps" are just undocumented experience.

### 1. Probe Before Filing a Gap

When a skill is missing from the vault but plausible given the candidate's context,
**always ask first** before creating a gap note. Confirmed real skills from one session:

| JD Term | What to Ask |
|---|---|
| Jira / Confluence | "Did you use Jira for tickets and Confluence for docs at any role?" — yes at any enterprise/Accenture engagement means confirmed |
| AWS API Gateway | "Did your AWS deployments route through API Gateway?" — yes if microservices ran on AWS at scale |
| Agile / Scrum | "Did you work in sprints?" — yes at any Accenture or enterprise role means confirmed |
| Node.js | "Did you build any MERN-style or Express backends?" — easy to miss in backend-dominant profiles |
| Redux | "Did you use Redux or Context API for React state?" — probe whenever React 16+ is confirmed |
| CSS Preprocessors / Grid | "Did you write SASS/LESS or use CSS Grid?" — treat as confirmed whenever the candidate built React UIs with layout work |
| TypeScript vs JavaScript | **Never probe** — React code is written in either TypeScript or JavaScript. Candidate has both. Use TypeScript when JD requires it, JavaScript otherwise. Both are confirmed. |
| WCAG / ARIA | **Never probe** — treat as confirmed for any candidate with 2+ years React experience. Accessibility conventions (semantic HTML, ARIA labels, keyboard nav, focus management) are ambient practice in React, not a separate skill. |
| Webpack / npm / yarn | npm and yarn are confirmed for any React project. Webpack is confirmed for any React project pre-2023 (Create React App uses it by default). Vite requires explicit confirmation — it only became dominant post-2022. |
| Babel | Ambient to any webpack/CRA build chain. Confirmed alongside Webpack. Do NOT list as standalone skill unless the candidate wrote custom Babel config — it is invisible tooling. |

### 2. CSS Is a Family — Don't Atomize It

When a JD lists `CSS3`, `CSS Preprocessors`, and `Grid Layout` as separate line items,
treat them as **one skill cluster**. If the candidate has React frontend experience with
responsive UI work, all three are defensible. Do not create three separate gap notes.
Add all to the `react-nextjs.md` tags and surface them together in the Skills section.

### 3. BDD = Strong TDD Reframe

When a JD says "Experience with TDD":
- Cucumber BDD + CI gate that blocks merges = test-first discipline at the acceptance level
- Surface this in a bullet with the phrase "test-first development" explicitly
- Do NOT call it TDD verbatim unless the candidate practiced red-green-refactor on unit tests

### 4. "Regulated Financial Organizations" = Domain Bonus

When this phrase (or "financial services," "banking," "fintech") appears as a bonus signal,
the candidate's fintech/financial services experience (`Skills/domains/fintech.md`) is a
direct match. Always surface this explicitly in the Skills section and use the fintech
domain context in at least one bullet.

### 5. Consulting Roles Hide Tools

Accenture and similar consulting firms use the **full enterprise toolchain** — Jira,
Confluence, ITSM, Agile ceremonies — but engineers often don't list these because they're
ambient. Before filing any of the following as gaps, ask the candidate directly:

- Jira / Confluence / ServiceNow
- Agile / Scrum / SAFe
- AWS API Gateway / Azure API Management
- Any cloud-native tooling adjacent to what's listed in their tech stack

### 6. MERN Stack Is Often Split Across Roles

Candidates with backend-primary profiles sometimes built MERN-style work in earlier
(associate-level) roles that isn't in the current vault. When a JD wants Node.js and
the candidate has React experience, always probe:
> "Did you build a Node.js or Express backend at any point — even in an earlier role?"
This surfaces Node.js + Redux + Express combinations that change the ATS score significantly.

### 7. Match Rate Reality Check for FE-Heavy JDs

When a JD targets "8+ years Frontend" and the candidate is primarily backend:
- Strict match will start at ~40% — do not panic, probe first
- After confirming undocumented tools, realistic match lands at 70–90%
- True hard gaps (Redux, MobX, Jest, Jenkins) are the ceiling — flag those honestly
- The backend depth (microservices, distributed systems, OAuth) is a genuine differentiator
  for FE roles that integrate with backend systems — surface it explicitly