"""
Generate ATS-optimized resume for Senior React Engineer (Online Banking)
Tailored for: Kalyankumar Konduru
"""

from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import os

OUTPUT_PATH = os.path.join(os.path.dirname(__file__), "Resumes", "OnlineBank_SeniorReactEngineer.docx")

def set_font(run, name="Calibri", size=11, bold=False):
    run.font.name = name
    run.font.size = Pt(size)
    run.bold = bold

def add_hyperlink(paragraph, text, url):
    """Embed a clickable hyperlink run into an existing paragraph."""
    part = paragraph.part
    r_id = part.relate_to(
        url,
        "http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink",
        is_external=True,
    )
    hyperlink = OxmlElement("w:hyperlink")
    hyperlink.set(qn("r:id"), r_id)
    new_run = OxmlElement("w:r")
    rPr = OxmlElement("w:rPr")
    rFonts = OxmlElement("w:rFonts")
    rFonts.set(qn("w:ascii"), "Calibri")
    rFonts.set(qn("w:hAnsi"), "Calibri")
    rPr.append(rFonts)
    sz = OxmlElement("w:sz")
    sz.set(qn("w:val"), "20")  # 10pt = 20 half-points
    rPr.append(sz)
    szCs = OxmlElement("w:szCs")
    szCs.set(qn("w:val"), "20")
    rPr.append(szCs)
    new_run.append(rPr)
    t = OxmlElement("w:t")
    t.text = text
    t.set(qn("xml:space"), "preserve")
    new_run.append(t)
    hyperlink.append(new_run)
    paragraph._p.append(hyperlink)

def add_horizontal_rule(doc):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(2)
    pPr = p._p.get_or_add_pPr()
    pBdr = OxmlElement("w:pBdr")
    bottom = OxmlElement("w:bottom")
    bottom.set(qn("w:val"), "single")
    bottom.set(qn("w:sz"), "6")
    bottom.set(qn("w:space"), "1")
    bottom.set(qn("w:color"), "000000")
    pBdr.append(bottom)
    pPr.append(pBdr)

def add_section_header(doc, title):
    add_horizontal_rule(doc)
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(4)
    p.paragraph_format.space_after = Pt(2)
    run = p.add_run(title.upper())
    set_font(run, size=11, bold=True)

def add_bullet(doc, text, indent=0.25):
    p = doc.add_paragraph(style="List Bullet")
    p.paragraph_format.left_indent = Inches(indent)
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(1)
    run = p.add_run(text)
    set_font(run, size=10)

def add_role_header(doc, company, role, dates, client=None):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(4)
    p.paragraph_format.space_after = Pt(1)
    r1 = p.add_run(company)
    set_font(r1, size=10, bold=True)
    r2 = p.add_run(f"  |  {role}")
    set_font(r2, size=10)
    r3 = p.add_run(f"  |  {dates}")
    set_font(r3, size=10, bold=False)
    r3.font.color.rgb = RGBColor(0x44, 0x44, 0x44)
    if client:
        p2 = doc.add_paragraph()
        p2.paragraph_format.space_before = Pt(0)
        p2.paragraph_format.space_after = Pt(1)
        rc = p2.add_run(client)
        set_font(rc, size=10)
        rc.italic = True


