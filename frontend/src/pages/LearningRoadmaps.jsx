import React, { useState, useEffect } from 'react';
import { useAuth } from '../context/AuthContext';
import { 
  Map, 
  CheckCircle2, 
  ExternalLink, 
  BookOpen, 
  Code, 
  Plus, 
  Sparkles, 
  Check, 
  Clock 
} from 'lucide-react';

export default function LearningRoadmaps() {
  const { token } = useAuth();
  const [roadmaps, setRoadmaps] = useState([]);
  const [selectedRoadmap, setSelectedRoadmap] = useState(null);
  const [newSkill, setNewSkill] = useState('');
  const [loading, setLoading] = useState(true);
  const [generating, setGenerating] = useState(false);

  const fetchRoadmaps = async () => {
    try {
      const res = await fetch('/api/roadmaps', {
        headers: { Authorization: `Bearer ${token}` }
      });
      const data = await res.json();
      setRoadmaps(data);
      if (data && data.length > 0 && !selectedRoadmap) {
        setSelectedRoadmap(data[0]);
      }
    } catch (err) {
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchRoadmaps();
  }, [token]);

  const handleCreateRoadmap = async (e) => {
    e.preventDefault();
    if (!newSkill.trim()) return;

    setGenerating(true);
    try {
      const res = await fetch('/api/roadmaps/generate', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          Authorization: `Bearer ${token}`
        },
        body: JSON.stringify({ skill_name: newSkill })
      });
      const data = await res.json();
      setRoadmaps([data, ...roadmaps]);
      setSelectedRoadmap(data);
      setNewSkill('');
    } catch (err) {
      alert('Failed to generate roadmap: ' + err.message);
    } finally {
      setGenerating(false);
    }
  };

  const handleToggleMilestone = async (phaseIdx, taskIdx) => {
    if (!selectedRoadmap) return;

    const updatedMilestones = JSON.parse(JSON.stringify(selectedRoadmap.milestones));
    const currentStatus = updatedMilestones[phaseIdx].tasks[taskIdx].completed;
    updatedMilestones[phaseIdx].tasks[taskIdx].completed = !currentStatus;

    // Check if all are completed
    const allCompleted = updatedMilestones.every(m => m.tasks.every(t => t.completed));
    const newStatus = allCompleted ? 'Mastered' : 'In Progress';

    const updatedRm = {
      ...selectedRoadmap,
      milestones: updatedMilestones,
      status: newStatus
    };
    setSelectedRoadmap(updatedRm);

    // Update in parent array
    setRoadmaps(roadmaps.map(r => r.id === selectedRoadmap.id ? updatedRm : r));

    try {
      await fetch(`/api/roadmaps/${selectedRoadmap.id}/milestones`, {
        method: 'PUT',
        headers: {
          'Content-Type': 'application/json',
          Authorization: `Bearer ${token}`
        },
        body: JSON.stringify({ milestones: updatedMilestones })
      });
    } catch (err) {
      console.error('Failed to sync milestone', err);
    }
  };

  if (loading) {
    return (
      <div className="p-8 flex items-center justify-center">
        <div className="w-8 h-8 border-4 border-elevora-blue border-t-transparent rounded-full animate-spin"></div>
      </div>
    );
  }

  // Calculate completion percentage
  let completedCount = 0;
  let totalCount = 0;
  if (selectedRoadmap && selectedRoadmap.milestones) {
    selectedRoadmap.milestones.forEach(m => {
      m.tasks?.forEach(t => {
        totalCount++;
        if (t.completed) completedCount++;
      });
    });
  }
  const progressPct = totalCount > 0 ? Math.round((completedCount / totalCount) * 100) : 0;

  return (
    <div className="space-y-6">
      {/* Top Banner */}
      <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-4 bg-white p-6 rounded-2xl border border-elevora-border shadow-sm">
        <div>
          <span className="text-xs font-bold text-elevora-blue uppercase tracking-wider">Module 4</span>
          <h2 className="text-2xl font-extrabold text-elevora-navy">Personalized Learning Roadmaps</h2>
          <p className="text-xs text-elevora-muted mt-1">
            Follow structured 3-phase curricula with curated free documentation, tutorials, and milestone tracking.
          </p>
        </div>

        {/* Create new Roadmap Form */}
        <form onSubmit={handleCreateRoadmap} className="flex items-center space-x-2">
          <input
            type="text"
            required
            placeholder="e.g. Docker, Redis, FastAPI..."
            value={newSkill}
            onChange={e => setNewSkill(e.target.value)}
            className="px-3.5 py-2 bg-slate-50 border border-elevora-border rounded-xl text-xs w-48 sm:w-60 focus:outline-none focus:ring-2 focus:ring-elevora-blue/20"
          />
          <button
            type="submit"
            disabled={generating}
            className="px-4 py-2 bg-elevora-blue hover:bg-elevora-blueDark text-white text-xs font-bold rounded-xl shadow transition disabled:opacity-50 shrink-0 flex items-center space-x-1"
          >
            <Plus className="w-3.5 h-3.5" />
            <span>{generating ? 'Creating...' : 'Create Roadmap'}</span>
          </button>
        </form>
      </div>

      {/* Main Grid: Roadmap Selector Sidebar & Details View */}
      <div className="grid grid-cols-1 lg:grid-cols-12 gap-6">
        {/* Left: Roadmaps List (4 cols) */}
        <div className="lg:col-span-4 bg-white rounded-2xl border border-elevora-border shadow-sm p-4 space-y-3">
          <h4 className="text-xs font-bold text-slate-500 uppercase tracking-wider px-2">Your Active Roadmaps</h4>
          {roadmaps.length > 0 ? (
            <div className="space-y-2">
              {roadmaps.map(rm => (
                <div
                  key={rm.id}
                  onClick={() => setSelectedRoadmap(rm)}
                  className={`p-3.5 rounded-xl border cursor-pointer transition ${
                    selectedRoadmap?.id === rm.id
                      ? 'bg-elevora-sky/50 border-elevora-blue shadow-sm'
                      : 'bg-slate-50/50 border-elevora-border hover:bg-slate-100'
                  }`}
                >
                  <div className="flex items-center justify-between mb-1">
                    <h5 className="text-sm font-bold text-elevora-navy capitalize">{rm.skill_name}</h5>
                    <span className={`text-[10px] font-bold px-2 py-0.5 rounded-full ${
                      rm.status === 'Mastered' ? 'bg-emerald-100 text-emerald-700' : 'bg-blue-100 text-elevora-blue'
                    }`}>
                      {rm.status || 'In Progress'}
                    </span>
                  </div>
                  <p className="text-[11px] text-slate-500">3-Phase Action Plan &bull; Free Docs</p>
                </div>
              ))}
            </div>
          ) : (
            <div className="text-center py-8 text-xs text-slate-400">
              No roadmaps yet. Type a skill name above or use Job Matching!
            </div>
          )}
        </div>

        {/* Right: Selected Roadmap Milestones & Resources (8 cols) */}
        <div className="lg:col-span-8 bg-white rounded-2xl border border-elevora-border shadow-sm p-6 space-y-6">
          {selectedRoadmap ? (
            <>
              {/* Header with Progress Gauge */}
              <div className="border-b border-slate-200 pb-4">
                <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-2 mb-3">
                  <div>
                    <h3 className="text-xl font-extrabold text-elevora-navy capitalize">
                      {selectedRoadmap.skill_name} Learning Path
                    </h3>
                    <p className="text-xs text-slate-500 mt-0.5">
                      Completed {completedCount} of {totalCount} practical milestones
                    </p>
                  </div>
                  <div className="flex items-center space-x-2">
                    <span className="text-sm font-black text-elevora-blue">{progressPct}%</span>
                    <div className="w-28 bg-slate-200 h-2.5 rounded-full overflow-hidden">
                      <div
                        className="bg-elevora-blue h-full transition-all duration-300"
                        style={{ width: `${progressPct}%` }}
                      ></div>
                    </div>
                  </div>
                </div>
              </div>

              {/* Phases */}
              <div className="space-y-6">
                {selectedRoadmap.milestones && selectedRoadmap.milestones.map((phase, pIdx) => (
                  <div key={pIdx} className="p-4 bg-slate-50 border border-elevora-border rounded-xl space-y-3">
                    <div className="flex items-center justify-between">
                      <span className="text-xs font-bold uppercase tracking-wider text-elevora-blue">
                        {phase.phase} &bull; {phase.duration}
                      </span>
                      <h4 className="text-sm font-bold text-elevora-navy">{phase.title}</h4>
                    </div>

                    {/* Tasks with Checkboxes */}
                    <div className="space-y-2 border-t border-slate-200 pt-3">
                      {phase.tasks && phase.tasks.map((task, tIdx) => (
                        <label
                          key={tIdx}
                          className="flex items-start space-x-3 p-2 bg-white rounded-lg border border-slate-200 cursor-pointer hover:border-elevora-blue transition"
                        >
                          <input
                            type="checkbox"
                            checked={!!task.completed}
                            onChange={() => handleToggleMilestone(pIdx, tIdx)}
                            className="w-4 h-4 mt-0.5 text-elevora-blue rounded focus:ring-elevora-blue border-slate-300 cursor-pointer"
                          />
                          <span className={`text-xs ${task.completed ? 'line-through text-slate-400 font-normal' : 'text-slate-800 font-semibold'}`}>
                            {task.task}
                          </span>
                        </label>
                      ))}
                    </div>

                    {/* Free Curated Resources */}
                    {phase.resources && phase.resources.length > 0 && (
                      <div className="border-t border-slate-200 pt-3 space-y-1.5">
                        <span className="text-[11px] font-bold text-slate-500 flex items-center space-x-1">
                          <BookOpen className="w-3.5 h-3.5 text-emerald-600" />
                          <span>Curated Free Documentation & Tutorials:</span>
                        </span>
                        <div className="flex flex-wrap gap-2">
                          {phase.resources.map((res, rIdx) => (
                            <a
                              key={rIdx}
                              href={res.url}
                              target="_blank"
                              rel="noreferrer"
                              className="inline-flex items-center space-x-1 px-2.5 py-1 rounded-lg bg-white border border-slate-300 hover:border-elevora-blue hover:text-elevora-blue text-[11px] font-semibold text-slate-700 shadow-sm transition"
                            >
                              <span>{res.title}</span>
                              <ExternalLink className="w-3 h-3 text-slate-400" />
                            </a>
                          ))}
                        </div>
                      </div>
                    )}
                  </div>
                ))}
              </div>
            </>
          ) : (
            <div className="text-center py-12 text-xs text-slate-400">
              Select or generate a roadmap to see the weekly curriculum.
            </div>
          )}
        </div>
      </div>
    </div>
  );
}
