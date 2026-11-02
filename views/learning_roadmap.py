"""
ELEVORA - Personalized Learning Roadmap View (Enterprise SaaS Edition)
Timeline curricula, curated free resources, portfolio proof, and milestone progress tracking.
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
from core.ui_components import render_top_header

def show():
    user = st.session_state.user
    user_id = user["id"]

    render_top_header(
        title="🗺️ Personalized Learning Roadmaps",
        subtitle="Bridge technical skill gaps with structured weekly milestones, free official resources, and real-world portfolio projects.",
        badge="Career Acceleration",
        badge_type="primary"
    )

    preselected = getattr(st.session_state, "target_roadmap_skill", None)

    ctrl1, ctrl2 = st.columns([2, 1])

    with ctrl1:
        skill_choices = sorted(list(SKILLS_TAXONOMY.keys()))
        default_index = skill_choices.index(preselected.lower()) if (preselected and preselected.lower() in skill_choices) else 0

        selected_skill = st.selectbox(
            "Select Skill to Master:",
            skill_choices,
            index=default_index,
            format_func=lambda x: f"{x.title()} ({SKILLS_TAXONOMY[x]['category']})"
        )

    with ctrl2:
        st.write("")
        st.write("")
        if st.button("➕ Generate New Roadmap", key="btn_create_rm"):
            roadmap_data = generate_skill_roadmap(selected_skill)
            save_roadmap(user_id, roadmap_data["skill_name"], roadmap_data["milestones"])
            st.success(f"Roadmap generated for {selected_skill.title()}!")

    # Fetch Roadmaps
    user_roadmaps = get_user_roadmaps(user_id)

    if not user_roadmaps:
        default_plan = generate_skill_roadmap(selected_skill)
        save_roadmap(user_id, default_plan["skill_name"], default_plan["milestones"])
        user_roadmaps = get_user_roadmaps(user_id)

    st.write("")
    st.divider()

    rm_options = {f"{r['skill_name']} &bull; {r['status']} ({r['created_at'][:10]})": r for r in user_roadmaps}
    active_rm_label = st.selectbox("My Roadmaps:", list(rm_options.keys()))
    active_rm = rm_options[active_rm_label]
    rm_id = active_rm["id"]
    milestones = json.loads(active_rm["milestones_json"])

    completed_count = sum(1 for m in milestones if m.get("completed", False))
    total_count = len(milestones)
    progress_pct = int((completed_count / max(1, total_count)) * 100)

    # Active Roadmap Header
    st.markdown(f"""
    <div class='elevora-card' style='border-top: 4px solid #356AE6; padding: 22px;'>
        <div style='display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 10px;'>
            <div>
                <h3 style='margin: 0; font-size: 20px;'>{active_rm['skill_name']} Mastery Plan</h3>
                <p style='color: #64748B; font-size: 13px; margin: 4px 0 0 0;'>
                    Progress: {completed_count} of {total_count} milestones achieved ({progress_pct}%)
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

    has_changes = False

    for idx, milestone in enumerate(milestones):
        is_done = milestone.get("completed", False)
        status_symbol = "✅" if is_done else "📌"

        st.markdown(f"""
        <div class='elevora-card' style='border-left: 5px solid {'#10B981' if is_done else '#356AE6'}; margin-bottom: 16px;'>
            <div style='display: flex; justify-content: space-between; margin-bottom: 6px;'>
                <strong style='font-size: 16px; color: #142B4A;'>{status_symbol} {milestone['phase']} &mdash; {milestone['title']}</strong>
                <span class='elevora-badge badge-primary' style='font-size: 11px;'>{milestone['timeframe']}</span>
            </div>
            <p style='font-size: 13px; color: #334155; margin-bottom: 12px;'>{milestone['description']}</p>
        </div>
        """, unsafe_allow_html=True)

        col_r, col_e = st.columns([1, 1])

        with col_r:
            st.markdown("**📚 Curated Free Resources:**")
            for res in milestone.get("resources", []):
                st.markdown(f"- [{res['name']}]({res['url']}) &bull; *{res['type']}*")

        with col_e:
            st.markdown("**🛠️ Practical Proof & Exercises:**")
            for ex in milestone.get("exercises", []):
                st.markdown(f"- {ex}")

        checked = st.checkbox(
            f"Mark '{milestone['title']}' as Completed",
            value=is_done,
            key=f"pro_rm_{rm_id}_step_{idx}"
        )
        if checked != is_done:
            milestone["completed"] = checked
            has_changes = True

        st.write("")

    if has_changes:
        update_roadmap_milestone(rm_id, user_id, milestones)
        st.success("Milestone progress saved!")
        st.rerun()

    st.markdown("""
    <div class='elevora-card' style='background: #FFFBEB; border-left: 4px solid #F59E0B; padding: 14px;'>
        <strong style='color: #92400E;'>💡 Placement Portfolio Advice:</strong>
        <p style='color: #92400E; font-size: 13px; margin: 4px 0 0 0;'>
            Upon completing Phase 3, record 1 quantified bullet point in your Elevora resume and link your public GitHub repository with an architecture diagram.
        </p>
    </div>
    """, unsafe_allow_html=True)
