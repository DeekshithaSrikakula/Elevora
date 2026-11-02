"""
ELEVORA - Professional Career Intelligence Platform
Full-Stack Web Application (FastAPI + Modern SaaS Frontend)

Run command:
    python main.py
Or:
    uvicorn main:app --reload --port 8000
"""

import os
import json
from typing import Dict, Any, List, Optional
from fastapi import FastAPI, HTTPException, UploadFile, File, Form, Depends, Header, Response
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse, JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from core.database import (
    init_db,
    get_connection,
    get_user_by_username_or_email,
    get_profile,
    update_profile,
    save_resume,
    get_user_resumes,
    delete_resume,
    save_analysis,
    get_user_analyses,
    save_job,
    get_user_jobs,
    save_skill_gap,
    get_user_skill_gaps,
    save_roadmap,
    get_user_roadmaps,
    update_roadmap_milestone,
    save_interview,
    get_user_interviews
)
from core.auth import register_user, authenticate_user
from core.skills_data import SKILLS_TAXONOMY
from core.resume_parser import parse_resume_file
from core.ats_analyzer import analyze_resume_ats
from core.job_matcher import extract_job_skills, calculate_skill_gap
from core.pdf_generator import generate_pdf_resume, generate_latex_resume
from core.roadmap_engine import generate_skill_roadmap
from core.interview_engine import (
    get_roles_list,
    get_questions_for_role,
    evaluate_interview_answer,
    INTERVIEW_QUESTIONS
)

# Initialize Database
init_db()

app = FastAPI(
    title="ELEVORA Career Development Platform",
    description="Intelligent Resume Building, ATS Scoring, Job Matching, Skill Gap Analysis & Mock Interviews",
    version="2.0.0"
)

# CORS configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Static files directory
STATIC_DIR = os.path.join(os.path.dirname(__file__), "static")
os.makedirs(STATIC_DIR, exist_ok=True)
app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")

# ----------------- Auth Dependency -----------------

def get_current_user_id(authorization: Optional[str] = Header(None)) -> int:
    """Simple session bearer authentication for demo and local usage."""
    if not authorization:
        # Default demo user if header omitted for easy exploration
        return 1
    try:
        parts = authorization.split()
        if len(parts) == 2 and parts[0].lower() == "bearer":
            return int(parts[1])
        return int(authorization)
    except Exception:
        return 1

# ----------------- Pydantic Models -----------------

class RegisterRequest(BaseModel):
    username: str
    email: str
    password: str

class LoginRequest(BaseModel):
    identifier: str
    password: str

class ProfileUpdateRequest(BaseModel):
    full_name: str
    phone: str
    target_role: str
    experience_level: str
    bio: str
    skills: str

class ResumeSaveRequest(BaseModel):
    title: str
    template_name: str = "Modern ATS Clean"
    resume_data: Dict[str, Any]

class JobMatchRequest(BaseModel):
    job_title: str
    company: str = "Target Employer"
    job_text: str
    candidate_skills: List[str]

class RoadmapCreateRequest(BaseModel):
    skill_name: str

class MilestoneUpdateRequest(BaseModel):
    milestones: List[Dict[str, Any]]

class InterviewEvalRequest(BaseModel):
    role: str
    category: str
    question_id: str
    question: str
    user_answer: str

# ----------------- Root / Frontend Route -----------------

@app.get("/")
def serve_index():
    index_path = os.path.join(STATIC_DIR, "index.html")
    if os.path.exists(index_path):
        return FileResponse(index_path)
    return {"message": "ELEVORA API is running. Visit /docs for Swagger API documentation."}

# ----------------- Authentication Routes -----------------

@app.post("/api/auth/register")
def api_register(req: RegisterRequest):
    success, msg, user_data = register_user(req.username, req.email, req.password)
    if not success:
        raise HTTPException(status_code=400, detail=msg)
    return {"success": True, "message": msg, "user": user_data, "token": str(user_data["id"])}

@app.post("/api/auth/login")
def api_login(req: LoginRequest):
    success, msg, user_data = authenticate_user(req.identifier, req.password)
    if not success:
        raise HTTPException(status_code=401, detail=msg)
    return {"success": True, "message": msg, "user": user_data, "token": str(user_data["id"])}

@app.get("/api/auth/me")
def api_me(user_id: int = Depends(get_current_user_id)):
    profile = get_profile(user_id)
    if not profile:
        return {"user_id": user_id, "username": "Candidate", "target_role": "Software Engineer"}
    return profile

# ----------------- Profile Routes -----------------

@app.get("/api/profile")
def api_get_profile(user_id: int = Depends(get_current_user_id)):
    profile = get_profile(user_id) or {}
    return profile

@app.put("/api/profile")
def api_update_profile(req: ProfileUpdateRequest, user_id: int = Depends(get_current_user_id)):
    update_profile(
        user_id,
        req.full_name,
        req.phone,
        req.target_role,
        req.experience_level,
        req.bio,
        req.skills
    )
    return {"success": True, "message": "Profile updated successfully."}

