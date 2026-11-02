"""
ELEVORA - Interview Preparation & Mock Interview Engine
Provides role-specific technical and behavioral questions, mock interview sessions,
and intelligent answer evaluation with STAR method feedback.
"""

import os
import re
from typing import Dict, List, Any

# Curated Question Bank tailored for freshers & campus placements
INTERVIEW_QUESTIONS = {
    "Software Engineer (Python/General)": [
        {
            "id": "se_1",
            "category": "Technical",
            "question": "Explain the difference between mutable and immutable data types in Python. Give examples.",
            "keywords": ["mutable", "immutable", "list", "tuple", "dict", "id", "memory", "modify", "string"],
            "model_answer": "In Python, mutable objects (like lists, dictionaries, and sets) can be altered in-place after creation without changing their memory identity. Immutable objects (like integers, floats, strings, and tuples) cannot be altered; modifying them creates a new object in memory."
        },
        {
            "id": "se_2",
            "category": "Technical",
            "question": "What is the difference between a Process and a Thread? When would you use multi-threading vs multi-processing?",
            "keywords": ["memory", "process", "thread", "cpu", "io", "gil", "concurrency", "parallel"],
            "model_answer": "A process has its own independent virtual memory address space, whereas threads within the same process share memory. Multi-threading is ideal for I/O-bound operations (network/disk calls), while multi-processing is suited for CPU-bound computations to bypass the Python GIL."
        },
        {
            "id": "se_3",
            "category": "Technical",
            "question": "How do indexing and transactions work in relational databases (ACID properties)?",
            "keywords": ["b-tree", "atomicity", "consistency", "isolation", "durability", "index", "speed", "query", "acid"],
            "model_answer": "Indexes (typically B-Trees) accelerate lookup queries by maintaining a balanced search tree over key columns. ACID properties ensure database transactions are Atomically indivisible, Consistently valid, Isolated from other concurrent transactions, and Durably saved upon commit."
        }
    ],
    "Full Stack Web Developer": [
        {
            "id": "fs_1",
            "category": "Technical",
            "question": "What is the Virtual DOM in React and how does reconciliation work?",
            "keywords": ["virtual dom", "reconciliation", "diffing", "render", "state", "batching", "tree", "fiber"],
            "model_answer": "The Virtual DOM is a lightweight in-memory representation of the real DOM. When state changes, React constructs a new virtual tree, runs a diffing algorithm to compute minimal changes, and efficiently batches updates to the real DOM."
        },
        {
            "id": "fs_2",
            "category": "Technical",
            "question": "Explain how JWT (JSON Web Tokens) work for stateless authentication between frontend and backend.",
            "keywords": ["jwt", "header", "payload", "signature", "secret", "stateless", "bearer", "token", "auth"],
            "model_answer": "A JWT comprises three parts: Header, Payload, and Signature. Upon login, the server signs a token with a secret key. The frontend sends this token in the Authorization header on subsequent requests. The server validates the cryptographic signature without querying session tables, enabling stateless scaling."
        },
        {
            "id": "fs_3",
            "category": "Technical",
            "question": "Explain CORS (Cross-Origin Resource Sharing) and how you resolve CORS errors in web applications.",
            "keywords": ["cors", "origin", "headers", "access-control-allow-origin", "preflight", "options", "security"],
            "model_answer": "CORS is a browser security mechanism that restricts HTTP requests made by scripts across different origins. It is resolved by configuring the backend server to include the Access-Control-Allow-Origin header and handling preflight OPTIONS requests."
        }
    ],
    "Data Scientist & AI Engineer": [
        {
            "id": "ds_1",
            "category": "Technical",
            "question": "What is the difference between overfitting and underfitting in Machine Learning? How do you prevent overfitting?",
            "keywords": ["overfitting", "underfitting", "bias", "variance", "regularization", "cross-validation", "dropout", "pruning"],
            "model_answer": "Overfitting occurs when a model learns training noise with high variance and fails to generalize. Underfitting occurs when the model is too simple (high bias). Overfitting is prevented using cross-validation, regularization (L1/L2), dropout, pruning, and data augmentation."
        },
        {
            "id": "ds_2",
            "category": "Technical",
            "question": "When would you prefer using Precision over Recall, and vice-versa? Give practical business examples.",
            "keywords": ["precision", "recall", "false positive", "false negative", "f1-score", "tradeoff", "spam", "medical"],
            "model_answer": "Precision is preferred when false positives are costly (e.g., spam email detection or loan fraud flags). Recall is critical when false negatives are dangerous (e.g., medical cancer diagnosis or defect detection where missing an instance is catastrophic)."
        }
    ],
    "HR & Behavioral (Campus & Freshers)": [
        {
            "id": "hr_1",
            "category": "Behavioral",
            "question": "Tell me about a challenging technical bug or academic obstacle you encountered and how you solved it. (Use STAR format)",
            "keywords": ["situation", "task", "action", "result", "debug", "solved", "learned", "outcome", "team"],
            "model_answer": "Describe a specific challenge: Situation (project context), Task (what was needed), Action (step-by-step diagnostic process and collaboration), and Result (the concrete fix, metrics improved, and key lessons learned)."
        },
        {
            "id": "hr_2",
            "category": "Behavioral",
            "question": "Where do you see yourself in the next 3 to 5 years, and how does this role align with your goals?",
            "keywords": ["skills", "growth", "mentor", "architecture", "impact", "learning", "value", "goals"],
            "model_answer": "Focus on deepening technical competence, mastering system design, contributing to high-impact products, and stepping up into mentoring junior colleagues while driving organizational value."
        },
        {
            "id": "hr_3",
            "category": "Behavioral",
            "question": "How do you handle disagreements with a teammate regarding code review or project architecture?",
            "keywords": ["communication", "listen", "data", "compromise", "constructive", "respect", "team", "review"],
            "model_answer": "I listen actively to understand their perspective, review requirements objectively using data or benchmarks rather than personal preference, discuss trade-offs collaboratively, and align on what serves the user and codebase best."
        }
    ]
}

