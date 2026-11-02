"""
ELEVORA - PDF & LaTeX Resume Generation Module
Provides:
1. High-fidelity direct PDF generation using ReportLab (works everywhere with zero LaTeX dependencies).
2. Clean ATS-compliant LaTeX source code generation for Overleaf and local compilation.
"""

import os
import io
from typing import Dict, Any

# ReportLab imports for pure-Python direct PDF generation
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, HRFlowable
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT

def generate_pdf_resume(resume_data: Dict[str, Any], template_name: str = "Modern ATS") -> bytes:
    """
    Generates a professional, ATS-friendly PDF resume using ReportLab.
    Returns the PDF as raw bytes ready for download or preview.
    """
    buffer = io.BytesIO()
    doc = SimpleDocTemplate(
        buffer,
        pagesize=letter,
        rightMargin=0.5 * inch,
        leftMargin=0.5 * inch,
        topMargin=0.4 * inch,
        bottomMargin=0.4 * inch
    )

    styles = getSampleStyleSheet()

    # Custom Color Palette
    PRIMARY = colors.HexColor("#142B4A")     # Elevora Navy
    SECONDARY = colors.HexColor("#356AE6")   # Royal Blue
    TEXT_DARK = colors.HexColor("#263445")   # Dark Slate
    MUTED = colors.HexColor("#64748B")       # Slate Muted
    LINE_COLOR = colors.HexColor("#CBD5E1")

    # Typography styles
    name_style = ParagraphStyle(
        'ResumeName',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=20,
        leading=24,
        textColor=PRIMARY,
        alignment=TA_CENTER
    )

    contact_style = ParagraphStyle(
        'ResumeContact',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=9,
        leading=12,
        textColor=MUTED,
        alignment=TA_CENTER
    )

    section_heading = ParagraphStyle(
        'ResumeSection',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=12,
        leading=15,
        textColor=PRIMARY,
        spaceBefore=8,
        spaceAfter=3
    )

    item_title = ParagraphStyle(
        'ItemTitle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=10,
        leading=13,
        textColor=TEXT_DARK
    )

    item_subtitle = ParagraphStyle(
        'ItemSubtitle',
        parent=styles['Normal'],
        fontName='Helvetica-Oblique',
        fontSize=9,
        leading=12,
        textColor=MUTED
    )

    body_style = ParagraphStyle(
        'ResumeBody',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=9.5,
        leading=13,
        textColor=TEXT_DARK
    )

    bullet_style = ParagraphStyle(
        'ResumeBullet',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=9,
        leading=12.5,
        textColor=TEXT_DARK,
        leftIndent=12,
        firstLineIndent=-8
    )

    story = []

    # 1. Header (Name & Contact)
    personal = resume_data.get("personal", {})
    full_name = personal.get("full_name", "Your Name")
    story.append(Paragraph(full_name.upper(), name_style))
    story.append(Spacer(1, 3))

    contact_parts = []
    if personal.get("email"):
        contact_parts.append(personal["email"])
    if personal.get("phone"):
        contact_parts.append(personal["phone"])
    if personal.get("location"):
        contact_parts.append(personal["location"])
    if personal.get("linkedin"):
        contact_parts.append(personal["linkedin"])
    if personal.get("github"):
        contact_parts.append(personal["github"])

    contact_line = " | ".join(contact_parts)
    if contact_line:
        story.append(Paragraph(contact_line, contact_style))
    story.append(Spacer(1, 6))
    story.append(HRFlowable(width="100%", thickness=1.5, color=SECONDARY, spaceAfter=8))

    # 2. Professional Summary
    summary = resume_data.get("summary", "").strip()
    if summary:
        story.append(Paragraph("PROFESSIONAL SUMMARY", section_heading))
        story.append(HRFlowable(width="100%", thickness=0.5, color=LINE_COLOR, spaceAfter=4))
        story.append(Paragraph(summary, body_style))
        story.append(Spacer(1, 6))

    # 3. Technical & Professional Skills
    skills = resume_data.get("skills", {})
    if skills:
        story.append(Paragraph("TECHNICAL & CORE SKILLS", section_heading))
        story.append(HRFlowable(width="100%", thickness=0.5, color=LINE_COLOR, spaceAfter=4))

        skill_lines = []
        if isinstance(skills, dict):
            for cat, items in skills.items():
                if items:
                    formatted_items = items if isinstance(items, str) else ", ".join(items)
                    skill_lines.append(f"<b>{cat}:</b> {formatted_items}")
        elif isinstance(skills, list):
            skill_lines.append(", ".join(skills))
        elif isinstance(skills, str):
            skill_lines.append(skills)

        for sl in skill_lines:
            story.append(Paragraph(sl, body_style))
            story.append(Spacer(1, 2))
        story.append(Spacer(1, 4))

    # 4. Education
    education = resume_data.get("education", [])
    if education:
        story.append(Paragraph("EDUCATION", section_heading))
        story.append(HRFlowable(width="100%", thickness=0.5, color=LINE_COLOR, spaceAfter=4))

        for edu in education:
            degree = edu.get("degree", "Degree")
            institution = edu.get("institution", "University")
            year = edu.get("year", "Graduation Year")
            score = edu.get("score", "")

            title_row = [
                Paragraph(f"<b>{degree}</b>, {institution}", item_title),
                Paragraph(f"<b>{year}</b>", ParagraphStyle('RightDate', parent=item_title, alignment=TA_RIGHT))
            ]
            t = Table([title_row], colWidths=[5.5 * inch, 2.0 * inch])
            t.setStyle(TableStyle([
                ('VALIGN', (0,0), (-1,-1), 'TOP'),
                ('LEFTPADDING', (0,0), (-1,-1), 0),
                ('RIGHTPADDING', (0,0), (-1,-1), 0),
                ('BOTTOMPADDING', (0,0), (-1,-1), 0),
                ('TOPPADDING', (0,0), (-1,-1), 0),
            ]))
            story.append(t)

            if score:
                story.append(Paragraph(f"Grade/CGPA: {score}", item_subtitle))
            story.append(Spacer(1, 4))
        story.append(Spacer(1, 4))

    # 5. Projects
    projects = resume_data.get("projects", [])
    if projects:
        story.append(Paragraph("KEY PROJECTS", section_heading))
        story.append(HRFlowable(width="100%", thickness=0.5, color=LINE_COLOR, spaceAfter=4))

        for proj in projects:
            title = proj.get("title", "Project Name")
            tech_stack = proj.get("tech_stack", "")
            bullets = proj.get("bullets", [])

            header_text = f"<b>{title}</b>"
            if tech_stack:
                header_text += f" | <i>{tech_stack}</i>"

            story.append(Paragraph(header_text, item_title))

            if isinstance(bullets, list):
                for b in bullets:
                    if b.strip():
                        story.append(Paragraph(f"&bull; {b.strip()}", bullet_style))
            elif isinstance(bullets, str):
                for line in bullets.split("\n"):
                    if line.strip():
                        story.append(Paragraph(f"&bull; {line.strip()}", bullet_style))

            story.append(Spacer(1, 4))
        story.append(Spacer(1, 4))

    # 6. Experience / Internships
    experience = resume_data.get("experience", [])
    if experience:
        story.append(Paragraph("WORK EXPERIENCE & INTERNSHIPS", section_heading))
        story.append(HRFlowable(width="100%", thickness=0.5, color=LINE_COLOR, spaceAfter=4))

        for exp in experience:
            role = exp.get("role", "Intern")
            company = exp.get("company", "Company")
            duration = exp.get("duration", "Duration")
            bullets = exp.get("bullets", [])

            title_row = [
                Paragraph(f"<b>{role}</b> &mdash; {company}", item_title),
                Paragraph(f"<b>{duration}</b>", ParagraphStyle('RightDate', parent=item_title, alignment=TA_RIGHT))
            ]
            t = Table([title_row], colWidths=[5.5 * inch, 2.0 * inch])
            t.setStyle(TableStyle([
                ('VALIGN', (0,0), (-1,-1), 'TOP'),
                ('LEFTPADDING', (0,0), (-1,-1), 0),
                ('RIGHTPADDING', (0,0), (-1,-1), 0),
                ('BOTTOMPADDING', (0,0), (-1,-1), 0),
                ('TOPPADDING', (0,0), (-1,-1), 0),
            ]))
            story.append(t)

            if isinstance(bullets, list):
                for b in bullets:
                    if b.strip():
                        story.append(Paragraph(f"&bull; {b.strip()}", bullet_style))
            elif isinstance(bullets, str):
                for line in bullets.split("\n"):
                    if line.strip():
                        story.append(Paragraph(f"&bull; {line.strip()}", bullet_style))

            story.append(Spacer(1, 4))

    # Build Document
    doc.build(story)
    pdf_bytes = buffer.getvalue()
    buffer.close()
    return pdf_bytes

