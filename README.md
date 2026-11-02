# ELEVORA

> **Tagline:** *Your Skills. Your Growth. Your Future.*  
> Intelligent Career Development, Resume Building, Job Matching & Skill Gap Analysis Platform.

---

## 📌 1. Overview

**ELEVORA** is an end-to-end career intelligence and placement readiness SaaS platform designed specifically for students, fresh graduates, and junior engineers. Built as a high-performance **FastAPI full-stack application**, Elevora transforms academic backgrounds and technical skills into compelling, ATS-compliant resumes, identifies exact job requirements, highlights skill gaps, generates weekly learning roadmaps with free curated resources, and provides mock interview preparation with structured STAR feedback.

---

## 🚀 2. Key Modules & Features

### 📑 Module 1: Smart Resume Builder
* **Guided Multi-Section Form:** Structured tabs for Personal Details, Professional Summary, Technical Skills, Education, Projects, and Work Experience.
* **Instant Profile Presets:** One-click pre-fills (*Computer Science Graduate*, *Full-Stack Web Developer*) for rapid drafting.
* **Direct ATS PDF Export:** Pure-Python PDF generation via `ReportLab` — works everywhere with zero LaTeX installation crashes.
* **Overleaf-Compatible LaTeX Source:** View, edit, and copy clean `.tex` code for Overleaf.
* **Persistent Library:** Save, download, and delete multiple resume versions.

### 🎯 Module 2: AI Resume Analyzer & ATS Scorecard
* **Multi-Format Parsing:** Drag-and-drop ingestion of PDF, DOCX, and TXT resumes.
* **Explainable 0–100 ATS Score:**
  1. *Structure & Section Completeness (25 pts)*
  2. *Contact & Portfolio Links (15 pts)*
  3. *Skills Density & Industry Keywords (30 pts)*
  4. *Action Verbs & Quantifiable Results (30 pts)*
* **Actionable Recommendations:** Highlights detected technical skills, flags missing headings, alerts to passive phrasing, and provides an improvement checklist.

### 🔍 Module 3: Job Intelligence & Dual-Vector Skill Gap Analyzer
* **Job Requirement Extraction:** Scans job descriptions and identifies mandatory skills, preferred tools, and qualifications.
* **Weighted Match Scoring:** 70% weight on mandatory skills + 30% weight on preferred skills.
* **Visual Breakdown:** Categorized badges displaying **Matching Skills** (possessed) vs. **Missing Skills** (to learn).
* **Priority Classification:** High-priority (mandatory baseline), Medium-priority (applied tools), and Low-priority (differentiator).
* **1-Click Roadmap Handoff:** Instantly generates a learning roadmap for any missing skill.

### 🗺️ Module 4: Personalized Learning Roadmaps
* **3-Phase Structured Curriculum:** Week 1 Foundations, Weeks 2-3 Applied Practice, Week 4 Capstone Portfolio Proof.
* **Curated Free Resources:** Official documentation links, high-quality free video tutorials, and interactive exercises.
* **Milestone Progress Tracking:** Interactive checkboxes with database persistence to track skill mastery.

### 🎙️ Module 5: Mock Interview Preparation Room
* **Domain Question Banks:** Technical and behavioral questions for *Software Engineers*, *Full-Stack Developers*, *Data Scientists / ML Engineers*, and *HR Campus Rounds*.
* **STAR Evaluation Engine:** Evaluates student answers against technical keywords, word count, clarity, and STAR (Situation, Task, Action, Result) methodology.
* **Instant Scoring & Model Answers:** Provides an interview readiness score (0–100), highlighted strengths, suggested keywords, and expert reference answers.

### 📊 Module 6: Personal Career Dashboard
* **Dynamic Placement Metrics:** Live tracking of resumes built, latest ATS score, job match percentage, and active roadmap milestones.
* **Placement Readiness Index:** Composite readiness gauge synthesized from ATS compatibility, job fit, and mock interview attempts.
* **Recommended Next Action:** Guides students step-by-step through their placement preparation.

---

## 🛠️ 3. Technology Stack

* **Backend:** FastAPI (Python 3.11+), Pydantic, Uvicorn
* **Frontend:** Modern Single-Page SaaS Application (HTML5, Tailwind CSS, Chart.js, Lucide Icons, Vanilla JS)
* **API Documentation:** Interactive Swagger UI at `http://localhost:8000/docs`
* **Database:** SQLite (`data/elevora.db`) with relational integrity
* **Document Processing:** `reportlab`, `pdfplumber`, `PyPDF2`, `python-docx`
* **NLP & Matching:** Regex pattern tokenization, keyword density algorithms, TF-IDF cosine similarity principles
* **Authentication:** Salted PBKDF2-HMAC-SHA256 password hashing

---

## 📂 4. Project Structure

```
ELEVORA/
│
├── main.py                     # FastAPI application & REST API routes
├── requirements.txt            # Python dependencies
├── .env.example                # Environment variables template
├── .gitignore                  # Git ignore rules
├── README.md                   # Complete documentation
│
├── static/                     # Modern Single-Page SaaS Frontend
│   └── index.html              # Full UI (Tailwind, Chart.js, Lucide Icons)
│
├── core/                       # Backend Logic & Engines
│   ├── auth.py                 # PBKDF2-HMAC salted password security
│   ├── database.py             # SQLite models and persistence
│   ├── skills_data.py          # Domain skills taxonomy & free resources
│   ├── resume_parser.py        # PDF/DOCX/TXT multi-format parser
│   ├── ats_analyzer.py         # Explainable 0-100 ATS scoring engine
│   ├── job_matcher.py          # Skill gap & match percentage engine
│   ├── pdf_generator.py        # ReportLab ATS PDF & LaTeX generators
│   ├── roadmap_engine.py       # Personalized 3-phase curriculum builder
│   ├── interview_engine.py     # Mock interview simulator & evaluator
│   └── ui_components.py        # Shared visual component definitions
│
└── data/
    └── elevora.db              # SQLite relational database (auto-created)
```

---

## ⚡ 5. Setup & Running

### Step 1: Install Dependencies
```bash
cd E:\ELEVORA
pip install -r requirements.txt
```

### Step 2: Start ELEVORA
```bash
python main.py
```
*(Or `uvicorn main:app --reload --port 8000`)*

Open your browser at:
* 🌐 **Web Application:** **`http://localhost:8000`**
* 📚 **Interactive Swagger API Docs:** **`http://localhost:8000/docs`**