def get_roles_list() -> List[str]:
    """Returns available interview roles."""
    return list(INTERVIEW_QUESTIONS.keys())

def get_questions_for_role(role: str) -> List[Dict[str, Any]]:
    """Retrieves questions for a selected role."""
    return INTERVIEW_QUESTIONS.get(role, INTERVIEW_QUESTIONS["Software Engineer (Python/General)"])

def evaluate_interview_answer(question_obj: Dict[str, Any], user_answer: str) -> Dict[str, Any]:
    """
    Evaluates student's answer using keyword coverage, structural depth,
    and STAR methodology. Returns score, feedback, and strengths.
    """
    cleaned_answer = user_answer.strip()
    words = cleaned_answer.split()
    word_count = len(words)
    lower_answer = cleaned_answer.lower()

    if word_count < 15:
        return {
            "score": 25,
            "tier": "Insufficient Detail",
            "feedback": "Your answer is too brief. Provide more technical depth, concrete examples, or structured reasoning.",
            "matched_keywords": [],
            "missing_keywords": question_obj.get("keywords", [])[:4],
            "strengths": ["Quick initial response."],
            "improvements": ["Elaborate on the 'Why' and 'How'.", "Include technical terminology.", "Provide a real-world scenario."]
        }

    # Keyword matching
    expected_keywords = question_obj.get("keywords", [])
    matched_keywords = [kw for kw in expected_keywords if kw in lower_answer]
    missing_keywords = [kw for kw in expected_keywords if kw not in lower_answer]

    keyword_ratio = len(matched_keywords) / max(1, len(expected_keywords))

    # Structural scoring
    length_score = min(35, int((word_count / 80) * 35))
    keyword_score = int(keyword_ratio * 45)
    
    # Behavioral STAR check
    star_score = 0
    if question_obj.get("category") == "Behavioral":
        star_indicators = ["situation", "task", "action", "result", "because", "impact", "resolved", "learned"]
        star_found = sum(1 for ind in star_indicators if ind in lower_answer)
        star_score = min(20, star_found * 5)
    else:
        # Technical clarity bonus
        if any(w in lower_answer for w in ["for example", "specifically", "in contrast", "such as", "furthermore"]):
            star_score = 20
        else:
            star_score = 10

    total_score = min(100, max(20, length_score + keyword_score + star_score))

    # Strengths and improvements
    strengths = []
    improvements = []

    if word_count >= 50:
        strengths.append(f"Good answer depth with {word_count} words.")
    if matched_keywords:
        strengths.append(f"Effectively utilized key industry terms: {', '.join(matched_keywords[:4])}.")
    if star_score >= 15:
        strengths.append("Structured logic with clear context and outcome.")

    if not strengths:
        strengths.append("Answer addresses the core prompt.")

    if missing_keywords:
        improvements.append(f"Consider referencing key related concepts like: {', '.join(missing_keywords[:3])}.")
    if word_count < 45:
        improvements.append("Expand on trade-offs or practical project experiences.")
    if "result" not in lower_answer and question_obj.get("category") == "Behavioral":
        improvements.append("Conclude with the concrete outcome or lesson learned from the experience.")

    return {
        "score": total_score,
        "tier": "Strong Answer" if total_score >= 80 else ("Satisfactory" if total_score >= 60 else "Needs Practice"),
        "feedback": f"Scored {total_score}/100. {'Excellent articulation with solid technical concepts!' if total_score >= 80 else 'Good start, but adding more domain keywords and practical metrics will elevate your answer.'}",
        "matched_keywords": matched_keywords,
        "missing_keywords": missing_keywords[:4],
        "strengths": strengths,
        "improvements": improvements,
        "model_answer": question_obj.get("model_answer", "")
    }
