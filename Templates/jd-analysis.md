---
company: "{{company_name}}"
role: "{{role_title}}"
date_analyzed: {{date}}
required_match_pct: 0
preferred_match_pct: 0
status: "{{draft|applied|interview|rejected|offer}}"
tags: [jd/{{company_tag}}, jd/analysis]
---

## Job Description Source
{{paste URL or text}}

## Required Skills
| Skill | Vault Match | Tag | Status |
|---|---|---|---|
| | | | ✅ / ❌ / ⚠️ partial |

**Required match:** {{X}}%

## Preferred Skills
| Skill | Vault Match | Tag | Status |
|---|---|---|---|
| | | | ✅ / ❌ / ⚠️ partial |

**Preferred match:** {{X}}%

## Gaps Identified
- [ ] Gap 1 → created `Skills/Gaps/{{gap-name}}.md`
- [ ] Gap 2

## Resume Strategy
- Which bullets to emphasize:
- Keywords to surface:
- Projects section needed? Y/N

## Generated Resume
→ `Resumes/{{Company}}_{{Role}}.docx`
