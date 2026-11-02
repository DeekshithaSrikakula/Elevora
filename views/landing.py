"""
ELEVORA - Landing Page View
Modern, student-friendly SaaS presentation of the Elevora platform.
"""

import streamlit as st

def show():
    # Navbar
    nav_col1, nav_col2 = st.columns([8, 2])
    with nav_col1:
        st.markdown("""
        <div style='display: flex; align-items: center; gap: 12px; margin-top: 5px;'>
            <div style='background: #356AE6; width: 38px; height: 38px; border-radius: 10px; display: flex; align-items: center; justify-content: center; color: white; font-weight: 800; font-size: 20px;'>E</div>
            <div>
                <span style='font-size: 26px; font-weight: 800; color: #142B4A; letter-spacing: -0.5px;'>ELEVORA</span>
                <span style='font-size: 13px; color: #64748B; margin-left: 8px; font-weight: 500;'>Career Intelligence</span>
            </div>
        </div>
        """, unsafe_allow_html=True)
    with nav_col2:
        if st.button("Sign In / Register", key="landing_signin_btn"):
            st.session_state.page = "auth"
            st.rerun()

    st.write("")

    # Hero Section
    st.markdown("""
    <div class='elevora-hero'>
        <span class='elevora-badge badge-primary' style='background: rgba(234, 242, 255, 0.15); color: #EAF2FF; border: 1px solid rgba(255,255,255,0.2);'>
            Designed for Students & Fresh Graduates
        </span>
        <h1 style='margin-top: 15px;'>Your Skills. Your Growth. Your Future.</h1>
        <p>
            Transform your academic journey into a compelling tech career. Elevora helps you build ATS-compliant resumes, analyze job requirements, identify missing skills with personalized roadmaps, and practice mock interviews.
        </p>
    </div>
    """, unsafe_allow_html=True)

    # Call to action buttons
    cta_col1, cta_col2, cta_col3 = st.columns([2, 2, 4])
    with cta_col1:
        if st.button("🚀 Get Started Free", key="hero_start_btn"):
            st.session_state.page = "auth"
            st.rerun()
    with cta_col2:
        if st.button("📄 Explore Features", key="hero_features_btn"):
            st.session_state.page = "auth"
            st.rerun()

    st.write("")
    st.write("")

    # 4 Core Value Pillars
    st.markdown("<h3 style='text-align: center; margin-bottom: 25px;'>Why Freshers Choose Elevora</h3>", unsafe_allow_html=True)
    
    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.markdown("""
        <div class='elevora-card' style='height: 240px;'>
            <div style='font-size: 28px; margin-bottom: 10px;'>📑</div>
            <h4 style='font-size: 18px; margin-bottom: 8px;'>Smart Resume Builder</h4>
            <p style='font-size: 14px; color: #64748B; line-height: 1.5;'>
                Create professional, ATS-formatted resumes with live PDF export and standard LaTeX generation.
            </p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class='elevora-card' style='height: 240px;'>
            <div style='font-size: 28px; margin-bottom: 10px;'>🎯</div>
            <h4 style='font-size: 18px; margin-bottom: 8px;'>ATS Analyzer & Score</h4>
            <p style='font-size: 14px; color: #64748B; line-height: 1.5;'>
                Upload your PDF or DOCX resume to get an explainable 0–100 score, detect keywords, and fix weak bullets.
            </p>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div class='elevora-card' style='height: 240px;'>
            <div style='font-size: 28px; margin-bottom: 10px;'>🗺️</div>
            <h4 style='font-size: 18px; margin-bottom: 8px;'>Skill Gap Roadmaps</h4>
            <p style='font-size: 14px; color: #64748B; line-height: 1.5;'>
                Compare your profile with real job descriptions and receive personalized step-by-step learning paths.
            </p>
        </div>
        """, unsafe_allow_html=True)

    with col4:
        st.markdown("""
        <div class='elevora-card' style='height: 240px;'>
            <div style='font-size: 28px; margin-bottom: 10px;'>🎙️</div>
            <h4 style='font-size: 18px; margin-bottom: 8px;'>Mock Interview Prep</h4>
            <p style='font-size: 14px; color: #64748B; line-height: 1.5;'>
                Practice role-specific technical and STAR behavioral questions with instant feedback and ratings.
            </p>
        </div>
        """, unsafe_allow_html=True)

    st.write("")
    st.write("")

    # Student Friendly Workflow Banner
    st.markdown("""
    <div class='elevora-card' style='background: #FFFFFF; border-left: 6px solid #356AE6; padding: 25px;'>
        <h3 style='margin-bottom: 10px;'>Simple 4-Step Career Launch Workflow</h3>
        <div style='display: grid; grid-template-columns: repeat(auto-fit, minmax(220px, 1fr)); gap: 15px; margin-top: 15px;'>
            <div>
                <strong>1. Build or Upload</strong>
                <p style='font-size: 13px; color: #64748B;'>Create a clean ATS resume in minutes or upload your existing document.</p>
            </div>
            <div>
                <strong>2. Paste Target Job</strong>
                <p style='font-size: 13px; color: #64748B;'>See exactly which mandatory and preferred skills employers look for.</p>
            </div>
            <div>
                <strong>3. Bridge the Gap</strong>
                <p style='font-size: 13px; color: #64748B;'>Follow curated free tutorials and project blueprints to build real proof.</p>
            </div>
            <div>
                <strong>4. Ace the Interview</strong>
                <p style='font-size: 13px; color: #64748B;'>Simulate technical & HR rounds to communicate your achievements with confidence.</p>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.write("")
    st.markdown("<p style='text-align: center; color: #64748B; font-size: 13px;'>ELEVORA &bull; Empowering the Next Generation of Tech Professionals</p>", unsafe_allow_html=True)
