"""
ELEVORA - Resume Parser Module
Extracts text, contact details, structured sections, and bullet points
from PDF, DOCX, and TXT resume files.
"""

import re
import io
from typing import Dict, List, Any

# PDF Parsers
try:
    import pdfplumber
    HAS_PDFPLUMBER = True
except ImportError:
    HAS_PDFPLUMBER = False

try:
    import PyPDF2
    HAS_PYPDF2 = True
except ImportError:
    HAS_PYPDF2 = False

# DOCX Parser
try:
    import docx
    HAS_DOCX = True
except ImportError:
    HAS_DOCX = False

SECTION_PATTERNS = {
    "summary": [
        r"summary", r"profile", r"about\s*me", r"career\s*objective", r"professional\s*summary",
        r"executive\s*summary", r"overview", r"personal\s*statement", r"objective"
    ],
    "education": [
        r"education", r"academic\s*background", r"qualifications", r"academic\s*credentials",
        r"academics", r"academic\s*history", r"educational\s*qualifications", r"degrees?", r"colleges?"
    ],
    "experience": [
        r"experience", r"experiences", r"work\s*experience", r"employment\s*history", r"internships?",
        r"intern\b", r"professional\s*experience", r"work\s*history", r"practical\s*experience",
        r"industry\s*experience", r"career\s*history", r"training", r"industrial\s*training",
        r"summer\s*training", r"vocational\s*training", r"work\s*summary", r"positions?\s*of\s*responsibility",
        r"leadership", r"volunteering", r"extracurricular", r"activities", r"work\s*exp", r"work\s*ex\b"
    ],
    "skills": [
        r"skills?", r"technical\s*skills?", r"technologies", r"core\s*competencies",
        r"tools\s*(&|and)\s*technologies", r"technical\s*expertise", r"skill\s*set", r"areas\s*of\s*expertise",
        r"languages\s*(&|and)\s*frameworks", r"computer\s*skills", r"proficiencies", r"technical\s*summary"
    ],
    "projects": [
        r"projects?", r"academic\s*projects?", r"personal\s*projects?", r"key\s*projects?",
        r"technical\s*projects?", r"project\s*work", r"selected\s*projects?", r"capstone"
    ],
    "certifications": [
        r"certifications?", r"certificates?", r"courses?", r"licenses?",
        r"credentials", r"online\s*certifications?"
    ]
}

def extract_text_from_pdf(file_bytes: bytes) -> str:
    """Extracts plain text from PDF bytes using pdfplumber with PyPDF2 fallback."""
    text = ""
    if HAS_PDFPLUMBER:
        try:
            with pdfplumber.open(io.BytesIO(file_bytes)) as pdf:
                for page in pdf.pages:
                    page_text = page.extract_text()
                    if page_text:
                        text += page_text + "\n"
            if text.strip():
                return text
        except Exception:
            pass

    if HAS_PYPDF2:
        try:
            reader = PyPDF2.PdfReader(io.BytesIO(file_bytes))
            for page in reader.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + "\n"
        except Exception:
            pass

    return text

def extract_text_from_docx(file_bytes: bytes) -> str:
    """Extracts text from DOCX bytes using python-docx."""
    if not HAS_DOCX:
        return ""
    try:
        doc = docx.Document(io.BytesIO(file_bytes))
        paragraphs = [p.text for p in doc.paragraphs if p.text.strip()]
        for table in doc.tables:
            for row in table.rows:
                row_text = " | ".join(cell.text.strip() for cell in row.cells if cell.text.strip())
                if row_text:
                    paragraphs.append(row_text)
        return "\n".join(paragraphs)
    except Exception:
        return ""

def parse_resume_bytes(file_bytes: bytes, filename: str = "resume.pdf") -> Dict[str, Any]:
    """Parses raw resume bytes into structured dictionary."""
    fname = (filename or "resume.pdf").lower()

    if fname.endswith(".pdf"):
        raw_text = extract_text_from_pdf(file_bytes)
    elif fname.endswith((".docx", ".doc")):
        raw_text = extract_text_from_docx(file_bytes)
    else:
        try:
            raw_text = file_bytes.decode("utf-8", errors="ignore")
        except Exception:
            raw_text = str(file_bytes)

    contact_info = extract_contact_info(raw_text)
    detected_sections = detect_sections(raw_text)
    bullet_points = extract_bullet_points(raw_text)

    return {
        "filename": filename,
        "raw_text": raw_text,
        "contact_info": contact_info,
        "sections": detected_sections,
        "bullet_points": bullet_points,
        "char_count": len(raw_text),
        "word_count": len(raw_text.split())
    }

