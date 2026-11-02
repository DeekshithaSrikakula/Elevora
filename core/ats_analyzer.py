"""
ELEVORA - ATS Analyzer Module
Calculates an explainable, transparent ATS score (0-100) based on:
1. Section Completeness (25%)
2. Contact & Identity Information (15%)
3. Skills Density & Variety (30%)
4. Action Verbs & Quantifiable Metrics (30%)
Provides actionable, student-friendly improvement suggestions.
"""

import re
from typing import Dict, List, Any
from core.skills_data import SKILLS_TAXONOMY, normalize_skill

# Strong action verbs for freshers & software engineering
STRONG_ACTION_VERBS = [
    "accelerated", "achieved", "analyzed", "architected", "automated",
    "built", "collaborated", "compiled", "configured", "constructed",
    "created", "debugged", "deployed", "designed", "developed",
    "engineered", "enhanced", "established", "executed", "expanded",
    "formulated", "generated", "implemented", "improved", "increased",
    "integrated", "launched", "maximized", "minimized", "modeled",
    "modernized", "optimized", "orchestrated", "refactored", "resolved",
    "restructured", "scaled", "secured", "streamlined", "transformed"
]

# Weak, passive expressions to avoid
WEAK_PHRASES = [
    "responsible for", "duties included", "helped with", "assisted in",
    "worked on", "handled tasks", "participated in", "familiar with"
]

def analyze_resume_ats(parsed_resume: Dict[str, Any]) -> Dict[str, Any]:
    """
    Performs full ATS evaluation and returns an explainable scorecard.
    """
    raw_text = parsed_resume.get("raw_text", "")
    lower_text = raw_text.lower()
    contact = parsed_resume.get("contact_info", {})
    sections = parsed_resume.get("sections", {})
    bullet_points = parsed_resume.get("bullet_points", [])

    suggestions = []
    category_scores = {}

    # ---------------- 1. Section Completeness (Max: 25 pts) ----------------
    section_score = 0
    missing_sections = []

    essential_sections = [
        ("skills", 7, "Skills"),
        ("projects", 7, "Projects"),
        ("education", 6, "Education"),
        ("experience", 3, "Experience / Internships"),
        ("summary", 2, "Professional Summary / Objective")
    ]

    for key, weight, label in essential_sections:
        is_present = sections.get(key, False)
        # For freshers & students: technical projects fulfill the practical experience requirement
        if key == "experience" and not is_present and sections.get("projects", False):
            is_present = True
            section_score += weight
        elif is_present:
            section_score += weight
        else:
            missing_sections.append(label)
            suggestions.append(f"Missing Section: Add a clear '{label}' heading to help ATS parsers categorize your background.")

    category_scores["sections"] = {
        "score": section_score,
        "max": 25,
        "label": "Structure & Sections",
        "description": "Essential resume headers (Skills, Education, Projects, Experience)"
    }

    # ---------------- 2. Contact & Professional Links (Max: 15 pts) ----------------
    contact_score = 0
    if contact.get("email"):
        contact_score += 5
    else:
        suggestions.append("Missing Email: Ensure your professional email is clearly placed at the top.")

    if contact.get("phone"):
        contact_score += 4
    else:
        suggestions.append("Missing Phone: Add a valid contact phone number with country/area code.")

    if contact.get("linkedin"):
        contact_score += 3
    else:
        suggestions.append("Profile Link: Add your LinkedIn profile URL to boost credibility.")

    if contact.get("github") or contact.get("portfolio"):
        contact_score += 3
    else:
        suggestions.append("Portfolio/GitHub: Add your GitHub profile or project portfolio link.")

    category_scores["contact"] = {
        "score": contact_score,
        "max": 15,
        "label": "Contact & Links",
        "description": "Professional contact channels and portfolio links"
    }

    # ---------------- 3. Skills Density & Categorization (Max: 30 pts) ----------------
    detected_skills = []
    
    # Check all taxonomy skills
    for skill_name in SKILLS_TAXONOMY.keys():
        pattern = rf"\b{re.escape(skill_name)}\b"
        if re.search(pattern, lower_text):
            detected_skills.append(skill_name)

    num_skills = len(detected_skills)
    if num_skills >= 10:
        skills_score = 30
    elif num_skills >= 7:
        skills_score = 24
    elif num_skills >= 5:
        skills_score = 18
    elif num_skills >= 3:
        skills_score = 12
    elif num_skills >= 1:
        skills_score = 6
    else:
        skills_score = 0
        suggestions.append("Keyword Deficit: Very few technical skills detected. Explicitly list tools, languages, and frameworks.")

    if num_skills < 6:
        suggestions.append(f"Expand Skills: Only {num_skills} skills found. Aim for 8-12 relevant technical competencies.")

    category_scores["skills"] = {
        "score": skills_score,
        "max": 30,
        "label": "Skills & Keywords",
        "description": "Coverage of industry-standard tools, languages, and competencies"
    }

    # ---------------- 4. Bullet Points & Action Verbs (Max: 30 pts) ----------------
    action_verb_count = 0
    weak_bullet_issues = []
    metric_count = 0

    # Check for strong action verbs
    for verb in STRONG_ACTION_VERBS:
        if re.search(rf"\b{verb}\b", lower_text):
            action_verb_count += 1

    # Check for weak passive phrases
    for phrase in WEAK_PHRASES:
        if phrase in lower_text:
            weak_bullet_issues.append(f"Avoid passive phrase '{phrase}'. Start bullets with strong action verbs like 'Engineered', 'Optimized', or 'Implemented'.")

    # Check for numbers/metrics (%, numbers, currency, multipliers)
    metric_matches = re.findall(r"\b(\d+[\%kK\+]?|\$\d+|\d+\s*(?:users|clients|records|requests|hours|seconds|ms))\b", raw_text)
    metric_count = len(metric_matches)

    verb_score = min(15, action_verb_count * 3)
    metric_score = min(15, metric_count * 3)
    bullet_score = verb_score + metric_score

    if action_verb_count < 3:
        suggestions.append("Action Verbs: Use strong action verbs (e.g., 'Engineered', 'Architected', 'Implemented') at the start of project bullets.")

    if metric_count < 2:
        suggestions.append("Quantify Results: Add numerical evidence (e.g., 'reduced load time by 35%', 'processed 500+ records') to demonstrate real impact.")

    category_scores["content_quality"] = {
        "score": bullet_score,
        "max": 30,
        "label": "Action Verbs & Impact",
        "description": "Strong action verbs and measurable quantifiable results"
    }

    # ---------------- Total Overall Score ----------------
    total_score = section_score + contact_score + skills_score + bullet_score
    total_score = max(5, min(100, total_score))

    # Rating Tier
    if total_score >= 85:
        tier = "Excellent (ATS Ready)"
        tier_color = "#10B981"
    elif total_score >= 70:
        tier = "Good (Minor Polish Needed)"
        tier_color = "#356AE6"
    elif total_score >= 50:
        tier = "Fair (Needs Improvements)"
        tier_color = "#F59E0B"
    else:
        tier = "Needs Significant Rework"
        tier_color = "#EF4444"

    return {
        "overall_score": total_score,
        "tier": tier,
        "tier_color": tier_color,
        "category_scores": category_scores,
        "detected_skills": detected_skills,
        "missing_sections": missing_sections,
        "weak_bullet_issues": weak_bullet_issues[:4],
        "suggestions": suggestions[:8],
        "word_count": len(raw_text.split()),
        "action_verb_count": action_verb_count,
        "metric_count": metric_count
    }
