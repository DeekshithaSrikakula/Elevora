"""
ELEVORA - AI Resume Analyzer View
Upload PDF/DOCX or evaluate saved resumes with transparent 0-100 ATS scoring,
section checking, and actionable improvement recommendations.
"""

import streamlit as st
import json
import plotly.graph_objects as go
from core.resume_parser import parse_resume_file
from core.ats_analyzer import analyze_resume_ats
from core.database import save_analysis, get_user_resumes

def show():
    user = st.session_state.user
    user_id = user["id"]

    # Module Explanation Guidance
    st.markdown("""
    <div class='module-header'>
        <h2>🎯 AI Resume Analyzer & ATS Scorecard</h2>
        <p>Audit your resume against industry ATS screening criteria, detect keyword coverage, and eliminate weak phrasing.</p>
        <div class='module-meta-grid'>
            <div class='module-meta-item'><strong>Why You Need It:</strong> Understand why automated screening bots approve or discard resumes.</div>
            <div class='module-meta-item'><strong>Input Required:</strong> Upload your PDF or DOCX resume document.</div>
            <div class='module-meta-item'><strong>What You Get:</strong> Explainable 0–100 score, section audit, keyword list, and actionable fixes.</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    input_method = st.radio(
        "Choose Analysis Source:",
        ["Upload File (PDF / DOCX)", "Select from My Saved Resumes"],
        horizontal=True
    )

    parsed_result = None

    if input_method == "Upload File (PDF / DOCX)":
        uploaded_file = st.file_uploader(
            "Upload your Resume (PDF, DOCX)",
            type=["pdf", "docx", "doc", "txt"],
            help="Maximum 5MB file size. Plain ATS text will be extracted safely."
        )
        if uploaded_file:
            if st.button("🚀 Analyze Resume"):
                with st.spinner("Extracting sections and analyzing ATS compatibility..."):
                    parsed_result = parse_resume_file(uploaded_file)
    else:
        saved_resumes = get_user_resumes(user_id)
        if saved_resumes:
            options = {f"{r['title']} (Created: {r['created_at'][:10]})": r for r in saved_resumes}
            selected_label = st.selectbox("Choose Saved Resume:", list(options.keys()))
            if st.button("🚀 Analyze Selected Resume"):
                sel_res = options[selected_label]
                data = json.loads(sel_res["data_json"])
                # Synthesize text for analysis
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
            st.info("No saved resumes found. Upload a file above or create one in the Resume Builder.")

    # ----------------- DISPLAY SCORECARD -----------------
    if parsed_result:
        analysis = analyze_resume_ats(parsed_result)
        
        # Persist to database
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

        # Score Row
        score_col1, score_col2 = st.columns([1, 1])

        with score_col1:
            st.markdown(f"""
            <div class='elevora-card' style='text-align: center; padding: 30px;'>
                <div style='font-size: 14px; color: #64748B; font-weight: 600; text-transform: uppercase;'>Overall ATS Score</div>
                <div style='font-size: 64px; font-weight: 800; color: {analysis["tier_color"]}; margin: 8px 0;'>
                    {analysis["overall_score"]}<span style='font-size: 24px; color: #94A3B8;'>/100</span>
                </div>
                <span class='elevora-badge' style='background: {analysis["tier_color"]}20; color: {analysis["tier_color"]}; font-size: 14px; padding: 6px 14px;'>
                    {analysis["tier"]}
                </span>
                <p style='color: #64748B; font-size: 13px; margin-top: 14px;'>
                    Analyzed {analysis['word_count']} words &bull; Found {len(analysis['detected_skills'])} tech skills &bull; {analysis['action_verb_count']} strong action verbs
                </p>
            </div>
            """, unsafe_allow_html=True)

        with score_col2:
            st.markdown("<div class='elevora-card' style='padding: 24px;'>", unsafe_allow_html=True)
            st.subheader("Category Breakdown")
            
            for cat_key, cat_data in analysis["category_scores"].items():
                pct = int((cat_data["score"] / cat_data["max"]) * 100)
                st.write(f"**{cat_data['label']}**: {cat_data['score']}/{cat_data['max']} pts ({pct}%)")
                st.progress(pct / 100.0)
                st.caption(cat_data["description"])
            
            st.markdown("</div>", unsafe_allow_html=True)

        st.write("")

        # Skills & Missing Sections
        detail1, detail2 = st.columns(2)

        with detail1:
            st.markdown("<div class='elevora-card'>", unsafe_allow_html=True)
            st.subheader("Detected Technical & Core Skills")
            if analysis["detected_skills"]:
                skills_html = " ".join([f"<span class='elevora-badge badge-primary' style='margin: 3px;'>{s.title()}</span>" for s in analysis["detected_skills"]])
                st.markdown(skills_html, unsafe_allow_html=True)
            else:
                st.warning("No standard technical skills detected. Ensure technologies like Python, SQL, React, etc. are mentioned explicitly.")
            st.markdown("</div>", unsafe_allow_html=True)

        with detail2:
            st.markdown("<div class='elevora-card'>", unsafe_allow_html=True)
            st.subheader("Structural Section Audit")
            if analysis["missing_sections"]:
                st.error(f"Missing Essential Sections: {', '.join(analysis['missing_sections'])}")
                st.caption("ATS software looks for standard headings like 'Skills', 'Projects', and 'Education' to extract data accurately.")
            else:
                st.success("✅ All core resume sections (Skills, Projects, Education, Experience) detected!")
            st.markdown("</div>", unsafe_allow_html=True)

        st.write("")

        # Actionable Suggestions & Weak Phrasing
        st.subheader("📋 Actionable Improvement Checklist")
        for i, tip in enumerate(analysis["suggestions"]):
            st.markdown(f"""
            <div class='elevora-card' style='padding: 12px 18px; margin-bottom: 8px; border-left: 4px solid #356AE6;'>
                <strong>Fix #{i+1}:</strong> {tip}
            </div>
            """, unsafe_allow_html=True)

        if analysis["weak_bullet_issues"]:
            st.subheader("⚠️ Weak Phrasing Found")
            for issue in analysis["weak_bullet_issues"]:
                st.markdown(f"""
                <div class='elevora-warning-box'>
                    {issue}
                </div>
                """, unsafe_allow_html=True)

        # Direct CTA to next steps
        st.write("")
        btn_c1, btn_c2 = st.columns([1, 1])
        with btn_c1:
            if st.button("&rarr; Compare with Target Job (Job Matching)", key="goto_job_match"):
                st.session_state.page = "job_matching"
                st.rerun()
        with btn_c2:
            if st.button("&rarr; Edit Resume in Builder", key="goto_builder"):
                st.session_state.page = "resume_builder"
                st.rerun()
