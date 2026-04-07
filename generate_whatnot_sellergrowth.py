"""
Generate ATS-optimized resume for Software Engineer – Seller Growth, Whatnot
Tailored for: Kalyankumar Konduru
JD: JDs/Whatnot_SWE-SellerGrowth_2026-04-06.md

JD Emphasis: Full-stack (Python + React/GraphQL), identity verification (IDV),
             fraud detection / trust-risk systems, A/B testing / experimentation,
             data pipelines / seller enrichment, scalable infrastructure,
             notifications / lifecycle triggers, Next.js preferred
"""

from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import os
import re

OUTPUT_PATH = os.path.join(
    os.path.dirname(__file__),
    "Resumes",
    "Whatnot_SWE-SellerGrowth.docx",
)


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
    """Supports **bold** markers inside bullet text."""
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
    r = contact_p.add_run("  |  ")
    set_font(r, size=10)
    add_hyperlink(contact_p, "github.com/KalyankumarKonduru", "https://github.com/KalyankumarKonduru")
    r = contact_p.add_run("  |  Fort Wayne, IN")
    set_font(r, size=10)

    # ── Skills ────────────────────────────────────────────────────────────────
    # Whatnot emphasis: Python, React, GraphQL, Next.js, full-stack,
    # fraud/IDV/trust, data pipelines, A/B testing, scalable infra
    add_section_header(doc, "Skills")
    skills_lines = [
        ("Languages:",
         "Python, JavaScript (ES6+), TypeScript, Java"),
        ("Frontend:",
         "React, Next.js, Redux, HTML5, CSS3, Responsive Design"),
        ("Backend:",
         "FastAPI, Node.js, Express, GraphQL, REST APIs"),
        ("Data & Storage:",
         "PostgreSQL, Redis, SQL"),
        ("Infrastructure:",
         "Docker, Kubernetes, AWS (ECS, EC2, S3), Terraform, GitLab CI/CD"),
        ("Security & Auth:",
         "OAuth 2.0, SAML 2.0, Okta, RBAC, Identity Verification (IDV)"),
        ("Testing & Growth:",
         "A/B Testing, Cucumber (BDD), Gatling, load testing"),
        ("Tools:",
         "Git, Jira, Confluence"),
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
    add_role_header(
        doc,
        "Medical Informatics Engineering",
        "Software Engineer",
        "Jun 2025 - Dec 2025",
    )
    mie_bullets = [
        "Built **Python** enrichment pipelines on 10K+ daily records, eliminating manual patient case routing.",
        "Designed 8 **FastAPI** REST endpoints, cutting provider query time from 420ms to 160ms.",
        "Developed **React**/**Next.js** clinical views so care teams could pull patient histories without switching systems.",
        "Implemented **GraphQL** API layer, collapsing multi-step REST calls into a single frontend request.",
        "Integrated 3 **REST APIs** with **JavaScript** identity verification hooks, keeping patient data exchange HIPAA-compliant in real time.",
        "Deployed **Python** services to **AWS ECS** via **Docker**, cutting provisioning time by 75%.",
        "Configured **GitLab CI/CD** with **A/B testing** flags, shipping to production with zero defects.",
    ]
    for b in mie_bullets:
        add_bullet(doc, b)

    # ── Accenture SE ──────────────────────────────────────────────────────────
    add_role_header(
        doc,
        "Accenture",
        "Software Engineer",
        "Feb 2021 - Dec 2023",
        client="Client: Fresenius Medical Care - $20B revenue, 350,000 patients, 40 countries",
    )
    se_bullets = [
        "Implemented **OAuth 2.0**/**SAML 2.0** with **Okta** for 350K patients, removing per-portal login barriers across the Fresenius platform.",
        "Engineered **FastAPI** on **PostgreSQL** with **Redis**, sustaining 100K+ transactions at 99.9% uptime.",
        "Introduced **GraphQL** API layer, letting frontend teams fetch patient data without multiplying REST endpoints.",
        "Automated **RBAC** fraud-signal pipeline in **Python**, shifting compliance from reactive case review to active threat monitoring.",
        "Deployed 6 **Python**/**Java** on **Kubernetes** via **Terraform**, reducing release failures to zero.",
        "Diagnosed 3 API bottlenecks via **Gatling** load tests, rearchitecting call paths to async before any downtime occurred.",
        "Enforced **Cucumber** BDD tests gated in **GitLab CI**, cutting post-release defects by 35%.",
    ]
    for b in se_bullets:
        add_bullet(doc, b)

    # ── Accenture ASE ─────────────────────────────────────────────────────────
    # Whatnot emphasis: React/TypeScript (full-stack), A/B testing, Next.js,
    #                   GraphQL schema, Node.js, sprint delivery
    add_role_header(
        doc,
        "Accenture",
        "Associate Software Engineer",
        "May 2019 - Dec 2020",
    )
    ase_bullets = [
        "Shipped 4 **React**/**TypeScript** dashboards with **Redux**, giving 500 users real-time data under 200ms.",
        "Ran **A/B tests** on clinical task flows, lifting workflow completion rates 20%.",
        "Extracted 12 **Next.js** components into a shared library, cutting new-feature UI build time by 30%.",
        "Built **Python**/**Node.js** backends with **JavaScript** integrations powering 4 full-stack dashboards.",
        "Designed **GraphQL** schema for clinical data queries so each dashboard loaded only the fields it needed.",
        "Tracked delivery milestones in **Jira** across engineering, QA, and product, hitting every roadmap SLA.",
    ]
    for b in ase_bullets:
        add_bullet(doc, b)

    # ── Projects ──────────────────────────────────────────────────────────────
    add_section_header(doc, "Projects")

    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(4)
    p.paragraph_format.space_after = Pt(1)
    r1 = p.add_run("Polaris - Kubernetes Autoscaler")
    set_font(r1, size=10, bold=True)
    r2 = p.add_run("  |  Go, gRPC, kubebuilder, Prometheus, Kafka  |  ")
    set_font(r2, size=10)
    add_hyperlink(p, "github.com/KalyankumarKonduru/polaris", "https://github.com/KalyankumarKonduru/polaris")

    polaris_bullets = [
        "Built a **Kubernetes** operator in **Go** with kubebuilder v4, cutting manual scaling interventions by 90%.",
        "Applied Holt-Winters smoothing to pre-scale 15 min before traffic peaks, reaching 4.2% MAPE.",
        "Shipped **gRPC** service and **GCP** cost optimizer with **OpenTelemetry** tracing via **Helm** charts.",
    ]
    for b in polaris_bullets:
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
