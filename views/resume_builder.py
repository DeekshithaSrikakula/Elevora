"""
ELEVORA - Smart Resume Builder View (Enterprise SaaS Edition)
Guided Multi-Section Editor + Live PDF Engine + Template Switcher + LaTeX Studio
"""

import streamlit as st
import json
from streamlit_ace import st_ace
from core.pdf_generator import generate_pdf_resume, generate_latex_resume
from core.database import save_resume, get_profile
from core.ui_components import render_top_header, render_step_progress, render_score_ring

PRESET_PROFILES = {
    "Computer Science Graduate": {
        "personal": {
            "full_name": "Aditya Verma",
            "email": "aditya.verma@example.com",
            "phone": "+91 98765 43210",
            "location": "Bengaluru, India",
            "linkedin": "linkedin.com/in/adityaverma",
            "github": "github.com/adityaverma"
        },
        "summary": "High-performing Computer Science graduate with strong foundations in Data Structures, Algorithms, and Python backend engineering. Passionate about designing robust distributed microservices and scalable web applications.",
        "skills": {
            "Languages": "Python, Java, C++, SQL, JavaScript",
            "Frameworks": "FastAPI, Flask, React, RESTful APIs",
            "Databases & Tools": "PostgreSQL, SQLite, Git, GitHub, Docker, Linux",
            "Core Competencies": "Object-Oriented Programming (OOP), Data Structures & Algorithms, Agile Development"
        },
        "education": [
            {
                "degree": "B.Tech in Computer Science and Engineering",
                "institution": "National Institute of Technology",
                "year": "2022 - 2026",
                "score": "8.7 / 10.0 CGPA"
            }
        ],
        "projects": [
            {
                "title": "ELEVORA - Career Intelligence & Resume Platform",
                "tech_stack": "Python, Streamlit, NLP, ReportLab, SQLite",
                "bullets": "Architected an intelligent career platform serving automated ATS scoring and skill gap analysis.\nEngineered multi-format document parsers handling PDF, DOCX, and TXT files.\nImplemented mock interview simulators with structured STAR answer feedback."
            },
            {
                "title": "Distributed Task Scheduler API",
                "tech_stack": "FastAPI, PostgreSQL, Redis, Docker",
                "bullets": "Designed asynchronous job processing workers capable of handling 500+ concurrent requests.\nOptimized SQL queries with indexed foreign keys, reducing response latencies by 35%."
            }
        ],
        "experience": [
            {
                "role": "Software Engineering Intern",
                "company": "NextGen Cloud Labs",
                "duration": "June 2025 - August 2025",
                "bullets": "Engineered REST APIs and resolved 20+ backend regression defects in production.\nCollaborated in bi-weekly Agile sprints and participated in rigorous peer code reviews on GitHub."
            }
        ]
    },
    "Full-Stack Web Developer": {
        "personal": {
            "full_name": "Priya Sharma",
            "email": "priya.sharma@example.com",
            "phone": "+91 91234 56789",
            "location": "Hyderabad, India",
            "linkedin": "linkedin.com/in/priyasharma",
            "github": "github.com/priyasharma"
        },
        "summary": "Creative Full-Stack Web Developer proficient in React, Node.js, and TypeScript. Experienced in building responsive, accessible client interfaces and secure RESTful backend architectures.",
        "skills": {
            "Frontend": "React, JavaScript (ES6+), TypeScript, HTML5, CSS3, Tailwind CSS",
            "Backend": "Node.js, Express, REST APIs, JWT Authentication",
            "Databases & Tools": "MongoDB, PostgreSQL, Git, Webpack, Postman",
            "Core Competencies": "Responsive Web Design, State Management (Redux/Zustand), Web Accessibility"
        },
        "education": [
            {
                "degree": "B.E. in Information Technology",
                "institution": "College of Engineering",
                "year": "2022 - 2026",
                "score": "8.4 / 10.0 CGPA"
            }
        ],
        "projects": [
            {
                "title": "Collaborative Kanban Task Board",
                "tech_stack": "React, Node.js, Socket.io, Tailwind CSS",
                "bullets": "Built real-time synchronized drag-and-drop workspace supporting multi-user boards.\nImplemented JWT-based stateless authentication with secure HTTP-only refresh tokens."
            }
        ],
        "experience": [
            {
                "role": "Frontend Developer Intern",
                "company": "PixelCraft Studios",
                "duration": "May 2025 - July 2025",
                "bullets": "Refactored legacy UI components into reusable React design system components.\nImproved Core Web Vitals and reduced cumulative layout shifts by 40%."
            }
        ]
    }
}

