"""
ELEVORA - Database Module (SQLite)
Simple, robust, reliable database management without external database server requirements.
"""

import sqlite3
import os
import json
from datetime import datetime

DB_DIR = "data"
DB_PATH = os.path.join(DB_DIR, "elevora.db")

def get_connection():
    """Returns a connection to the SQLite database."""
    os.makedirs(DB_DIR, exist_ok=True)
    conn = sqlite3.connect(DB_PATH, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    """Initializes all required database tables with safe schema creation."""
    conn = get_connection()
    cursor = conn.cursor()

    # 1. Users Table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE NOT NULL,
        email TEXT UNIQUE NOT NULL,
        password_hash TEXT NOT NULL,
        salt TEXT NOT NULL,
        created_at TEXT NOT NULL
    )
    """)

    # 2. User Profiles Table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS user_profiles (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER UNIQUE NOT NULL,
        full_name TEXT,
        phone TEXT,
        target_role TEXT,
        experience_level TEXT,
        bio TEXT,
        skills TEXT,
        updated_at TEXT,
        FOREIGN KEY(user_id) REFERENCES users(id)
    )
    """)

    # 3. Resumes Table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS resumes (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER NOT NULL,
        title TEXT NOT NULL,
        template_name TEXT DEFAULT 'Modern ATS',
        data_json TEXT NOT NULL,
        created_at TEXT NOT NULL,
        updated_at TEXT NOT NULL,
        FOREIGN KEY(user_id) REFERENCES users(id)
    )
    """)

    # 4. Resume Analyses Table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS resume_analyses (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER NOT NULL,
        filename TEXT NOT NULL,
        overall_score INTEGER NOT NULL,
        detected_skills_json TEXT NOT NULL,
        missing_sections_json TEXT NOT NULL,
        weak_bullets_json TEXT NOT NULL,
        suggestions_json TEXT NOT NULL,
        created_at TEXT NOT NULL,
        FOREIGN KEY(user_id) REFERENCES users(id)
    )
    """)

    # 5. Job Descriptions Table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS job_descriptions (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER NOT NULL,
        title TEXT NOT NULL,
        company TEXT,
        raw_text TEXT NOT NULL,
        extracted_skills_json TEXT NOT NULL,
        created_at TEXT NOT NULL,
        FOREIGN KEY(user_id) REFERENCES users(id)
    )
    """)

    # 6. Skill Gap Results Table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS skill_gaps (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER NOT NULL,
        job_id INTEGER,
        job_title TEXT NOT NULL,
        match_score INTEGER NOT NULL,
        matching_skills_json TEXT NOT NULL,
        missing_skills_json TEXT NOT NULL,
        created_at TEXT NOT NULL,
        FOREIGN KEY(user_id) REFERENCES users(id)
    )
    """)

    # 7. Learning Roadmaps Table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS roadmaps (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER NOT NULL,
        skill_name TEXT NOT NULL,
        milestones_json TEXT NOT NULL,
        status TEXT DEFAULT 'In Progress',
        created_at TEXT NOT NULL,
        FOREIGN KEY(user_id) REFERENCES users(id)
    )
    """)

    # 8. Interview Sessions Table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS interview_sessions (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER NOT NULL,
        role TEXT NOT NULL,
        category TEXT NOT NULL,
        question TEXT NOT NULL,
        user_answer TEXT NOT NULL,
        score INTEGER NOT NULL,
        feedback TEXT NOT NULL,
        created_at TEXT NOT NULL,
        FOREIGN KEY(user_id) REFERENCES users(id)
    )
    """)

    conn.commit()
    conn.close()

# ----------------- User & Profile Helpers -----------------

def get_user_by_username_or_email(identifier):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "SELECT * FROM users WHERE LOWER(username) = LOWER(?) OR LOWER(email) = LOWER(?)",
        (identifier, identifier)
    )
    row = cursor.fetchone()
    conn.close()
    return dict(row) if row else None

def create_user(username, email, password_hash, salt):
    conn = get_connection()
    cursor = conn.cursor()
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    cursor.execute(
        "INSERT INTO users (username, email, password_hash, salt, created_at) VALUES (?, ?, ?, ?, ?)",
        (username, email, password_hash, salt, now)
    )
    user_id = cursor.lastrowid

    # Create empty profile
    cursor.execute(
        "INSERT INTO user_profiles (user_id, full_name, phone, target_role, experience_level, bio, skills, updated_at) VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
        (user_id, username, "", "Software Engineer", "Entry Level / Fresher", "", "", now)
    )
    conn.commit()
    conn.close()
    return user_id

