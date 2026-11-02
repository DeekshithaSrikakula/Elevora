"""
ELEVORA - Job Description & Skill Gap Analyzer View (Enterprise SaaS Edition)
Visual gap analysis, Plotly charts, prioritized missing skill roadmaps.
"""

import streamlit as st
import json
import plotly.graph_objects as go
from core.job_matcher import extract_job_skills, calculate_skill_gap
from core.database import (
    save_job,
    save_skill_gap,
    get_user_resumes,
    get_user_analyses
)
from core.ui_components import (
    render_top_header,
    render_score_ring,
    render_skill_badges
)

SAMPLE_JOBS = {
    "Junior Python / Backend Developer": """
We are looking for a Junior Python Developer to join our backend engineering team.
Requirements:
- Strong proficiency in Python and object-oriented programming.
- Hands-on experience with web frameworks like FastAPI, Flask, or Django.
- Good understanding of relational databases (PostgreSQL or SQL) and writing optimized queries.
- Experience with Git for version control and collaborative branching.
- Familiarity with Docker, Linux, and REST API development is a plus.
- Excellent problem solving and communication skills.
Education: Bachelor's degree in Computer Science or related technical field.
    """,
    "Full Stack Web Developer (React + Node)": """
Seeking an energetic Full Stack Developer ready to build modern web interfaces and scalable microservices.
Mandatory Skills:
- Proficiency in JavaScript and modern React (Hooks, State Management).
- Experience with HTML, CSS, Flexbox, and modern CSS frameworks.
- Backend experience with Node.js and Express.
- Experience with SQL or MongoDB databases.
- Git, GitHub, and unit testing practices.
Nice to Have:
- TypeScript, AWS deployment, Docker containerization.
    """,
    "Data Analyst / Junior ML Engineer": """
Exciting opportunity for a Junior Machine Learning Engineer / Data Analyst.
Key Responsibilities & Skills:
- Solid programming skills in Python.
- Proficiency with Pandas, NumPy, and Scikit-learn for data manipulation and modeling.
- Strong SQL skills for querying data warehouses.
- Understanding of Core Machine Learning algorithms (Linear/Logistic Regression, Decision Trees, Random Forest).
- Experience with data visualization tools and NLP basics is preferred.
    """
}

