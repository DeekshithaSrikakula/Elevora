"""
ELEVORA - My Profile & Career Settings View
Manage personal career targets, profile information, and saved resumes.
"""

import streamlit as st
import json
from core.database import (
    get_profile,
    update_profile,
    get_user_resumes,
    delete_resume
)
from core.pdf_generator import generate_pdf_resume

def show():
    user = st.session_state.user
    user_id = user["id"]
    profile = get_profile(user_id) or {}

    st.markdown("""
    <div class='module-header'>
        <h2>👤 My Profile & Career Settings</h2>
        <p>Keep your career goals, target roles, and resume library organized in one central hub.</p>
    </div>
    """, unsafe_allow_html=True)

    tab_profile, tab_resumes = st.tabs(["Personal Profile & Goals", "My Saved Resumes"])

    with tab_profile:
        with st.form("profile_form"):
            st.subheader("Candidate Information")
            col1, col2 = st.columns(2)
            with col1:
                name_val = st.text_input("Full Name", value=profile.get("full_name") or user["username"].title())
                phone_val = st.text_input("Phone Number", value=profile.get("phone", ""))
                target_val = st.selectbox(
                    "Target Job Goal:",
                    [
                        "Software Engineer (Python/General)",
                        "Full Stack Web Developer",
                        "Frontend Developer",
                        "Backend Developer",
                        "Data Scientist / AI Engineer",
                        "DevOps / Cloud Engineer"
                    ],
                    index=0
                )
            with col2:
                email_val = st.text_input("Account Email", value=user.get("email", ""), disabled=True)
                exp_val = st.selectbox(
                    "Experience Level:",
                    ["Student / Final Year", "Fresh Graduate (0-1 year)", "Junior Engineer (1-2 years)"]
                )
                skills_val = st.text_input("Primary Skills (comma separated)", value=profile.get("skills", "Python, SQL, React, Git"))

            bio_val = st.text_area("Short Bio / Career Statement", value=profile.get("bio", "Eager computer science graduate focused on building scalable software applications."), height=100)

            save_btn = st.form_submit_button("Save Profile Settings")
            if save_btn:
                update_profile(user_id, name_val, phone_val, target_val, exp_val, bio_val, skills_val)
                st.success("Profile updated successfully!")
                st.rerun()

    with tab_resumes:
        st.subheader("Saved Resume Documents")
        resumes = get_user_resumes(user_id)

        if resumes:
            for r in resumes:
                with st.expander(f"📄 {r['title']} (Template: {r['template_name']}) &bull; {r['created_at'][:10]}"):
                    data = json.loads(r["data_json"])
                    st.write(f"**Name:** {data.get('personal', {}).get('full_name', '')}")
                    st.write(f"**Email:** {data.get('personal', {}).get('email', '')}")
                    st.write(f"**Summary:** {data.get('summary', '')[:180]}...")

                    c_dl, c_del = st.columns([2, 8])
                    with c_dl:
                        try:
                            pdf_bytes = generate_pdf_resume(data)
                            st.download_button(
                                "⬇️ Download PDF",
                                pdf_bytes,
                                file_name=f"{r['title'].replace(' ', '_')}.pdf",
                                mime="application/pdf",
                                key=f"dl_saved_res_{r['id']}"
                            )
                        except Exception as e:
                            st.error(f"Error generating PDF: {e}")
                    with c_del:
                        if st.button("🗑️ Delete Resume", key=f"del_res_{r['id']}"):
                            delete_resume(user_id, r["id"])
                            st.success(f"Resume '{r['title']}' deleted.")
                            st.rerun()
        else:
            st.info("No saved resumes in your library yet. Use the Resume Builder to draft and save one.")