# ----------------- Dashboard Stats Route -----------------

@app.get("/api/dashboard/stats")
def api_dashboard_stats(user_id: int = Depends(get_current_user_id)):
    profile = get_profile(user_id) or {}
    resumes = get_user_resumes(user_id)
    analyses = get_user_analyses(user_id, limit=1)
    skill_gaps = get_user_skill_gaps(user_id, limit=1)
    roadmaps = get_user_roadmaps(user_id)
    interviews = get_user_interviews(user_id, limit=5)

    latest_ats_score = analyses[0]["overall_score"] if analyses else None
    latest_job_match = skill_gaps[0]["match_score"] if skill_gaps else None
    completed_roadmaps = sum(1 for r in roadmaps if r.get("status") == "Mastered")
    total_roadmaps = len(roadmaps)

    # Readiness forecast index
    interview_avg = int(sum(i["score"] for i in interviews) / max(1, len(interviews))) if interviews else 40
    ats_c = (latest_ats_score or 50) * 0.4
    job_c = (latest_job_match or 45) * 0.4
    int_c = interview_avg * 0.2
    readiness_index = int(ats_c + job_c + int_c)

    return {
        "user_name": profile.get("full_name", "Candidate"),
        "target_role": profile.get("target_role", "Software Engineer"),
        "total_resumes": len(resumes),
        "latest_ats_score": latest_ats_score,
        "latest_job_match": latest_job_match,
        "completed_roadmaps": completed_roadmaps,
        "total_roadmaps": total_roadmaps,
        "readiness_index": readiness_index,
        "recent_resumes": resumes[:4],
        "active_roadmaps": roadmaps[:4]
    }

# ----------------- Resume Builder Routes -----------------

@app.post("/api/resumes")
def api_save_resume(req: ResumeSaveRequest, user_id: int = Depends(get_current_user_id)):
    rid = save_resume(user_id, req.title, req.template_name, req.resume_data)
    return {"success": True, "resume_id": rid, "message": f"Resume '{req.title}' saved."}

@app.get("/api/resumes")
def api_get_resumes(user_id: int = Depends(get_current_user_id)):
    resumes = get_user_resumes(user_id)
    # Parse data_json for each
    for r in resumes:
        try:
            r["data"] = json.loads(r["data_json"])
        except Exception:
            r["data"] = {}
    return resumes

@app.delete("/api/resumes/{resume_id}")
def api_delete_resume(resume_id: int, user_id: int = Depends(get_current_user_id)):
    delete_resume(user_id, resume_id)
    return {"success": True, "message": "Resume deleted successfully."}

@app.post("/api/resumes/export-pdf")
def api_export_pdf(req: ResumeSaveRequest):
    try:
        pdf_bytes = generate_pdf_resume(req.resume_data, template_name=req.template_name)
        filename = f"{req.resume_data.get('personal', {}).get('full_name', 'Resume').replace(' ', '_')}.pdf"
        return Response(
            content=pdf_bytes,
            media_type="application/pdf",
            headers={"Content-Disposition": f"attachment; filename={filename}"}
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"PDF generation failed: {str(e)}")

@app.post("/api/resumes/export-latex")
def api_export_latex(req: ResumeSaveRequest):
    latex_code = generate_latex_resume(req.resume_data)
    return {"latex_code": latex_code}

# ----------------- Resume Analyzer Routes -----------------

@app.post("/api/resume/analyze-file")
async def api_analyze_file(file: UploadFile = File(...), user_id: int = Depends(get_current_user_id)):
    try:
        parsed_result = parse_resume_file(file)
        analysis = analyze_resume_ats(parsed_result)

        aid = save_analysis(
            user_id,
            parsed_result.get("filename", file.filename),
            analysis["overall_score"],
            analysis["detected_skills"],
            analysis["missing_sections"],
            analysis["weak_bullet_issues"],
            analysis["suggestions"]
        )
        analysis["analysis_id"] = aid
        analysis["filename"] = file.filename
        return analysis
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to analyze resume: {str(e)}")

@app.post("/api/resume/analyze-saved/{resume_id}")
def api_analyze_saved(resume_id: int, user_id: int = Depends(get_current_user_id)):
    resumes = get_user_resumes(user_id)
    target = next((r for r in resumes if r["id"] == resume_id), None)
    if not target:
        raise HTTPException(status_code=404, detail="Resume not found.")

    data = json.loads(target["data_json"])
    raw_text = f"{data.get('summary', '')}\n"
    for k, v in data.get("skills", {}).items():
        raw_text += f"{k}: {v}\n"
    for edu in data.get("education", []):
        raw_text += f"Education: {edu.get('degree', '')} at {edu.get('institution', '')}\n"
    for proj in data.get("projects", []):
        raw_text += f"Project: {proj.get('title', '')} - {proj.get('bullets', '')}\n"
    for exp in data.get("experience", []):
        raw_text += f"Experience: {exp.get('role', '')} at {exp.get('company', '')} - {exp.get('bullets', '')}\n"

    parsed_result = {
        "filename": target["title"],
        "raw_text": raw_text,
        "contact_info": data.get("personal", {}),
        "sections": {"summary": True, "skills": True, "education": True, "projects": True, "experience": True},
        "bullet_points": []
    }
    analysis = analyze_resume_ats(parsed_result)
    save_analysis(
        user_id,
        target["title"],
        analysis["overall_score"],
        analysis["detected_skills"],
        analysis["missing_sections"],
        analysis["weak_bullet_issues"],
        analysis["suggestions"]
    )
    return analysis

