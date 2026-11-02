"""
ELEVORA - Job Description & Skill Gap Analyzer View
Extracts job requirements, compares against candidate's profile,
visualizes matched vs. missing skills, and routes to learning roadmaps.
"""

import streamlit as st
import json
import plotly.express as px
import plotly.graph_objects as go
from core.job_matcher import extract_job_skills, calculate_skill_gap
from core.database import (
    save_job,
    save_skill_gap,
    get_user_resumes,
    get_user_analyses,
    get_user_jobs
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

    # Module Explanation Guidance
    st.markdown("""
    <div class='module-header'>
        <h2>🔍 Job Intelligence & Skill Gap Analyzer</h2>
        <p>Compare your resume against any real job description to measure fit, identify critical missing tools, and target your preparation.</p>
        <div class='module-meta-grid'>
            <div class='module-meta-item'><strong>Why You Need It:</strong> Stop guessing why you don't hear back. See exact employer requirements.</div>
            <div class='module-meta-item'><strong>Input Required:</strong> Paste a Job Description and choose a resume to compare.</div>
            <div class='module-meta-item'><strong>What You Get:</strong> Match %, Matching Skills list, Missing Skills list, and Priority recommendations.</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    col_input1, col_input2 = st.columns([1, 1])

    with col_input1:
        st.subheader("1. Target Job Description")
        preset = st.selectbox(
            "Load a Sample Job or Paste Your Own:",
            ["Custom (Paste Job Description)", "Junior Python / Backend Developer", "Full Stack Web Developer (React + Node)", "Data Analyst / Junior ML Engineer"]
        )

        default_text = SAMPLE_JOBS.get(preset, "") if preset != "Custom (Paste Job Description)" else ""
        job_title = st.text_input("Job Role Title", value=preset if preset != "Custom (Paste Job Description)" else "Software Engineer")
        company_name = st.text_input("Company Name (Optional)", value="Tech Company")
        job_text = st.text_area("Job Description Content", value=default_text, height=200, placeholder="Paste job requirements, responsibilities, and qualifications here...")

    with col_input2:
        st.subheader("2. Candidate Resume to Compare")
        saved_resumes = get_user_resumes(user_id)
        candidate_skills = []

        if saved_resumes:
            options = {f"{r['title']} (Saved: {r['created_at'][:10]})": r for r in saved_resumes}
            chosen_label = st.selectbox("Select Your Resume:", list(options.keys()))
            chosen_res = options[chosen_label]
            data = json.loads(chosen_res["data_json"])
            # Extract skills from resume data
            skills_dict = data.get("skills", {})
            if isinstance(skills_dict, dict):
                for v in skills_dict.values():
                    candidate_skills.extend([s.strip().lower() for s in v.split(",") if s.strip()])
            elif isinstance(skills_dict, list):
                candidate_skills.extend([s.strip().lower() for s in skills_dict])
            
            st.info(f"Loaded {len(candidate_skills)} skills from '{chosen_res['title']}'.")
        else:
            # Check latest analysis
            analyses = get_user_analyses(user_id, limit=1)
            if analyses:
                candidate_skills = json.loads(analyses[0]["detected_skills_json"])
                st.info(f"Using {len(candidate_skills)} skills from your latest resume analysis ({analyses[0]['filename']}).")
            else:
                st.warning("No resume found. You can enter your current skills manually below:")
                manual_skills = st.text_area("Your Skills (comma separated)", value="python, sql, git, html, css, problem solving")
                candidate_skills = [s.strip().lower() for s in manual_skills.split(",") if s.strip()]

    st.write("")
    run_match = st.button("🚀 Run Skill Gap Analysis", key="btn_run_match")

    # ----------------- DISPLAY SKILL GAP ANALYSIS -----------------
    if run_match:
        if not job_text.strip():
            st.error("Please enter or select a Job Description.")
            return

        with st.spinner("Analyzing requirements and mapping skill coverage..."):
            extracted_job = extract_job_skills(job_text)
            gap_results = calculate_skill_gap(candidate_skills, extracted_job)

            # Persist to database
            jid = save_job(user_id, job_title, company_name, job_text, extracted_job["all_skills"])
            save_skill_gap(user_id, jid, job_title, gap_results["match_percentage"], gap_results["matching_skills"], gap_results["missing_skills"])

        st.write("")
        st.divider()

        # Match Score Display
        score_c1, score_c2 = st.columns([1, 1])

        with score_c1:
            match_pct = gap_results["match_percentage"]
            color = "#10B981" if match_pct >= 70 else ("#356AE6" if match_pct >= 50 else "#F59E0B")
            
            st.markdown(f"""
            <div class='elevora-card' style='text-align: center; padding: 25px;'>
                <div style='font-size: 14px; color: #64748B; font-weight: 600;'>SKILL MATCH SCORE</div>
                <div style='font-size: 56px; font-weight: 800; color: {color}; margin: 6px 0;'>
                    {match_pct}%
                </div>
                <p style='color: #263445; font-size: 14px; margin-bottom: 6px;'>
                    <strong>{len(gap_results['matching_skills'])}</strong> skills matched &bull; <strong>{len(gap_results['missing_skills'])}</strong> missing
                </p>
                <div style='font-size: 12px; color: #64748B;'>
                    {gap_results['score_explanation']}
                </div>
            </div>
            """, unsafe_allow_html=True)

        with score_c2:
            # Plotly Donut Chart
            matched_count = len(gap_results['matching_skills'])
            missing_count = len(gap_results['missing_skills'])

            fig = go.Figure(data=[go.Pie(
                labels=['Matching Skills', 'Missing Skills'],
                values=[matched_count, missing_count],
                hole=.6,
                marker_colors=['#10B981', '#F59E0B']
            )])
            fig.update_layout(
                title_text="Skill Distribution",
                showlegend=True,
                margin=dict(t=35, b=10, l=10, r=10),
                height=220
            )
            st.plotly_chart(fig, use_container_width=True)

        st.write("")

        # Matching Skills vs Missing Skills Columns
        col_m1, col_m2 = st.columns(2)

        with col_m1:
            st.markdown("<div class='elevora-card'>", unsafe_allow_html=True)
            st.markdown("<h4>✅ Matching Skills (You Possess)</h4>", unsafe_allow_html=True)
            if gap_results["matching_skills"]:
                for s in gap_results["matching_skills"]:
                    st.markdown(f"<span class='elevora-badge badge-success' style='margin: 4px; font-size: 13px;'>✓ {s.title()}</span>", unsafe_allow_html=True)
            else:
                st.warning("No direct skill matches detected. Review the job description requirements.")
            st.markdown("</div>", unsafe_allow_html=True)

        with col_m2:
            st.markdown("<div class='elevora-card'>", unsafe_allow_html=True)
            st.markdown("<h4>❌ Missing Skills to Acquire</h4>", unsafe_allow_html=True)
            if gap_results["missing_skills"]:
                for s in gap_results["missing_skills"]:
                    st.markdown(f"<span class='elevora-badge badge-warning' style='margin: 4px; font-size: 13px;'>+ {s.title()}</span>", unsafe_allow_html=True)
            else:
                st.success("🎉 You possess all required technical skills for this role!")
            st.markdown("</div>", unsafe_allow_html=True)

        st.write("")

        # Priority Breakdown Table
        st.subheader("🎯 Priority Learning Roadmap Recommendations")
        p_high = gap_results["priority_breakdown"]["high"]
        p_med = gap_results["priority_breakdown"]["medium"]
        p_low = gap_results["priority_breakdown"]["low"]

        pr_c1, pr_c2, pr_c3 = st.columns(3)
        with pr_c1:
            st.markdown(f"""
            <div class='elevora-card' style='border-top: 4px solid #EF4444;'>
                <strong>High Priority (Mandatory)</strong>
                <p style='font-size: 12px; color: #64748B;'>Must learn first to meet baseline screening:</p>
                {'<br>'.join([f'&bull; <b>{s.title()}</b>' for s in p_high]) if p_high else '<i>No high priority gaps!</i>'}
            </div>
            """, unsafe_allow_html=True)

        with pr_c2:
            st.markdown(f"""
            <div class='elevora-card' style='border-top: 4px solid #F59E0B;'>
                <strong>Medium Priority (Applied)</strong>
                <p style='font-size: 12px; color: #64748B;'>Strongly recommended tools & frameworks:</p>
                {'<br>'.join([f'&bull; <b>{s.title()}</b>' for s in p_med]) if p_med else '<i>No medium priority gaps!</i>'}
            </div>
            """, unsafe_allow_html=True)

        with pr_c3:
            st.markdown(f"""
            <div class='elevora-card' style='border-top: 4px solid #356AE6;'>
                <strong>Nice to Have (Bonus)</strong>
                <p style='font-size: 12px; color: #64748B;'>Differentiating advanced skills:</p>
                {'<br>'.join([f'&bull; <b>{s.title()}</b>' for s in p_low]) if p_low else '<i>No low priority gaps!</i>'}
            </div>
            """, unsafe_allow_html=True)

        st.write("")
        # Call to Action: Generate Roadmap
        if gap_results["missing_skills"]:
            st.markdown("""
            <div class='elevora-info-box'>
                <strong>Ready to close these skill gaps?</strong> Elevora can generate a personalized, weekly learning plan complete with free tutorials, documentation, and mini-project ideas.
            </div>
            """, unsafe_allow_html=True)

            target_skill_to_learn = st.selectbox(
                "Choose a Missing Skill to generate a Roadmap for:",
                gap_results["missing_skills"]
            )
            if st.button(f"🚀 Generate Learning Roadmap for {target_skill_to_learn.title()}"):
                st.session_state.target_roadmap_skill = target_skill_to_learn
                st.session_state.page = "learning_roadmap"
                st.rerun()
