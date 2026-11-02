import React, { useState } from 'react';
import { useAuth } from '../context/AuthContext';
import { 
  FileSearch, 
  Upload, 
  CheckCircle2, 
  AlertTriangle, 
  Sparkles, 
  ArrowRight,
  ShieldCheck,
  FileText
} from 'lucide-react';

export default function ResumeAnalyzer() {
  const { token } = useAuth();
  const [file, setFile] = useState(null);
  const [loading, setLoading] = useState(false);
  const [analysis, setAnalysis] = useState(null);
  const [error, setError] = useState('');

  const handleFileChange = (e) => {
    if (e.target.files && e.target.files[0]) {
      setFile(e.target.files[0]);
    }
  };

  const handleUpload = async (e) => {
    e.preventDefault();
    if (!file) return;

    setLoading(true);
    setError('');
    try {
      const formData = new FormData();
      formData.append('file', file);

      const res = await fetch('/api/resume/analyze-file', {
        method: 'POST',
        headers: { Authorization: `Bearer ${token}` },
        body: formData
      });

      if (!res.ok) {
        const errData = await res.json();
        throw new Error(errData.detail || 'Analysis failed');
      }

      const data = await res.json();
      setAnalysis(data);
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="space-y-6">
      {/* Top Banner */}
      <div className="bg-white p-6 rounded-2xl border border-elevora-border shadow-sm">
        <span className="text-xs font-bold text-elevora-blue uppercase tracking-wider">Module 2</span>
        <h2 className="text-2xl font-extrabold text-elevora-navy">AI Resume Analyzer & ATS Scorecard</h2>
        <p className="text-xs text-elevora-muted mt-1">
          Upload any PDF, DOCX, or TXT resume to audit keyword density, structural completeness, and quantifiable impact.
        </p>
      </div>

      {/* Upload Box */}
      <div className="bg-white p-6 sm:p-8 rounded-2xl border border-elevora-border shadow-sm">
        <form onSubmit={handleUpload} className="space-y-4">
          <div className="border-2 border-dashed border-slate-300 hover:border-elevora-blue rounded-2xl p-8 text-center transition bg-slate-50/50">
            <Upload className="w-10 h-10 text-elevora-blue mx-auto mb-3" />
            <h4 className="text-sm font-bold text-elevora-navy mb-1">
              {file ? file.name : 'Drag & drop your resume here, or browse files'}
            </h4>
            <p className="text-xs text-slate-500 mb-4">Supported formats: PDF, DOCX, TXT (Max 10MB)</p>
            <label className="inline-flex items-center px-4 py-2 rounded-xl bg-white border border-slate-300 hover:bg-slate-50 text-xs font-bold text-elevora-navy shadow-sm cursor-pointer transition">
              <span>Choose File</span>
              <input
                type="file"
                accept=".pdf,.docx,.txt"
                onChange={handleFileChange}
                className="hidden"
              />
            </label>
          </div>

          {error && (
            <div className="p-3 bg-rose-50 border border-rose-200 text-rose-700 text-xs font-semibold rounded-xl flex items-center space-x-2">
              <AlertTriangle className="w-4 h-4 shrink-0" />
              <span>{error}</span>
            </div>
          )}

          <div className="flex justify-end">
            <button
              type="submit"
              disabled={!file || loading}
              className="px-6 py-2.5 bg-elevora-blue hover:bg-elevora-blueDark text-white text-xs font-bold rounded-xl shadow transition disabled:opacity-50 flex items-center space-x-2"
            >
              {loading ? (
                <div className="w-4 h-4 border-2 border-white border-t-transparent rounded-full animate-spin"></div>
              ) : (
                <>
                  <Sparkles className="w-4 h-4" />
                  <span>Scan Resume with ATS Engine</span>
                </>
              )}
            </button>
          </div>
        </form>
      </div>

      {/* Analysis Results View */}
      {analysis && (
        <div className="space-y-6">
          {/* Top Score Banner */}
          <div className="bg-white p-6 rounded-2xl border border-elevora-border shadow-sm flex flex-col md:flex-row items-center justify-between gap-6">
            <div className="flex items-center space-x-6">
              <div className="w-24 h-24 rounded-full border-8 border-elevora-blue/20 border-t-elevora-blue flex items-center justify-center font-black text-2xl text-elevora-navy shrink-0 shadow-inner">
                {analysis.overall_score}
                <span className="text-xs font-normal text-slate-400">/100</span>
              </div>
              <div>
                <span className="text-xs font-bold uppercase tracking-wider px-2.5 py-0.5 rounded-full bg-elevora-sky text-elevora-blue">
                  {analysis.tier}
                </span>
                <h3 className="text-xl font-bold text-elevora-navy mt-1.5">{analysis.filename}</h3>
                <p className="text-xs text-slate-500 mt-0.5">
                  Explainable ATS audit generated using keyword density and section structure models.
                </p>
              </div>
            </div>

            <div className="grid grid-cols-2 sm:grid-cols-4 gap-3 w-full md:w-auto">
              {Object.entries(analysis.pillar_scores || {}).map(([pillar, val]) => (
                <div key={pillar} className="p-3 bg-slate-50 rounded-xl border border-slate-200 text-center">
                  <div className="text-lg font-black text-elevora-navy">{val.score}/{val.max}</div>
                  <div className="text-[10px] font-bold text-slate-500 capitalize">{pillar}</div>
                </div>
              ))}
            </div>
          </div>

          {/* Detected Skills & Missing Sections */}
          <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
            {/* Skills */}
            <div className="bg-white p-6 rounded-2xl border border-elevora-border shadow-sm space-y-3">
              <div className="flex items-center space-x-2">
                <CheckCircle2 className="w-5 h-5 text-emerald-600" />
                <h4 className="text-sm font-bold text-elevora-navy">Detected Technical Skills ({analysis.detected_skills?.length || 0})</h4>
              </div>
              <div className="flex flex-wrap gap-1.5">
                {analysis.detected_skills && analysis.detected_skills.length > 0 ? (
                  analysis.detected_skills.map((s, i) => (
                    <span key={i} className="px-2.5 py-1 rounded-lg bg-emerald-50 text-emerald-700 border border-emerald-200 text-xs font-semibold">
                      {s}
                    </span>
                  ))
                ) : (
                  <p className="text-xs text-slate-400">No industry technical keywords identified.</p>
                )}
              </div>
            </div>

            {/* Missing Sections */}
            <div className="bg-white p-6 rounded-2xl border border-elevora-border shadow-sm space-y-3">
              <div className="flex items-center space-x-2">
                <AlertTriangle className="w-5 h-5 text-amber-500" />
                <h4 className="text-sm font-bold text-elevora-navy">Structural Completeness Check</h4>
              </div>
              {analysis.missing_sections && analysis.missing_sections.length > 0 ? (
                <div className="space-y-1.5">
                  {analysis.missing_sections.map((sec, i) => (
                    <div key={i} className="flex items-center space-x-2 text-xs font-semibold text-rose-600 bg-rose-50 p-2 rounded-lg border border-rose-200">
                      <span>Missing Section:</span>
                      <strong className="capitalize">{sec}</strong>
                    </div>
                  ))}
                </div>
              ) : (
                <p className="text-xs font-semibold text-emerald-700 bg-emerald-50 p-3 rounded-lg border border-emerald-200">
                  🎉 All standard ATS sections (Summary, Skills, Education, Projects, Experience) detected!
                </p>
              )}
            </div>
          </div>

          {/* Actionable Suggestions & Weak Bullets */}
          <div className="bg-white p-6 rounded-2xl border border-elevora-border shadow-sm space-y-4">
            <h4 className="text-sm font-bold text-elevora-navy">Actionable Improvement Recommendations</h4>
            <div className="space-y-2">
              {analysis.suggestions && analysis.suggestions.map((sug, i) => (
                <div key={i} className="p-3 bg-slate-50 border border-slate-200 rounded-xl text-xs text-slate-700 flex items-start space-x-2">
                  <span className="font-bold text-elevora-blue">{i + 1}.</span>
                  <span>{sug}</span>
                </div>
              ))}
            </div>
          </div>
        </div>
      )}
    </div>
  );
}