# ----------------- Job Matching & Skill Gap Routes -----------------

@app.post("/api/job/match")
def api_job_match(req: JobMatchRequest, user_id: int = Depends(get_current_user_id)):
    if not req.job_text.strip():
        raise HTTPException(status_code=400, detail="Job description text is required.")

    extracted_job = extract_job_skills(req.job_text)
    gap_results = calculate_skill_gap(req.candidate_skills, extracted_job)

    jid = save_job(user_id, req.job_title, req.company, req.job_text, extracted_job["all_skills"])
    gid = save_skill_gap(
        user_id,
        jid,
        req.job_title,
        gap_results["match_percentage"],
        gap_results["matching_skills"],
        gap_results["missing_skills"]
    )

    return {
        "job_id": jid,
        "gap_id": gid,
        "job_title": req.job_title,
        "company": req.company,
        "match_percentage": gap_results["match_percentage"],
        "matching_skills": gap_results["matching_skills"],
        "missing_skills": gap_results["missing_skills"],
        "priority_breakdown": gap_results["priority_breakdown"],
        "score_explanation": gap_results["score_explanation"],
        "experience_required": extracted_job["experience_required"],
        "education_required": extracted_job["education_required"]
    }

# ----------------- Learning Roadmap Routes -----------------

@app.get("/api/roadmaps")
def api_get_roadmaps(user_id: int = Depends(get_current_user_id)):
    roadmaps = get_user_roadmaps(user_id)
    for rm in roadmaps:
        try:
            rm["milestones"] = json.loads(rm["milestones_json"])
        except Exception:
            rm["milestones"] = []
    return roadmaps

@app.post("/api/roadmaps/generate")
def api_generate_roadmap(req: RoadmapCreateRequest, user_id: int = Depends(get_current_user_id)):
    roadmap_data = generate_skill_roadmap(req.skill_name)
    rm_id = save_roadmap(user_id, roadmap_data["skill_name"], roadmap_data["milestones"])
    roadmap_data["id"] = rm_id
    roadmap_data["status"] = "In Progress"
    return roadmap_data

@app.put("/api/roadmaps/{roadmap_id}/milestones")
def api_update_milestones(roadmap_id: int, req: MilestoneUpdateRequest, user_id: int = Depends(get_current_user_id)):
    update_roadmap_milestone(roadmap_id, user_id, req.milestones)
    return {"success": True, "message": "Milestones updated."}

@app.get("/api/skills/taxonomy")
def api_get_skills_taxonomy():
    return SKILLS_TAXONOMY

# ----------------- Mock Interview Preparation Routes -----------------

@app.get("/api/interviews/roles")
def api_get_interview_roles():
    return get_roles_list()

@app.get("/api/interviews/questions")
def api_get_interview_questions(role: str):
    return get_questions_for_role(role)

@app.post("/api/interviews/evaluate")
def api_evaluate_interview(req: InterviewEvalRequest, user_id: int = Depends(get_current_user_id)):
    # Find question object in bank
    role_questions = get_questions_for_role(req.role)
    q_obj = next((q for q in role_questions if q.get("id") == req.question_id or q.get("question") == req.question), None)
    if not q_obj:
        q_obj = {
            "id": req.question_id,
            "category": req.category,
            "question": req.question,
            "keywords": ["problem", "solution", "engineering", "impact", "result"],
            "model_answer": "Structure your answer using the STAR format with concrete outcomes."
        }

    eval_result = evaluate_interview_answer(q_obj, req.user_answer)
    save_interview(
        user_id,
        req.role,
        req.category,
        req.question,
        req.user_answer,
        eval_result["score"],
        eval_result["feedback"]
    )
    return eval_result

@app.get("/api/interviews/history")
def api_get_interview_history(user_id: int = Depends(get_current_user_id)):
    return get_user_interviews(user_id, limit=20)

# ----------------- Main Launcher -----------------

if __name__ == "__main__":
    import uvicorn
    print("\n" + "="*60)
    print("  🚀 ELEVORA CAREER DEVELOPMENT PLATFORM")
    print("  Tagline: Your Skills. Your Growth. Your Future.")
    print("  Running on: http://localhost:8000")
    print("  Interactive API Docs: http://localhost:8000/docs")
    print("="*60 + "\n")
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
