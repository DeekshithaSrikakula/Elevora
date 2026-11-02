"""
ELEVORA - Smart Resume Builder View
Interactive form-based builder + Live PDF Generator (ReportLab) + LaTeX Editor (st_ace)
"""

import streamlit as st
import json
from streamlit_ace import st_ace
from core.pdf_generator import generate_pdf_resume, generate_latex_resume
from core.database import save_resume, get_profile

def show():
    user = st.session_state.user
    user_id = user["id"]
    profile = get_profile(user_id) or {}

    # Module Explanation Guidance
    st.markdown("""
    <div class='module-header'>
        <h2>📑 Smart Resume Builder</h2>
        <p>Design an ATS-compliant, recruiter-ready resume tailored for campus placements and entry-level engineering roles.</p>
        <div class='module-meta-grid'>
            <div class='module-meta-item'><strong>Why You Need It:</strong> 75% of resumes are filtered out by ATS parsers before human review due to bad layout.</div>
            <div class='module-meta-item'><strong>Input Required:</strong> Your education, technical competencies, projects, and achievements.</div>
            <div class='module-meta-item'><strong>What You Get:</strong> Direct ATS-compliant PDF + Overleaf-compatible LaTeX source.</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # Initialize resume drafting state
    if "draft_resume" not in st.session_state:
        st.session_state.draft_resume = {
            "personal": {
                "full_name": profile.get("full_name") or user["username"].title(),
                "email": user.get("email", ""),
                "phone": profile.get("phone", "+91 98765 43210"),
                "location": "Bengaluru, India",
                "linkedin": "linkedin.com/in/yourprofile",
                "github": "github.com/yourusername"
            },
            "summary": "Motivated Computer Science graduate with strong foundations in Python, Data Structures, and Web Development. Passionate about engineering scalable software solutions and eager to contribute to collaborative engineering teams.",
            "skills": {
                "Languages": "Python, Java, JavaScript, C++, SQL",
                "Web & Frameworks": "React, Flask, FastAPI, HTML5, CSS3, REST APIs",
                "Databases & Tools": "PostgreSQL, SQLite, Git, GitHub, Docker, Linux",
                "Core Concepts": "Data Structures & Algorithms, Object-Oriented Programming (OOP), System Design basics"
            },
            "education": [
                {
                    "degree": "B.Tech in Computer Science and Engineering",
                    "institution": "Institute of Technology & Science",
                    "year": "2022 - 2026",
                    "score": "8.6 / 10.0 CGPA"
                }
            ],
            "projects": [
                {
                    "title": "ELEVORA - Career Intelligence Platform",
                    "tech_stack": "Python, Streamlit, NLP, SQLite, ReportLab",
                    "bullets": "Engineered an intelligent career platform serving automated ATS scoring and skill gap analysis.\nImplemented multi-format document parsers and custom PDF generation engines.\nDesigned role-specific mock interview simulations with structured STAR answer feedback."
                },
                {
                    "title": "E-Commerce Microservice API",
                    "tech_stack": "FastAPI, PostgreSQL, Docker, JWT",
                    "bullets": "Architected RESTful endpoints for user authentication and order processing with JWT verification.\nOptimized SQL queries with indexed foreign keys, reducing response latencies by 30%."
                }
            ],
            "experience": [
                {
                    "role": "Software Engineering Intern",
                    "company": "Tech Innovators Lab",
                    "duration": "June 2025 - August 2025",
                    "bullets": "Developed automated test suites and resolved 15+ backend API regression defects.\nCollaborated in bi-weekly Agile sprints and conducted peer code reviews on GitHub."
                }
            ]
        }

    builder_col, preview_col = st.columns([1, 1])

    # ----------------- LEFT: GUIDED FORM -----------------
    with builder_col:
        st.subheader("Edit Resume Information")

        form_tab1, form_tab2, form_tab3, form_tab4, form_tab5, form_tab6 = st.tabs([
            "Contact", "Summary", "Skills", "Education", "Projects", "Experience"
        ])

        with form_tab1:
            st.session_state.draft_resume["personal"]["full_name"] = st.text_input(
                "Full Name", value=st.session_state.draft_resume["personal"]["full_name"]
            )
            col_e1, col_e2 = st.columns(2)
            with col_e1:
                st.session_state.draft_resume["personal"]["email"] = st.text_input(
                    "Email", value=st.session_state.draft_resume["personal"]["email"]
                )
            with col_e2:
                st.session_state.draft_resume["personal"]["phone"] = st.text_input(
                    "Phone", value=st.session_state.draft_resume["personal"]["phone"]
                )
            st.session_state.draft_resume["personal"]["location"] = st.text_input(
                "Location (City, Country)", value=st.session_state.draft_resume["personal"]["location"]
            )
            col_l1, col_l2 = st.columns(2)
            with col_l1:
                st.session_state.draft_resume["personal"]["linkedin"] = st.text_input(
                    "LinkedIn URL", value=st.session_state.draft_resume["personal"]["linkedin"]
                )
            with col_l2:
                st.session_state.draft_resume["personal"]["github"] = st.text_input(
                    "GitHub URL", value=st.session_state.draft_resume["personal"]["github"]
                )

        with form_tab2:
            st.session_state.draft_resume["summary"] = st.text_area(
                "Professional Summary / Career Objective",
                value=st.session_state.draft_resume["summary"],
                height=120,
                help="Keep to 2-3 concise sentences highlighting core technical strengths and career direction."
            )

        with form_tab3:
            st.caption("Categorize skills so recruiters and ATS bots can quickly spot relevant tools.")
            skills_dict = st.session_state.draft_resume.get("skills", {})
            st.session_state.draft_resume["skills"]["Languages"] = st.text_input(
                "Programming Languages", value=skills_dict.get("Languages", "Python, Java, C++, SQL")
            )
            st.session_state.draft_resume["skills"]["Web & Frameworks"] = st.text_input(
                "Frameworks & Web Tech", value=skills_dict.get("Web & Frameworks", "React, FastAPI, Flask, HTML/CSS")
            )
            st.session_state.draft_resume["skills"]["Databases & Tools"] = st.text_input(
                "Databases, Cloud & Tools", value=skills_dict.get("Databases & Tools", "PostgreSQL, Git, Docker, Linux")
            )
            st.session_state.draft_resume["skills"]["Core Concepts"] = st.text_input(
                "Core Computer Science", value=skills_dict.get("Core Concepts", "Data Structures, Algorithms, OOP")
            )

        with form_tab4:
            st.caption("Add your degrees or academic qualifications.")
            edu_list = st.session_state.draft_resume.get("education", [])
            for i, edu in enumerate(edu_list):
                with st.expander(f"Education #{i+1}: {edu.get('degree', 'Degree')}", expanded=(i == 0)):
                    edu["degree"] = st.text_input(f"Degree / Program #{i+1}", value=edu.get("degree", ""))
                    edu["institution"] = st.text_input(f"College / University #{i+1}", value=edu.get("institution", ""))
                    col_yr, col_sc = st.columns(2)
                    with col_yr:
                        edu["year"] = st.text_input(f"Graduation Period #{i+1}", value=edu.get("year", ""))
                    with col_sc:
                        edu["score"] = st.text_input(f"CGPA / Percentage #{i+1}", value=edu.get("score", ""))

        with form_tab5:
            st.caption("Include 2-3 significant technical projects. Use strong action verbs!")
            proj_list = st.session_state.draft_resume.get("projects", [])
            for i, proj in enumerate(proj_list):
                with st.expander(f"Project #{i+1}: {proj.get('title', 'Project')}", expanded=(i == 0)):
                    proj["title"] = st.text_input(f"Project Title #{i+1}", value=proj.get("title", ""))
                    proj["tech_stack"] = st.text_input(f"Technologies Used #{i+1}", value=proj.get("tech_stack", ""))
                    raw_bullets = proj.get("bullets", "")
                    if isinstance(raw_bullets, list):
                        raw_bullets = "\n".join(raw_bullets)
                    proj["bullets"] = st.text_area(
                        f"Bullet Points (one per line) #{i+1}",
                        value=raw_bullets,
                        height=100
                    )

        with form_tab6:
            st.caption("Internships, part-time technical work, or open source contributions.")
            exp_list = st.session_state.draft_resume.get("experience", [])
            for i, exp in enumerate(exp_list):
                with st.expander(f"Experience #{i+1}: {exp.get('role', 'Role')}", expanded=(i == 0)):
                    exp["role"] = st.text_input(f"Designation / Role #{i+1}", value=exp.get("role", ""))
                    exp["company"] = st.text_input(f"Company / Organization #{i+1}", value=exp.get("company", ""))
                    exp["duration"] = st.text_input(f"Dates / Duration #{i+1}", value=exp.get("duration", ""))
                    raw_bullets = exp.get("bullets", "")
                    if isinstance(raw_bullets, list):
                        raw_bullets = "\n".join(raw_bullets)
                    exp["bullets"] = st.text_area(
                        f"Responsibilities & Accomplishments #{i+1}",
                        value=raw_bullets,
                        height=100
                    )

        st.write("")
        # Save resume to DB
        resume_title = st.text_input("Resume Title for Saving", value=f"{st.session_state.draft_resume['personal']['full_name']} Resume")
        if st.button("💾 Save Resume to Elevora"):
            rid = save_resume(user_id, resume_title, "Modern ATS", st.session_state.draft_resume)
            st.success(f"Resume saved successfully! (ID: {rid})")

    # ----------------- RIGHT: PREVIEW & EXPORT -----------------
    with preview_col:
        st.subheader("Preview & Export")

        view_tab1, view_tab2 = st.tabs(["PDF Resume", "LaTeX Code (Overleaf)"])

        with view_tab1:
            try:
                pdf_bytes = generate_pdf_resume(st.session_state.draft_resume)
                st.download_button(
                    label="⬇️ Download ATS Resume (PDF)",
                    data=pdf_bytes,
                    file_name=f"{st.session_state.draft_resume['personal']['full_name'].replace(' ', '_')}_Resume.pdf",
                    mime="application/pdf",
                    key="dl_pdf_btn"
                )
                st.success("✅ Clean ATS PDF ready for download!")
                
                # Summary card preview
                st.markdown(f"""
                <div class='elevora-card' style='background: white; border-top: 4px solid #142B4A;'>
                    <h3 style='margin: 0; color: #142B4A;'>{st.session_state.draft_resume['personal']['full_name']}</h3>
                    <p style='color: #64748B; font-size: 13px; margin: 4px 0 12px 0;'>
                        {st.session_state.draft_resume['personal']['email']} | {st.session_state.draft_resume['personal']['phone']}
                    </p>
                    <hr style='border: 0; border-top: 1px solid #E2E8F0; margin: 8px 0;'/>
                    <strong style='font-size: 13px;'>Summary</strong>
                    <p style='font-size: 12px; color: #263445; line-height: 1.4;'>{st.session_state.draft_resume['summary']}</p>
                    <strong style='font-size: 13px;'>Key Skills</strong>
                    <p style='font-size: 12px; color: #263445;'>{st.session_state.draft_resume['skills'].get('Languages', '')}</p>
                    <strong style='font-size: 13px;'>Projects</strong>
                    <p style='font-size: 12px; color: #263445;'>{len(st.session_state.draft_resume.get('projects', []))} key projects documented</p>
                </div>
                """, unsafe_allow_html=True)
            except Exception as e:
                st.error(f"PDF generation error: {e}")

        with view_tab2:
            latex_code = generate_latex_resume(st.session_state.draft_resume)
            st.caption("Standard LaTeX source. You can copy this or download .tex to compile in Overleaf.")

            st.download_button(
                label="⬇️ Download LaTeX (.tex) Source",
                data=latex_code,
                file_name="resume.tex",
                mime="text/plain",
                key="dl_tex_btn"
            )

            edited_latex = st_ace(
                value=latex_code,
                language="latex",
                theme="chrome",
                height=450,
                key="latex_code_editor"
            )