def show():
    user = st.session_state.user
    user_id = user["id"]

    render_top_header(
        title="🔍 Job Intelligence & Skill Gap Analyzer",
        subtitle="Compare your profile against actual job descriptions to reveal exact gaps and prioritized learning steps.",
        badge="Market Intelligence",
        badge_type="primary"
    )

    col1, col2 = st.columns([1, 1])

    with col1:
        st.markdown("<div class='elevora-card'>", unsafe_allow_html=True)
        st.subheader("1. Target Job Description")
        preset = st.selectbox(
            "Select Preset or Paste Custom Job:",
            ["Custom Job Description", "Junior Python / Backend Developer", "Full Stack Web Developer (React + Node)", "Data Analyst / Junior ML Engineer"]
        )

        default_text = SAMPLE_JOBS.get(preset, "") if preset != "Custom Job Description" else ""
        job_title = st.text_input("Role Title", value=preset if preset != "Custom Job Description" else "Software Engineer")
        company_name = st.text_input("Company Name", value="Target Employer")
        job_text = st.text_area("Job Requirements & Qualifications", value=default_text, height=200, placeholder="Paste JD requirements here...")
        st.markdown("</div>", unsafe_allow_html=True)

    with col2:
        st.markdown("<div class='elevora-card'>", unsafe_allow_html=True)
        st.subheader("2. Candidate Profile for Comparison")
        saved_resumes = get_user_resumes(user_id)
        candidate_skills = []

        if saved_resumes:
            options = {f"{r['title']} ({r['template_name']} &bull; {r['created_at'][:10]})": r for r in saved_resumes}
            chosen_label = st.selectbox("Select Your Resume:", list(options.keys()))
            chosen_res = options[chosen_label]
            data = json.loads(chosen_res["data_json"])
            skills_dict = data.get("skills", {})
            if isinstance(skills_dict, dict):
                for v in skills_dict.values():
                    candidate_skills.extend([s.strip().lower() for s in v.split(",") if s.strip()])
            elif isinstance(skills_dict, list):
                candidate_skills.extend([s.strip().lower() for s in skills_dict])

            st.success(f"Loaded {len(candidate_skills)} skills from '{chosen_res['title']}'.")
        else:
            analyses = get_user_analyses(user_id, limit=1)
            if analyses:
                candidate_skills = json.loads(analyses[0]["detected_skills_json"])
                st.info(f"Loaded {len(candidate_skills)} skills from latest resume scan.")
            else:
                st.warning("No resume found. Specify your current skills below:")
                manual_skills = st.text_area("Skills (comma-separated):", value="python, sql, git, html, css, problem solving")
                candidate_skills = [s.strip().lower() for s in manual_skills.split(",") if s.strip()]
        st.markdown("</div>", unsafe_allow_html=True)

    st.write("")
    if st.button("🚀 Run Dual-Vector Skill Gap Analysis", key="btn_run_gap_analysis"):
        if not job_text.strip():
            st.error("Please enter a valid Job Description.")
            return

        with st.spinner("Extracting role requirements and computing alignment..."):
            extracted_job = extract_job_skills(job_text)
            gap_results = calculate_skill_gap(candidate_skills, extracted_job)

            jid = save_job(user_id, job_title, company_name, job_text, extracted_job["all_skills"])
            save_skill_gap(user_id, jid, job_title, gap_results["match_percentage"], gap_results["matching_skills"], gap_results["missing_skills"])

        st.write("")
        st.divider()

        # Score & Donut
        c_score, c_chart = st.columns([1, 1])

        with c_score:
            tier_str = "Strong Match" if gap_results["match_percentage"] >= 75 else ("Moderate Alignment" if gap_results["match_percentage"] >= 50 else "High Gap")
            render_score_ring(
                score=gap_results["match_percentage"],
                max_score=100,
                label="Job Alignment Fit",
                tier=tier_str
            )
            st.caption(gap_results["score_explanation"])

        with c_chart:
            # Donut chart
            fig = go.Figure(data=[go.Pie(
                labels=['Matching Competencies', 'Missing Competencies'],
                values=[len(gap_results['matching_skills']), len(gap_results['missing_skills'])],
                hole=.6,
                marker_colors=['#10B981', '#F59E0B']
            )])
            fig.update_layout(
                title_text="Competency Breakdown",
                showlegend=True,
                margin=dict(t=35, b=10, l=10, r=10),
                height=220
            )
            st.plotly_chart(fig, use_container_width=True)

        st.write("")

        # Matching vs Missing Skills
        col_m, col_g = st.columns(2)

        with col_m:
            st.markdown("<div class='elevora-card'>", unsafe_allow_html=True)
            st.markdown(f"<h4>✅ Matching Skills ({len(gap_results['matching_skills'])})</h4>", unsafe_allow_html=True)
            render_skill_badges(gap_results["matching_skills"], badge_type="success", prefix="✓ ")
            st.markdown("</div>", unsafe_allow_html=True)

        with col_g:
            st.markdown("<div class='elevora-card'>", unsafe_allow_html=True)
            st.markdown(f"<h4>❌ Missing Skills ({len(gap_results['missing_skills'])})</h4>", unsafe_allow_html=True)
            render_skill_badges(gap_results["missing_skills"], badge_type="warning", prefix="+ ")
            st.markdown("</div>", unsafe_allow_html=True)

        st.write("")

        # Priority Recommendations
        st.subheader("🎯 Priority Action Recommendations")
        p_high = gap_results["priority_breakdown"]["high"]
        p_med = gap_results["priority_breakdown"]["medium"]
        p_low = gap_results["priority_breakdown"]["low"]

        pr1, pr2, pr3 = st.columns(3)
        with pr1:
            st.markdown(f"""
            <div class='elevora-card' style='border-top: 4px solid #EF4444;'>
                <strong>High Priority (Mandatory)</strong>
                <p style='font-size: 12px; color: #64748B;'>Must learn first for baseline filtering:</p>
                {'<br>'.join([f'&bull; <b>{s.title()}</b>' for s in p_high]) if p_high else '<i>No high priority gaps!</i>'}
            </div>
            """, unsafe_allow_html=True)

        with pr2:
            st.markdown(f"""
            <div class='elevora-card' style='border-top: 4px solid #F59E0B;'>
                <strong>Medium Priority (Applied)</strong>
                <p style='font-size: 12px; color: #64748B;'>Recommended tools & frameworks:</p>
                {'<br>'.join([f'&bull; <b>{s.title()}</b>' for s in p_med]) if p_med else '<i>No medium priority gaps!</i>'}
            </div>
            """, unsafe_allow_html=True)

        with pr3:
            st.markdown(f"""
            <div class='elevora-card' style='border-top: 4px solid #356AE6;'>
                <strong>Nice to Have (Differentiator)</strong>
                <p style='font-size: 12px; color: #64748B;'>Advanced bonus skills:</p>
                {'<br>'.join([f'&bull; <b>{s.title()}</b>' for s in p_low]) if p_low else '<i>No low priority gaps!</i>'}
            </div>
            """, unsafe_allow_html=True)

        # One-Click Roadmap Generator
        if gap_results["missing_skills"]:
            st.write("")
            st.markdown("<div class='elevora-info-box'><strong>Bridge This Gap:</strong> Generate a personalized, weekly learning plan with free documentation, video tutorials, and a capstone project idea.</div>", unsafe_allow_html=True)
            
            target_skill = st.selectbox("Select a Missing Skill to generate Roadmap:", gap_results["missing_skills"])
            if st.button(f"🚀 Generate 4-Week Roadmap for {target_skill.title()}"):
                st.session_state.target_roadmap_skill = target_skill
                st.session_state.page = "learning_roadmap"
                st.rerun()
