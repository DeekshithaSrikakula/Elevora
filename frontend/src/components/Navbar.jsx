import React from 'react';
import { Link, useNavigate } from 'react-router-dom';
import { useAuth } from '../context/AuthContext';
import { Sparkles, User, LogOut, LayoutDashboard, FileText, Crosshair, Map, ShieldCheck } from 'lucide-react';

export default function Navbar() {
  const { user, isAuthenticated, logout } = useAuth();
  const navigate = useNavigate();

  const handleLogout = () => {
    logout();
    navigate('/');
  };

  return (
    <header className="sticky top-0 z-50 bg-white/95 backdrop-blur-md border-b border-elevora-border">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 h-16 flex items-center justify-between">
        {/* Brand Logo - Always links to Landing Page */}
        <Link to="/" className="flex items-center space-x-3 group">
          <div className="w-10 h-10 rounded-xl bg-gradient-to-tr from-elevora-navy to-elevora-blue flex items-center justify-center text-white shadow-md shadow-elevora-blue/20 group-hover:scale-105 transition">
            <Sparkles className="w-5 h-5" />
          </div>
          <div>
            <span className="text-xl font-extrabold text-elevora-navy tracking-tight">ELEVORA</span>
            <span className="hidden sm:inline-block ml-2 text-xs font-semibold px-2 py-0.5 rounded-full bg-elevora-sky text-elevora-blue border border-elevora-blue/20">
              Career SaaS
            </span>
          </div>
        </Link>

        {/* Navigation links & User actions */}
        <div className="flex items-center space-x-2 sm:space-x-4">
          {isAuthenticated ? (
            <>
              <div className="hidden md:flex items-center space-x-1">
                <Link to="/" className="px-3 py-2 text-sm font-semibold text-elevora-slate hover:text-elevora-blue rounded-lg hover:bg-slate-100 transition">
                  Overview
                </Link>
                <Link to="/dashboard" className="px-3 py-2 text-sm font-semibold text-elevora-slate hover:text-elevora-blue rounded-lg hover:bg-slate-100 transition">
                  Dashboard
                </Link>
                <Link to="/builder" className="px-3 py-2 text-sm font-semibold text-elevora-slate hover:text-elevora-blue rounded-lg hover:bg-slate-100 transition">
                  Resume Builder
                </Link>
                <Link to="/analyzer" className="px-3 py-2 text-sm font-semibold text-elevora-slate hover:text-elevora-blue rounded-lg hover:bg-slate-100 transition">
                  ATS Scanner
                </Link>
                <Link to="/job-match" className="px-3 py-2 text-sm font-semibold text-elevora-slate hover:text-elevora-blue rounded-lg hover:bg-slate-100 transition">
                  Job Match
                </Link>
                <Link to="/roadmaps" className="px-3 py-2 text-sm font-semibold text-elevora-slate hover:text-elevora-blue rounded-lg hover:bg-slate-100 transition">
                  Roadmaps
                </Link>
              </div>

              <div className="h-6 w-px bg-slate-200 hidden md:block"></div>

              <div className="flex items-center space-x-2">
                <Link to="/profile" className="flex items-center space-x-2 px-3 py-1.5 rounded-lg bg-slate-100 hover:bg-slate-200 text-elevora-slate text-sm font-bold transition">
                  <User className="w-4 h-4 text-elevora-blue" />
                  <span className="hidden sm:inline">{user?.full_name || user?.username || 'Candidate'}</span>
                </Link>
                <button
                  onClick={handleLogout}
                  title="Sign Out"
                  className="p-2 text-slate-500 hover:text-rose-600 hover:bg-rose-50 rounded-lg transition"
                >
                  <LogOut className="w-4 h-4" />
                </button>
              </div>
            </>
          ) : (
            <>
              <Link to="/login" className="text-sm font-bold text-elevora-slate hover:text-elevora-blue px-3 py-2 rounded-lg transition">
                Sign In
              </Link>
              <Link to="/register" className="text-sm font-bold bg-elevora-blue hover:bg-elevora-blueDark text-white px-4 py-2 rounded-lg shadow-sm hover:shadow transition">
                Start Free
              </Link>
            </>
          )}
        </div>
      </div>
    </header>
  );
}
