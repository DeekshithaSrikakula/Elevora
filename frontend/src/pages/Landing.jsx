import React from 'react';
import { Link, useNavigate } from 'react-router-dom';
import { useAuth } from '../context/AuthContext';
import { 
  Sparkles, 
  Rocket, 
  Play, 
  FileText, 
  FileSearch, 
  Crosshair, 
  Map, 
  CheckCircle2, 
  Award, 
  ArrowRight,
  TrendingUp,
  Cpu
} from 'lucide-react';

export default function Landing() {
  const { isAuthenticated, user, loginAsDemo } = useAuth();
  const navigate = useNavigate();

  const handleDemo = () => {
    loginAsDemo();
    navigate('/dashboard');
  };

  return (
    <div className="min-h-screen bg-white">
      {/* Hero Section */}
      <section className="relative overflow-hidden pt-12 pb-20 md:pt-20 md:pb-28 border-b border-elevora-border bg-gradient-to-b from-[#F5F8FE] via-white to-white">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 text-center relative z-10">
          {/* Badge */}
          <div className="inline-flex items-center space-x-2 px-4 py-1.5 rounded-full bg-elevora-sky text-elevora-blue border border-elevora-blue/20 text-xs sm:text-sm font-bold uppercase tracking-wider mb-8 shadow-sm">
            <span>🎓 Designed for Students & Fresh Graduates</span>
          </div>

          {/* Heading */}
          <h1 className="text-4xl sm:text-6xl font-extrabold text-elevora-navy tracking-tight max-w-4xl mx-auto leading-tight sm:leading-none mb-6">
            Your Skills. Your Growth. <br />
            <span className="text-elevora-blue">Your Future.</span>
          </h1>

          {/* Subtitle */}
          <p className="text-lg text-elevora-muted max-w-2xl mx-auto leading-relaxed mb-10">
            Transform your academic achievements into a compelling tech career. Elevora helps you craft ATS-compliant resumes, detect missing skills against target job descriptions, and master actionable learning roadmaps.
          </p>

          {/* CTA Buttons */}
          <div className="flex flex-col sm:flex-row items-center justify-center gap-4 max-w-md mx-auto mb-16">
            {isAuthenticated ? (
              <>
                <Link
                  to="/dashboard"
                  className="w-full sm:w-auto bg-elevora-blue hover:bg-elevora-blueDark text-white px-8 py-3.5 rounded-xl text-base font-bold shadow-lg shadow-elevora-blue/25 hover:shadow-xl transition flex items-center justify-center space-x-2"
                >
                  <Rocket className="w-5 h-5" />
                  <span>Go to Candidate Dashboard</span>
                </Link>
                <Link
                  to="/builder"
                  className="w-full sm:w-auto bg-slate-100 hover:bg-slate-200 text-elevora-navy border border-slate-300 px-8 py-3.5 rounded-xl text-base font-bold transition flex items-center justify-center space-x-2"
                >
                  <FileText className="w-4 h-4 text-elevora-blue" />
                  <span>Resume Builder</span>
                </Link>
              </>
            ) : (
              <>
                <Link
                  to="/register"
                  className="w-full sm:w-auto bg-elevora-blue hover:bg-elevora-blueDark text-white px-8 py-3.5 rounded-xl text-base font-bold shadow-lg shadow-elevora-blue/25 hover:shadow-xl transition flex items-center justify-center space-x-2"
                >
                  <Rocket className="w-5 h-5" />
                  <span>Start Free &bull; No Credit Card</span>
                </Link>
                <button
                  onClick={handleDemo}
                  className="w-full sm:w-auto bg-slate-100 hover:bg-slate-200 text-elevora-navy border border-slate-300 px-8 py-3.5 rounded-xl text-base font-bold transition flex items-center justify-center space-x-2"
                >
                  <Play className="w-4 h-4 text-elevora-blue" />
                  <span>Explore Live Demo (1-Click)</span>
                </button>
              </>
            )}
          </div>

          {/* Proof Highlights */}
          <div className="grid grid-cols-2 md:grid-cols-4 gap-4 max-w-4xl mx-auto">
            <div className="p-4 rounded-xl border border-elevora-border bg-white shadow-sm text-left">
              <div className="text-2xl font-black text-elevora-blue mb-1">0–100</div>
              <div className="text-xs font-bold text-elevora-slate">Explainable ATS Scoring</div>
              <p className="text-[11px] text-elevora-muted mt-0.5">Strict keyword & section weighting</p>
            </div>
            <div className="p-4 rounded-xl border border-elevora-border bg-white shadow-sm text-left">
              <div className="text-2xl font-black text-elevora-navy mb-1">ReportLab</div>
              <div className="text-xs font-bold text-elevora-slate">Pure-Python ATS PDF</div>
              <p className="text-[11px] text-elevora-muted mt-0.5">Zero external binary crashes</p>
            </div>
            <div className="p-4 rounded-xl border border-elevora-border bg-white shadow-sm text-left">
              <div className="text-2xl font-black text-elevora-blue mb-1">70 / 30</div>
              <div className="text-xs font-bold text-elevora-slate">Weighted Job Matching</div>
              <p className="text-[11px] text-elevora-muted mt-0.5">Mandatory vs. preferred skills</p>
            </div>
            <div className="p-4 rounded-xl border border-elevora-border bg-white shadow-sm text-left">
              <div className="text-2xl font-black text-emerald-600 mb-1">3-Phase</div>
              <div className="text-xs font-bold text-elevora-slate">Free Learning Roadmaps</div>
              <p className="text-[11px] text-elevora-muted mt-0.5">Official docs & free exercises</p>
            </div>
          </div>
        </div>
      </section>

      {/* Feature Grid Section */}
      <section className="py-20 bg-slate-50 border-b border-elevora-border">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="text-center max-w-2xl mx-auto mb-16">
            <h2 className="text-3xl font-extrabold text-elevora-navy">Four Core Career Engines</h2>
            <p className="text-slate-600 mt-2">Everything a student needs to get hired in tech, engineered without clutter.</p>
          </div>

          <div className="grid md:grid-cols-2 gap-8 max-w-5xl mx-auto">
            {/* Card 1 */}
            <div className="bg-white p-8 rounded-2xl border border-elevora-border shadow-sm hover:shadow-md transition">
              <div className="w-12 h-12 rounded-xl bg-elevora-sky flex items-center justify-center text-elevora-blue mb-5">
                <FileText className="w-6 h-6" />
              </div>
              <h3 className="text-xl font-bold text-elevora-navy mb-2">Smart Resume Builder</h3>
              <p className="text-sm text-slate-600 leading-relaxed mb-4">
                Structured forms with pre-filled CS templates, live formatting preview, ReportLab direct PDF generation, and Overleaf-ready LaTeX code.
              </p>
              <ul className="space-y-2 text-xs font-semibold text-slate-700">
                <li className="flex items-center space-x-2"><CheckCircle2 className="w-4 h-4 text-emerald-500" /><span>Instant presets for Computer Science graduates</span></li>
                <li className="flex items-center space-x-2"><CheckCircle2 className="w-4 h-4 text-emerald-500" /><span>Zero-LaTeX pure PDF export built for ATS parsers</span></li>
              </ul>
            </div>

            {/* Card 2 */}
            <div className="bg-white p-8 rounded-2xl border border-elevora-border shadow-sm hover:shadow-md transition">
              <div className="w-12 h-12 rounded-xl bg-elevora-sky flex items-center justify-center text-elevora-blue mb-5">
                <FileSearch className="w-6 h-6" />
              </div>
              <h3 className="text-xl font-bold text-elevora-navy mb-2">AI Resume Analyzer & ATS Scorecard</h3>
              <p className="text-sm text-slate-600 leading-relaxed mb-4">
                Drag-and-drop existing PDF, DOCX, or TXT resumes to audit section completeness, contact links, keyword density, and weak bullet points.
              </p>
              <ul className="space-y-2 text-xs font-semibold text-slate-700">
                <li className="flex items-center space-x-2"><CheckCircle2 className="w-4 h-4 text-emerald-500" /><span>Explainable 0–100 score breakdown across 4 pillars</span></li>
                <li className="flex items-center space-x-2"><CheckCircle2 className="w-4 h-4 text-emerald-500" /><span>Action verb transformation suggestions for bullets</span></li>
              </ul>
            </div>

            {/* Card 3 */}
            <div className="bg-white p-8 rounded-2xl border border-elevora-border shadow-sm hover:shadow-md transition">
              <div className="w-12 h-12 rounded-xl bg-elevora-sky flex items-center justify-center text-elevora-blue mb-5">
                <Crosshair className="w-6 h-6" />
              </div>
              <h3 className="text-xl font-bold text-elevora-navy mb-2">Job Matcher & Skill Gap Analyzer</h3>
              <p className="text-sm text-slate-600 leading-relaxed mb-4">
                Paste any job description from LinkedIn or campus drives. Elevora extracts mandatory skills vs. nice-to-haves and prioritizes missing requirements.
              </p>
              <ul className="space-y-2 text-xs font-semibold text-slate-700">
                <li className="flex items-center space-x-2"><CheckCircle2 className="w-4 h-4 text-emerald-500" /><span>70% mandatory + 30% preferred weighted scoring</span></li>
                <li className="flex items-center space-x-2"><CheckCircle2 className="w-4 h-4 text-emerald-500" /><span>1-click handoff from missing skill to learning roadmap</span></li>
              </ul>
            </div>

            {/* Card 4 */}
            <div className="bg-white p-8 rounded-2xl border border-elevora-border shadow-sm hover:shadow-md transition">
              <div className="w-12 h-12 rounded-xl bg-elevora-sky flex items-center justify-center text-elevora-blue mb-5">
                <Map className="w-6 h-6" />
              </div>
              <h3 className="text-xl font-bold text-elevora-navy mb-2">Personalized Learning Roadmaps</h3>
              <p className="text-sm text-slate-600 leading-relaxed mb-4">
                Generate tailored 3-phase weekly curricula for any missing technical skill, complete with verified free documentation links and hands-on milestones.
              </p>
              <ul className="space-y-2 text-xs font-semibold text-slate-700">
                <li className="flex items-center space-x-2"><CheckCircle2 className="w-4 h-4 text-emerald-500" /><span>Curated official docs & free interactive tutorials</span></li>
                <li className="flex items-center space-x-2"><CheckCircle2 className="w-4 h-4 text-emerald-500" /><span>Persistent milestone checklist to track mastery</span></li>
              </ul>
            </div>
          </div>
        </div>
      </section>

      {/* Footer */}
      <footer className="py-10 bg-white text-center text-xs text-slate-500 border-t border-slate-200">
        <p className="font-semibold text-slate-700">ELEVORA &bull; Your Skills. Your Growth. Your Future.</p>
        <p className="mt-1">Modern Career Intelligence & Placement Readiness SaaS</p>
      </footer>
    </div>
  );
}
