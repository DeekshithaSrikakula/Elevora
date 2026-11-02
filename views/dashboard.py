"""
ELEVORA - Personal Career Dashboard View (Enterprise SaaS Edition)
Dynamic placement readiness tracker, live metrics, and guided actions.
"""

import streamlit as st
import json
from core.database import (
    get_profile,
    get_user_resumes,
    get_user_analyses,
    get_user_skill_gaps,
    get_user_roadmaps,
    get_user_interviews
)
from core.ui_components import (
    render_top_header,
    render_metric_card,
    render_score_ring,
    render_skill_badges
)

def show():
    user = st.session_state.user
    user_id = user["id"]
    profile = get_profile(user_id) or {}

    target_role = profile.get("target_role", "Software Engineer")
    full_name = profile.get("full_name") or user["username"].title()

    # Module Header
    render_top_header(
        title=f"Welcome back, {full_name} 👋",
        subtitle=f"Target Career Goal: {target_role} &bull; Placement Readiness Hub",
        badge="Pro Student Tier",
        badge_type="primary"
    )

    # Fetch Real Data from SQLite
    resumes = get_user_resumes(user_id)
    analyses = get_user_analyses(user_id, limit=1)
    skill_gaps = get_user_skill_gaps(user_id, limit=1)
    roadmaps = get_user_roadmaps(user_id)
    interviews = get_user_interviews(user_id, limit=5)

    latest_ats_score = analyses[0]["overall_score"] if analyses else None
    latest_job_match = skill_gaps[0]["match_score"] if skill_gaps else None
    completed_roadmaps = sum(1 for r in roadmaps if r.get("status") == "Mastered")
    total_roadmaps = len(roadmaps)

    # 4 Key Metric Cards
    m1, m2, m3, m4 = st.columns(4)

    with m1:
        render_metric_card(
            title="Resumes in Library",
            value=str(len(resumes)),
            subtitle="Saved ATS versions",
            icon="📄",
            color="#142B4A"
        )

    with m2:
        ats_val = f"{latest_ats_score}/100" if latest_ats_score is not None else "--"
        ats_sub = "Latest ATS Scan" if latest_ats_score is not None else "No scan run yet"
        render_metric_card(
            title="ATS Compatibility",
            value=ats_val,
            subtitle=ats_sub,
            icon="🎯",
            color="#356AE6"
        )

    with m3:
        fit_val = f"{latest_job_match}%" if latest_job_match is not None else "--"
        fit_sub = "Target Job Fit" if latest_job_match is not None else "Run Job Matcher"
        render_metric_card(
            title="Job Match Fit",
            value=fit_val,
            subtitle=fit_sub,
            icon="⚡",
            color="#10B981"
        )

    with m4:
        road_val = f"{completed_roadmaps}/{total_roadmaps}" if total_roadmaps > 0 else "0"
        road_sub = "Competencies Mastered" if total_roadmaps > 0 else "No active roadmaps"
        render_metric_card(
            title="Skills Mastered",
            value=road_val,
            subtitle=road_sub,
            icon="🏆",
            color="#F59E0B"
        )

    st.write("")

    # Placement Readiness Forecast
    # Composite readiness score = 40% ATS Score + 40% Job Match + 20% Interview avg
    interview_avg = int(sum(i["score"] for i in interviews) / max(1, len(interviews))) if interviews else 0
    ats_component = (latest_ats_score or 50) * 0.4
    job_component = (latest_job_match or 45) * 0.4
    interview_component = (interview_avg if interviews else 40) * 0.2
    readiness_index = int(ats_component + job_component + interview_component)

    readiness_col1, readiness_col2 = st.columns([1, 2])

    with readiness_col1:
        tier_label = "Interview Ready" if readiness_index >= 75 else ("On Track" if readiness_index >= 55 else "Preparation Needed")
        render_score_ring(
            score=readiness_index,
            max_score=100,
            label="Placement Readiness Index",
            tier=tier_label
        )

    with readiness_col2:
        # Guidance & Recommended Next Step
        action_text = ""
        action_btn_text = ""
        action_target_page = "resume_builder"

        if len(resumes) == 0:
            action_text = "You haven't built an ATS resume yet. Draft a professional PDF resume to kick off your placement preparation."
            action_btn_text = "Draft Resume Now"
            action_target_page = "resume_builder"
        elif latest_ats_score is None:
            action_text = "Run your resume through the ATS Analyzer to verify section headings, contact links, and keyword density."
            action_btn_text = "Scan My Resume"
            action_target_page = "resume_analyzer"
        elif latest_job_match is None:
            action_text = "Compare your skills against a target Job Description to highlight missing requirements before applying."
            action_btn_text = "Analyze Job Description"
            action_target_page = "job_matching"
        elif total_roadmaps == 0:
            action_text = "Generate a personalized 4-week learning roadmap for your identified skill gaps to build portfolio proof."
            action_btn_text = "Generate Roadmap"
            action_target_page = "learning_roadmap"
        else:
            action_text = "Practice verbal communication and technical questions in the Mock Interview Room to build interview confidence."
            action_btn_text = "Start Mock Interview"
            action_target_page = "interview_prep"

        st.markdown(f"""
        <div class='elevora-card' style='background: #FFFFFF; border-left: 5px solid #356AE6; padding: 22px;'>
            <div style='display: flex; justify-content: space-between; align-items: center; margin-bottom: 8px;'>
                <strong style='color: #142B4A; font-size: 16px;'>🎯 Recommended Next Action</strong>
                <span class='elevora-badge badge-primary'>High Impact</span>
            </div>
            <p style='color: #263445; font-size: 14px; line-height: 1.5; margin-bottom: 16px;'>
                {action_text}
            </p>
        </div>
        """, unsafe_allow_html=True)

        if st.button(f"&rarr; {action_btn_text}", key="dash_next_action_btn"):
            st.session_state.page = action_target_page
            st.rerun()

    st.write("")
    st.write("")

    # Split: Resumes vs Active Roadmaps
    sec1, sec2 = st.columns(2)

    with sec1:
        st.subheader("Your Resumes")
        if resumes:
            for r in resumes[:3]:
                st.markdown(f"""
                <div class='elevora-card' style='padding: 14px 18px; margin-bottom: 8px;'>
                    <div style='display: flex; justify-content: space-between;'>
                        <strong>📄 {r['title']}</strong>
                        <span style='font-size: 12px; color: #64748B;'>{r['created_at'][:10]}</span>
                    </div>
                    <div style='font-size: 12px; color: #64748B; margin-top: 4px;'>
                        Template: <span class='elevora-badge badge-primary' style='padding: 2px 8px; font-size: 11px;'>{r['template_name']}</span>
                    </div>
                </div>
                """, unsafe_allow_html=True)
            if st.button("Manage All Resumes &rarr;", key="goto_resumes_btn"):
                st.session_state.page = "profile"
                st.rerun()
        else:
            st.info("No resumes created yet. Use the Resume Builder to craft one.")

    with sec2:
        st.subheader("Active Learning Roadmaps")
        if roadmaps:
            for rm in roadmaps[:3]:
                milestones = json.loads(rm["milestones_json"])
                done = sum(1 for m in milestones if m.get("completed", False))
                total = len(milestones)
                pct = int((done / max(1, total)) * 100)
                badge_type = "badge-success" if pct == 100 else "badge-primary"
                st.markdown(f"""
                <div class='elevora-card' style='padding: 14px 18px; margin-bottom: 8px;'>
                    <div style='display: flex; justify-content: space-between;'>
                        <strong>🎯 {rm['skill_name']}</strong>
                        <span class='elevora-badge {badge_type}'>{rm['status']}</span>
                    </div>
                    <div style='font-size: 12px; color: #64748B; margin-top: 6px;'>
                        Progress: {done}/{total} milestones completed ({pct}%)
                    </div>
                </div>
                """, unsafe_allow_html=True)
            if st.button("Open Learning Roadmaps &rarr;", key="goto_roadmaps_btn"):
                st.session_state.page = "learning_roadmap"
                st.rerun()
        else:
            st.info("No active roadmaps. Run Job Matching to identify skills to learn.")
