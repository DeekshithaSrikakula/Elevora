"""
ELEVORA - Authentication View
Clean, secure Login & Sign Up interface with validation and state routing.
"""

import streamlit as st
from core.auth import authenticate_user, register_user

def show():
    if "auth_mode" not in st.session_state:
        st.session_state.auth_mode = "login"

    # Back to home button
    top_col1, top_col2 = st.columns([1, 8])
    with top_col1:
        if st.button("&larr; Home", key="back_home_btn"):
            st.session_state.page = "landing"
            st.rerun()

    st.write("")

    # Centered authentication container
    col_l, col_center, col_r = st.columns([1, 2, 1])

    with col_center:
        st.markdown("""
        <div style='text-align: center; margin-bottom: 20px;'>
            <div style='background: #356AE6; width: 44px; height: 44px; border-radius: 12px; display: inline-flex; align-items: center; justify-content: center; color: white; font-weight: 800; font-size: 24px; margin-bottom: 10px;'>E</div>
            <h2 style='margin-bottom: 4px;'>Welcome to ELEVORA</h2>
            <p style='color: #64748B; font-size: 14px;'>Your Skills. Your Growth. Your Future.</p>
        </div>
        """, unsafe_allow_html=True)

        mode_tab1, mode_tab2 = st.tabs(["Sign In", "Create Account"])

        # ----------------- SIGN IN TAB -----------------
        with mode_tab1:
            st.write("")
            with st.form("login_form"):
                identifier = st.text_input("Username or Email", placeholder="e.g. alex@example.com or alex")
                password = st.text_input("Password", type="password", placeholder="Enter your password")
                submit_login = st.form_submit_button("Sign In to Elevora")

                if submit_login:
                    if not identifier or not password:
                        st.error("Please provide both your username/email and password.")
                    else:
                        success, message, user_info = authenticate_user(identifier, password)
                        if success:
                            st.session_state.user = user_info
                            st.session_state.page = "dashboard"
                            st.success(message)
                            st.rerun()
                        else:
                            st.error(message)

        # ----------------- CREATE ACCOUNT TAB -----------------
        with mode_tab2:
            st.write("")
            with st.form("signup_form"):
                new_username = st.text_input("Choose Username", placeholder="e.g. dev_alex")
                new_email = st.text_input("Email Address", placeholder="e.g. alex@example.com")
                new_password = st.text_input("Password (min 6 characters)", type="password")
                confirm_password = st.text_input("Confirm Password", type="password")
                submit_signup = st.form_submit_button("Create Free Account")

                if submit_signup:
                    if new_password != confirm_password:
                        st.error("Passwords do not match. Please re-type.")
                    else:
                        success, message, user_info = register_user(new_username, new_email, new_password)
                        if success:
                            st.session_state.user = user_info
                            st.session_state.page = "dashboard"
                            st.success(message)
                            st.rerun()
                        else:
                            st.error(message)

        st.write("")
        st.markdown("""
        <div style='text-align: center; color: #94A3B8; font-size: 12px; margin-top: 15px;'>
            Protected by secure SHA-256 salted hashing. Your data stays private.
        </div>
        """, unsafe_allow_html=True)
