"""
ELEVORA - AI Resume Analyzer View (Enterprise SaaS Edition)
Multi-format parsing, SVG radial score gauge, keyword categorization,
and actionable before/after bullet point transformation.
"""

import streamlit as st
import json
from core.resume_parser import parse_resume_file
from core.ats_analyzer import analyze_resume_ats
from core.database import save_analysis, get_user_resumes
from core.ui_components import (
    render_top_header,
    render_score_ring,
    render_skill_badges,
    render_metric_card
)

def show():
    user = st.session_state.user
    user_id = user["id"]

    render_top_header(
        title="🎯 AI Resume Analyzer & ATS Scorecard",
        subtitle="Audit your resume against corporate applicant tracking systems, detect keywords, and eliminate weak phrasing.",
        badge="Enterprise ATS Standard",
        badge_type="primary"
    )

    src_tab1, src_tab2 = st.tabs(["Upload Document (PDF / DOCX)", "Evaluate Saved Resume"])

    parsed_result = None

    with src_tab1:
        uploaded_file = st.file_uploader(
            "Upload Resume File (PDF, DOCX, TXT):",
            type=["pdf", "docx", "doc", "txt"],
            help="Your resume is parsed securely in-memory. Plain text and structure are extracted."
        )
        if uploaded_file and st.button("🚀 Analyze Uploaded Document", key="btn_analyze_upload"):
            with st.spinner("Extracting sections, contact channels, and evaluating keywords..."):
                parsed_result = parse_resume_file(uploaded_file)

    with src_tab2:
        saved_resumes = get_user_resumes(user_id)
        if saved_resumes:
            options = {f"{r['title']} ({r['template_name']} &bull; {r['created_at'][:10]})": r for r in saved_resumes}
            chosen_label = st.selectbox("Select Resume:", list(options.keys()))
            if st.button("🚀 Analyze Selected Resume", key="btn_analyze_saved"):
                sel_res = options[chosen_label]
                data = json.loads(sel_res["data_json"])
                raw_text = f"{data.get('summary', '')}\n"
                for k, v in data.get("skills", {}).items():
                    raw_text += f"{k}: {v}\n"
                for edu in data.get("education", []):
                    raw_text += f"Education: {edu.get('degree', '')} at {edu.get('institution', '')}\n"
                for proj in data.get("projects", []):
                    raw_text += f"Project: {proj.get('title', '')} - {proj.get('bullets', '')}\n"
                for exp in data.get("experience", []):
                    raw_text += f"Experience: {exp.get('role', '')} at {exp.get('company', '')} - {exp.get('bullets', '')}\n"

                parsed_result = {
                    "filename": sel_res["title"],
                    "raw_text": raw_text,
                    "contact_info": data.get("personal", {}),
                    "sections": {"summary": True, "skills": True, "education": True, "projects": True, "experience": True},
                    "bullet_points": []
                }
        else:
            st.info("No saved resumes in your library yet. Upload a document above or use the Resume Builder.")

    # ----------------- DISPLAY SCORECARD -----------------
    if parsed_result:
        analysis = analyze_resume_ats(parsed_result)

        # Save record
        save_analysis(
            user_id,
            parsed_result.get("filename", "resume.pdf"),
            analysis["overall_score"],
            analysis["detected_skills"],
            analysis["missing_sections"],
            analysis["weak_bullet_issues"],
            analysis["suggestions"]
        )

        st.write("")
        st.divider()

        # Scorecard Overview
        col_gauge, col_breakdown = st.columns([1, 2])

        with col_gauge:
            render_score_ring(
                score=analysis["overall_score"],
                max_score=100,
                label="Overall ATS Score",
                tier=analysis["tier"]
            )
            st.markdown(f"""
            <div style='text-align: center; font-size: 12px; color: #64748B; margin-top: 8px;'>
                {analysis['word_count']} words parsed &bull; {analysis['action_verb_count']} impact verbs &bull; {analysis['metric_count']} quantified results
            </div>
            """, unsafe_allow_html=True)

        with col_breakdown:
            st.markdown("<div class='elevora-card'>", unsafe_allow_html=True)
            st.subheader("ATS Screening Breakdown")
            
            for cat_key, cat_data in analysis["category_scores"].items():
                pct = int((cat_data["score"] / cat_data["max"]) * 100)
                st.write(f"**{cat_data['label']}**: {cat_data['score']}/{cat_data['max']} pts ({pct}%)")
                st.progress(pct / 100.0)
                st.caption(cat_data["description"])
            st.markdown("</div>", unsafe_allow_html=True)

        st.write("")

        # Skills & Sections Audit
        col_skills, col_struct = st.columns(2)

        with col_skills:
            st.markdown("<div class='elevora-card'>", unsafe_allow_html=True)
            st.subheader(f"Detected Competencies ({len(analysis['detected_skills'])})")
            if analysis["detected_skills"]:
                render_skill_badges(analysis["detected_skills"], badge_type="primary")
            else:
                st.warning("No standard technical skills detected. Mention core languages explicitly.")
            st.markdown("</div>", unsafe_allow_html=True)

        with col_struct:
            st.markdown("<div class='elevora-card'>", unsafe_allow_html=True)
            st.subheader("Section Heading Audit")
            if analysis["missing_sections"]:
                st.markdown("<div class='elevora-warning-box'><strong>Missing Sections:</strong> " + ", ".join(analysis["missing_sections"]) + "<br><small>ATS parsers look for standard headings to categorize information accurately.</small></div>", unsafe_allow_html=True)
            else:
                st.markdown("<div class='elevora-card' style='background: #ECFDF5; border: 1px solid #10B981; padding: 12px;'><strong>✅ Structural Integrity:</strong> All core sections (Skills, Projects, Education, Experience) detected cleanly.</div>", unsafe_allow_html=True)
            st.markdown("</div>", unsafe_allow_html=True)

        st.write("")

        # Actionable Suggestions
        st.subheader("📋 Actionable Improvement Checklist")
        for i, tip in enumerate(analysis["suggestions"]):
            st.markdown(f"""
            <div class='elevora-card' style='padding: 12px 18px; margin-bottom: 8px; border-left: 4px solid #356AE6;'>
                <strong>Action #{i+1}:</strong> {tip}
            </div>
            """, unsafe_allow_html=True)

        # Before & After Bullet Point Examples
        st.write("")
        st.subheader("✨ Bullet Point Transformation (Before vs. After)")
        st.markdown("""
        <div style='display: grid; grid-template-columns: 1fr 1fr; gap: 15px;'>
            <div class='elevora-card' style='background: #FFF5F5; border-color: #FEB2B2;'>
                <span class='elevora-badge badge-danger'>❌ Before (Weak / Passive)</span>
                <p style='color: #742A2A; font-size: 13px; margin-top: 8px;'>
                    "Worked on a web application for booking flights and helped team with testing."
                </p>
                <div style='font-size: 11px; color: #9B2C2C;'>Lacks action verbs, specific tech stack, and measurable impact.</div>
            </div>
            <div class='elevora-card' style='background: #F0FFF4; border-color: #9AE6B4;'>
                <span class='elevora-badge badge-success'>✅ After (Strong / Quantified)</span>
                <p style='color: #22543D; font-size: 13px; margin-top: 8px;'>
                    "Engineered flight booking microservices using Python & FastAPI; authored unit tests covering 90% of endpoints, decreasing checkout latency by 25%."
                </p>
                <div style='font-size: 11px; color: #276749;'>Includes strong action verb ('Engineered'), tech stack, and numerical results.</div>
            </div>
        </div>
        """, unsafe_allow_html=True)

        st.write("")
        col_c1, col_c2 = st.columns([1, 1])
        with col_c1:
            if st.button("&rarr; Match With Target Job Description", key="btn_goto_job_match"):
                st.session_state.page = "job_matching"
                st.rerun()
        with col_c2:
            if st.button("&rarr; Edit & Improve in Resume Builder", key="btn_goto_builder"):
                st.session_state.page = "resume_builder"
                st.rerun()