def parse_resume_file(uploaded_file) -> Dict[str, Any]:
    """
    Main entry point for parsing uploaded resume.
    Supports FastAPI UploadFile, Streamlit file objects, and file-like buffers.
    """
    filename = getattr(uploaded_file, "filename", None) or getattr(uploaded_file, "name", "resume.pdf")

    # Read bytes safely
    if hasattr(uploaded_file, "file") and hasattr(uploaded_file.file, "read"):
        file_bytes = uploaded_file.file.read()
    elif hasattr(uploaded_file, "read"):
        content = uploaded_file.read()
        import inspect
        if inspect.iscoroutine(content):
            import asyncio
            try:
                loop = asyncio.get_event_loop()
                if loop.is_running():
                    # Running in existing event loop
                    import nest_asyncio
                    nest_asyncio.apply()
                    file_bytes = loop.run_until_complete(content)
                else:
                    file_bytes = loop.run_until_complete(content)
            except Exception:
                file_bytes = asyncio.run(content)
        else:
            file_bytes = content
    else:
        file_bytes = b""

    return parse_resume_bytes(file_bytes, filename)

def extract_contact_info(text: str) -> Dict[str, str]:
    """Extracts email, phone number, and professional URLs."""
    contact = {
        "email": None,
        "phone": None,
        "linkedin": None,
        "github": None,
        "portfolio": None
    }

    # Email
    email_match = re.search(r"[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+", text)
    if email_match:
        contact["email"] = email_match.group(0)

    # Phone (International & Indian formats supported)
    phone_match = re.search(r"(\+?\d{1,3}[-.\s]?)?\(?\d{3,4}\)?[-.\s]?\d{3,4}[-.\s]?\d{3,4}", text)
    if phone_match and len(re.sub(r"\D", "", phone_match.group(0))) >= 10:
        contact["phone"] = phone_match.group(0).strip()

    # LinkedIn
    linkedin_match = re.search(r"(?:https?://)?(?:www\.)?linkedin\.com/(?:in|profile)/[a-zA-Z0-9_-]+", text, re.IGNORECASE)
    if linkedin_match:
        contact["linkedin"] = linkedin_match.group(0)

    # GitHub
    github_match = re.search(r"(?:https?://)?(?:www\.)?github\.com/[a-zA-Z0-9_-]+", text, re.IGNORECASE)
    if github_match:
        contact["github"] = github_match.group(0)

    return contact

def detect_sections(text: str) -> Dict[str, bool]:
    """Checks for the presence of essential resume sections."""
    sections_found = {}
    lower_text = text.lower()
    
    # Handle widely-spaced headers like "E X P E R I E N C E" or "S K I L L S"
    collapsed = re.sub(r'(\b[a-zA-Z])\s+([a-zA-Z]\b)', r'\1\2', lower_text)
    collapsed = re.sub(r'(\b[a-zA-Z]{2,})\s+([a-zA-Z]\b)', r'\1\2', collapsed)
    clean_punc = re.sub(r'[:|\-–—_•*#~]+', ' ', lower_text)
    combined = lower_text + " " + collapsed + " " + clean_punc

    for section_name, patterns in SECTION_PATTERNS.items():
        found = False
        for pat in patterns:
            if re.search(rf"\b{pat}\b", combined) or re.search(rf"{pat}", clean_punc):
                found = True
                break
        sections_found[section_name] = found

    return sections_found

def extract_bullet_points(text: str) -> List[str]:
    """Extracts bullet points or list items from resume text."""
    lines = text.split("\n")
    bullets = []

    for line in lines:
        cleaned = line.strip()
        # Look for bullet symbols (•, -, *, numbers)
        if re.match(r"^([•\-\*■◆]|(\d+[\.\)]))\s+", cleaned):
            cleaned_bullet = re.sub(r"^([•\-\*■◆]|(\d+[\.\)]))\s*", "", cleaned)
            if len(cleaned_bullet) > 10:
                bullets.append(cleaned_bullet)
        elif len(cleaned) > 25 and cleaned.endswith((".", ";")):
            # Might be a narrative achievement statement
            bullets.append(cleaned)

    return bullets
