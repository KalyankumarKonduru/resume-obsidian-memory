"""
Generate ATS-optimized resume for Software Engineer II, Back End (Payments & Wallet) — Fanatics Betting & Gaming
Tailored for: Kalyankumar Konduru
JD Analysis: JD-Analysis/Fanatics_SoftwareEngineerII_2026-04-05.md

JD Emphasis: Java/Spring Boot, microservices, RESTful APIs, payment provider integrations,
             high-availability, scalable systems, regulated environment, AWS/GCP, Docker
"""

from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import os
import re

OUTPUT_PATH = os.path.join(os.path.dirname(__file__), "Resumes", "Fanatics_SoftwareEngineerII.docx")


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
    for part in re.split(r'(\*\*.*?\*\*)', text):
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
    r = contact_p.add_run("  |  ")
    set_font(r, size=10)
    add_hyperlink(contact_p, "github.com/KalyankumarKonduru", "https://github.com/KalyankumarKonduru")
    r = contact_p.add_run("  |  Fort Wayne, IN")
    set_font(r, size=10)

    # ── Skills ────────────────────────────────────────────────────────────────
    # Fanatics JD emphasis: Java/Spring Boot first, financial services domain,
    # distributed systems, AWS/GCP, Docker, OAuth integrations
    add_section_header(doc, "Skills")
    skills_lines = [
        ("Backend:",
         "Java (Spring Boot), Python (FastAPI, Flask), REST APIs, Microservices, Distributed Systems"),
        ("Infrastructure:",
         "Docker, Kubernetes, AWS (ECS, EC2, S3), GCP (GKE), CI/CD Pipelines (GitLab CI)"),
        ("Databases:",
         "PostgreSQL, Redis, SQL"),
        ("Testing:",
         "Cucumber (BDD), Gatling, unit testing"),
        ("Security:",
         "OAuth 2.0, OIDC, Okta"),
        ("Tools:",
         "Git, Jira"),
        ("Domains:",
         "Financial Services, Healthcare IT"),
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
    # Fanatics emphasis: high-availability REST services, Docker/AWS+GCP deployment,
    #                    third-party REST integrations, CI/CD and production operations
    add_role_header(
        doc,
        "Medical Informatics Engineering",
        "Software Engineer",
        "Jun 2025 - Dec 2025",
    )
    mie_bullets = [
        # B1 — REST microservices + performance | Verb: Built
        "Built 8 **FastAPI REST** microservices serving clinical data views, cutting average "
        "response latency from 420ms to 160ms via **SQL** join refactoring and **Redis** caching.",

        # B2 — Docker + AWS + GCP multi-cloud deployment | Verb: Containerized
        "Containerized 3 **Python** microservices in multi-stage **Docker** builds deployed to "
        "**AWS ECS** and **GKE**, reducing environment-provisioning time from 2 hours to "
        "12 minutes and eliminating deployment failures.",

        # B3 — third-party REST integrations + circuit breaker (maps to payment provider integrations) | Verb: Integrated
        "Integrated 3 third-party healthcare data suppliers via **REST APIs** with retry "
        "logic and circuit-breaker fallbacks, maintaining 99.9% data-availability SLA "
        "across 12 months of production.",

        # B4 — CI/CD + engineering best practices (Jira sprint tracking) | Verb: Automated
        "Automated releases via **GitLab CI/CD** with lint, unit-test, and deploy stages, "
        "eliminating 4 manual release steps per sprint tracked in **Jira** and blocking "
        "all merges on failed tests.",
    ]
    for b in mie_bullets:
        add_bullet(doc, b)

    # ── Accenture SE ──────────────────────────────────────────────────────────
    # Fanatics emphasis: Java/Spring Boot microservices, financial transaction processing,
    #                    RESTful API performance at scale, distributed Java pipelines,
    #                    OAuth/third-party integrations, Kubernetes HA, quality enforcement
    add_role_header(
        doc,
        "Accenture",
        "Software Engineer",
        "Feb 2021 - Dec 2023",
        client="Client: Fresenius Medical Care - $20B revenue, 350,000 patients, 40 countries",
    )
    se_bullets = [
        # B5 — Java/Spring Boot + OOP design patterns + financial transactions | Verb: Architected
        "Architected 5 **Java** **Spring Boot** microservices processing 100K+ daily transactions "
        "for a $20B client, applying OOP design patterns to enforce domain-bounded "
        "service interfaces.",

        # B6 — RESTful APIs at scale + PostgreSQL performance | Verb: Optimized
        "Optimized 12 **RESTful API** endpoints serving 350,000 patients by rewriting "
        "**PostgreSQL** stored procedures, cutting query latency from 850ms to 290ms "
        "under 5,000 concurrent requests.",

        # B7 — distributed Java pipelines + throughput (distributed systems signal) | Verb: Implemented
        "Implemented distributed **Java** data-ingestion pipelines consuming records from "
        "5 external vendors concurrently, sustaining throughput above 10,000 records per "
        "minute with zero data loss.",

        # B8 — OAuth 2.0/OIDC third-party integrations (payment provider analog) | Verb: Secured
        "Secured third-party service integrations via **OAuth 2.0**, **OIDC**, and **Okta**, "
        "enabling zero-touch SSO for 6 downstream providers while satisfying HIPAA "
        "compliance requirements.",

        # B9 — Kubernetes HA deployment + production reliability | Verb: Deployed
        "Deployed 6 **Java** and **Python** microservices on **Kubernetes** with rolling-update "
        "strategy, reducing deployment failures from 2 per release to zero over 18 "
        "months of production.",

        # B10 — Cucumber BDD + Gatling load testing + quality (well-tested code signal) | Verb: Enforced
        "Enforced quality via **Cucumber** BDD acceptance tests and **Gatling** load tests "
        "at 5,000 concurrent users, cutting post-release defects by 35% and sustaining "
        "99.9% uptime SLA.",
    ]
    for b in se_bullets:
        add_bullet(doc, b)

    # ── Accenture ASE ─────────────────────────────────────────────────────────
    # Fanatics emphasis: Flask REST APIs at scale, microservices architecture,
    #                    PostgreSQL reliability, code review / engineering best practices
    add_role_header(
        doc,
        "Accenture",
        "Associate Software Engineer",
        "May 2019 - Dec 2020",
    )
    ase_bullets = [
        # B11 — Flask REST APIs at scale + transaction volume | Verb: Delivered
        "Delivered 12 **Flask REST API** endpoints processing healthcare records across "
        "250 clinic integrations, handling 50,000 daily records with a validation "
        "error rate below 0.1%.",

        # B12 — monolith to microservices (architecture / design patterns signal) | Verb: Refactored
        "Refactored a 4-year monolithic **Flask** application into 3 domain-bounded "
        "microservices, reducing deployment surface by 60% and isolating data-write "
        "logic behind a dedicated service boundary.",

        # B13 — PostgreSQL schema migrations + zero-downtime reliability | Verb: Extended
        "Extended 3 **PostgreSQL** data models with new clinical attributes, shipping "
        "zero-downtime schema migrations across 2 staging and 1 production environment "
        "with no service interruption.",

        # B14 — Node.js/Express backend APIs + real-time performance | Verb: Developed
        "Developed **Node.js**/Express APIs powering 4 dashboards for 500 internal users, "
        "returning real-time queries across 6 months of clinical records in under 200ms.",

        # B15 — code review + engineering best practices + defect reduction | Verb: Mentored
        "Mentored 2 junior engineers through weekly code reviews on **REST API** design "
        "and **PostgreSQL** optimization, contributing to a 30% reduction in production "
        "defects over 6 months.",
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