def show():
    user = st.session_state.user
    user_id = user["id"]
    profile = get_profile(user_id) or {}

    render_top_header(
        title="📑 Smart Resume Builder",
        subtitle="Build ATS-compliant, recruiter-ready resumes tailored for placements and graduate engineering roles.",
        badge="ATS Optimized",
        badge_type="success"
    )

    # Initialize or update draft state
    if "draft_resume" not in st.session_state:
        st.session_state.draft_resume = PRESET_PROFILES["Computer Science Graduate"]

    # Pre-fill Selector Toolbar
    toolbar_col1, toolbar_col2 = st.columns([2, 1])
    with toolbar_col1:
        chosen_preset = st.selectbox(
            "Load Sample Profile (Optional Quick-Start):",
            ["Keep Current Edits", "Computer Science Graduate", "Full-Stack Web Developer"]
        )
        if chosen_preset != "Keep Current Edits" and st.button(f"Load '{chosen_preset}' Data"):
            st.session_state.draft_resume = PRESET_PROFILES[chosen_preset]
            st.success(f"Loaded {chosen_preset} template!")
            st.rerun()

    with toolbar_col2:
        template_name = st.selectbox(
            "Select Resume Template:",
            ["Modern ATS Clean", "Tech Minimalist", "Classic Academic"]
        )

    st.write("")

    # Split Screen Builder
    builder_col, preview_col = st.columns([1, 1])

    # ----------------- LEFT: GUIDED FORM -----------------
    with builder_col:
        st.markdown("<div class='elevora-card'>", unsafe_allow_html=True)
        st.subheader("Resume Sections")

        tab_contact, tab_summary, tab_skills, tab_edu, tab_proj, tab_exp = st.tabs([
            "Contact", "Summary", "Skills", "Education", "Projects", "Experience"
        ])

        with tab_contact:
            st.session_state.draft_resume["personal"]["full_name"] = st.text_input(
                "Full Name", value=st.session_state.draft_resume["personal"]["full_name"]
            )
            c1, c2 = st.columns(2)
            with c1:
                st.session_state.draft_resume["personal"]["email"] = st.text_input(
                    "Email Address", value=st.session_state.draft_resume["personal"]["email"]
                )
            with c2:
                st.session_state.draft_resume["personal"]["phone"] = st.text_input(
                    "Phone Number", value=st.session_state.draft_resume["personal"]["phone"]
                )
            st.session_state.draft_resume["personal"]["location"] = st.text_input(
                "Location (City, Country)", value=st.session_state.draft_resume["personal"].get("location", "Bengaluru, India")
            )
            c3, c4 = st.columns(2)
            with c3:
                st.session_state.draft_resume["personal"]["linkedin"] = st.text_input(
                    "LinkedIn Profile", value=st.session_state.draft_resume["personal"].get("linkedin", "")
                )
            with c4:
                st.session_state.draft_resume["personal"]["github"] = st.text_input(
                    "GitHub Profile", value=st.session_state.draft_resume["personal"].get("github", "")
                )

        with tab_summary:
            st.session_state.draft_resume["summary"] = st.text_area(
                "Professional Summary / Career Objective",
                value=st.session_state.draft_resume["summary"],
                height=130,
                help="2-3 impactful sentences highlighting technical specialization and value proposition."
            )

        with tab_skills:
            st.caption("Group skills into categorized domains for fast human and ATS skimming.")
            curr_skills = st.session_state.draft_resume.get("skills", {})
            st.session_state.draft_resume["skills"]["Languages"] = st.text_input(
                "Programming Languages", value=curr_skills.get("Languages", "Python, Java, C++, SQL")
            )
            st.session_state.draft_resume["skills"]["Frameworks & Web"] = st.text_input(
                "Frameworks & Web Tech", value=curr_skills.get("Frameworks & Web", curr_skills.get("Web & Frameworks", "FastAPI, React, Flask, REST APIs"))
            )
            st.session_state.draft_resume["skills"]["Databases & Tools"] = st.text_input(
                "Databases, Cloud & Tools", value=curr_skills.get("Databases & Tools", "PostgreSQL, Git, Docker, Linux")
            )
            st.session_state.draft_resume["skills"]["Core Competencies"] = st.text_input(
                "Core Computer Science", value=curr_skills.get("Core Competencies", curr_skills.get("Core Concepts", "Data Structures, Algorithms, OOP"))
            )

        with tab_edu:
            edu_list = st.session_state.draft_resume.get("education", [])
            for i, edu in enumerate(edu_list):
                with st.expander(f"Degree #{i+1}: {edu.get('degree', 'Education')}", expanded=(i == 0)):
                    edu["degree"] = st.text_input(f"Degree Program #{i+1}", value=edu.get("degree", ""))
                    edu["institution"] = st.text_input(f"University / Institute #{i+1}", value=edu.get("institution", ""))
                    col_y, col_s = st.columns(2)
                    with col_y:
                        edu["year"] = st.text_input(f"Graduation Period #{i+1}", value=edu.get("year", ""))
                    with col_s:
                        edu["score"] = st.text_input(f"Grade / CGPA #{i+1}", value=edu.get("score", ""))

        with tab_proj:
            st.caption("Add 2-3 key technical projects. Quantify achievements (%, numbers, speeds)!")
            proj_list = st.session_state.draft_resume.get("projects", [])
            for i, proj in enumerate(proj_list):
                with st.expander(f"Project #{i+1}: {proj.get('title', 'Project')}", expanded=(i == 0)):
                    proj["title"] = st.text_input(f"Project Name #{i+1}", value=proj.get("title", ""))
                    proj["tech_stack"] = st.text_input(f"Technologies Used #{i+1}", value=proj.get("tech_stack", ""))
                    raw_b = proj.get("bullets", "")
                    if isinstance(raw_b, list):
                        raw_b = "\n".join(raw_b)
                    proj["bullets"] = st.text_area(f"Impact Bullets (one per line) #{i+1}", value=raw_b, height=100)

        with tab_exp:
            st.caption("Internships, campus technical leadership, or freelance work.")
            exp_list = st.session_state.draft_resume.get("experience", [])
            for i, exp in enumerate(exp_list):
                with st.expander(f"Role #{i+1}: {exp.get('role', 'Experience')}", expanded=(i == 0)):
                    exp["role"] = st.text_input(f"Title / Role #{i+1}", value=exp.get("role", ""))
                    exp["company"] = st.text_input(f"Company / Organization #{i+1}", value=exp.get("company", ""))
                    exp["duration"] = st.text_input(f"Duration #{i+1}", value=exp.get("duration", ""))
                    raw_b = exp.get("bullets", "")
                    if isinstance(raw_b, list):
                        raw_b = "\n".join(raw_b)
                    exp["bullets"] = st.text_area(f"Accomplishments #{i+1}", value=raw_b, height=100)

        st.write("")
        # Save Button
        save_title = st.text_input("Save Name", value=f"{st.session_state.draft_resume['personal']['full_name']} Resume")
        if st.button("💾 Save Resume to Account Library"):
            rid = save_resume(user_id, save_title, template_name, st.session_state.draft_resume)
            st.success(f"Resume saved successfully! (Document ID: #{rid})")
        st.markdown("</div>", unsafe_allow_html=True)

    # ----------------- RIGHT: PREVIEW & DOWNLOAD -----------------
    with preview_col:
        st.markdown("<div class='elevora-card'>", unsafe_allow_html=True)
        st.subheader("Live Document Preview & Export")

        prev_tab1, prev_tab2 = st.tabs(["PDF Download & Preview", "LaTeX Studio (Overleaf)"])

        with prev_tab1:
            try:
                pdf_bytes = generate_pdf_resume(st.session_state.draft_resume, template_name=template_name)
                
                st.download_button(
                    label="⬇️ Download ATS-Formatted PDF",
                    data=pdf_bytes,
                    file_name=f"{st.session_state.draft_resume['personal']['full_name'].replace(' ', '_')}_Resume.pdf",
                    mime="application/pdf",
                    key="builder_dl_pdf_btn"
                )
                st.success("✅ Pure-Python PDF generated cleanly (zero LaTeX installation needed)!")

                # Live Visual Snapshot Card
                p = st.session_state.draft_resume['personal']
                st.markdown(f"""
                <div style='background: #FAFAFA; border: 1px solid #CBD5E1; border-radius: 8px; padding: 22px; font-family: sans-serif; margin-top: 15px;'>
                    <div style='text-align: center; border-bottom: 2px solid #356AE6; padding-bottom: 10px; margin-bottom: 12px;'>
                        <h2 style='margin: 0; color: #142B4A; font-size: 20px; text-transform: uppercase;'>{p.get('full_name', '')}</h2>
                        <div style='font-size: 11px; color: #64748B; margin-top: 4px;'>
                            {p.get('email', '')} &bull; {p.get('phone', '')} &bull; {p.get('location', '')}
                        </div>
                    </div>
                    <strong style='font-size: 11px; color: #142B4A; text-transform: uppercase;'>Summary</strong>
                    <p style='font-size: 12px; color: #334155; margin: 2px 0 10px 0;'>{st.session_state.draft_resume.get('summary', '')}</p>
                    <strong style='font-size: 11px; color: #142B4A; text-transform: uppercase;'>Education</strong>
                    <div style='font-size: 12px; color: #334155; margin-bottom: 10px;'>
                        {st.session_state.draft_resume.get('education', [{}])[0].get('degree', '')} &mdash; <i>{st.session_state.draft_resume.get('education', [{}])[0].get('institution', '')}</i>
                    </div>
                    <strong style='font-size: 11px; color: #142B4A; text-transform: uppercase;'>Technical Skills</strong>
                    <div style='font-size: 11px; color: #334155;'>
                        {st.session_state.draft_resume.get('skills', {}).get('Languages', '')}
                    </div>
                </div>
                """, unsafe_allow_html=True)

            except Exception as e:
                st.error(f"PDF build error: {e}")

        with prev_tab2:
            latex_code = generate_latex_resume(st.session_state.draft_resume)
            st.download_button(
                label="⬇️ Download LaTeX (.tex) Source",
                data=latex_code,
                file_name="resume.tex",
                mime="text/plain",
                key="builder_dl_tex_btn"
            )

            st_ace(
                value=latex_code,
                language="latex",
                theme="monokai",
                height=450,
                key="builder_latex_ace"
            )
        st.markdown("</div>", unsafe_allow_html=True)
