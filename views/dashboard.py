"""
ELEVORA - Personal Career Dashboard View
Live metrics, career development progress, recent activities, and actionable guidance.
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

def show():
    user = st.session_state.user
    user_id = user["id"]
    profile = get_profile(user_id) or {}

    target_role = profile.get("target_role", "Software Engineer")
    full_name = profile.get("full_name") or user["username"]

    # Welcome Header
    st.markdown(f"""
    <div class='module-header'>
        <div style='display: flex; justify-content: space-between; align-items: center;'>
            <div>
                <h2>Welcome back, {full_name} 👋</h2>
                <p>Target Career Goal: <strong>{target_role}</strong> &bull; ELEVORA Career Intelligence</p>
            </div>
            <div>
                <span class='elevora-badge badge-primary'>Active Learner</span>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # Fetch Real Data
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
        st.markdown(f"""
        <div class='elevora-metric-box'>
            <div class='elevora-metric-title'>Resumes Built</div>
            <div class='elevora-metric-value'>{len(resumes)}</div>
            <div class='elevora-metric-subtitle'>Saved in your account</div>
        </div>
        """, unsafe_allow_html=True)

    with m2:
        score_display = f"{latest_ats_score}/100" if latest_ats_score is not None else "--"
        score_sub = "Latest ATS Score" if latest_ats_score is not None else "No scan yet"
        st.markdown(f"""
        <div class='elevora-metric-box'>
            <div class='elevora-metric-title'>ATS Compatibility</div>
            <div class='elevora-metric-value' style='color: #356AE6;'>{score_display}</div>
            <div class='elevora-metric-subtitle'>{score_sub}</div>
        </div>
        """, unsafe_allow_html=True)

    with m3:
        match_display = f"{latest_job_match}%" if latest_job_match is not None else "--"
        match_sub = "Target Job Match" if latest_job_match is not None else "Run Job Matcher"
        st.markdown(f"""
        <div class='elevora-metric-box'>
            <div class='elevora-metric-title'>Job Fit Score</div>
            <div class='elevora-metric-value' style='color: #10B981;'>{match_display}</div>
            <div class='elevora-metric-subtitle'>{match_sub}</div>
        </div>
        """, unsafe_allow_html=True)

    with m4:
        road_display = f"{completed_roadmaps}/{total_roadmaps}" if total_roadmaps > 0 else "0"
        road_sub = "Skills Mastered" if total_roadmaps > 0 else "No roadmaps active"
        st.markdown(f"""
        <div class='elevora-metric-box'>
            <div class='elevora-metric-title'>Learning Milestones</div>
            <div class='elevora-metric-value'>{road_display}</div>
            <div class='elevora-metric-subtitle'>{road_sub}</div>
        </div>
        """, unsafe_allow_html=True)

    st.write("")

    # Recommended Next Action Banner (Smart guidance for students)
    action_text = ""
    action_btn_text = ""
    action_target_page = "resume_builder"

    if len(resumes) == 0:
        action_text = "You haven't built or uploaded a resume yet. Start by generating your first ATS-friendly resume."
        action_btn_text = "Build My First Resume"
        action_target_page = "resume_builder"
    elif latest_ats_score is None:
        action_text = "Run your resume through the ATS Analyzer to identify structural gaps and keyword missing."
        action_btn_text = "Analyze My Resume"
        action_target_page = "resume_analyzer"
    elif latest_job_match is None:
        action_text = "Compare your resume against a target job description to reveal missing requirements."
        action_btn_text = "Match With Target Job"
        action_target_page = "job_matching"
    elif total_roadmaps == 0:
        action_text = "Generate a personalized Learning Roadmap for your identified skill gaps."
        action_btn_text = "View Skill Gaps & Roadmaps"
        action_target_page = "learning_roadmap"
    else:
        action_text = "You're making great progress! Test your interview readiness with technical and behavioral mock rounds."
        action_btn_text = "Start Mock Interview"
        action_target_page = "interview_prep"

    st.markdown(f"""
    <div class='elevora-card' style='background: #EAF2FF; border-left: 5px solid #356AE6; padding: 18px 24px;'>
        <div style='display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 10px;'>
            <div>
                <strong style='color: #142B4A; font-size: 15px;'>💡 Recommended Next Action:</strong>
                <p style='color: #263445; margin: 4px 0 0 0; font-size: 14px;'>{action_text}</p>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    col_btn1, col_btn2 = st.columns([3, 7])
    with col_btn1:
        if st.button(f"&rarr; {action_btn_text}", key="next_action_btn"):
            st.session_state.page = action_target_page
            st.rerun()

    st.write("")
    st.write("")

    # Recent Activity & Quick Shortcuts
    sec1, sec2 = st.columns([1, 1])

    with sec1:
        st.subheader("Your Resumes")
        if resumes:
            for r in resumes[:3]:
                st.markdown(f"""
                <div class='elevora-card' style='padding: 12px 18px; margin-bottom: 8px;'>
                    <div style='display: flex; justify-content: space-between;'>
                        <strong>📄 {r['title']}</strong>
                        <span style='font-size: 12px; color: #64748B;'>{r['created_at'][:10]}</span>
                    </div>
                    <div style='font-size: 12px; color: #64748B; margin-top: 4px;'>
                        Template: {r['template_name']}
                    </div>
                </div>
                """, unsafe_allow_html=True)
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
                st.markdown(f"""
                <div class='elevora-card' style='padding: 12px 18px; margin-bottom: 8px;'>
                    <div style='display: flex; justify-content: space-between;'>
                        <strong>🎯 {rm['skill_name']}</strong>
                        <span class='elevora-badge badge-primary'>{rm['status']}</span>
                    </div>
                    <div style='font-size: 12px; color: #64748B; margin-top: 4px;'>
                        Progress: {done}/{total} milestones completed ({pct}%)
                    </div>
                </div>
                """, unsafe_allow_html=True)
        else:
            st.info("No active roadmaps. Run Job Matching to identify skills to learn.")
