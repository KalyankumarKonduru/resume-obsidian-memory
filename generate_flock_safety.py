"""
Generate ATS-optimized resume for Senior Software Engineer (Flock Safety)
Tailored for: Kalyankumar Konduru
JD: JDs/FlockSafety_SeniorSoftwareEngineer_2026-04-05.md

JD Emphasis: React, TypeScript, Node.js, performant UI optimizations,
             API design, AWS (EKS, Lambda), Kubernetes (EKS), Docker,
             full-stack, low-latency, cross-functional collaboration
"""

from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import os
import re

OUTPUT_PATH = os.path.join(
    os.path.dirname(__file__), "Resumes", "FlockSafety_SeniorSoftwareEngineer.docx"
)


def set_font(run, name: str = "Calibri", size: int = 11, bold: bool = False) -> None:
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
    p = doc.add_paragraph(style="List Bullet")
    p.paragraph_format.left_indent = Inches(indent)
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(1)
    for part in re.split(r"(\*\*.*?\*\*)", text):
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
    set_font(r3, size=10, bold=False)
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

    # ── Page margins ──────────────────────────────────────────────────────────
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
    # Flock JD emphasis: React/TypeScript/Node.js first (required),
    # AWS EKS + Lambda explicit, UI performance optimization surfaced
    add_section_header(doc, "Skills")
    skills_lines = [
        ("Frontend:",
         "React.js, TypeScript, JavaScript (ES6+), Redux, Node.js, CSS3"),
        ("Backend:",
         "Python (FastAPI, Flask), Java, REST APIs, Microservices, Distributed Systems"),
        ("Infrastructure:",
         "Docker, Kubernetes (EKS), AWS (EKS, Lambda, EC2, S3), Terraform, CI/CD Pipelines (GitLab CI)"),
        ("Databases:",
         "PostgreSQL, Redis, SQL"),
        ("Testing:",
         "Cucumber (BDD), Gatling, automated test suites, UAT"),
        ("Tools:",
         "Git, GitHub, Jira, Confluence"),
        ("Methodologies:",
         "Agile / Scrum, UI performance optimization, system design, code review"),
        ("Domains:",
         "Healthcare IT, Financial Services"),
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

    # ── MIE ───────────────────────────────────────────────────────────────────
    # Flock emphasis: API design + low-latency (video latency theme),
    #                 Docker/EKS deployment, CI/CD + automated tests
    add_role_header(
        doc,
        "Medical Informatics Engineering",
        "Software Engineer",
        "Jun 2025 - Dec 2025",
    )
    mie_bullets = [
        # B1 — API design + low-latency (echoes Flock video latency) | Verb: Built
        "Built 8 **FastAPI REST** endpoints serving clinical data views, cutting average "
        "response latency from 420ms to 160ms via SQL join refactoring and **Redis** caching.",

        # B2 — Docker + AWS EKS (required cloud tooling) | Verb: Containerized
        "Containerized 3 **Python** microservices in multi-stage **Docker** builds deployed "
        "to **AWS EKS**, cutting environment-provisioning time from 2 hours to 12 minutes "
        "and eliminating all deployment failures.",

        # B3 — GitLab CI/CD + automated test suites | Verb: Designed
        "Designed **GitLab CI/CD** pipeline with lint, unit-test, build, and deploy stages "
        "- gating all merges on test pass - eliminating 4 manual release steps per sprint.",

        # B4 — REST API reliability + retry logic | Verb: Integrated
        "Integrated 3 third-party healthcare data suppliers via **REST APIs** with retry "
        "logic and circuit-breaker fallbacks, maintaining 99.9% data-availability SLA "
        "across 12 months of production.",
    ]
    for b in mie_bullets:
        add_bullet(doc, b)

    # ── Accenture SE ──────────────────────────────────────────────────────────
    # Flock emphasis: API design at scale, Kubernetes/EKS, AWS Lambda,
    #                 automated tests, cross-functional delivery
    add_role_header(
        doc,
        "Accenture",
        "Software Engineer",
        "Feb 2021 - Dec 2023",
        client="Client: Fresenius Medical Care - $20B revenue, 350,000 patients, 40 countries",
    )
    se_bullets = [
        # B5 — API design at scale + low-latency | Verb: Engineered
        "Engineered **Python REST APIs** serving 350,000 patients across 40 countries, "
        "applying **PostgreSQL** stored procedures to reduce query latency from 850ms to "
        "290ms under 5,000 concurrent requests.",

        # B6 — Kubernetes (AWS EKS) + Docker deployment at scale | Verb: Deployed
        "Deployed 6 **Python** and **Java** microservices on **Kubernetes** (**AWS EKS**) "
        "with rolling-update strategy, reducing deployment failures from 2 per release "
        "to zero over 18 months of production.",

        # B7 — AWS Lambda event processing (required Lambda keyword) | Verb: Automated
        "Automated clinical event ingestion from 5 external vendors using **AWS Lambda** "
        "functions, enforcing schema validation to maintain 99.9% data integrity for "
        "350,000 patients across 40 countries.",

        # B8 — automated test suites + CI gate | Verb: Enforced
        "Enforced test-first development via **Cucumber BDD** tests gated in **GitLab CI** "
        "- blocking merges on test failure - cutting post-release defects by 35% "
        "over 6 months.",

        # B9 — performance diagnosis + async rearchitect | Verb: Diagnosed
        "Diagnosed 3 API bottlenecks via **Gatling** load tests at 5,000 concurrent "
        "requests, identified thread-pool saturation, and rearchitected to async "
        "processing to sustain 99.9% uptime SLA.",

        # B10 — cross-functional delivery | Verb: Coordinated
        "Coordinated feature delivery across engineering, product, and clinical teams in "
        "**Jira** sprint cycles, shipping 4 roadmap features per quarter with zero "
        "missed SLA commitments.",
    ]
    for b in se_bullets:
        add_bullet(doc, b)

    # ── Accenture ASE ─────────────────────────────────────────────────────────
    # Flock emphasis: React/TypeScript/Node.js full-stack (required),
    #                 performant UI optimizations (required), API design
    add_role_header(
        doc,
        "Accenture",
        "Associate Software Engineer",
        "May 2019 - Dec 2020",
    )
    ase_bullets = [
        # B11 — React + TypeScript + Redux + Node.js (all required JD keywords) | Verb: Shipped
        "Shipped 4 **React.js** + **TypeScript** dashboards with **Redux** state management "
        "and **CSS3** styling, backed by **Node.js**/Express APIs, enabling 500 clinical "
        "users to access real-time data in under 200ms.",

        # B12 — REST API design at scale | Verb: Delivered
        "Delivered 12 **Flask REST API** endpoints processing healthcare data across 250 "
        "clinic integrations, handling 50,000 daily records with a validation error "
        "rate below 0.1%.",

        # B13 — microservices architecture (system design signal) | Verb: Refactored
        "Refactored a 4-year monolithic **Flask** service into 3 domain-bounded "
        "microservices, reducing deployment surface by 60% and isolating patient-write "
        "logic behind a dedicated service boundary.",

        # B14 — performant UI optimizations (explicitly required by JD) | Verb: Optimized
        "Optimized 4 **React.js** dashboards by adding memoized selectors and lazy-loaded "
        "routes, cutting initial bundle size by 40% and reducing time-to-interactive "
        "from 3.2s to 0.9s for 500 clinical users.",

        # B15 — code review + mentoring | Verb: Mentored
        "Mentored 2 junior engineers through weekly code reviews on **React.js** component "
        "architecture and **REST API** design, contributing to a 30% reduction in "
        "API-related defects over 6 months.",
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
