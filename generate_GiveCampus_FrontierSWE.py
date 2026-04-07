"""
Generate ATS-optimized resume for Frontier Software Engineer (GiveCampus)
Tailored for: Kalyankumar Konduru
JD date: 2026-04-05
"""

import re
import os
from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUTPUT_PATH = os.path.join(
    os.path.dirname(__file__), "Resumes", "GiveCampus_FrontierSoftwareEngineer.docx"
)


def set_font(run, name: str = "Calibri", size: int = 10, bold: bool = False) -> None:
    run.font.name = name
    run.font.size = Pt(size)
    run.bold = bold


def add_hyperlink(paragraph, text: str, url: str) -> None:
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


def add_horizontal_rule(doc: Document) -> None:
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


def add_section_header(doc: Document, title: str) -> None:
    add_horizontal_rule(doc)
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(4)
    p.paragraph_format.space_after = Pt(2)
    run = p.add_run(title.upper())
    set_font(run, size=11, bold=True)


def add_bullet(doc: Document, text: str, indent: float = 0.25) -> None:
    """Add a bullet point, parsing **keyword** markers into bold runs."""
    p = doc.add_paragraph(style="List Bullet")
    p.paragraph_format.left_indent = Inches(indent)
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(1)
    parts = re.split(r"(\*\*[^*]+\*\*)", text)
    for part in parts:
        if part.startswith("**") and part.endswith("**"):
            run = p.add_run(part[2:-2])
            set_font(run, size=10, bold=True)
        else:
            run = p.add_run(part)
            set_font(run, size=10)


def add_role_header(
    doc: Document,
    company: str,
    role: str,
    dates: str,
    client: str | None = None,
) -> None:
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(4)
    p.paragraph_format.space_after = Pt(1)
    r1 = p.add_run(company)
    set_font(r1, size=10, bold=True)
    r2 = p.add_run(f"  |  {role}")
    set_font(r2, size=10)
    r3 = p.add_run(f"  |  {dates}")
    set_font(r3, size=10)
    r3.font.color.rgb = RGBColor(0x44, 0x44, 0x44)
    if client:
        p2 = doc.add_paragraph()
        p2.paragraph_format.space_before = Pt(0)
        p2.paragraph_format.space_after = Pt(1)
        rc = p2.add_run(client)
        set_font(rc, size=10)
        rc.italic = True


def build() -> None:
    doc = Document()

    # Page margins
    for section in doc.sections:
        section.top_margin = Inches(0.6)
        section.bottom_margin = Inches(0.6)
        section.left_margin = Inches(0.75)
        section.right_margin = Inches(0.75)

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
    r = contact_p.add_run("  |  ")
    set_font(r, size=10)
    add_hyperlink(contact_p, "github.com/KalyankumarKonduru", "https://github.com/KalyankumarKonduru")
    r = contact_p.add_run("  |  Fort Wayne, IN")
    set_font(r, size=10)

    # ── Skills ────────────────────────────────────────────────────────────────
    add_section_header(doc, "Skills")
    skills_lines = [
        ("Languages:", "Python, Java, JavaScript (ES6+), Node.js"),
        ("Frontend:", "React, Redux"),
        ("Backend:", "FastAPI, Flask, REST APIs, Microservices"),
        ("Databases:", "PostgreSQL, Redis, SQL"),
        ("Infrastructure:", "Docker, Kubernetes, AWS (ECS, API Gateway), GCP, Terraform, GitLab CI/CD"),
        ("AI Tools:", "GitHub Copilot, Claude Code (multi-agent orchestration)"),
        ("Testing:", "Cucumber (BDD), Gatling"),
        ("Auth:", "OAuth 2.0, SAML 2.0, Okta, RBAC"),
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

    # MIE — 5 bullets
    add_role_header(
        doc,
        "Medical Informatics Engineering",
        "Software Engineer",
        "Jun 2025 - Dec 2025",
    )
    mie_bullets = [
        "Built 8 **FastAPI** REST endpoints powering clinical data views, reducing average "
        "response time from 420ms to 160ms through **SQL** join restructuring and **Redis** caching.",

        "Containerized 3 **Python** microservices using multi-stage **Docker** builds on **AWS** "
        "ECS and **GCP** GKE, cutting provisioning from 2 hours to 12 minutes and eliminating "
        "all deployment failures.",

        "Designed **GitLab CI/CD** pipeline with lint, unit-test, build, and deploy stages - "
        "blocking merges on test failure - cutting 4 manual release steps per sprint.",

        "Integrated 3 third-party healthcare data APIs with retry logic and circuit-breaker "
        "fallbacks, maintaining 99.9% data-availability SLA across 12 months of production.",

        "Accelerated feature cycle from 3-day average to under 2 days by orchestrating "
        "**GitHub Copilot** and **Claude Code** across dedicated code-generation, review, "
        "and testing agents.",
    ]
    for b in mie_bullets:
        add_bullet(doc, b)

    # Accenture SE — 6 bullets
    add_role_header(
        doc,
        "Accenture",
        "Software Engineer",
        "Feb 2021 - Dec 2023",
        client="Client: Fresenius Medical Care - $20B revenue, 350,000 patients, 40 countries",
    )
    se_bullets = [
        "Architected **RESTful** microservice APIs routed through **AWS** API Gateway for "
        "**React**-based patient portals serving 350,000 patients across 40 countries, "
        "enforcing **OAuth 2.0** and RBAC on every endpoint.",

        "Eliminated 4 N+1 query patterns using **PostgreSQL** stored procedures and **Redis** "
        "caching, cutting average API response time from 850ms to 290ms across patient-data "
        "lookup screens.",

        "Migrated 6 **Python** and **Java** microservices to **Docker** on **Kubernetes** with "
        "**Terraform**-provisioned infrastructure, reducing release failures from 2 per deploy "
        "to near zero over 18 months.",

        "Implemented **OAuth 2.0** authorization-code flow and **SAML 2.0** federated SSO via "
        "**Okta**, eliminating 3 manual credential-provisioning steps and securing access for "
        "12,000 healthcare staff.",

        "Enforced test-first development using **Cucumber** BDD acceptance tests integrated in "
        "**GitLab CI** - blocking merges on failure - reducing post-release defects by 35% "
        "over 6 months.",

        "Diagnosed 3 API bottlenecks using **Gatling** load tests at 5,000 concurrent requests, "
        "identified thread-pool saturation, and rearchitected to async processing to sustain "
        "99.9% uptime SLA.",
    ]
    for b in se_bullets:
        add_bullet(doc, b)

    # Accenture ASE — 4 bullets
    add_role_header(
        doc,
        "Accenture",
        "Associate Software Engineer",
        "May 2019 - Dec 2020",
    )
    ase_bullets = [
        "Developed 12 **Flask** REST API endpoints for healthcare data intake across 250 clinic "
        "integrations, processing 50,000 daily records with a validation error rate below 0.1%.",

        "Refactored a 4-year monolithic **Flask** service into 3 domain-bounded microservices, "
        "cutting deployment surface area by 60% and isolating patient-write logic behind a "
        "dedicated service boundary.",

        "Shipped 4 **React** dashboards with **Redux** state and a **Node.js**/**Express** API "
        "layer, enabling 500 internal users to query real-time clinic data with average "
        "page-load under 200ms.",

        "Mentored 2 junior engineers through weekly code reviews on REST API design and **SQL** "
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
