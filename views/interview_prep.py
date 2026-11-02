"""
ELEVORA - Interview Preparation & Mock Simulator View
Practice role-specific technical & behavioral interview questions with
instant evaluation, keyword coverage checks, and STAR method feedback.
"""

import streamlit as st
from core.interview_engine import (
    get_roles_list,
    get_questions_for_role,
    evaluate_interview_answer
)
from core.database import (
    save_interview,
    get_user_interviews
)

def show():
    user = st.session_state.user
    user_id = user["id"]

    # Module Explanation Guidance
    st.markdown("""
    <div class='module-header'>
        <h2>🎙️ Mock Interview Preparation</h2>
        <p>Test your interview readiness with authentic technical and HR behavioral questions. Receive structured STAR feedback to sharpen your articulation.</p>
        <div class='module-meta-grid'>
            <div class='module-meta-item'><strong>Why You Need It:</strong> Technical knowledge alone isn't enough; you must communicate logic clearly to interviewers.</div>
            <div class='module-meta-item'><strong>Input Required:</strong> Select your target engineering domain and type your verbal response.</div>
            <div class='module-meta-item'><strong>What You Get:</strong> Readiness score (0–100), key concepts used/missing, and an expert model answer.</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    tab_practice, tab_history = st.tabs(["Practice Session", "My Interview History"])

    with tab_practice:
        col_role1, col_role2 = st.columns([1, 1])

        with col_role1:
            roles = get_roles_list()
            selected_role = st.selectbox("Select Target Role:", roles)

        with col_role2:
            questions = get_questions_for_role(selected_role)
            q_options = {f"[{q['category']}] {q['question'][:75]}...": q for q in questions}
            selected_q_label = st.selectbox("Choose Question:", list(q_options.keys()))
            active_q = q_options[selected_q_label]

        st.write("")

        # Question Presentation Card
        st.markdown(f"""
        <div class='elevora-card' style='background: #FFFFFF; border-left: 5px solid #356AE6; padding: 22px;'>
            <div style='display: flex; justify-content: space-between; margin-bottom: 8px;'>
                <span class='elevora-badge badge-primary'>{active_q['category']} Round</span>
                <span style='font-size: 12px; color: #64748B;'>Standard Interview Question</span>
            </div>
            <h3 style='color: #142B4A; font-size: 19px; line-height: 1.4; margin: 0;'>
                {active_q['question']}
            </h3>
        </div>
        """, unsafe_allow_html=True)

        # Answer Input
        user_answer = st.text_area(
            "Your Answer (Type as you would speak in an interview):",
            height=160,
            placeholder="Structure your answer clearly. For behavioral questions, use the STAR format: Situation, Task, Action, and Result. For technical questions, mention core mechanisms, trade-offs, and examples..."
        )

        btn_eval = st.button("🚀 Submit & Evaluate Answer", key="btn_eval_answer")

        if btn_eval:
            if not user_answer.strip():
                st.error("Please type your answer before submitting.")
                return

            with st.spinner("Analyzing answer depth, technical keywords, and clarity..."):
                eval_result = evaluate_interview_answer(active_q, user_answer)

                # Persist to database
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
            score_col1, score_col2 = st.columns([1, 1])

            with score_col1:
                tier_color = "#10B981" if eval_result["score"] >= 80 else ("#356AE6" if eval_result["score"] >= 60 else "#F59E0B")
                st.markdown(f"""
                <div class='elevora-card' style='text-align: center; padding: 25px;'>
                    <div style='font-size: 13px; color: #64748B; font-weight: 600;'>INTERVIEW READINESS SCORE</div>
                    <div style='font-size: 56px; font-weight: 800; color: {tier_color}; margin: 6px 0;'>
                        {eval_result['score']}<span style='font-size: 20px; color: #94A3B8;'>/100</span>
                    </div>
                    <span class='elevora-badge' style='background: {tier_color}20; color: {tier_color}; font-size: 13px;'>
                        {eval_result['tier']}
                    </span>
                    <p style='color: #263445; font-size: 13px; margin-top: 12px;'>
                        {eval_result['feedback']}
                    </p>
                </div>
                """, unsafe_allow_html=True)

            with score_col2:
                st.markdown("<div class='elevora-card' style='padding: 20px;'>", unsafe_allow_html=True)
                st.subheader("Key Industry Concepts")

                st.write("**Terms Effectively Mentioned:**")
                if eval_result["matched_keywords"]:
                    for kw in eval_result["matched_keywords"]:
                        st.markdown(f"<span class='elevora-badge badge-success' style='margin: 2px;'>✓ {kw}</span>", unsafe_allow_html=True)
                else:
                    st.caption("None of the standard technical keywords were detected.")

                st.write("")
                st.write("**Recommended Related Terms:**")
                if eval_result["missing_keywords"]:
                    for kw in eval_result["missing_keywords"]:
                        st.markdown(f"<span class='elevora-badge badge-warning' style='margin: 2px;'>+ {kw}</span>", unsafe_allow_html=True)
                else:
                    st.caption("Great coverage of core keywords!")
                st.markdown("</div>", unsafe_allow_html=True)

            # Strengths & Improvements
            st.write("")
            col_s1, col_s2 = st.columns(2)

            with col_s1:
                st.markdown("<div class='elevora-card'>", unsafe_allow_html=True)
                st.subheader("💪 What You Did Well")
                for s in eval_result["strengths"]:
                    st.markdown(f"- {s}")
                st.markdown("</div>", unsafe_allow_html=True)

            with col_s2:
                st.markdown("<div class='elevora-card'>", unsafe_allow_html=True)
                st.subheader("💡 Ways to Improve")
                for imp in eval_result["improvements"]:
                    st.markdown(f"- {imp}")
                st.markdown("</div>", unsafe_allow_html=True)

            # Model Answer
            st.write("")
            with st.expander("📖 View Expert Model Answer & Explanation", expanded=False):
                st.markdown(f"""
                <div class='elevora-info-box'>
                    <strong>Benchmark Answer:</strong><br><br>
                    {eval_result['model_answer']}
                </div>
                """, unsafe_allow_html=True)

    with tab_history:
        past_sessions = get_user_interviews(user_id, limit=15)
        if past_sessions:
            st.subheader(f"Your Past Practice Sessions ({len(past_sessions)})")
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
            st.info("No mock interview attempts recorded yet. Answer a question in the Practice tab!")
