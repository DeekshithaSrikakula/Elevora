import React, { useState } from 'react';
import { useAuth } from '../context/AuthContext';
import { 
  FileText, 
  Download, 
  Code, 
  Save, 
  Sparkles, 
  Check, 
  Plus, 
  Trash2, 
  Eye,
  BookOpen
} from 'lucide-react';

export default function ResumeBuilder() {
  const { token } = useAuth();
  const [activeTab, setActiveTab] = useState('personal');
  const [template, setTemplate] = useState('Modern ATS Clean');
  const [saving, setSaving] = useState(false);
  const [saveSuccess, setSaveSuccess] = useState(false);
  const [latexCopied, setLatexCopied] = useState(false);

  // Resume form state
  const [personal, setPersonal] = useState({
    full_name: 'Alex Johnson',
    email: 'alex.johnson@university.edu',
    phone: '+1 (555) 234-5678',
    location: 'San Francisco, CA',
    linkedin: 'linkedin.com/in/alex-johnson-dev',
    github: 'github.com/alexjohnson-tech'
  });

  const [summary, setSummary] = useState(
    'Aspiring Software Engineer with a solid foundation in Python, full-stack web architectures, and relational databases. Eager to contribute to scalable cloud solutions and solve complex algorithmic challenges.'
  );

  const [skills, setSkills] = useState({
    languages: 'Python, JavaScript (ES6+), SQL, C++',
    frameworks: 'FastAPI, React 19, Node.js, Express, Tailwind CSS',
    tools: 'Git, GitHub, Docker, Postman, Linux/Unix',
    core: 'Data Structures & Algorithms, RESTful APIs, OOP, Database Design'
  });

  const [education, setEducation] = useState([
    { degree: 'B.S. in Computer Science', institution: 'State University of Technology', year: '2022 - 2026', score: '3.85 GPA' }
  ]);

  const [projects, setProjects] = useState([
    {
      title: 'ELEVORA - Career Intelligence & Resume Platform',
      tech_stack: 'Python, FastAPI, React 19, SQLite, ReportLab',
      bullets: 'Architected full-stack career platform with automated ATS scoring and skill gap analysis.\nEngineered multi-format document parsers handling PDF, DOCX, and TXT files.\nGenerated automated 3-phase roadmaps with curated free documentation and milestone tracking.'
    },
    {
      title: 'Distributed Real-Time Task Scheduler',
      tech_stack: 'Python, Redis, Docker, PostgreSQL',
      bullets: 'Implemented an asynchronous priority queue processing 500+ tasks/sec with sub-50ms latency.\nUtilized Docker containers for reproducible multi-node deployment environments.'
    }
  ]);

  const [experience, setExperience] = useState([
    {
      title: 'Software Engineering Intern',
      company: 'InnovateX Labs',
      duration: 'Summer 2025 (3 months)',
      bullets: 'Collaborated on developing microservices for internal data processing pipelines.\nRefactored legacy REST endpoints, improving query response times by 32%.'
    }
  ]);

  const handleApplyPreset = (type) => {
    if (type === 'cs_grad') {
      setPersonal({
        full_name: 'Alex Johnson',
        email: 'alex.johnson@university.edu',
        phone: '+1 (555) 234-5678',
        location: 'San Francisco, CA',
        linkedin: 'linkedin.com/in/alex-johnson-dev',
        github: 'github.com/alexjohnson-tech'
      });
      setSummary('Final-year Computer Science student specializing in backend systems, distributed architectures, and API design.');
      setSkills({
        languages: 'Python, Java, C++, SQL',
        frameworks: 'FastAPI, Spring Boot, React',
        tools: 'Git, Docker, Linux, Postman',
        core: 'DSA, System Design, REST APIs, DBMS'
      });
    } else if (type === 'fullstack') {
      setPersonal({
        full_name: 'Jordan Lee',
        email: 'jordan.lee@devmail.io',
        phone: '+1 (555) 890-1234',
        location: 'Seattle, WA',
        linkedin: 'linkedin.com/in/jordanlee-fullstack',
        github: 'github.com/jordanleedev'
      });
      setSummary('Full-Stack Developer experienced in React, Node.js, and FastAPI. Passionate about building performant user interfaces and secure backends.');
      setSkills({
        languages: 'JavaScript, TypeScript, Python, HTML/CSS, SQL',
        frameworks: 'React 19, Next.js, Express, FastAPI, Tailwind CSS',
        tools: 'Git, Vite, Docker, Vercel, Supabase',
        core: 'Full-Stack Architecture, State Management, UI/UX Design'
      });
    }
  };

  const getPayload = () => ({
    personal,
    summary,
    skills: {
      'Programming Languages': skills.languages,
      'Frameworks & Libraries': skills.frameworks,
      'Developer Tools': skills.tools,
      'Core Competencies': skills.core
    },
    education,
    projects,
    experience
  });

  const handleSave = async () => {
    setSaving(true);
    try {
      const res = await fetch('/api/resumes', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          Authorization: `Bearer ${token}`
        },
        body: JSON.stringify({
          title: `${personal.full_name || 'Candidate'} - ${template}`,
          template_name: template,
          resume_data: getPayload()
        })
      });
      if (res.ok) {
        setSaveSuccess(true);
        setTimeout(() => setSaveSuccess(false), 3000);
      }
    } catch (err) {
      alert('Failed to save resume: ' + err.message);
    } finally {
      setSaving(false);
    }
  };

  const handleDownloadPDF = async () => {
    try {
      const res = await fetch('/api/resumes/export-pdf', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          title: `${personal.full_name || 'Resume'}`,
          template_name: template,
          resume_data: getPayload()
        })
      });
      if (!res.ok) throw new Error('PDF generation failed');

      const blob = await res.blob();
      const url = window.URL.createObjectURL(blob);
      const a = document.createElement('a');
      a.href = url;
      a.download = `${personal.full_name.replace(/\s+/g, '_')}_Resume.pdf`;
      document.body.appendChild(a);
      a.click();
      document.body.removeChild(a);
    } catch (err) {
      alert('Error generating PDF: ' + err.message);
    }
  };

  const handleCopyLatex = async () => {
    try {
      const res = await fetch('/api/resumes/export-latex', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          title: 'Resume',
          template_name: template,
          resume_data: getPayload()
        })
      });
      const data = await res.json();
      await navigator.clipboard.writeText(data.latex_code);
      setLatexCopied(true);
      setTimeout(() => setLatexCopied(false), 2500);
    } catch (err) {
      alert('Failed to generate LaTeX: ' + err.message);
    }
  };

  return (
    <div className="space-y-6">
      {/* Top Header & Presets */}
      <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-4 bg-white p-6 rounded-2xl border border-elevora-border shadow-sm">
        <div>
          <span className="text-xs font-bold text-elevora-blue uppercase tracking-wider">Module 1</span>
          <h2 className="text-2xl font-extrabold text-elevora-navy">Smart Resume Builder</h2>
          <p className="text-xs text-elevora-muted mt-1">
            Build ATS-compliant resumes with instant PDF export and Overleaf LaTeX code.
          </p>
        </div>

        {/* Action Controls */}
        <div className="flex flex-wrap items-center gap-2">
          <button
            onClick={() => handleApplyPreset('cs_grad')}
            className="px-3 py-1.5 rounded-lg border border-slate-300 text-xs font-bold text-slate-700 hover:bg-slate-50 transition"
          >
            ⚡ CS Graduate Preset
          </button>
          <button
            onClick={() => handleApplyPreset('fullstack')}
            className="px-3 py-1.5 rounded-lg border border-slate-300 text-xs font-bold text-slate-700 hover:bg-slate-50 transition"
          >
            ⚡ Full-Stack Preset
          </button>
          <button
            onClick={handleSave}
            disabled={saving}
            className="px-4 py-2 rounded-xl bg-slate-100 hover:bg-slate-200 text-elevora-navy text-xs font-bold transition flex items-center space-x-1.5"
          >
            {saveSuccess ? <Check className="w-3.5 h-3.5 text-emerald-600" /> : <Save className="w-3.5 h-3.5" />}
            <span>{saveSuccess ? 'Saved!' : 'Save'}</span>
          </button>
          <button
            onClick={handleCopyLatex}
            className="px-4 py-2 rounded-xl bg-indigo-50 hover:bg-indigo-100 text-indigo-700 text-xs font-bold transition flex items-center space-x-1.5"
          >
            {latexCopied ? <Check className="w-3.5 h-3.5 text-emerald-600" /> : <Code className="w-3.5 h-3.5" />}
            <span>{latexCopied ? 'LaTeX Copied!' : 'Copy LaTeX'}</span>
          </button>
          <button
            onClick={handleDownloadPDF}
            className="px-4 py-2 rounded-xl bg-elevora-blue hover:bg-elevora-blueDark text-white text-xs font-bold shadow transition flex items-center space-x-1.5"
          >
            <Download className="w-3.5 h-3.5" />
            <span>Download ATS PDF</span>
          </button>
        </div>
      </div>

      {/* Main Builder Grid: Form Editor (Left) & Live Preview (Right) */}
      <div className="grid grid-cols-1 lg:grid-cols-12 gap-6">
        {/* Left: Section Tabs & Inputs (7 cols) */}
        <div className="lg:col-span-7 bg-white rounded-2xl border border-elevora-border shadow-sm p-6 space-y-6">
          {/* Sub-navigation tabs */}
          <div className="flex border-b border-elevora-border space-x-2 overflow-x-auto pb-2">
            {[
              { id: 'personal', label: '1. Contact' },
              { id: 'summary', label: '2. Summary' },
              { id: 'skills', label: '3. Skills' },
              { id: 'education', label: '4. Education' },
              { id: 'projects', label: '5. Projects' },
              { id: 'experience', label: '6. Experience' }
            ].map(tab => (
              <button
                key={tab.id}
                onClick={() => setActiveTab(tab.id)}
                className={`px-3 py-1.5 rounded-lg text-xs font-bold shrink-0 transition ${
                  activeTab === tab.id
                    ? 'bg-elevora-sky text-elevora-blue'
                    : 'text-slate-500 hover:text-elevora-navy hover:bg-slate-50'
                }`}
              >
                {tab.label}
              </button>
            ))}
          </div>

          {/* Form Content by Active Tab */}
          {activeTab === 'personal' && (
            <div className="space-y-4">
              <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
                <div>
                  <label className="block text-xs font-bold text-slate-700 mb-1">Full Name</label>
                  <input
                    type="text"
                    value={personal.full_name}
                    onChange={e => setPersonal({ ...personal, full_name: e.target.value })}
                    className="w-full px-3.5 py-2 bg-slate-50 border border-elevora-border rounded-xl text-sm"
                  />
                </div>
                <div>
                  <label className="block text-xs font-bold text-slate-700 mb-1">Email</label>
                  <input
                    type="email"
                    value={personal.email}
                    onChange={e => setPersonal({ ...personal, email: e.target.value })}
                    className="w-full px-3.5 py-2 bg-slate-50 border border-elevora-border rounded-xl text-sm"
                  />
                </div>
                <div>
                  <label className="block text-xs font-bold text-slate-700 mb-1">Phone</label>
                  <input
                    type="text"
                    value={personal.phone}
                    onChange={e => setPersonal({ ...personal, phone: e.target.value })}
                    className="w-full px-3.5 py-2 bg-slate-50 border border-elevora-border rounded-xl text-sm"
                  />
                </div>
                <div>
                  <label className="block text-xs font-bold text-slate-700 mb-1">Location</label>
                  <input
                    type="text"
                    value={personal.location}
                    onChange={e => setPersonal({ ...personal, location: e.target.value })}
                    className="w-full px-3.5 py-2 bg-slate-50 border border-elevora-border rounded-xl text-sm"
                  />
                </div>
                <div>
                  <label className="block text-xs font-bold text-slate-700 mb-1">LinkedIn Profile</label>
                  <input
                    type="text"
                    value={personal.linkedin}
                    onChange={e => setPersonal({ ...personal, linkedin: e.target.value })}
                    className="w-full px-3.5 py-2 bg-slate-50 border border-elevora-border rounded-xl text-sm"
                  />
                </div>
                <div>
                  <label className="block text-xs font-bold text-slate-700 mb-1">GitHub / Portfolio</label>
                  <input
                    type="text"
                    value={personal.github}
                    onChange={e => setPersonal({ ...personal, github: e.target.value })}
                    className="w-full px-3.5 py-2 bg-slate-50 border border-elevora-border rounded-xl text-sm"
                  />
                </div>
              </div>
            </div>
          )}

          {activeTab === 'summary' && (
            <div className="space-y-4">
              <div>
                <label className="block text-xs font-bold text-slate-700 mb-1">
                  Professional Summary / Career Objective
                </label>
                <textarea
                  rows={5}
                  value={summary}
                  onChange={e => setSummary(e.target.value)}
                  className="w-full p-3.5 bg-slate-50 border border-elevora-border rounded-xl text-sm leading-relaxed"
                  placeholder="Summarize your engineering background and career objectives..."
                ></textarea>
                <p className="text-[11px] text-slate-400 mt-1">
                  Tip: Highlight core technical strengths and specific engineering aspirations.
                </p>
              </div>
            </div>
          )}

          {activeTab === 'skills' && (
            <div className="space-y-4">
              <div>
                <label className="block text-xs font-bold text-slate-700 mb-1">Programming Languages</label>
                <input
                  type="text"
                  value={skills.languages}
                  onChange={e => setSkills({ ...skills, languages: e.target.value })}
                  className="w-full px-3.5 py-2 bg-slate-50 border border-elevora-border rounded-xl text-sm"
                />
              </div>
              <div>
                <label className="block text-xs font-bold text-slate-700 mb-1">Frameworks & Libraries</label>
                <input
                  type="text"
                  value={skills.frameworks}
                  onChange={e => setSkills({ ...skills, frameworks: e.target.value })}
                  className="w-full px-3.5 py-2 bg-slate-50 border border-elevora-border rounded-xl text-sm"
                />
              </div>
              <div>
                <label className="block text-xs font-bold text-slate-700 mb-1">Developer Tools & Platforms</label>
                <input
                  type="text"
                  value={skills.tools}
                  onChange={e => setSkills({ ...skills, tools: e.target.value })}
                  className="w-full px-3.5 py-2 bg-slate-50 border border-elevora-border rounded-xl text-sm"
                />
              </div>
              <div>
                <label className="block text-xs font-bold text-slate-700 mb-1">Core Competencies</label>
                <input
                  type="text"
                  value={skills.core}
                  onChange={e => setSkills({ ...skills, core: e.target.value })}
                  className="w-full px-3.5 py-2 bg-slate-50 border border-elevora-border rounded-xl text-sm"
                />
              </div>
            </div>
          )}

          {activeTab === 'education' && (
            <div className="space-y-4">
              {education.map((edu, idx) => (
                <div key={idx} className="p-4 bg-slate-50 border border-elevora-border rounded-xl space-y-3">
                  <div className="flex justify-between items-center">
                    <span className="text-xs font-bold text-elevora-navy">Education Entry #{idx + 1}</span>
                    {education.length > 1 && (
                      <button
                        onClick={() => setEducation(education.filter((_, i) => i !== idx))}
                        className="text-rose-500 hover:text-rose-700 p-1"
                      >
                        <Trash2 className="w-3.5 h-3.5" />
                      </button>
                    )}
                  </div>
                  <div className="grid grid-cols-1 sm:grid-cols-2 gap-3">
                    <input
                      type="text"
                      placeholder="Degree / Program"
                      value={edu.degree}
                      onChange={e => {
                        const copy = [...education];
                        copy[idx].degree = e.target.value;
                        setEducation(copy);
                      }}
                      className="px-3 py-1.5 bg-white border border-elevora-border rounded-lg text-sm"
                    />
                    <input
                      type="text"
                      placeholder="University / College"
                      value={edu.institution}
                      onChange={e => {
                        const copy = [...education];
                        copy[idx].institution = e.target.value;
                        setEducation(copy);
                      }}
                      className="px-3 py-1.5 bg-white border border-elevora-border rounded-lg text-sm"
                    />
                    <input
                      type="text"
                      placeholder="Years (e.g. 2022 - 2026)"
                      value={edu.year}
                      onChange={e => {
                        const copy = [...education];
                        copy[idx].year = e.target.value;
                        setEducation(copy);
                      }}
                      className="px-3 py-1.5 bg-white border border-elevora-border rounded-lg text-sm"
                    />
                    <input
                      type="text"
                      placeholder="Grade / GPA"
                      value={edu.score}
                      onChange={e => {
                        const copy = [...education];
                        copy[idx].score = e.target.value;
                        setEducation(copy);
                      }}
                      className="px-3 py-1.5 bg-white border border-elevora-border rounded-lg text-sm"
                    />
                  </div>
                </div>
              ))}
              <button
                onClick={() => setEducation([...education, { degree: '', institution: '', year: '', score: '' }])}
                className="w-full py-2 border-2 border-dashed border-slate-300 rounded-xl text-xs font-bold text-slate-600 hover:border-elevora-blue hover:text-elevora-blue transition flex items-center justify-center space-x-1"
              >
                <Plus className="w-4 h-4" />
                <span>Add Education Entry</span>
              </button>
            </div>
          )}

          {activeTab === 'projects' && (
            <div className="space-y-4">
              {projects.map((proj, idx) => (
                <div key={idx} className="p-4 bg-slate-50 border border-elevora-border rounded-xl space-y-3">
                  <div className="flex justify-between items-center">
                    <span className="text-xs font-bold text-elevora-navy">Project Entry #{idx + 1}</span>
                    {projects.length > 1 && (
                      <button
                        onClick={() => setProjects(projects.filter((_, i) => i !== idx))}
                        className="text-rose-500 hover:text-rose-700 p-1"
                      >
                        <Trash2 className="w-3.5 h-3.5" />
                      </button>
                    )}
                  </div>
                  <input
                    type="text"
                    placeholder="Project Title"
                    value={proj.title}
                    onChange={e => {
                      const copy = [...projects];
                      copy[idx].title = e.target.value;
                      setProjects(copy);
                    }}
                    className="w-full px-3 py-1.5 bg-white border border-elevora-border rounded-lg text-sm font-bold"
                  />
                  <input
                    type="text"
                    placeholder="Tech Stack Used (comma-separated)"
                    value={proj.tech_stack}
                    onChange={e => {
                      const copy = [...projects];
                      copy[idx].tech_stack = e.target.value;
                      setProjects(copy);
                    }}
                    className="w-full px-3 py-1.5 bg-white border border-elevora-border rounded-lg text-sm"
                  />
                  <textarea
                    rows={3}
                    placeholder="Bullet points (one per line, starting with strong action verbs and metrics)"
                    value={proj.bullets}
                    onChange={e => {
                      const copy = [...projects];
                      copy[idx].bullets = e.target.value;
                      setProjects(copy);
                    }}
                    className="w-full p-3 bg-white border border-elevora-border rounded-lg text-sm leading-relaxed"
                  ></textarea>
                </div>
              ))}
              <button
                onClick={() => setProjects([...projects, { title: '', tech_stack: '', bullets: '' }])}
                className="w-full py-2 border-2 border-dashed border-slate-300 rounded-xl text-xs font-bold text-slate-600 hover:border-elevora-blue hover:text-elevora-blue transition flex items-center justify-center space-x-1"
              >
                <Plus className="w-4 h-4" />
                <span>Add Project Entry</span>
              </button>
            </div>
          )}

          {activeTab === 'experience' && (
            <div className="space-y-4">
              {experience.map((exp, idx) => (
                <div key={idx} className="p-4 bg-slate-50 border border-elevora-border rounded-xl space-y-3">
                  <div className="flex justify-between items-center">
                    <span className="text-xs font-bold text-elevora-navy">Experience #{idx + 1}</span>
                    <button
                      onClick={() => setExperience(experience.filter((_, i) => i !== idx))}
                      className="text-rose-500 hover:text-rose-700 p-1"
                    >
                      <Trash2 className="w-3.5 h-3.5" />
                    </button>
                  </div>
                  <div className="grid grid-cols-1 sm:grid-cols-3 gap-2">
                    <input
                      type="text"
                      placeholder="Job Title"
                      value={exp.title}
                      onChange={e => {
                        const copy = [...experience];
                        copy[idx].title = e.target.value;
                        setExperience(copy);
                      }}
                      className="px-3 py-1.5 bg-white border border-elevora-border rounded-lg text-sm font-bold"
                    />
                    <input
                      type="text"
                      placeholder="Company"
                      value={exp.company}
                      onChange={e => {
                        const copy = [...experience];
                        copy[idx].company = e.target.value;
                        setExperience(copy);
                      }}
                      className="px-3 py-1.5 bg-white border border-elevora-border rounded-lg text-sm"
                    />
                    <input
                      type="text"
                      placeholder="Duration"
                      value={exp.duration}
                      onChange={e => {
                        const copy = [...experience];
                        copy[idx].duration = e.target.value;
                        setExperience(copy);
                      }}
                      className="px-3 py-1.5 bg-white border border-elevora-border rounded-lg text-sm"
                    />
                  </div>
                  <textarea
                    rows={3}
                    placeholder="Responsibilities & outcomes (one per line)"
                    value={exp.bullets}
                    onChange={e => {
                      const copy = [...experience];
                      copy[idx].bullets = e.target.value;
                      setExperience(copy);
                    }}
                    className="w-full p-3 bg-white border border-elevora-border rounded-lg text-sm leading-relaxed"
                  ></textarea>
                </div>
              ))}
              <button
                onClick={() => setExperience([...experience, { title: '', company: '', duration: '', bullets: '' }])}
                className="w-full py-2 border-2 border-dashed border-slate-300 rounded-xl text-xs font-bold text-slate-600 hover:border-elevora-blue hover:text-elevora-blue transition flex items-center justify-center space-x-1"
              >
                <Plus className="w-4 h-4" />
                <span>Add Experience Entry</span>
              </button>
            </div>
          )}
        </div>

        {/* Right: Live Resume Document Preview (5 cols) */}
        <div className="lg:col-span-5 bg-white rounded-2xl border border-elevora-border shadow-sm p-6 sticky top-24 space-y-4">
          <div className="flex items-center justify-between border-b border-slate-200 pb-3">
            <div className="flex items-center space-x-2">
              <Eye className="w-4 h-4 text-elevora-blue" />
              <h3 className="text-sm font-bold text-elevora-navy">Live ATS Document Preview</h3>
            </div>
            <span className="text-[11px] font-semibold text-slate-500">Letter &bull; Standard ATS</span>
          </div>

          {/* Rendered Resume Document */}
          <div className="p-6 bg-slate-50 rounded-xl border border-slate-200 font-sans text-xs space-y-4 shadow-inner max-h-[700px] overflow-y-auto">
            {/* Header */}
            <div className="text-center border-b border-slate-300 pb-3">
              <h1 className="text-xl font-black text-slate-900 tracking-tight">{personal.full_name || 'Your Full Name'}</h1>
              <p className="text-[11px] text-slate-600 mt-1">
                {[personal.email, personal.phone, personal.location].filter(Boolean).join(' | ')}
              </p>
              <p className="text-[10px] text-elevora-blue mt-0.5">
                {[personal.linkedin, personal.github].filter(Boolean).join(' | ')}
              </p>
            </div>

            {/* Summary */}
            {summary && (
              <div>
                <h4 className="font-bold text-[11px] uppercase tracking-wider text-slate-800 border-b border-slate-300 pb-0.5 mb-1">
                  Professional Summary
                </h4>
                <p className="text-[11px] text-slate-700 leading-relaxed">{summary}</p>
              </div>
            )}

            {/* Technical Skills */}
            <div>
              <h4 className="font-bold text-[11px] uppercase tracking-wider text-slate-800 border-b border-slate-300 pb-0.5 mb-1">
                Technical Skills
              </h4>
              <div className="space-y-0.5 text-[11px] text-slate-700">
                {skills.languages && <p><strong>Languages:</strong> {skills.languages}</p>}
                {skills.frameworks && <p><strong>Frameworks:</strong> {skills.frameworks}</p>}
                {skills.tools && <p><strong>Developer Tools:</strong> {skills.tools}</p>}
                {skills.core && <p><strong>Core:</strong> {skills.core}</p>}
              </div>
            </div>

            {/* Education */}
            {education.length > 0 && (
              <div>
                <h4 className="font-bold text-[11px] uppercase tracking-wider text-slate-800 border-b border-slate-300 pb-0.5 mb-1">
                  Education
                </h4>
                <div className="space-y-2">
                  {education.map((edu, i) => (
                    <div key={i} className="flex justify-between items-baseline text-[11px]">
                      <div>
                        <strong className="text-slate-900">{edu.degree || 'Degree'}</strong>
                        <div className="text-slate-600">{edu.institution}</div>
                      </div>
                      <div className="text-right text-[10px] text-slate-500">
                        <div>{edu.year}</div>
                        <div>{edu.score}</div>
                      </div>
                    </div>
                  ))}
                </div>
              </div>
            )}

            {/* Projects */}
            {projects.length > 0 && (
              <div>
                <h4 className="font-bold text-[11px] uppercase tracking-wider text-slate-800 border-b border-slate-300 pb-0.5 mb-1">
                  Technical Projects
                </h4>
                <div className="space-y-3">
                  {projects.map((proj, i) => (
                    <div key={i} className="text-[11px]">
                      <div className="font-bold text-slate-900">{proj.title}</div>
                      {proj.tech_stack && (
                        <div className="text-[10px] text-elevora-blue font-semibold mb-1">Tech: {proj.tech_stack}</div>
                      )}
                      <ul className="list-disc list-inside space-y-0.5 text-slate-700 text-[10.5px]">
                        {proj.bullets.split('\n').filter(Boolean).map((b, bi) => (
                          <li key={bi}>{b}</li>
                        ))}
                      </ul>
                    </div>
                  ))}
                </div>
              </div>
            )}

            {/* Experience */}
            {experience.length > 0 && (
              <div>
                <h4 className="font-bold text-[11px] uppercase tracking-wider text-slate-800 border-b border-slate-300 pb-0.5 mb-1">
                  Experience & Internships
                </h4>
                <div className="space-y-2">
                  {experience.map((exp, i) => (
                    <div key={i} className="text-[11px]">
                      <div className="flex justify-between items-baseline font-bold text-slate-900">
                        <span>{exp.title} &bull; {exp.company}</span>
                        <span className="text-[10px] text-slate-500">{exp.duration}</span>
                      </div>
                      <ul className="list-disc list-inside space-y-0.5 text-slate-700 text-[10.5px]">
                        {exp.bullets.split('\n').filter(Boolean).map((b, bi) => (
                          <li key={bi}>{b}</li>
                        ))}
                      </ul>
                    </div>
                  ))}
                </div>
              </div>
            )}
          </div>
        </div>
      </div>
    </div>
  );
}
