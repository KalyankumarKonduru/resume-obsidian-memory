"""
Generate ATS-optimized resume for Java Python Full Stack Developer (Capgemini)
Tailored for: Kalyankumar Konduru
JD: JDs/Capgemini_JavaPythonFullStack_2026-04-07.md

JD Emphasis: Java, Spring Boot, Microservices, Python (backend/automation/data),
             React, JavaScript, HTML, CSS, REST APIs, JSON, SQL, NoSQL (Redis),
             Docker, Kubernetes, CI/CD, Git, enterprise-scale delivery
"""

from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import os
import re

OUTPUT_PATH = os.path.join(
    os.path.dirname(__file__), "Resumes", "Capgemini_JavaPythonFullStack.docx"
)


def set_font(run, name: str = "Calibri", size: int = 11, bold: bool = False) -> None:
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
    # Capgemini JD emphasis: Java/Spring Boot/Microservices first (required),
    # Python backend/automation, React full-stack, Docker/Kubernetes infra
    add_section_header(doc, "Skills")
    skills_lines = [
        ("Languages:",
         "Java, Python, JavaScript (ES6+)"),
        ("Frontend:",
         "React.js, Redux, HTML5, CSS3"),
        ("Backend:",
         "Spring Boot, FastAPI, Flask, REST APIs, JSON, Microservices"),
        ("Databases:",
         "PostgreSQL, Redis (NoSQL), SQL"),
        ("Infrastructure:",
         "Docker, Kubernetes, CI/CD Pipelines (GitLab CI), Git"),
        ("Auth / Security:",
         "OAuth 2.0, RBAC, Okta"),
        ("Testing:",
         "Cucumber (BDD), Gatling"),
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
    # Capgemini emphasis: Python microservices + REST APIs + SQL (B1),
    #                     Docker + Kubernetes + CI/CD (B2),
    #                     Python automation + JSON data processing (B3),
    #                     Redis/NoSQL + REST performance (B4)
    add_role_header(
        doc,
        "Medical Informatics Engineering",
        "Software Engineer",
        "Jun 2025 - Dec 2025",
    )
    mie_bullets = [
        # B1 — Python FastAPI + SQL | 86 chars
        "Built **Python FastAPI** microservices that dropped **SQL** query latency from 420ms to 160ms.",

        # B2 — Docker + Kubernetes | 99 chars
        "Containerized **Python** services in **Docker** + **Kubernetes**, removing environment drift across deployments.",

        # B3 — GitLab CI/CD | 96 chars
        "Configured **GitLab CI/CD** with lint, test, and deploy stages, shrinking release steps from 5 to 1.",

        # B4 — Redis + REST API | 99 chars
        "Applied **Redis** caching to the **REST API** layer, trimming DB reads by 65% so queries stayed under 80ms.",

        # B5 — Python automation + JSON (surfaces JD's "Python automation/data processing" + JSON distribution) | 98 chars
        "Wrote **Python** scripts automating **JSON** data mapping across 3 clinical feeds, replacing manual steps.",
    ]
    for b in mie_bullets:
        add_bullet(doc, b)

    # ── Accenture SE ──────────────────────────────────────────────────────────
    # Capgemini emphasis: Java Spring Boot microservices (B5),
    #                     Python REST APIs at scale + SQL (B6),
    #                     Java + Python + Docker + Kubernetes (B7),
    #                     CI/CD + Git + code quality (B8),
    #                     Redis/NoSQL + performance (B9),
    #                     React + JavaScript + CSS frontend delivery (B10)
    add_role_header(
        doc,
        "Accenture",
        "Software Engineer",
        "Feb 2021 - Dec 2023",
        client="Client: Fresenius Medical Care - $20B revenue, 350,000 patients, 40 countries",
    )
    se_bullets = [
        # B5 — Java + Spring Boot + Microservices | ~92 chars rendered, domino = independent deploys
        "Split a $20B monolith into **Java Spring Boot** microservices, letting each domain deploy alone.",

        # B6 — Python + FastAPI + PostgreSQL + scale | ~98 chars rendered
        "Engineered **Python FastAPI** for 350K patients, cutting **PostgreSQL** query latency from 850ms to 290ms.",

        # B7 — Docker + Kubernetes (container pair, Java/Python in B5/B6) | ~81 chars rendered
        "Deployed services to **Kubernetes** + **Docker**, keeping deployment failures at zero for 18 months.",

        # B8 — CI/CD + Git + Cucumber BDD + code quality | ~90 chars rendered
        "Enforced **GitLab CI/CD** gates with **Cucumber BDD** on every **Git** merge, cutting defects by 35%.",

        # B9 — Gatling + Redis (NoSQL) + performance | ~92 chars rendered
        "Diagnosed 3 API bottlenecks via **Gatling**, added **Redis** caching, and cut database reads by 55%.",

        # B10 — React.js (primary, implies JS) + CSS3 (supporting style layer) | ~93 chars rendered
        "Delivered **React.js** dashboards with **CSS3** responsive design, keeping load under 200ms for clinic staff.",
    ]
    for b in se_bullets:
        add_bullet(doc, b)

    # ── Accenture ASE ─────────────────────────────────────────────────────────
    # Capgemini emphasis: React + Redux + CSS full-stack (B11),
    #                     Python Flask + REST APIs + JSON (B12),
    #                     Java Spring Boot microservices (B13),
    #                     HTML + JavaScript performance optimization (B14),
    #                     Git code review + REST API design (B15)
    add_role_header(
        doc,
        "Accenture",
        "Associate Software Engineer",
        "May 2019 - Dec 2020",
    )
    ase_bullets = [
        # B11 — React + Redux + Flask REST | ~97 chars rendered, domino not user count
        "Shipped **React.js** + **Redux** dashboards with **Flask REST** APIs, giving clinic staff live inventory views.",

        # B12 — Python Flask + REST APIs + JSON | ~100 chars rendered
        "Exposed **Python Flask REST APIs** for 250 clinics with **JSON** validation, holding error rates below 0.1%.",

        # B13 — Java + Spring Boot + Microservices | ~99 chars rendered
        "Refactored a **Java** monolith into **Spring Boot** microservices, letting each domain deploy independently.",

        # B14 — React.js (pair=JS) + HTML (markup layer) | ~93 chars rendered
        "Optimized **React.js** + **HTML** templates with lazy-loaded modules, cutting TTI from 3.2s to 0.9s.",

        # B15 — Git + REST API + code review | ~94 chars rendered
        "Mentored 2 engineers on **Git** workflows and **REST API** design, cutting API-related defects by 30%.",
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
