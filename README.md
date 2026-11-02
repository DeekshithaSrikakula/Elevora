# ELEVORA

> **Tagline:** *Your Skills. Your Growth. Your Future.*  
> Intelligent Career Development, Resume Building, Job Matching & Skill Gap Analysis Platform.

---

## 📌 1. Overview

**ELEVORA** is an end-to-end career intelligence and placement readiness SaaS platform designed specifically for students, fresh graduates, and junior engineers. ELEVORA transforms academic backgrounds and technical skills into compelling, ATS-compliant resumes, identifies exact job requirements, highlights skill gaps, generates weekly learning roadmaps with free curated resources, and provides mock interview preparation with structured STAR feedback.

---

## 🚀 2. Key Modules & Features

### 📑 Module 1: Smart Resume Builder
* **Guided Step-by-Step Form:** Sections for Personal Info, Professional Summary, Education, Technical & Soft Skills, Projects, and Work Experience/Internships.
* **Direct ATS PDF Export:** Generates clean, standardized ATS resumes using pure Python (`ReportLab`) with zero LaTeX installation dependencies.
* **Overleaf-Compatible LaTeX Generation:** Provides clean LaTeX source code and in-browser editor (`streamlit-ace`) with `.tex` export.
* **Save & Retrieve:** Persistent storage of multiple resume versions in SQLite.

### 🎯 Module 2: AI Resume Analyzer & ATS Scorecard
* **Multi-Format Parsing:** Extracts text, sections, and contact channels from PDF, DOCX, and TXT resumes.
* **Explainable 0–100 ATS Score:** Transparent breakdown across 4 key pillars:
  1. *Structure & Section Completeness (25 pts)*
  2. *Contact & Portfolio Links (15 pts)*
  3. *Skills Density & Industry Keywords (30 pts)*
  4. *Action Verbs & Quantifiable Results (30 pts)*
* **Actionable Recommendations:** Specific alerts for missing sections, weak passive phrasing, and keyword deficits.

### 🔍 Module 3: Job Description & Skill Gap Analyzer
* **Job Requirement Extraction:** Identifies mandatory skills, preferred tools, experience level, and educational expectations.
* **Skill Gap Calculation:** Compares candidate competencies against job expectations using weighted match scoring (70% mandatory / 30% preferred).
* **Interactive Visualizations:** Plotly donut and distribution charts comparing matched vs. missing skills.
* **Priority Categorization:** High-priority (mandatory baseline), Medium-priority (applied tools), and Low-priority (bonus) skill classification.

### 🗺️ Module 4: Personalized Learning Roadmaps
* **3-Phase Structured Curriculum:** Week 1 Foundations, Weeks 2-3 Applied Projects, Week 4 Capstone Portfolio Proof.
* **Curated Free Resources:** Official documentation links, high-quality free video tutorials, and interactive exercises.
* **Milestone Progress Tracking:** Interactive checkboxes with database persistence to track skill mastery.

### 🎙️ Module 5: Mock Interview Preparation
* **Role-Specific Question Bank:** Curated technical & HR behavioral questions for Software Engineers, Full-Stack Developers, Data Scientists, and Freshers.
* **STAR Evaluation Engine:** Heuristic evaluation scoring length, technical keywords, structured reasoning, and action-result alignment.
* **Instant Constructive Feedback:** Identifies strengths, suggests missed terminology, and provides expert model answers.

### 📊 Module 6: Personal Career Dashboard
* **Dynamic Placement Metrics:** Live tracking of resumes built, latest ATS score, job match percentage, and active roadmap progress.
* **Smart Next Action Guidance:** Direct pointers guiding the student toward the next high-leverage task.

---

## 🛠️ 3. Technology Stack

* **Frontend:** Streamlit 1.53+, Streamlit-Ace, Plotly Express
* **UI/UX Design System:** Custom CSS (`assets/css/style.css`) with Elevora Navy (`#142B4A`) and Royal Blue (`#356AE6`) SaaS styling
* **Backend:** Python 3.11+, Modular MVC architecture
* **Database:** SQLite (`data/elevora.db`) with relational integrity
* **Document Processing:** `reportlab`, `pdfplumber`, `PyPDF2`, `python-docx`
* **NLP & Matching:** Regex pattern tokenization, keyword density algorithms, TF-IDF cosine similarity principles
* **Authentication:** Salted PBKDF2-HMAC-SHA256 password hashing

---

## 📂 4. Project Structure

```
ELEVORA/
│
├── app.py                      # Main entry point & session router
├── requirements.txt            # Python dependencies
├── .env.example                # Environment variables template
├── .gitignore                  # Git ignore rules
├── README.md                   # Complete documentation
│
├── assets/
│   └── css/
│       └── style.css           # Elevora Design System (#142B4A / #356AE6)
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
│   └── interview_engine.py     # Mock interview simulator & evaluator
│
├── views/                      # UI Views
│   ├── landing.py              # SaaS landing page with feature cards
│   ├── auth_page.py            # Secure Login & Registration
│   ├── dashboard.py            # Dynamic career dashboard
│   ├── resume_builder.py       # Step-by-step form + PDF/LaTeX export
│   ├── resume_analyzer.py      # ATS score gauge & section audit
│   ├── job_matching.py         # Job description & skill gap analyzer
│   ├── learning_roadmap.py     # Milestone checklist & resource hub
│   ├── interview_prep.py       # Mock interview simulator & history
│   └── profile.py              # Career targets & saved resumes library
│
└── data/
    └── elevora.db              # SQLite relational database (auto-created)
```

---

## ⚡ 5. Setup & Installation

### Step 1: Clone or Open Project
```bash
cd E:\ELEVORA
```

### Step 2: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 3: Run the Application
```bash
streamlit run app.py
```
Open your browser at `http://localhost:8501`.

---

## 🔒 6. Security & Data Integrity

* **Zero Hardcoded Secrets:** Configurable via `.env` with fallback to native NLP engines.
* **Password Hashing:** Standard library `hashlib.pbkdf2_hmac` with unique 16-byte random salt per user.
* **Isolated Data Access:** Resumes and analyses are linked strictly to the authenticated `user_id`.
