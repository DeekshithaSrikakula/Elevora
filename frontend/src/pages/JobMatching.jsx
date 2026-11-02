import React, { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { useAuth } from '../context/AuthContext';
import { 
  Crosshair, 
  CheckCircle2, 
  AlertCircle, 
  Sparkles, 
  ArrowRight, 
  Map, 
  Building, 
  Briefcase 
} from 'lucide-react';

export default function JobMatching() {
  const { token } = useAuth();
  const navigate = useNavigate();

  const [jobTitle, setJobTitle] = useState('Junior Full-Stack / Backend Engineer');
  const [company, setCompany] = useState('Google / Tech Innovators');
  const [candidateSkills, setCandidateSkills] = useState('Python, JavaScript, React, SQL, Git, HTML, CSS');
  const [jobText, setJobText] = useState(
    `We are seeking a Junior Software Engineer with a passion for web development and clean code.\n\n` +
    `Requirements:\n` +
    `- Proficiency in Python, FastAPI, or Node.js.\n` +
    `- Strong familiarity with Git, Docker, and REST APIs.\n` +
    `- Experience with PostgreSQL or relational databases.\n` +
    `- Basic understanding of cloud infrastructure (AWS/GCP) is a plus.\n` +
    `- Solid grasp of Data Structures and Algorithms.`
  );

  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState(null);
  const [error, setError] = useState('');

  const handleMatch = async (e) => {
    e.preventDefault();
    setLoading(true);
    setError('');

    const skillsArray = candidateSkills.split(',').map(s => s.trim()).filter(Boolean);

    try {
      const res = await fetch('/api/job/match', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          Authorization: `Bearer ${token}`
        },
        body: JSON.stringify({
          job_title: jobTitle,
          company: company,
          job_text: jobText,
          candidate_skills: skillsArray
        })
      });

      if (!res.ok) {
        const errData = await res.json();
        throw new Error(errData.detail || 'Job matching failed');
      }

      const data = await res.json();
      setResult(data);
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  const handleGenerateRoadmap = async (skillName) => {
    try {
      await fetch('/api/roadmaps/generate', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          Authorization: `Bearer ${token}`
        },
        body: JSON.stringify({ skill_name: skillName })
      });
      navigate('/roadmaps');
    } catch (err) {
      alert('Failed to launch roadmap: ' + err.message);
    }
  };

  return (
    <div className="space-y-6">
      {/* Top Header */}
      <div className="bg-white p-6 rounded-2xl border border-elevora-border shadow-sm">
        <span className="text-xs font-bold text-elevora-blue uppercase tracking-wider">Module 3</span>
        <h2 className="text-2xl font-extrabold text-elevora-navy">Job Intelligence & Skill Gap Analyzer</h2>
        <p className="text-xs text-elevora-muted mt-1">
          Paste any job description to uncover mandatory skills, calculate your 70/30 weighted match score, and prioritize missing tools.
        </p>
      </div>

      {/* Input Form */}
      <div className="bg-white p-6 sm:p-8 rounded-2xl border border-elevora-border shadow-sm">
        <form onSubmit={handleMatch} className="space-y-4">
          <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
            <div>
              <label className="block text-xs font-bold text-slate-700 mb-1">Target Job Title</label>
              <div className="relative">
                <Briefcase className="w-4 h-4 text-slate-400 absolute left-3.5 top-3" />
                <input
                  type="text"
                  required
                  value={jobTitle}
                  onChange={e => setJobTitle(e.target.value)}
                  className="w-full pl-10 pr-3.5 py-2.5 bg-slate-50 border border-elevora-border rounded-xl text-sm"
                  placeholder="e.g. Junior Backend Developer"
                />
              </div>
            </div>

            <div>
              <label className="block text-xs font-bold text-slate-700 mb-1">Target Employer / Company</label>
              <div className="relative">
                <Building className="w-4 h-4 text-slate-400 absolute left-3.5 top-3" />
                <input
                  type="text"
                  required
                  value={company}
                  onChange={e => setCompany(e.target.value)}
                  className="w-full pl-10 pr-3.5 py-2.5 bg-slate-50 border border-elevora-border rounded-xl text-sm"
                  placeholder="e.g. Stripe / Microsoft"
                />
              </div>
            </div>
          </div>

          <div>
            <label className="block text-xs font-bold text-slate-700 mb-1">
              Your Current Technical Skills (comma-separated)
            </label>
            <input
              type="text"
              required
              value={candidateSkills}
              onChange={e => setCandidateSkills(e.target.value)}
              className="w-full px-3.5 py-2.5 bg-slate-50 border border-elevora-border rounded-xl text-sm"
              placeholder="e.g. Python, SQL, React, Git, JavaScript"
            />
          </div>

          <div>
            <label className="block text-xs font-bold text-slate-700 mb-1">
              Paste Complete Job Description Text
            </label>
            <textarea
              rows={6}
              required
              value={jobText}
              onChange={e => setJobText(e.target.value)}
              className="w-full p-3.5 bg-slate-50 border border-elevora-border rounded-xl text-sm leading-relaxed"
              placeholder="Paste the full job post requirements, qualifications, and role responsibilities..."
            ></textarea>
          </div>

          {error && (
            <div className="p-3 bg-rose-50 border border-rose-200 text-rose-700 text-xs font-semibold rounded-xl flex items-center space-x-2">
              <AlertCircle className="w-4 h-4 shrink-0" />
              <span>{error}</span>
            </div>
          )}

          <div className="flex justify-end">
            <button
              type="submit"
              disabled={loading}
              className="px-6 py-2.5 bg-elevora-blue hover:bg-elevora-blueDark text-white text-xs font-bold rounded-xl shadow transition disabled:opacity-50 flex items-center space-x-2"
            >
              {loading ? (
                <div className="w-4 h-4 border-2 border-white border-t-transparent rounded-full animate-spin"></div>
              ) : (
                <>
                  <Crosshair className="w-4 h-4" />
                  <span>Execute Dual-Vector Gap Analysis</span>
                </>
              )}
            </button>
          </div>
        </form>
      </div>

      {/* Results View */}
      {result && (
        <div className="space-y-6">
          {/* Match Score Banner */}
          <div className="bg-white p-6 rounded-2xl border border-elevora-border shadow-sm flex flex-col sm:flex-row items-center justify-between gap-6">
            <div className="flex items-center space-x-6">
              <div className="w-24 h-24 rounded-full border-8 border-elevora-blue/20 border-t-elevora-blue flex items-center justify-center font-black text-2xl text-elevora-navy shrink-0 shadow-inner">
                {result.match_percentage}%
              </div>
              <div>
                <span className="text-xs font-bold uppercase tracking-wider px-2.5 py-0.5 rounded-full bg-elevora-sky text-elevora-blue">
                  Role Alignment Score
                </span>
                <h3 className="text-xl font-bold text-elevora-navy mt-1.5">{result.job_title} &bull; {result.company}</h3>
                <p className="text-xs text-slate-500 mt-0.5">{result.score_explanation}</p>
              </div>
            </div>

            <div className="flex items-center space-x-3 text-xs font-semibold">
              <div className="px-3 py-2 bg-emerald-50 text-emerald-700 border border-emerald-200 rounded-xl text-center">
                <span className="block font-black text-base">{result.matching_skills?.length || 0}</span>
                <span>Matching Skills</span>
              </div>
              <div className="px-3 py-2 bg-rose-50 text-rose-700 border border-rose-200 rounded-xl text-center">
                <span className="block font-black text-base">{result.missing_skills?.length || 0}</span>
                <span>Missing Skills</span>
              </div>
            </div>
          </div>

          {/* Breakdown Grid: Matching vs Missing */}
          <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
            {/* Matching Skills */}
            <div className="bg-white p-6 rounded-2xl border border-elevora-border shadow-sm space-y-4">
              <div className="flex items-center space-x-2">
                <CheckCircle2 className="w-5 h-5 text-emerald-600" />
                <h4 className="text-sm font-bold text-elevora-navy">Matching Technical Skills</h4>
              </div>
              <div className="flex flex-wrap gap-2">
                {result.matching_skills && result.matching_skills.length > 0 ? (
                  result.matching_skills.map((s, i) => (
                    <span key={i} className="px-3 py-1.5 rounded-xl bg-emerald-50 text-emerald-700 border border-emerald-200 text-xs font-bold flex items-center space-x-1">
                      <span>✓</span>
                      <span>{s}</span>
                    </span>
                  ))
                ) : (
                  <p className="text-xs text-slate-400">No overlapping skills found in job requirements.</p>
                )}
              </div>
            </div>

            {/* Missing Skills with 1-Click Roadmap Trigger */}
            <div className="bg-white p-6 rounded-2xl border border-elevora-border shadow-sm space-y-4">
              <div className="flex items-center space-x-2">
                <AlertCircle className="w-5 h-5 text-rose-500" />
                <h4 className="text-sm font-bold text-elevora-navy">Missing Skills & Bridge Priority</h4>
              </div>

              {result.missing_skills && result.missing_skills.length > 0 ? (
                <div className="space-y-2.5">
                  {result.missing_skills.map((skill, i) => {
                    const priority = result.priority_breakdown?.high?.includes(skill)
                      ? 'High'
                      : result.priority_breakdown?.medium?.includes(skill)
                      ? 'Medium'
                      : 'Low';

                    return (
                      <div key={i} className="p-3 bg-slate-50 border border-slate-200 rounded-xl flex items-center justify-between">
                        <div className="flex items-center space-x-2">
                          <span className={`text-[10px] font-black uppercase tracking-wider px-2 py-0.5 rounded-full ${
                            priority === 'High' 
                              ? 'bg-rose-100 text-rose-700' 
                              : priority === 'Medium' 
                              ? 'bg-amber-100 text-amber-700' 
                              : 'bg-slate-200 text-slate-700'
                          }`}>
                            {priority}
                          </span>
                          <span className="text-xs font-bold text-slate-800 capitalize">{skill}</span>
                        </div>
                        <button
                          onClick={() => handleGenerateRoadmap(skill)}
                          className="px-2.5 py-1 rounded-lg bg-elevora-sky hover:bg-elevora-blue hover:text-white text-elevora-blue text-xs font-bold transition flex items-center space-x-1"
                        >
                          <Map className="w-3.5 h-3.5" />
                          <span>Generate Roadmap</span>
                        </button>
                      </div>
                    );
                  })}
                </div>
              ) : (
                <p className="text-xs text-emerald-700 font-semibold bg-emerald-50 p-3 rounded-lg border border-emerald-200">
                  🎉 Exceptional match! You possess all extracted technical requirements for this role.
                </p>
              )}
            </div>
          </div>
        </div>
      )}
    </div>
  );
}