def build():
    doc = Document()

    # ── Page margins ──────────────────────────────────────────────────────────
    for section in doc.sections:
        section.top_margin    = Inches(0.6)
        section.bottom_margin = Inches(0.6)
        section.left_margin   = Inches(0.75)
        section.right_margin  = Inches(0.75)

    # ── Header ────────────────────────────────────────────────────────────────
    name_p = doc.add_paragraph()
    name_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    name_p.paragraph_format.space_after = Pt(2)
    nr = name_p.add_run("Kalyankumar Konduru")
    set_font(nr, size=16, bold=True)

    contact_p = doc.add_paragraph()
    contact_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    contact_p.paragraph_format.space_before = Pt(0)
    contact_p.paragraph_format.space_after = Pt(4)
    add_hyperlink(contact_p, "kkalyankumar.dev@gmail.com", "mailto:kkalyankumar.dev@gmail.com")
    r = contact_p.add_run("  |  510-948-7177  |  ")
    set_font(r, size=10)
    add_hyperlink(contact_p, "linkedin.com/in/kalyankumarraju", "https://www.linkedin.com/in/kalyankumarraju/")
    r = contact_p.add_run("  |  Fort Wayne, IN")
    set_font(r, size=10)

    # ── Skills ────────────────────────────────────────────────────────────────
    add_section_header(doc, "Skills")
    skills_lines = [
        ("Frontend:",
         "React 16+, Redux, TypeScript, JavaScript (ES6+), Next.js, CSS3, SASS, CSS Grid"),
        ("Backend:",
         "Python (FastAPI, Flask), Java, Node.js, REST APIs, Microservices, Distributed Systems"),
        ("Infrastructure:",
         "Docker, Kubernetes, AWS (ECS, API Gateway), Azure, Terraform, GitLab CI/CD"),
        ("Databases:",
         "PostgreSQL, Redis, SQL"),
        ("Auth / Security:",
         "OAuth 2.0, SAML 2.0, OIDC, Okta, RBAC"),
        ("Testing:",
         "Cucumber (BDD), Gatling"),
        ("Methodologies:",
         "Agile / Scrum, CI/CD delivery, test-first development"),
        ("Tools:",
         "Jira, Confluence, GitLab, Git"),
    ]
    for label, value in skills_lines:
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(1)
        rl = p.add_run(f"{label}  ")
        set_font(rl, size=10, bold=True)
        rv = p.add_run(value)
        set_font(rv, size=10)

    # ── Experience ────────────────────────────────────────────────────────────
    add_section_header(doc, "Experience")

    # MIE
    add_role_header(
        doc,
        "Medical Informatics Engineering",
        "Software Engineer Intern",
        "Jun 2025 – Dec 2025",
    )
    mie_bullets = [
        "Built 8 FastAPI REST endpoints powering the web application's clinical data views, "
        "reducing average response time from 420ms to 160ms through SQL join restructuring "
        "and Redis caching.",

        "Containerized 3 Python microservices using multi-stage Docker builds on AWS ECS, "
        "cutting environment-provisioning time from 2 hours to 12 minutes and eliminating "
        "all deployment failures over 6 months.",

        "Designed GitLab CI/CD pipeline with lint, unit-test, build, and deploy stages — "
        "blocking merges on test failure — eliminating 4 manual release steps per sprint.",

        "Integrated 3 third-party healthcare data APIs with retry logic and circuit-breaker "
        "fallbacks, maintaining 99.9% data-availability SLA across 12 months of production.",
    ]
    for b in mie_bullets:
        add_bullet(doc, b)

    # Accenture SE
    add_role_header(
        doc,
        "Accenture",
        "Software Engineer",
        "Jan 2022 – Dec 2023",
        client="Client: Fresenius Medical Care — $20B revenue, 350,000 patients, 40 countries",
    )
    ase_se_bullets = [
        "Architected RESTful microservice APIs routed through AWS API Gateway for React-based "
        "patient portals serving 350,000 patients across 40 countries, enforcing OAuth 2.0 "
        "authorization and RBAC on every endpoint.",

        "Eliminated 4 N+1 query patterns using PostgreSQL stored procedures and Redis caching, "
        "cutting average API response time from 850ms to 290ms across patient-data "
        "lookup screens.",

        "Containerized 6 Python and Java microservices with Docker and deployed on Kubernetes "
        "with rolling-update strategy, reducing deployment failures from 2 per release to "
        "near zero over 18 months.",

        "Implemented OAuth 2.0 authorization-code flow and SAML 2.0 federated SSO via Okta, "
        "eliminating 3 manual credential-provisioning steps and securing access for "
        "12,000 healthcare staff.",

        "Enforced test-first development using Cucumber BDD acceptance tests integrated in "
        "GitLab CI — blocking merges on failure — reducing post-release defects by 35% "
        "over 6 months.",

        "Diagnosed 3 API bottlenecks using Gatling load tests at 5,000 concurrent requests, "
        "identified thread-pool saturation, and rearchitected to async processing to "
        "sustain 99.9% uptime SLA.",
    ]
    for b in ase_se_bullets:
        add_bullet(doc, b)

    # Accenture ASE
    add_role_header(
        doc,
        "Accenture",
        "Associate Software Engineer",
        "May 2019 – Dec 2021",
    )
    ase_bullets = [
        "Developed 12 Flask REST API endpoints for healthcare data intake across 250 clinic "
        "integrations, processing 50,000 daily records with a validation error rate below 0.1%.",

        "Refactored a 4-year monolithic Flask service into 3 domain-bounded microservices, "
        "cutting deployment surface area by 60% and isolating patient-write logic behind "
        "a dedicated service boundary.",

        "Shipped 4 React dashboards with Redux store management backed by a Node.js/Express "
        "API layer, enabling 500 internal users to query real-time clinic data with average "
        "page-load times under 200ms.",

        "Mentored 2 junior engineers through weekly code reviews on REST API design and SQL "
        "optimization patterns, contributing to a 30% reduction in API-related defects "
        "over 6 months.",
    ]
    for b in ase_bullets:
        add_bullet(doc, b)

    # ── Education ─────────────────────────────────────────────────────────────
    add_section_header(doc, "Education")
    edu_p = doc.add_paragraph()
    edu_p.paragraph_format.space_before = Pt(2)
    edu_p.paragraph_format.space_after = Pt(0)
    r1 = edu_p.add_run("Purdue University")
    set_font(r1, size=10, bold=True)
    r2 = edu_p.add_run("  |  Master of Science, Computer Science  |  GPA 3.8  |  2025")
    set_font(r2, size=10)

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    doc.save(OUTPUT_PATH)
    print(f"Saved: {OUTPUT_PATH}")


if __name__ == "__main__":
    build()