def get_profile(user_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM user_profiles WHERE user_id = ?", (user_id,))
    row = cursor.fetchone()
    conn.close()
    return dict(row) if row else None

def update_profile(user_id, full_name, phone, target_role, experience_level, bio, skills):
    conn = get_connection()
    cursor = conn.cursor()
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    cursor.execute("""
        UPDATE user_profiles
        SET full_name = ?, phone = ?, target_role = ?, experience_level = ?, bio = ?, skills = ?, updated_at = ?
        WHERE user_id = ?
    """, (full_name, phone, target_role, experience_level, bio, skills, now, user_id))
    conn.commit()
    conn.close()

# ----------------- Resume Helpers -----------------

def save_resume(user_id, title, template_name, data_dict):
    conn = get_connection()
    cursor = conn.cursor()
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    cursor.execute("""
        INSERT INTO resumes (user_id, title, template_name, data_json, created_at, updated_at)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (user_id, title, template_name, json.dumps(data_dict), now, now))
    resume_id = cursor.lastrowid
    conn.commit()
    conn.close()
    return resume_id

def get_user_resumes(user_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM resumes WHERE user_id = ? ORDER BY id DESC", (user_id,))
    rows = cursor.fetchall()
    conn.close()
    return [dict(r) for r in rows]

def delete_resume(user_id, resume_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM resumes WHERE id = ? AND user_id = ?", (resume_id, user_id))
    conn.commit()
    conn.close()

# ----------------- Resume Analysis Helpers -----------------

def save_analysis(user_id, filename, score, skills, missing_sections, weak_bullets, suggestions):
    conn = get_connection()
    cursor = conn.cursor()
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    cursor.execute("""
        INSERT INTO resume_analyses (
            user_id, filename, overall_score, detected_skills_json,
            missing_sections_json, weak_bullets_json, suggestions_json, created_at
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        user_id, filename, score,
        json.dumps(skills), json.dumps(missing_sections),
        json.dumps(weak_bullets), json.dumps(suggestions), now
    ))
    analysis_id = cursor.lastrowid
    conn.commit()
    conn.close()
    return analysis_id

def get_user_analyses(user_id, limit=5):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM resume_analyses WHERE user_id = ? ORDER BY id DESC LIMIT ?", (user_id, limit))
    rows = cursor.fetchall()
    conn.close()
    return [dict(r) for r in rows]

# ----------------- Job & Skill Gap Helpers -----------------

def save_job(user_id, title, company, raw_text, skills):
    conn = get_connection()
    cursor = conn.cursor()
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    cursor.execute("""
        INSERT INTO job_descriptions (user_id, title, company, raw_text, extracted_skills_json, created_at)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (user_id, title, company, raw_text, json.dumps(skills), now))
    job_id = cursor.lastrowid
    conn.commit()
    conn.close()
    return job_id

def get_user_jobs(user_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM job_descriptions WHERE user_id = ? ORDER BY id DESC", (user_id,))
    rows = cursor.fetchall()
    conn.close()
    return [dict(r) for r in rows]

def save_skill_gap(user_id, job_id, job_title, match_score, matching_skills, missing_skills):
    conn = get_connection()
    cursor = conn.cursor()
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    cursor.execute("""
        INSERT INTO skill_gaps (user_id, job_id, job_title, match_score, matching_skills_json, missing_skills_json, created_at)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (user_id, job_id, job_title, match_score, json.dumps(matching_skills), json.dumps(missing_skills), now))
    gap_id = cursor.lastrowid
    conn.commit()
    conn.close()
    return gap_id

def get_user_skill_gaps(user_id, limit=5):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM skill_gaps WHERE user_id = ? ORDER BY id DESC LIMIT ?", (user_id, limit))
    rows = cursor.fetchall()
    conn.close()
    return [dict(r) for r in rows]

# ----------------- Learning Roadmap Helpers -----------------

def save_roadmap(user_id, skill_name, milestones):
    conn = get_connection()
    cursor = conn.cursor()
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    cursor.execute("""
        INSERT INTO roadmaps (user_id, skill_name, milestones_json, status, created_at)
        VALUES (?, ?, ?, 'In Progress', ?)
    """, (user_id, skill_name, json.dumps(milestones), now))
    roadmap_id = cursor.lastrowid
    conn.commit()
    conn.close()
    return roadmap_id

def get_user_roadmaps(user_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM roadmaps WHERE user_id = ? ORDER BY id DESC", (user_id,))
    rows = cursor.fetchall()
    conn.close()
    return [dict(r) for r in rows]

def update_roadmap_milestone(roadmap_id, user_id, updated_milestones):
    conn = get_connection()
    cursor = conn.cursor()
    
    # Check if all completed
    all_done = all(m.get("completed", False) for m in updated_milestones) if updated_milestones else False
    status = "Mastered" if all_done else "In Progress"
    
    cursor.execute("""
        UPDATE roadmaps
        SET milestones_json = ?, status = ?
        WHERE id = ? AND user_id = ?
    """, (json.dumps(updated_milestones), status, roadmap_id, user_id))
    conn.commit()
    conn.close()

# ----------------- Interview Sessions Helpers -----------------

def save_interview(user_id, role, category, question, answer, score, feedback):
    conn = get_connection()
    cursor = conn.cursor()
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    cursor.execute("""
        INSERT INTO interview_sessions (user_id, role, category, question, user_answer, score, feedback, created_at)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """, (user_id, role, category, question, answer, score, feedback, now))
    session_id = cursor.lastrowid
    conn.commit()
    conn.close()
    return session_id

def get_user_interviews(user_id, limit=10):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM interview_sessions WHERE user_id = ? ORDER BY id DESC LIMIT ?", (user_id, limit))
    rows = cursor.fetchall()
    conn.close()
    return [dict(r) for r in rows]
