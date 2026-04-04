# ATSResume — Second Brain for Job Search

An Obsidian vault that acts as a structured knowledge graph of your skills, work history,
and resume rules. Feed it a job description and it tells you exactly what matches, what's
missing, and generates an ATS-optimized resume.

## How It Works

```
JD in → Skills/ tags matched → gaps identified → resume generated → DOCX out
```

### Vault Structure

```
ATSResume/
├── Skills/
│   ├── backend/          # Python, Java, APIs, databases, auth
│   ├── frontend/         # React, Next.js
│   ├── infrastructure/   # AWS, Azure, Docker, K8s, Terraform, CI/CD
│   ├── testing/          # Cucumber, Gatling, UAT
│   ├── domains/          # Healthcare, Fintech
│   ├── SWE-General/      # Architecture, system design, mentoring
│   └── Gaps/             # Auto-created when JD skills don't match
├── Experience/           # One note per role with XYZ bullets
├── Templates/            # Obsidian templates for new notes
├── Resumes/              # Generated DOCX output
├── scripts/              # Automation (canvas builder, gap checker)
├── resume-optimizer-SKILL.md   # Resume rules engine
├── CLAUDE.md             # Agent instructions
└── skill-graph.canvas    # Visual skill map
```

### Skill Note Format

Every skill has frontmatter tags that the agent matches against JD keywords:

```yaml
---
skill: "Python"
category: "backend"
sub_role: "api"
proficiency: "expert"
tags: [skill/python, skill/fastapi, skill/flask, role/backend]
---
```

### Quick Start

1. Clone this repo
2. Open the folder as an Obsidian vault
3. Paste a JD into Claude with the `CLAUDE.md` instructions active
4. Resume lands in `Resumes/`

### Resume Rules

All resume generation follows `resume-optimizer-SKILL.md` — no buzzwords,
XYZ formula on every bullet, 95%+ ATS keyword match, active voice only.

### Contact

Kalyankumar Konduru
kkalyankumar.dev@gmail.com | linkedin.com/in/kalyankumarraju
