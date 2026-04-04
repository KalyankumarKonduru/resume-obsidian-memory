# Resume Agent Instructions

## Vault
Path: /Users/kalyankumarkonduru/Downloads/ATSResume
MCP server: obsidian (already connected)

## When I give you a job description, do this in order:
1. Read all .md files under Skills/ in the vault via obsidian MCP
2. Extract every `tags:` line from each file's frontmatter
3. Parse the JD — list required skills and preferred skills separately
4. Compare: what % of required skills have a matching tag in vault?
5. IF match ≥95%: skip to step 7
6. IF match <95%: create a gap note for each missing skill in Skills/Gaps/
   using this frontmatter:
   ---
   skill: "<name>"
   category: "<backend|frontend|fullstack|swe>"
   proficiency: "gap"
   tags: [skill/<tag>, skill/gap]
   ---
   Then run: node ~/obsidian-scripts/update-graph.js
7. Generate the resume using ALL rules in resume-optimizer-SKILL.md:
   - XYZ formula every bullet
   - Past-tense action verb every opener
   - Zero buzzwords
   - 22–28 words per bullet
   - 95% ATS keyword match
8. Output as DOCX to /Users/kalyankumarkonduru/Downloads/ATSResume/Resumes/Company_Role.docx

## Candidate background is in the vault Skills/ folder.
## Resume rules are in resume-optimizer-SKILL.md in this project.
