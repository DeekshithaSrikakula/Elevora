import React, { useState, useEffect } from 'react';
import { Link } from 'react-router-dom';
import { useAuth } from '../context/AuthContext';
import { 
  FileText, 
  FileSearch, 
  Crosshair, 
  Map, 
  Sparkles, 
  TrendingUp, 
  ArrowRight, 
  CheckCircle2, 
  Clock, 
  Download,
  AlertCircle
} from 'lucide-react';

export default function Dashboard() {
  const { token, user } = useAuth();
  const [stats, setStats] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetch('/api/dashboard/stats', {
      headers: { Authorization: `Bearer ${token}` }
    })
      .then(res => res.json())
      .then(data => {
        setStats(data);
        setLoading(false);
      })
      .catch(() => setLoading(false));
  }, [token]);

  if (loading) {
    return (
      <div className="p-8 flex items-center justify-center">
        <div className="w-8 h-8 border-4 border-elevora-blue border-t-transparent rounded-full animate-spin"></div>
      </div>
    );
  }

  const readinessIndex = stats?.readiness_index || 48;

  return (
    <div className="space-y-6">
      {/* Placement Readiness Hero Banner */}
      <div className="relative overflow-hidden rounded-2xl bg-gradient-to-r from-elevora-navy via-[#1c385f] to-elevora-blue text-white p-6 sm:p-8 shadow-lg">
        <div className="relative z-10 max-w-2xl">
          <span className="inline-block px-3 py-1 rounded-full text-xs font-bold uppercase tracking-wider bg-white/15 text-elevora-sky border border-white/20 mb-3">
            Placement Readiness Hub
          </span>
          <h2 className="text-2xl sm:text-3xl font-extrabold mb-2">
            Welcome back, {stats?.user_name || user?.full_name || 'Candidate'} 👋
          </h2>
          <p className="text-elevora-sky/90 text-sm leading-relaxed mb-6">
            Target Career Goal: <strong className="text-white">{stats?.target_role || 'Software Engineer'}</strong>. Elevora continuously calculates your ATS scores, bridges missing skill requirements, and accelerates your placement readiness.
          </p>
          <div className="flex flex-wrap items-center gap-3">
            <Link
              to="/job-match"
              className="bg-white text-elevora-navy hover:bg-slate-100 px-5 py-2.5 rounded-xl text-sm font-bold shadow transition flex items-center space-x-2"
            >
              <Crosshair className="w-4 h-4 text-elevora-blue" />
              <span>Match Target Job</span>
            </Link>
            <Link
              to="/analyzer"
              className="bg-white/10 hover:bg-white/20 text-white border border-white/30 px-5 py-2.5 rounded-xl text-sm font-semibold transition flex items-center space-x-2"
            >
              <FileSearch className="w-4 h-4 text-elevora-sky" />
              <span>Scan Existing Resume</span>
            </Link>
          </div>
        </div>
      </div>

      {/* Metric Cards Grid */}
      <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
        {/* Card 1 */}
        <div className="bg-white p-5 rounded-2xl border border-elevora-border shadow-sm flex items-center space-x-4">
          <div className="w-12 h-12 rounded-xl bg-blue-50 text-elevora-blue flex items-center justify-center shrink-0">
            <FileText className="w-6 h-6" />
          </div>
          <div>
            <div className="text-2xl font-black text-elevora-navy">{stats?.total_resumes ?? 0}</div>
            <div className="text-xs font-bold text-slate-500">Resumes Created</div>
          </div>
        </div>

        {/* Card 2 */}
        <div className="bg-white p-5 rounded-2xl border border-elevora-border shadow-sm flex items-center space-x-4">
          <div className="w-12 h-12 rounded-xl bg-indigo-50 text-indigo-600 flex items-center justify-center shrink-0">
            <FileSearch className="w-6 h-6" />
          </div>
          <div>
            <div className="text-2xl font-black text-elevora-navy">
              {stats?.latest_ats_score !== null ? `${stats.latest_ats_score}/100` : 'Pending'}
            </div>
            <div className="text-xs font-bold text-slate-500">Latest ATS Score</div>
          </div>
        </div>

        {/* Card 3 */}
        <div className="bg-white p-5 rounded-2xl border border-elevora-border shadow-sm flex items-center space-x-4">
          <div className="w-12 h-12 rounded-xl bg-emerald-50 text-emerald-600 flex items-center justify-center shrink-0">
            <Crosshair className="w-6 h-6" />
          </div>
          <div>
            <div className="text-2xl font-black text-elevora-navy">
              {stats?.latest_job_match !== null ? `${stats.latest_job_match}%` : 'Pending'}
            </div>
            <div className="text-xs font-bold text-slate-500">Target Job Fit</div>
          </div>
        </div>

        {/* Card 4 */}
        <div className="bg-white p-5 rounded-2xl border border-elevora-border shadow-sm flex items-center space-x-4">
          <div className="w-12 h-12 rounded-xl bg-amber-50 text-amber-600 flex items-center justify-center shrink-0">
            <Map className="w-6 h-6" />
          </div>
          <div>
            <div className="text-2xl font-black text-elevora-navy">
              {stats?.completed_roadmaps ?? 0} / {stats?.total_roadmaps ?? 0}
            </div>
            <div className="text-xs font-bold text-slate-500">Roadmap Milestones</div>
          </div>
        </div>
      </div>

      {/* Placement Readiness Index & Recommended Action */}
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        {/* Readiness Index */}
        <div className="bg-white p-6 rounded-2xl border border-elevora-border shadow-sm space-y-4">
          <div className="flex items-center justify-between">
            <h3 className="text-base font-bold text-elevora-navy">Placement Readiness Index</h3>
            <span className="text-xs font-bold px-2 py-0.5 rounded-full bg-elevora-sky text-elevora-blue">
              AI Forecast
            </span>
          </div>

          <div className="text-center py-4">
            <div className="inline-flex items-center justify-center w-28 h-28 rounded-full border-8 border-elevora-blue/20 border-t-elevora-blue text-3xl font-black text-elevora-navy shadow-inner">
              {readinessIndex}%
            </div>
            <p className="text-xs font-bold text-slate-600 mt-3">
              {readinessIndex >= 75 ? '🔥 Placement Ready' : readinessIndex >= 50 ? '📈 Good Momentum — Bridge Minor Gaps' : '⚠️ Foundational Prep Required'}
            </p>
            <p className="text-[11px] text-slate-400 mt-1">Weighted: 50% Resume ATS + 50% Job Fit</p>
          </div>

          <div className="space-y-2 text-xs font-medium text-slate-600 border-t border-slate-100 pt-3">
            <div className="flex justify-between">
              <span>ATS Resume Baseline:</span>
              <strong className="text-elevora-navy">{stats?.latest_ats_score || 50}/100</strong>
            </div>
            <div className="flex justify-between">
              <span>Skill Requirement Coverage:</span>
              <strong className="text-elevora-navy">{stats?.latest_job_match || 45}%</strong>
            </div>
          </div>
        </div>

        {/* Recommended Next Action */}
        <div className="lg:col-span-2 bg-white p-6 rounded-2xl border border-elevora-border shadow-sm flex flex-col justify-between">
          <div>
            <div className="flex items-center space-x-2 text-elevora-blue font-bold text-xs uppercase tracking-wider mb-2">
              <Sparkles className="w-4 h-4" />
              <span>Recommended Next Action</span>
            </div>
            <h3 className="text-xl font-bold text-elevora-navy mb-2">
              {stats?.latest_ats_score === null 
                ? 'Scan or Create Your Primary ATS Resume'
                : stats?.latest_job_match === null
                ? 'Run Skill Gap Analysis Against a Target Job'
                : 'Work on Priority Roadmap Milestones'}
            </h3>
            <p className="text-sm text-slate-600 leading-relaxed mb-6">
              {stats?.latest_ats_score === null
                ? 'Upload your resume to check ATS keyword density, weak bullet points, and section formatting before campus applications.'
                : stats?.latest_job_match === null
                ? 'Paste the description of your dream job role to identify missing mandatory skills and generate tailored study plans.'
                : 'Follow your 3-phase roadmap, check off weekly milestones, and add hands-on projects to your resume.'}
            </p>
          </div>

          <div className="flex items-center space-x-3">
            {stats?.latest_ats_score === null ? (
              <Link to="/analyzer" className="bg-elevora-blue hover:bg-elevora-blueDark text-white px-5 py-2.5 rounded-xl text-sm font-bold shadow transition flex items-center space-x-2">
                <span>Start Resume Scan</span>
                <ArrowRight className="w-4 h-4" />
              </Link>
            ) : stats?.latest_job_match === null ? (
              <Link to="/job-match" className="bg-elevora-blue hover:bg-elevora-blueDark text-white px-5 py-2.5 rounded-xl text-sm font-bold shadow transition flex items-center space-x-2">
                <span>Analyze Job Description</span>
                <ArrowRight className="w-4 h-4" />
              </Link>
            ) : (
              <Link to="/roadmaps" className="bg-elevora-blue hover:bg-elevora-blueDark text-white px-5 py-2.5 rounded-xl text-sm font-bold shadow transition flex items-center space-x-2">
                <span>Continue Roadmap</span>
                <ArrowRight className="w-4 h-4" />
              </Link>
            )}
          </div>
        </div>
      </div>

      {/* Recent Resumes & Active Roadmaps */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        {/* Saved Resumes */}
        <div className="bg-white p-6 rounded-2xl border border-elevora-border shadow-sm space-y-4">
          <div className="flex items-center justify-between">
            <h3 className="text-base font-bold text-elevora-navy">Saved Resumes</h3>
            <Link to="/builder" className="text-xs font-bold text-elevora-blue hover:underline">
              + New Resume
            </Link>
          </div>

          {stats?.recent_resumes && stats.recent_resumes.length > 0 ? (
            <div className="space-y-3">
              {stats.recent_resumes.map((r) => (
                <div key={r.id} className="p-3 bg-slate-50 border border-slate-200 rounded-xl flex items-center justify-between">
                  <div className="flex items-center space-x-3">
                    <FileText className="w-5 h-5 text-elevora-blue" />
                    <div>
                      <h4 className="text-sm font-bold text-elevora-navy">{r.title}</h4>
                      <p className="text-[11px] text-slate-500">{r.template_name} &bull; {r.created_at}</p>
                    </div>
                  </div>
                  <Link
                    to="/builder"
                    className="p-2 text-slate-600 hover:text-elevora-blue hover:bg-white rounded-lg transition"
                    title="Edit in Builder"
                  >
                    <ArrowRight className="w-4 h-4" />
                  </Link>
                </div>
              ))}
            </div>
          ) : (
            <div className="text-center py-8 text-xs text-slate-400">
              No resumes created yet. Use the Smart Resume Builder to craft one!
            </div>
          )}
        </div>

        {/* Active Learning Roadmaps */}
        <div className="bg-white p-6 rounded-2xl border border-elevora-border shadow-sm space-y-4">
          <div className="flex items-center justify-between">
            <h3 className="text-base font-bold text-elevora-navy">Active Roadmaps</h3>
            <Link to="/roadmaps" className="text-xs font-bold text-elevora-blue hover:underline">
              View All
            </Link>
          </div>

          {stats?.active_roadmaps && stats.active_roadmaps.length > 0 ? (
            <div className="space-y-3">
              {stats.active_roadmaps.map((rm) => (
                <div key={rm.id} className="p-3 bg-slate-50 border border-slate-200 rounded-xl flex items-center justify-between">
                  <div className="flex items-center space-x-3">
                    <Map className="w-5 h-5 text-emerald-600" />
                    <div>
                      <h4 className="text-sm font-bold text-elevora-navy">{rm.skill_name}</h4>
                      <p className="text-[11px] text-slate-500">Status: {rm.status || 'In Progress'}</p>
                    </div>
                  </div>
                  <Link
                    to="/roadmaps"
                    className="p-2 text-slate-600 hover:text-emerald-600 hover:bg-white rounded-lg transition"
                  >
                    <ArrowRight className="w-4 h-4" />
                  </Link>
                </div>
              ))}
            </div>
          ) : (
            <div className="text-center py-8 text-xs text-slate-400">
              No active roadmaps. Scan a job description to bridge your skill gaps!
            </div>
          )}
        </div>
      </div>
    </div>
  );
}
