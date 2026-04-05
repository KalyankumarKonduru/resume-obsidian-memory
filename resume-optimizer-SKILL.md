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

Distilled from a full resume-building session covering: discovery, XYZ formula rewriting,
ATS gap analysis against two Goldman Sachs JDs, buzzword elimination, passive voice removal,
bullet concision, verb variety, projects section strategy, and head-to-head ATS comparison.

---

## The Non-Negotiables (Always Apply)

### 1. XYZ Formula — Every Single Bullet

Structure: **Accomplished [X] as measured by [Y] by doing [Z]**

Every bullet must have all three:
- **X** — what you achieved (the outcome)
- **Y** — how it's measured (a number, percentage, time saved, scale)
- **Z** — specifically how you did it (the method, tool, or approach)

**Good:** "Dropped average API latency from 850ms to 290ms by rewriting N+1 queries in 4 PostgreSQL stored procedures and adding Redis caching."
**Bad:** "Optimized database queries to improve performance."

If Y is missing, the bullet fails. Push for real numbers — even rough ones the candidate can defend.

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

### 5. Bullet Concision — Target 22–28 Words Per Bullet

Mid-level resume standard (Jugal Bhatt benchmark): avg ~25 words/bullet.

Audit process:
1. Extract all bullets, count words each
2. Flag any over 30 words
3. Cut by: removing redundant context ("in order to", "which allowed", "so that"), collapsing
   long lists (name 2–3 key items, not 6), and trimming location/geography unless it's a signal

**Never cut:** the metric (Y), the method (Z), or key ATS keywords from the JD.

---

### 6. Passive Voice — Zero Instances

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
- ❌ More than 23 bullets total (recruiter attention cap)
- ❌ Fewer than 4 bullets per role
- ❌ Any bullet under 15 words (too thin to be credible)
- ❌ Any bullet over 35 words (loses recruiter mid-sentence)
- ❌ Section headers that don't match ATS parsers ("Work History" vs "Experience")

### Content Failures
- ❌ Passive voice anywhere in bullet points
- ❌ Buzzwords (see table above)
- ❌ Missing Y component — a bullet without a metric is decoration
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
10. **Word count audit** — Confirm avg 22–28 words/bullet, flag outliers

---

## Quick Reference Checklist (Run Before Every Delivery)

```
[ ] Every bullet has X + Y (metric) + Z (method)
[ ] Every bullet opens with a past-tense action verb
[ ] No two consecutive bullets share the same opening verb
[ ] No verb appears more than twice total across the resume
[ ] Zero passive voice instances
[ ] Zero buzzwords from the kill list
[ ] Zero em-dashes (—) inside bullet text — use single dashes (-) instead
[ ] Average bullet length 22–28 words
[ ] No bullet over 35 words
[ ] GitHub link in header
[ ] Consulting roles include client name and scale context
[ ] Skills section matches only what appears in experience or projects
[ ] JD keyword match estimated at 85%+ on required skills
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