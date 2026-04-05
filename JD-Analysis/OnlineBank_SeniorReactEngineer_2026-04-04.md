---
company: "Online Banking (company name unknown)"
role: "Senior React Engineer"
date_analyzed: 2026-04-04
required_match_pct: 100
preferred_match_pct: 42
status: "draft"
tags: [jd/online-bank, jd/analysis]
---

## Job Description Source
Remote (AZ, NC, or TX only). Online Banking web application. Pod-based Agile delivery.

## Required Skills
| Skill | Vault Match | Tag | Status |
|---|---|---|---|
| Bachelor's + 4 yrs OR HS/GED + 8 yrs software dev | MS CS Purdue 2025 + 5+ yrs | profile | ✅ |

**Required match:** 100%

## Preferred Skills
| Skill | Vault Match | Tag | Status |
|---|---|---|---|
| React 16+ | react-nextjs.md | skill/react | ✅ |
| Redux | — | — | ❌ gap |
| MobX Store Management | — | — | ❌ gap |
| Node.js | — | — | ❌ gap |
| TypeScript | react-nextjs.md | skill/typescript | ✅ |
| ES6 | react-nextjs.md (implicit via JS) | skill/javascript | ⚠️ partial |
| CSS3 | react-nextjs.md (responsive UI implied) | — | ⚠️ partial |
| CSS Preprocessors | — | — | ❌ gap |
| Grid Layout | — | — | ❌ gap |
| Jest | — | — | ❌ gap |
| Agile/Iterative | — (practiced, undocumented) | — | ⚠️ reframe |
| TDD | cucumber.md (BDD adjacent) | skill/bdd | ⚠️ reframe |
| CI/CD | cicd.md | skill/cicd | ✅ |
| Distributed systems | distributed-systems.md | skill/distributed-systems | ✅ |
| Microservices architecture | rest-apis.md | skill/microservices | ✅ |
| RESTful web services | rest-apis.md | skill/rest-api | ✅ |
| Web applications | fullstack.md | skill/fullstack | ✅ |
| Transactional databases | database.md | skill/database | ✅ |
| Enterprise integration | api-gateway.md | skill/enterprise-integration | ✅ confirmed |
| API gateways | api-gateway.md | skill/aws-api-gateway | ✅ confirmed |
| Jira | jira-confluence.md | skill/jira | ✅ confirmed |
| Confluence | jira-confluence.md | skill/confluence | ✅ confirmed |
| GitLab | git.md, cicd.md | skill/gitlab | ✅ |
| Docker | docker.md | skill/docker | ✅ |
| Jenkins | — | — | ❌ gap |
| Regulated financial organizations | fintech.md | domain/fintech | ✅ |

**Preferred match (strict ✅ only):** 13/26 = 50% (updated after Jira/Confluence confirmed)
**Preferred match (✅ + ⚠️ reframes):** 19/26 = 73% (updated after API Gateway confirmed)

## Gaps Identified
- [x] Redux → created `Skills/Gaps/redux.md`
- [x] MobX → created `Skills/Gaps/mobx.md`
- [x] Node.js → created `Skills/Gaps/nodejs.md`
- [x] Jest → created `Skills/Gaps/jest.md`
- [x] CSS Preprocessors + Grid Layout → created `Skills/Gaps/css-preprocessors-grid.md`
- [x] Agile/Scrum → created `Skills/Gaps/agile-scrum.md` (reframe — likely practiced)
- [x] TDD → created `Skills/Gaps/tdd.md` (reframe — BDD adjacent)
- [x] Jira + Confluence → created `Skills/Gaps/jira-confluence.md` (reframe — likely used)
- [x] Jenkins → created `Skills/Gaps/jenkins.md`
- [x] API Gateways + Enterprise Integration → created `Skills/Gaps/api-gateway.md`

## Fit Assessment — Honest Read
**Strengths for this role:**
- Fintech/banking domain experience (JD specifically says "bonus points")
- Deep microservices + distributed systems (React SPA integrates with microservices)
- OAuth 2.0 / RBAC (banking apps require enterprise auth)
- Docker, GitLab CI/CD, Kubernetes (the full DevOps stack)
- Mentoring and architecture guidance (JD heavily emphasizes this)

**Honest gaps:**
- This JD wants 8+ years FE-focused. Candidate has 5+ years total, ~2 years React. That's a YoE gap.
- Redux and MobX are explicitly requested and absent from vault.
- CSS layout depth (Grid, preprocessors) is unproven.
- Jest is the standard React test tool — absent.

**Resume strategy:**
- Lead with React/TypeScript in Skills (first line)
- Frame Accenture SE bullets around "React-facing APIs" — the candidate built the backend services that React UIs consumed
- Use fintech/banking domain as a strong differentiator (explicitly a bonus)
- Emphasize the architectural/design dimension (JD: "spend most time on design of systems")
- Add Agile/Scrum to Skills — defensible from Accenture enterprise context
- Surface "test-first development" language in Cucumber bullet to address TDD signal
- Skip projects section — no documented React project with real metrics to show

## Generated Resume
→ `Resumes/OnlineBank_SeniorReactEngineer.docx`
