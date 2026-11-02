"""
ELEVORA - Learning Roadmap Engine
Generates structured, step-by-step learning roadmaps with free tutorials,
documentation, practice exercises, and portfolio project suggestions.
"""

from typing import Dict, List, Any
from core.skills_data import SKILLS_TAXONOMY, normalize_skill

def generate_skill_roadmap(skill_name: str) -> Dict[str, Any]:
    """
    Constructs a 3-phase, 4-week structured curriculum for a given skill.
    """
    key = normalize_skill(skill_name)
    info = SKILLS_TAXONOMY.get(key, {})

    description = info.get("description", f"Mastery of {skill_name} for industry readiness.")
    docs_link = info.get("docs", "https://devdocs.io/")
    free_tutorials = info.get("free_tutorials", ["Free YouTube Video Series", "Interactive Documentation"])
    practice = info.get("practice", "Daily algorithmic and practical problem solving.")
    project_idea = info.get("project_idea", f"Build a practical end-to-end project using {skill_name}.")

    milestones = [
        {
            "id": 1,
            "phase": "Phase 1: Foundations & Core Concepts",
            "timeframe": "Week 1",
            "title": f"Fundamentals of {skill_name.title()}",
            "description": f"Learn syntax, fundamental architecture, and basic operations.",
            "resources": [
                {"name": "Official Documentation", "url": docs_link, "type": "Documentation"},
                {"name": free_tutorials[0] if free_tutorials else "Beginner Guide", "url": docs_link, "type": "Video / Tutorial"}
            ],
            "exercises": [
                f"Set up development environment and verify tooling for {skill_name}.",
                f"Complete 5 beginner coding drills or configuration exercises."
            ],
            "completed": False
        },
        {
            "id": 2,
            "phase": "Phase 2: Applied Development & Best Practices",
            "timeframe": "Week 2 - 3",
            "title": f"Intermediate Application & Integration",
            "description": f"Understand design patterns, asynchronous workflows, and API interactions.",
            "resources": [
                {"name": free_tutorials[1] if len(free_tutorials) > 1 else "Intermediate Best Practices", "url": docs_link, "type": "Tutorial"},
                {"name": "Practice Exercises", "url": "https://exercism.org/", "type": "Interactive Practice"}
            ],
            "exercises": [
                practice,
                "Debug and refactor an existing open-source snippet."
            ],
            "completed": False
        },
        {
            "id": 3,
            "phase": "Phase 3: Portfolio Project & Practical Proof",
            "timeframe": "Week 4",
            "title": "Capstone Project & Resume Demonstration",
            "description": f"Build tangible proof of competence to showcase on your resume.",
            "resources": [
                {"name": "GitHub Starter Templates", "url": "https://github.com", "type": "Code Repository"}
            ],
            "exercises": [
                project_idea,
                "Push complete source code to GitHub with detailed README and architecture diagram.",
                "Add quantified bullet point to your Elevora resume."
            ],
            "completed": False
        }
    ]

    return {
        "skill_name": skill_name.title(),
        "category": info.get("category", "Technical Competency"),
        "level": info.get("level", "Industry Essential"),
        "description": description,
        "docs_link": docs_link,
        "milestones": milestones
    }
