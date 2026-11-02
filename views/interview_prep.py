"""
ELEVORA - Mock Interview Preparation View (Enterprise SaaS Edition)
Realistic screening simulation, instant STAR scoring, and benchmark model answers.
"""

import streamlit as st
from core.interview_engine import (
    get_roles_list,
    get_questions_for_role,
    evaluate_interview_answer
)
from core.database import save_interview, get_user_interviews
from core.ui_components import render_top_header, render_score_ring, render_skill_badges

def show():
    user = st.session_state.user
    user_id = user["id"]

    render_top_header(
        title="🎙️ Mock Interview Preparation",
        subtitle="Simulate real technical and behavioral screening rounds. Sharpen your articulation with structured STAR feedback.",
        badge="Placement Simulation",
        badge_type="primary"
    )

    tab_sim, tab_log = st.tabs(["Interactive Practice Room", "My Interview History"])

    with tab_sim:
        col_r1, col_r2 = st.columns([1, 1])

        with col_r1:
            roles = get_roles_list()
            selected_role = st.selectbox("Choose Target Engineering Role:", roles)

        with col_r2:
            questions = get_questions_for_role(selected_role)
            q_options = {f"[{q['category']}] {q['question'][:75]}...": q for q in questions}
            selected_q_label = st.selectbox("Select Interview Question:", list(q_options.keys()))
            active_q = q_options[selected_q_label]

        st.write("")

        # Question Presentation Card
        st.markdown(f"""
        <div class='elevora-card' style='border-left: 5px solid #356AE6; padding: 22px;'>
            <div style='display: flex; justify-content: space-between; margin-bottom: 8px;'>
                <span class='elevora-badge badge-primary'>{active_q['category']} Round</span>
                <span style='font-size: 12px; color: #64748B;'>Standard Campus Screening Prompt</span>
            </div>
            <h3 style='color: #142B4A; font-size: 19px; line-height: 1.4; margin: 0;'>
                "{active_q['question']}"
            </h3>
        </div>
        """, unsafe_allow_html=True)

        user_answer = st.text_area(
            "Your Verbal Response (Type as you would speak in an interview):",
            height=160,
            placeholder="Structure your answer clearly. For behavioral questions, follow the STAR format (Situation, Task, Action, Result). For technical questions, state the core definition, internal mechanism, and real-world example..."
        )

        btn_eval = st.button("🚀 Submit & Evaluate Response", key="btn_eval_pro_answer")

        if btn_eval:
            if not user_answer.strip():
                st.error("Please enter your answer before submitting.")
                return

            with st.spinner("Evaluating technical concepts, depth, and STAR structure..."):
                eval_result = evaluate_interview_answer(active_q, user_answer)

                save_interview(
                    user_id,
                    selected_role,
                    active_q["category"],
                    active_q["question"],
                    user_answer,
                    eval_result["score"],
                    eval_result["feedback"]
                )

            st.write("")
            st.divider()

            # Evaluation Scorecard
            col_sc, col_kw = st.columns([1, 2])

            with col_sc:
                render_score_ring(
                    score=eval_result["score"],
                    max_score=100,
                    label="Interview Readiness",
                    tier=eval_result["tier"]
                )
                st.caption(eval_result["feedback"])

            with col_kw:
                st.markdown("<div class='elevora-card'>", unsafe_allow_html=True)
                st.subheader("Technical Terminology & Keywords")

                st.write("**Terms Used Effectively:**")
                if eval_result["matched_keywords"]:
                    render_skill_badges(eval_result["matched_keywords"], badge_type="success", prefix="✓ ")
                else:
                    st.caption("No standard technical keywords were detected in your response.")

                st.write("")
                st.write("**Recommended Industry Terminology:**")
                if eval_result["missing_keywords"]:
                    render_skill_badges(eval_result["missing_keywords"], badge_type="warning", prefix="+ ")
                else:
                    st.caption("Outstanding coverage of core industry concepts!")
                st.markdown("</div>", unsafe_allow_html=True)

            st.write("")
            col_str, col_imp = st.columns(2)

            with col_str:
                st.markdown("<div class='elevora-card'>", unsafe_allow_html=True)
                st.subheader("💪 Notable Strengths")
                for s in eval_result["strengths"]:
                    st.markdown(f"- {s}")
                st.markdown("</div>", unsafe_allow_html=True)

            with col_imp:
                st.markdown("<div class='elevora-card'>", unsafe_allow_html=True)
                st.subheader("💡 Improvement Suggestions")
                for imp in eval_result["improvements"]:
                    st.markdown(f"- {imp}")
                st.markdown("</div>", unsafe_allow_html=True)

            # Benchmark Expert Answer
            st.write("")
            with st.expander("📖 View Expert Benchmark Answer", expanded=False):
                st.markdown(f"""
                <div class='elevora-info-box'>
                    <strong>Benchmark Response:</strong><br><br>
                    {eval_result['model_answer']}
                </div>
                """, unsafe_allow_html=True)

    with tab_log:
        past_sessions = get_user_interviews(user_id, limit=15)
        if past_sessions:
            st.subheader(f"Your Past Interview Rounds ({len(past_sessions)})")
            for sess in past_sessions:
                score_badge = "badge-success" if sess['score'] >= 80 else ("badge-primary" if sess['score'] >= 60 else "badge-warning")
                st.markdown(f"""
                <div class='elevora-card' style='margin-bottom: 10px; padding: 14px 18px;'>
                    <div style='display: flex; justify-content: space-between; align-items: center;'>
                        <strong>{sess['question']}</strong>
                        <span class='elevora-badge {score_badge}'>{sess['score']}/100</span>
                    </div>
                    <p style='color: #64748B; font-size: 12px; margin: 4px 0 0 0;'>
                        Role: {sess['role']} &bull; Category: {sess['category']} &bull; Date: {sess['created_at'][:10]}
                    </p>
                </div>
                """, unsafe_allow_html=True)
        else:
            st.info("No recorded interview attempts yet. Practice with a question above!")
