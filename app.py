"""
ELEVORA - Career Intelligence Platform
Tagline: Your Skills. Your Growth. Your Future.

Main Application Controller & Router
"""

import os
import streamlit as st
from core.database import init_db

# Page Configuration
st.set_page_config(
    page_title="ELEVORA | Career Intelligence Platform",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Initialize Database
init_db()

# Session State Initialization
if "user" not in st.session_state:
    st.session_state.user = None

if "page" not in st.session_state:
    st.session_state.page = "landing"

# Load Design System CSS
css_file = os.path.join("assets", "css", "style.css")
if os.path.exists(css_file):
    with open(css_file, "r", encoding="utf-8") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# Import View Handlers
from views.landing import show as show_landing
from views.auth_page import show as show_auth
from views.dashboard import show as show_dashboard
from views.resume_builder import show as show_builder
from views.resume_analyzer import show as show_analyzer
from views.job_matching import show as show_job_matching
from views.learning_roadmap import show as show_roadmap
from views.interview_prep import show as show_interview
from views.profile import show as show_profile

# ================= ROUTING =================

# 1. GUEST FLOW (Before Login)
if st.session_state.user is None:
    if st.session_state.page == "auth":
        show_auth()
    else:
        show_landing()

# 2. AUTHENTICATED USER FLOW
else:
    user = st.session_state.user
    display_name = user.get("username", "Candidate").title()

    # ----------------- SIDEBAR NAVIGATION -----------------
    with st.sidebar:
        st.markdown("""
        <div style='display: flex; align-items: center; gap: 10px; margin-bottom: 20px;'>
            <div style='background: #356AE6; width: 36px; height: 36px; border-radius: 8px; display: flex; align-items: center; justify-content: center; color: white; font-weight: 800; font-size: 18px;'>E</div>
            <div>
                <span style='font-size: 20px; font-weight: 800; color: #142B4A; letter-spacing: -0.5px;'>ELEVORA</span>
                <div style='font-size: 11px; color: #64748B;'>Career Platform</div>
            </div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown(f"""
        <div style='background: #EAF2FF; padding: 10px 14px; border-radius: 8px; margin-bottom: 18px;'>
            <div style='font-size: 11px; color: #356AE6; font-weight: 600; text-transform: uppercase;'>Signed In As</div>
            <strong style='color: #142B4A; font-size: 14px;'>{display_name}</strong>
        </div>
        """, unsafe_allow_html=True)

        # Navigation Options
        nav_items = [
            ("📊 Dashboard", "dashboard"),
            ("📑 Smart Resume Builder", "resume_builder"),
            ("🎯 AI Resume Analyzer", "resume_analyzer"),
            ("🔍 Job Matching & Gaps", "job_matching"),
            ("🗺️ Learning Roadmaps", "learning_roadmap"),
            ("🎙️ Mock Interview Prep", "interview_prep"),
            ("👤 My Profile & Resumes", "profile")
        ]

        # Determine current active selection
        current_page = st.session_state.page
        page_keys = [item[1] for item in nav_items]
        current_index = page_keys.index(current_page) if current_page in page_keys else 0

        selected_label = st.radio(
            "Navigation",
            [item[0] for item in nav_items],
            index=current_index,
            label_visibility="collapsed"
        )

        # Match label back to page key
        for label, page_key in nav_items:
            if label == selected_label and st.session_state.page != page_key:
                st.session_state.page = page_key
                st.rerun()

        st.write("")
        st.write("")
        st.divider()

        # Logout Button
        if st.button("🚪 Sign Out", key="sidebar_logout_btn"):
            st.session_state.user = None
            st.session_state.page = "landing"
            st.rerun()

    # ----------------- MAIN VIEW DISPATCHER -----------------
    page = st.session_state.page

    if page == "dashboard":
        show_dashboard()
    elif page == "resume_builder":
        show_builder()
    elif page == "resume_analyzer":
        show_analyzer()
    elif page == "job_matching":
        show_job_matching()
    elif page == "learning_roadmap":
        show_roadmap()
    elif page == "interview_prep":
        show_interview()
    elif page == "profile":
        show_profile()
    else:
        show_dashboard()