def generate_latex_resume(resume_data: Dict[str, Any]) -> str:
    """
    Generates clean, ATS-compliant LaTeX code ready for Overleaf or local pdflatex.
    """
    personal = resume_data.get("personal", {})
    name = personal.get("full_name", "Your Name")
    email = personal.get("email", "email@example.com")
    phone = personal.get("phone", "+1 234 567 890")
    location = personal.get("location", "City, Country")
    linkedin = personal.get("linkedin", "")
    github = personal.get("github", "")

    contact_parts = [email, phone, location]
    if linkedin:
        contact_parts.append(linkedin)
    if github:
        contact_parts.append(github)
    contact_str = " $\\vert$ ".join(contact_parts)

    latex_code = f"""\\documentclass[letterpaper,10pt]{{article}}
\\usepackage[empty]{{fullpage}}
\\usepackage{{titlesec}}
\\usepackage{{enumitem}}
\\usepackage{{hyperref}}
\\usepackage{{xcolor}}

\\definecolor{{primaryNavy}}{{HTML}}{{142B4A}}
\\definecolor{{royalBlue}}{{HTML}}{{356AE6}}

\\hypersetup{{
    colorlinks=true,
    linkcolor=royalBlue,
    urlcolor=royalBlue
}}

\\titleformat{{\\section}}{{\\vspace{{-4pt}}\\scshape\\raggedright\\large\\color{{primaryNavy}}}}{{}}{{0em}}{{}}[\\color{{royalBlue}}\\titlerule \\vspace{{-5pt}}]
\\pagestyle{{empty}}

\\begin{{document}}

% ---------- HEADING ----------
\\begin{{center}}
    {{\\Huge \\textbf{{{name}}}}} \\\\ \\vspace{{3pt}}
    \\small {contact_str}
\\end{{center}}

\\vspace{{-10pt}}
"""

    # Summary
    summary = resume_data.get("summary", "").strip()
    if summary:
        latex_code += f"""
\\section{{Professional Summary}}
\\small{{{summary}}}
"""

    # Skills
    skills = resume_data.get("skills", {})
    if skills:
        latex_code += """
\\section{Technical Skills}
\\begin{itemize}[leftmargin=0.15in, label={}]
    \\small{\\item{
"""
        if isinstance(skills, dict):
            for cat, items in skills.items():
                items_str = items if isinstance(items, str) else ", ".join(items)
                latex_code += f"        \\textbf{{{cat}}}: {{{items_str}}} \\\\\n"
        elif isinstance(skills, list):
            latex_code += f"        {', '.join(skills)}\n"
        latex_code += """    }}
\\end{itemize}
"""

    # Education
    education = resume_data.get("education", [])
    if education:
        latex_code += """
\\section{Education}
\\begin{itemize}[leftmargin=0.15in, label={}]
"""
        for edu in education:
            degree = edu.get("degree", "Degree")
            inst = edu.get("institution", "University")
            year = edu.get("year", "Year")
            score = edu.get("score", "")
            latex_code += f"""    \\item
    \\textbf{{{degree}}} \\hfill {year} \\\\
    \\textit{{{inst}}} \\hfill \\small{{{score}}}
"""
        latex_code += "\\end{itemize}\n"

    # Projects
    projects = resume_data.get("projects", [])
    if projects:
        latex_code += """
\\section{Key Projects}
\\begin{itemize}[leftmargin=0.15in, label={}]
"""
        for proj in projects:
            title = proj.get("title", "Project Title")
            tech = proj.get("tech_stack", "")
            bullets = proj.get("bullets", [])
            latex_code += f"""    \\item
    \\textbf{{{title}}} $\\vert$ \\textit{{{tech}}}
    \\begin{{itemize}}[leftmargin=0.2in]
"""
            if isinstance(bullets, list):
                for b in bullets:
                    if b.strip():
                        latex_code += f"        \\item {b.strip()}\n"
            latex_code += """    \\end{itemize}
"""
        latex_code += "\\end{itemize}\n"

    # Experience
    experience = resume_data.get("experience", [])
    if experience:
        latex_code += """
\\section{Work Experience & Internships}
\\begin{itemize}[leftmargin=0.15in, label={}]
"""
        for exp in experience:
            role = exp.get("role", "Role")
            comp = exp.get("company", "Company")
            dur = exp.get("duration", "Duration")
            bullets = exp.get("bullets", [])
            latex_code += f"""    \\item
    \\textbf{{{role}}} &mdash; {comp} \\hfill {dur}
    \\begin{{itemize}}[leftmargin=0.2in]
"""
            if isinstance(bullets, list):
                for b in bullets:
                    if b.strip():
                        latex_code += f"        \\item {b.strip()}\n"
            latex_code += """    \\end{itemize}
"""
        latex_code += "\\end{itemize}\n"

    latex_code += "\\end{document}\n"
    return latex_code
