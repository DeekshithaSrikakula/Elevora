import React, { useState } from 'react';
import { Link, useNavigate } from 'react-router-dom';
import { useAuth } from '../context/AuthContext';
import { Sparkles, ArrowRight, ShieldCheck, AlertCircle } from 'lucide-react';

export default function Login() {
  const [identifier, setIdentifier] = useState('');
  const [password, setPassword] = useState('');
  const [error, setError] = useState('');
  const { login, loginAsDemo, loading } = useAuth();
  const navigate = useNavigate();

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError('');
    const res = await login(identifier, password);
    if (res.success) {
      navigate('/dashboard');
    } else {
      setError(res.error || 'Invalid credentials. Please try again.');
    }
  };

  const handleDemo = () => {
    loginAsDemo();
    navigate('/dashboard');
  };

  return (
    <div className="min-h-[calc(100vh-4rem)] flex items-center justify-center p-4 bg-slate-50">
      <div className="w-full max-w-md bg-white rounded-2xl border border-elevora-border shadow-xl p-8 space-y-6">
        <div className="text-center space-y-2">
          <div className="w-12 h-12 rounded-xl bg-elevora-sky text-elevora-blue flex items-center justify-center mx-auto mb-3">
            <Sparkles className="w-6 h-6" />
          </div>
          <h2 className="text-2xl font-extrabold text-elevora-navy">Welcome to ELEVORA</h2>
          <p className="text-xs text-elevora-muted">Sign in to your career intelligence portal</p>
        </div>

        {error && (
          <div className="p-3 rounded-xl bg-rose-50 border border-rose-200 text-rose-700 text-xs font-semibold flex items-center space-x-2">
            <AlertCircle className="w-4 h-4 shrink-0" />
            <span>{error}</span>
          </div>
        )}

        <form onSubmit={handleSubmit} className="space-y-4">
          <div>
            <label className="block text-xs font-bold text-slate-700 mb-1">Username or Email</label>
            <input
              type="text"
              required
              value={identifier}
              onChange={(e) => setIdentifier(e.target.value)}
              placeholder="e.g. alex@elevora.com"
              className="w-full px-3.5 py-2.5 bg-slate-50 border border-elevora-border rounded-xl text-sm focus:outline-none focus:ring-2 focus:ring-elevora-blue/20 focus:border-elevora-blue"
            />
          </div>

          <div>
            <label className="block text-xs font-bold text-slate-700 mb-1">Password</label>
            <input
              type="password"
              required
              value={password}
              onChange={(e) => setPassword(e.target.value)}
              placeholder="••••••••"
              className="w-full px-3.5 py-2.5 bg-slate-50 border border-elevora-border rounded-xl text-sm focus:outline-none focus:ring-2 focus:ring-elevora-blue/20 focus:border-elevora-blue"
            />
          </div>

          <button
            type="submit"
            disabled={loading}
            className="w-full bg-elevora-blue hover:bg-elevora-blueDark text-white font-bold py-2.5 rounded-xl shadow-md transition flex items-center justify-center space-x-2 text-sm disabled:opacity-50"
          >
            {loading ? (
              <div className="w-4 h-4 border-2 border-white border-t-transparent rounded-full animate-spin"></div>
            ) : (
              <>
                <span>Sign In</span>
                <ArrowRight className="w-4 h-4" />
              </>
            )}
          </button>
        </form>

        <div className="relative flex py-1 items-center">
          <div className="flex-grow border-t border-slate-200"></div>
          <span className="flex-shrink mx-3 text-xs text-slate-400 font-semibold">OR</span>
          <div className="flex-grow border-t border-slate-200"></div>
        </div>

        <button
          onClick={handleDemo}
          className="w-full bg-slate-100 hover:bg-slate-200 text-elevora-navy font-bold py-2.5 rounded-xl border border-slate-300 transition text-sm flex items-center justify-center space-x-2"
        >
          <ShieldCheck className="w-4 h-4 text-elevora-blue" />
          <span>Explore with Demo Candidate (1-Click)</span>
        </button>

        <p className="text-center text-xs text-slate-500">
          New to Elevora?{' '}
          <Link to="/register" className="text-elevora-blue font-bold hover:underline">
            Create an account
          </Link>
        </p>
      </div>
    </div>
  );
}
