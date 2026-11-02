"""
Verification Test Script for ELEVORA Core Engines
"""

from core.database import init_db, get_user_by_username_or_email
from core.auth import register_user, authenticate_user
from core.skills_data import SKILLS_TAXONOMY
from core.ats_analyzer import analyze_resume_ats
from core.job_matcher import extract_job_skills, calculate_skill_gap
from core.pdf_generator import generate_pdf_resume, generate_latex_resume
from core.roadmap_engine import generate_skill_roadmap
from core.interview_engine import get_questions_for_role, evaluate_interview_answer

def run_tests():
    print("1. Initializing DB...")
    init_db()

    print("2. Testing User Registration & Authentication...")
    success, msg, user = register_user("testuser", "test@elevora.com", "securePassword123")
    if not success and "already taken" in msg:
        success, msg, user = authenticate_user("testuser", "securePassword123")
    assert success, f"Auth failed: {msg}"
    print("   -> Auth passed!")

    print("3. Testing PDF Generation...")
    sample_resume = {
        "personal": {"full_name": "Test Student", "email": "test@elevora.com", "phone": "1234567890"},
        "summary": "CS Graduate seeking software engineering role.",
        "skills": {"Languages": "Python, SQL, React"},
        "education": [{"degree": "B.Tech CS", "institution": "Tech Univ", "year": "2026", "score": "8.5 CGPA"}],
        "projects": [{"title": "Web App", "tech_stack": "Python, SQLite", "bullets": "Built web app with 99% uptime."}],
        "experience": []
    }
    pdf_bytes = generate_pdf_resume(sample_resume)
    assert len(pdf_bytes) > 1000, "PDF bytes too small!"
    print(f"   -> PDF generated successfully! ({len(pdf_bytes)} bytes)")

    print("4. Testing LaTeX Generation...")
    latex_code = generate_latex_resume(sample_resume)
    assert "\\begin{document}" in latex_code, "LaTeX missing document start!"
    print("   -> LaTeX code generated successfully!")

    print("5. Testing ATS Analyzer...")
    parsed = {
        "raw_text": "Test Student. Python, SQL, Git, React. Education: B.Tech CS at Tech Univ. Projects: Built web app with 99% uptime. Managed database.",
        "contact_info": {"email": "test@elevora.com", "phone": "1234567890"},
        "sections": {"skills": True, "education": True, "projects": True, "summary": True},
        "bullet_points": ["Built web app with 99% uptime."]
    }
    ats_score = analyze_resume_ats(parsed)
    assert 0 <= ats_score["overall_score"] <= 100, "ATS score out of range!"
    print(f"   -> ATS Analyzer passed! Score: {ats_score['overall_score']}/100, Tier: {ats_score['tier']}")

    print("6. Testing Job Matcher & Skill Gap...")
    job_text = "Looking for a Python Developer with experience in FastAPI, PostgreSQL, Git, Docker, and REST APIs."
    extracted = extract_job_skills(job_text)
    gap = calculate_skill_gap(["python", "git", "sql"], extracted)
    assert "match_percentage" in gap, "Gap match missing percentage!"
    print(f"   -> Job Match passed! Match: {gap['match_percentage']}%, Matching: {gap['matching_skills']}, Missing: {gap['missing_skills']}")

    print("7. Testing Learning Roadmap Generator...")
    roadmap = generate_skill_roadmap("docker")
    assert len(roadmap["milestones"]) == 3, "Roadmap should have 3 phases!"
    print(f"   -> Roadmap generated passed for {roadmap['skill_name']} with {len(roadmap['milestones'])} milestones!")

    print("8. Testing Interview Evaluator...")
    q = get_questions_for_role("Software Engineer (Python/General)")[0]
    eval_res = evaluate_interview_answer(q, "Mutable objects like lists can be modified in place. Immutable objects like tuples and strings cannot be changed after creation.")
    assert "score" in eval_res, "Evaluation result missing score!"
    print(f"   -> Interview evaluation passed! Score: {eval_res['score']}/100, Feedback: {eval_res['feedback'][:60]}...")

    print("\n[SUCCESS] ALL ELEVORA ENGINE TESTS PASSED PERFECTLY!")

if __name__ == "__main__":
    run_tests()
