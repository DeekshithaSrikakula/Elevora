import React from 'react';
import { NavLink } from 'react-router-dom';
import { LayoutDashboard, FileText, FileSearch, Crosshair, Map, User, Sparkles, Globe } from 'lucide-react';
import { useAuth } from '../context/AuthContext';

export default function Sidebar() {
  const { user } = useAuth();

  const navItems = [
    { name: 'Dashboard', path: '/dashboard', icon: LayoutDashboard },
    { name: 'Smart Resume Builder', path: '/builder', icon: FileText },
    { name: 'ATS Resume Analyzer', path: '/analyzer', icon: FileSearch },
    { name: 'Job Matching & Gaps', path: '/job-match', icon: Crosshair },
    { name: 'Learning Roadmaps', path: '/roadmaps', icon: Map },
    { name: 'My Profile', path: '/profile', icon: User },
    { name: 'Platform Landing', path: '/', icon: Globe },
  ];

  return (
    <aside className="w-64 bg-white border-r border-elevora-border flex flex-col justify-between hidden md:flex shrink-0">
      <div className="p-4 space-y-6">
        {/* User Card Pill */}
        <div className="p-3.5 bg-slate-50 border border-elevora-border rounded-xl flex items-center space-x-3">
          <div className="w-10 h-10 rounded-lg bg-elevora-blue text-white flex items-center justify-center font-bold text-sm shadow-sm">
            {(user?.full_name || user?.username || 'C').charAt(0).toUpperCase()}
          </div>
          <div className="min-w-0 flex-1">
            <h4 className="text-sm font-bold text-elevora-navy truncate">{user?.full_name || user?.username || 'Candidate'}</h4>
            <p className="text-xs text-elevora-muted truncate">{user?.target_role || 'Target: Software Engineer'}</p>
          </div>
        </div>

        {/* Navigation list */}
        <nav className="space-y-1">
          {navItems.map((item) => {
            const Icon = item.icon;
            return (
              <NavLink
                key={item.path}
                to={item.path}
                className={({ isActive }) =>
                  `flex items-center space-x-3 px-3.5 py-2.5 rounded-xl text-sm font-semibold transition ${
                    isActive
                      ? 'bg-elevora-sky text-elevora-blue font-bold shadow-sm'
                      : 'text-slate-600 hover:text-elevora-blue hover:bg-slate-50'
                  }`
                }
              >
                <Icon className="w-4 h-4" />
                <span>{item.name}</span>
              </NavLink>
            );
          })}
        </nav>
      </div>

      {/* Sidebar Footer */}
      <div className="p-4 border-t border-elevora-border bg-slate-50/50">
        <div className="flex items-center space-x-2 text-xs font-semibold text-slate-500">
          <Sparkles className="w-3.5 h-3.5 text-elevora-blue" />
          <span>Elevora Placement v2.0</span>
        </div>
      </div>
    </aside>
  );
}
