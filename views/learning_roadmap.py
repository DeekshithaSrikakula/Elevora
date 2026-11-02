"""
ELEVORA - Personalized Learning Roadmap View
Interactive, milestone-driven skill acquisition plans with curated free resources,
practice exercises, capstone project blueprints, and progress tracking.
"""

import streamlit as st
import json
from core.roadmap_engine import generate_skill_roadmap
from core.skills_data import SKILLS_TAXONOMY
from core.database import (
    save_roadmap,
    get_user_roadmaps,
    update_roadmap_milestone
)

def show():
    user = st.session_state.user
    user_id = user["id"]

    # Module Explanation Guidance
    st.markdown("""
    <div class='module-header'>
        <h2>🗺️ Personalized Learning Roadmaps</h2>
        <p>Bridge your skill gaps with structured weekly milestones, free official resources, and real-world portfolio projects.</p>
        <div class='module-meta-grid'>
            <div class='module-meta-item'><strong>Why You Need It:</strong> Watching tutorials passively is not enough. You need hands-on proof to show recruiters.</div>
            <div class='module-meta-item'><strong>Input Required:</strong> Choose a missing skill from your job gap analysis or explore the taxonomy.</div>
            <div class='module-meta-item'><strong>What You Get:</strong> Weekly plan, free resources, exercises, capstone project idea, and progress tracking.</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # Pre-select target skill if forwarded from Job Matching
    preselected = getattr(st.session_state, "target_roadmap_skill", None)

    col_ctrl1, col_ctrl2 = st.columns([2, 1])

    with col_ctrl1:
        skill_choices = sorted(list(SKILLS_TAXONOMY.keys()))
        default_index = skill_choices.index(preselected.lower()) if (preselected and preselected.lower() in skill_choices) else 0

        selected_skill = st.selectbox(
            "Select Skill to Learn:",
            skill_choices,
            index=default_index,
            format_func=lambda x: f"{x.title()} ({SKILLS_TAXONOMY[x]['category']})"
        )

    with col_ctrl2:
        st.write("")
        st.write("")
        if st.button("➕ Generate New Roadmap", key="btn_create_roadmap"):
            roadmap_data = generate_skill_roadmap(selected_skill)
            save_roadmap(user_id, roadmap_data["skill_name"], roadmap_data["milestones"])
            st.success(f"Roadmap generated for {selected_skill.title()}!")

    # Fetch User Roadmaps
    user_roadmaps = get_user_roadmaps(user_id)

    if not user_roadmaps:
        # Auto-create one for demonstration if none exist
        default_plan = generate_skill_roadmap(selected_skill)
        save_roadmap(user_id, default_plan["skill_name"], default_plan["milestones"])
        user_roadmaps = get_user_roadmaps(user_id)

    st.write("")
    st.divider()

    # Roadmap selector
    rm_options = {f"{r['skill_name']} &bull; Status: {r['status']} ({r['created_at'][:10]})": r for r in user_roadmaps}
    active_rm_label = st.selectbox("Active Roadmaps:", list(rm_options.keys()))
    active_rm = rm_options[active_rm_label]
    rm_id = active_rm["id"]
    milestones = json.loads(active_rm["milestones_json"])

    # Progress Calculation
    completed_count = sum(1 for m in milestones if m.get("completed", False))
    total_count = len(milestones)
    progress_pct = int((completed_count / max(1, total_count)) * 100)

    # Roadmap Header Card
    st.markdown(f"""
    <div class='elevora-card' style='background: white; border-top: 4px solid #356AE6; padding: 20px;'>
        <div style='display: flex; justify-content: space-between; align-items: center;'>
            <div>
                <h3 style='margin: 0;'>{active_rm['skill_name']} Mastery Roadmap</h3>
                <p style='color: #64748B; font-size: 13px; margin: 4px 0 0 0;'>
                    Progress: {completed_count} of {total_count} milestones completed ({progress_pct}%)
                </p>
            </div>
            <div>
                <span class='elevora-badge {'badge-success' if progress_pct == 100 else 'badge-primary'}'>
                    {active_rm['status']}
                </span>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.progress(progress_pct / 100.0)
    st.write("")

    # Display Milestones
    has_changes = False

    for idx, milestone in enumerate(milestones):
        with st.container():
            is_done = milestone.get("completed", False)
            status_emoji = "✅" if is_done else "📌"

            st.markdown(f"""
            <div class='elevora-card' style='border-left: 5px solid {'#10B981' if is_done else '#356AE6'}; margin-bottom: 15px;'>
                <div style='display: flex; justify-content: space-between;'>
                    <strong style='font-size: 16px; color: #142B4A;'>{status_emoji} {milestone['phase']} &mdash; {milestone['title']}</strong>
                    <span style='font-size: 12px; color: #64748B; font-weight: 600;'>{milestone['timeframe']}</span>
                </div>
                <p style='font-size: 13px; color: #263445; margin: 8px 0;'>{milestone['description']}</p>
            </div>
            """, unsafe_allow_html=True)

            m_col1, m_col2 = st.columns([1, 1])

            with m_col1:
                st.markdown("**📚 Free Learning Resources:**")
                for res in milestone.get("resources", []):
                    st.markdown(f"- [{res['name']}]({res['url']}) &bull; *{res['type']}*")

            with m_col2:
                st.markdown("**🛠️ Practical Exercises & Proof:**")
                for ex in milestone.get("exercises", []):
                    st.markdown(f"- {ex}")

            # Checkbox to complete milestone
            checked = st.checkbox(
                f"Mark '{milestone['title']}' as Completed",
                value=is_done,
                key=f"rm_{rm_id}_step_{idx}"
            )
            if checked != is_done:
                milestone["completed"] = checked
                has_changes = True

            st.write("")

    if has_changes:
        update_roadmap_milestone(rm_id, user_id, milestones)
        st.success("Milestone progress saved!")
        st.rerun()

    # Practical Evidence Tip
    st.markdown("""
    <div class='elevora-card' style='background: #FFFBEB; border-left: 4px solid #F59E0B; padding: 14px;'>
        <strong style='color: #92400E;'>💡 Pro-Tip for Campus Placements:</strong>
        <p style='color: #92400E; font-size: 13px; margin: 4px 0 0 0;'>
            Do not just check off tutorials. Once you complete Phase 3, link your GitHub repository in your resume and add 1 quantified bullet point explaining what you built!
        </p>
    </div>
    """, unsafe_allow_html=True)
