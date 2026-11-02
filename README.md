# ELEVORA

> **Tagline:** *Your Skills. Your Growth. Your Future.*  
> Intelligent Career Development, Resume Building, Job Matching & Skill Gap Analysis Platform.

---

## 📌 1. Overview

**ELEVORA** is an end-to-end career intelligence and placement readiness SaaS platform designed specifically for students, fresh graduates, and junior engineers. Built as a high-performance **FastAPI full-stack application**, Elevora transforms academic backgrounds and technical skills into compelling, ATS-compliant resumes, identifies exact job requirements, highlights skill gaps, and generates weekly learning roadmaps with free curated resources.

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

### 📊 Module 5: Personal Career Dashboard
* **Dynamic Placement Metrics:** Live tracking of resumes built, latest ATS score, job match percentage, and active roadmap milestones.
* **Placement Readiness Index:** Composite readiness gauge synthesized from ATS compatibility (50%) and target job skill match (50%).
* **Recommended Next Action:** Guides students step-by-step through their placement preparation.

---

## 🛠️ 3. Technology Stack

* **Frontend:** **React 19**, **Vite**, **React Router DOM 7**, **Lucide-React**, **Tailwind CSS**
* **Backend:** **FastAPI (Python 3.11+)**, Pydantic, Uvicorn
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
├── frontend/                   # Modern React 19 + Vite Frontend (TransitIQ Architecture)
│   ├── package.json            # React, Vite, Lucide-React, Router dependencies
│   ├── vite.config.js          # Vite config with API reverse proxy
│   ├── index.html              # HTML5 entry with Plus Jakarta Sans & Outfit fonts
│   ├── dist/                   # Production build (auto-served by FastAPI)
│   └── src/
│       ├── main.jsx            # React root mount
│       ├── App.jsx             # Router and page shell configuration
│       ├── index.css           # Brand typography and scrollbars
│       ├── context/
│       │   └── AuthContext.jsx # React Context for user sessions & demo login
│       ├── components/
│       │   ├── Navbar.jsx      # Top responsive navigation
│       │   ├── Sidebar.jsx     # App sidebar navigation with active indicator
│       │   └── ProtectedRoute.jsx # Route guard for candidate pages
│       └── pages/
│           ├── Landing.jsx     # High-converting SaaS landing page
│           ├── Login.jsx       # Sign in with 1-click Demo Candidate button
│           ├── Register.jsx    # Student registration
│           ├── Dashboard.jsx   # Placement readiness hub & metrics
│           ├── ResumeBuilder.jsx # Form editor + live preview + ReportLab PDF export
│           ├── ResumeAnalyzer.jsx # Drag-and-drop ATS scorecard & recommendations
│           ├── JobMatching.jsx # Job requirement extraction & skill gap breakdown
│           ├── LearningRoadmaps.jsx # 3-Phase curricula with milestone checkboxes
│           └── Profile.jsx     # Candidate target role and skills settings
│
├── core/                       # Backend Logic & AI Engines
│   ├── auth.py                 # PBKDF2-HMAC salted password security
│   ├── database.py             # SQLite models and persistence
│   ├── skills_data.py          # Domain skills taxonomy & free resources
│   ├── resume_parser.py        # PDF/DOCX/TXT multi-format parser
│   ├── ats_analyzer.py         # Explainable 0-100 ATS scoring engine
│   ├── job_matcher.py          # Skill gap & match percentage engine
│   ├── pdf_generator.py        # ReportLab ATS PDF & LaTeX generators
│   ├── roadmap_engine.py       # Personalized 3-phase curriculum builder
│   └── ui_components.py        # Shared visual component definitions
│
└── data/
    └── elevora.db              # SQLite relational database (auto-created)
```

---

## ⚡ 5. Setup & Running

### Option A: Single Command Run (Runs Both React Frontend & FastAPI)
```bash
cd E:\ELEVORA
python main.py
```
Open **[http://localhost:8000](http://localhost:8000)** in your browser!

---

### Option B: Vite Hot-Reloading Development Mode
If you are developing React components and want instant 50ms hot-reloading:

**Terminal 1 (Backend):**
```bash
cd E:\ELEVORA
python main.py
```

**Terminal 2 (Frontend):**
```bash
cd E:\ELEVORA\frontend
npm run dev
```
Open **[http://localhost:5173](http://localhost:5173)** in your browser!

---

* 📚 **Interactive Swagger API Docs:** **`http://localhost:8000/docs`**
