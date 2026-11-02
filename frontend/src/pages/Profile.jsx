import React, { useState, useEffect } from 'react';
import { useAuth } from '../context/AuthContext';
import { User, Save, Check, Sparkles, AlertCircle } from 'lucide-react';

export default function Profile() {
  const { token, user } = useAuth();
  const [profile, setProfile] = useState({
    full_name: '',
    phone: '',
    target_role: 'Software Engineer',
    experience_level: 'Student / Fresh Graduate',
    bio: '',
    skills: ''
  });
  const [loading, setLoading] = useState(true);
  const [saving, setSaving] = useState(false);
  const [success, setSuccess] = useState(false);

  useEffect(() => {
    fetch('/api/profile', {
      headers: { Authorization: `Bearer ${token}` }
    })
      .then(res => res.json())
      .then(data => {
        if (data && data.profile) {
          setProfile({
            full_name: data.profile.full_name || user?.full_name || '',
            phone: data.profile.phone || '',
            target_role: data.profile.target_role || 'Software Engineer',
            experience_level: data.profile.experience_level || 'Student / Fresh Graduate',
            bio: data.profile.bio || '',
            skills: data.profile.skills || ''
          });
        }
        setLoading(false);
      })
      .catch(() => setLoading(false));
  }, [token]);

  const handleSubmit = async (e) => {
    e.preventDefault();
    setSaving(true);
    try {
      const res = await fetch('/api/profile', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          Authorization: `Bearer ${token}`
        },
        body: JSON.stringify(profile)
      });
      if (res.ok) {
        setSuccess(true);
        setTimeout(() => setSuccess(false), 3000);
      }
    } catch (err) {
      alert('Failed to update profile: ' + err.message);
    } finally {
      setSaving(false);
    }
  };

  if (loading) {
    return (
      <div className="p-8 flex items-center justify-center">
        <div className="w-8 h-8 border-4 border-elevora-blue border-t-transparent rounded-full animate-spin"></div>
      </div>
    );
  }

  return (
    <div className="max-w-3xl mx-auto space-y-6">
      <div className="bg-white p-6 rounded-2xl border border-elevora-border shadow-sm">
        <span className="text-xs font-bold text-elevora-blue uppercase tracking-wider">Candidate Profile</span>
        <h2 className="text-2xl font-extrabold text-elevora-navy">Career Goals & Settings</h2>
        <p className="text-xs text-elevora-muted mt-1">
          Customize your target job title, experience level, and default technical skills to power recommendations across Elevora.
        </p>
      </div>

      <div className="bg-white p-6 sm:p-8 rounded-2xl border border-elevora-border shadow-sm">
        <form onSubmit={handleSubmit} className="space-y-4">
          <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
            <div>
              <label className="block text-xs font-bold text-slate-700 mb-1">Full Legal Name</label>
              <input
                type="text"
                required
                value={profile.full_name}
                onChange={e => setProfile({ ...profile, full_name: e.target.value })}
                className="w-full px-3.5 py-2.5 bg-slate-50 border border-elevora-border rounded-xl text-sm"
              />
            </div>

            <div>
              <label className="block text-xs font-bold text-slate-700 mb-1">Contact Phone</label>
              <input
                type="text"
                value={profile.phone}
                onChange={e => setProfile({ ...profile, phone: e.target.value })}
                placeholder="+1 (555) 000-0000"
                className="w-full px-3.5 py-2.5 bg-slate-50 border border-elevora-border rounded-xl text-sm"
              />
            </div>

            <div>
              <label className="block text-xs font-bold text-slate-700 mb-1">Target Career Role</label>
              <input
                type="text"
                required
                value={profile.target_role}
                onChange={e => setProfile({ ...profile, target_role: e.target.value })}
                className="w-full px-3.5 py-2.5 bg-slate-50 border border-elevora-border rounded-xl text-sm"
                placeholder="e.g. Software Engineer, Data Scientist"
              />
            </div>

            <div>
              <label className="block text-xs font-bold text-slate-700 mb-1">Experience Level</label>
              <select
                value={profile.experience_level}
                onChange={e => setProfile({ ...profile, experience_level: e.target.value })}
                className="w-full px-3.5 py-2.5 bg-slate-50 border border-elevora-border rounded-xl text-sm"
              >
                <option value="Student / Fresh Graduate">Student / Fresh Graduate</option>
                <option value="Junior Engineer (0-2 years)">Junior Engineer (0-2 years)</option>
                <option value="Mid-Level (2-5 years)">Mid-Level (2-5 years)</option>
              </select>
            </div>
          </div>

          <div>
            <label className="block text-xs font-bold text-slate-700 mb-1">Short Professional Bio</label>
            <textarea
              rows={3}
              value={profile.bio}
              onChange={e => setProfile({ ...profile, bio: e.target.value })}
              placeholder="A brief 2-sentence summary of your technical interests..."
              className="w-full p-3.5 bg-slate-50 border border-elevora-border rounded-xl text-sm"
            ></textarea>
          </div>

          <div>
            <label className="block text-xs font-bold text-slate-700 mb-1">
              Default Technical Skills (comma-separated)
            </label>
            <input
              type="text"
              value={profile.skills}
              onChange={e => setProfile({ ...profile, skills: e.target.value })}
              placeholder="Python, React, SQL, Git, FastAPI, Docker"
              className="w-full px-3.5 py-2.5 bg-slate-50 border border-elevora-border rounded-xl text-sm"
            />
          </div>

          {success && (
            <div className="p-3 bg-emerald-50 border border-emerald-200 text-emerald-700 text-xs font-semibold rounded-xl flex items-center space-x-2">
              <Check className="w-4 h-4 shrink-0" />
              <span>Profile updated successfully!</span>
            </div>
          )}

          <div className="flex justify-end pt-2">
            <button
              type="submit"
              disabled={saving}
              className="px-6 py-2.5 bg-elevora-blue hover:bg-elevora-blueDark text-white text-xs font-bold rounded-xl shadow transition disabled:opacity-50 flex items-center space-x-2"
            >
              {saving ? (
                <div className="w-4 h-4 border-2 border-white border-t-transparent rounded-full animate-spin"></div>
              ) : (
                <>
                  <Save className="w-4 h-4" />
                  <span>Save Profile</span>
                </>
              )}
            </button>
          </div>
        </form>
      </div>
    </div>
  );
}
