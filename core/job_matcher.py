"""
ELEVORA - Job Description & Skill Gap Analyzer
Extracts required competencies from Job Descriptions, compares them against
the candidate's resume, computes match percentages, and prioritizes missing skills.
"""

import re
from typing import Dict, List, Any, Set
from core.skills_data import SKILLS_TAXONOMY, normalize_skill

def extract_job_skills(job_text: str) -> Dict[str, Any]:
    """
    Scans a job description text and identifies technical tools, languages,
    frameworks, and soft skills required by the employer.
    """
    lower_text = job_text.lower()
    found_skills = set()
    mandatory_skills = set()
    preferred_skills = set()

    for skill_name, info in SKILLS_TAXONOMY.items():
        pattern = rf"\b{re.escape(skill_name)}\b"
        if re.search(pattern, lower_text):
            found_skills.add(skill_name)
            
            # Check context for mandatory vs preferred
            pos = lower_text.find(skill_name)
            snippet = lower_text[max(0, pos-80):min(len(lower_text), pos+80)]
            
            if any(w in snippet for w in ["required", "must have", "mandatory", "essential", "minimum", "proficiency in"]):
                mandatory_skills.add(skill_name)
            elif any(w in snippet for w in ["plus", "preferred", "nice to have", "bonus", "familiarity with"]):
                preferred_skills.add(skill_name)
            else:
                # Default based on taxonomy level
                if info.get("level") == "Core":
                    mandatory_skills.add(skill_name)
                else:
                    preferred_skills.add(skill_name)

    # Experience level check
    exp_match = re.search(r"(\d+)\+?\s*(?:to\s*(\d+))?\s*years?(?:\s*of)?\s*experience", lower_text)
    exp_required = exp_match.group(0) if exp_match else "Fresher / Entry Level (0-2 years)"

    # Degree check
    degree = "Bachelor's degree in CS, IT, or related engineering field"
    if "master" in lower_text:
        degree = "Master's or Bachelor's in CS / Data Science"

    return {
        "all_skills": sorted(list(found_skills)),
        "mandatory_skills": sorted(list(mandatory_skills)),
        "preferred_skills": sorted(list(preferred_skills)),
        "experience_required": exp_required,
        "education_required": degree
    }

def calculate_skill_gap(candidate_skills: List[str], job_skills: Dict[str, Any]) -> Dict[str, Any]:
    """
    Compares candidate's skills with job requirements and calculates match percentage.
    """
    candidate_set = {normalize_skill(s) for s in candidate_skills}
    all_job_skills = {normalize_skill(s) for s in job_skills.get("all_skills", [])}
    mandatory_job_skills = {normalize_skill(s) for s in job_skills.get("mandatory_skills", [])}
    preferred_job_skills = {normalize_skill(s) for s in job_skills.get("preferred_skills", [])}

    if not all_job_skills:
        # Default fallback if job text didn't list specific skills
        all_job_skills = {"python", "sql", "git", "problem solving", "communication"}
        mandatory_job_skills = {"python", "sql"}
        preferred_job_skills = {"git", "problem solving", "communication"}

    matching_skills = sorted(list(candidate_set.intersection(all_job_skills)))
    missing_skills = sorted(list(all_job_skills.difference(candidate_set)))

    # Calculate match percentage
    # Mandatory skills weigh 70%, preferred skills weigh 30%
    mandatory_match_count = len(candidate_set.intersection(mandatory_job_skills))
    mandatory_total = max(1, len(mandatory_job_skills))
    
    preferred_match_count = len(candidate_set.intersection(preferred_job_skills))
    preferred_total = max(1, len(preferred_job_skills))

    mandatory_score = (mandatory_match_count / mandatory_total) * 70
    preferred_score = (preferred_match_count / preferred_total) * 30
    overall_match = int(round(mandatory_score + preferred_score))
    overall_match = max(5, min(100, overall_match))

    # Priority ranking for missing skills
    priority_breakdown = {
        "high": [],     # Mandatory Core skills missing
        "medium": [],   # Mandatory Advanced or Preferred Core
        "low": []       # Optional / nice-to-have
    }

    for skill in missing_skills:
        info = SKILLS_TAXONOMY.get(skill, {})
        is_mandatory = skill in mandatory_job_skills
        level = info.get("level", "Core")

        if is_mandatory and level == "Core":
            priority_breakdown["high"].append(skill)
        elif is_mandatory or level == "Core":
            priority_breakdown["medium"].append(skill)
        else:
            priority_breakdown["low"].append(skill)

    # Explanation formula
    explanation = (
        f"Match Score is calculated as: 70% weighted on Mandatory Skills ({mandatory_match_count}/{mandatory_total} matched) "
        f"+ 30% weighted on Preferred Skills ({preferred_match_count}/{preferred_total} matched). "
        f"Total Match: {overall_match}%."
    )

    return {
        "match_percentage": overall_match,
        "matching_skills": matching_skills,
        "missing_skills": missing_skills,
        "priority_breakdown": priority_breakdown,
        "mandatory_matched": f"{mandatory_match_count}/{mandatory_total}",
        "preferred_matched": f"{preferred_match_count}/{preferred_total}",
        "score_explanation": explanation
    }
