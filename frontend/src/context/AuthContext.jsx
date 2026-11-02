import React, { createContext, useContext, useState, useEffect } from 'react';

const AuthContext = createContext(null);

export const AuthProvider = ({ children }) => {
  const [user, setUser] = useState(() => {
    const saved = localStorage.getItem('elevora_user');
    return saved ? JSON.parse(saved) : null;
  });
  const [token, setToken] = useState(() => localStorage.getItem('elevora_token'));
  const [loading, setLoading] = useState(false);

  useEffect(() => {
    if (token && !user) {
      // Fetch user profile
      fetch('/api/profile', {
        headers: { Authorization: `Bearer ${token}` }
      })
        .then(res => res.json())
        .then(data => {
          if (data && data.profile) {
            setUser({ id: data.user_id, ...data.profile });
            localStorage.setItem('elevora_user', JSON.stringify({ id: data.user_id, ...data.profile }));
          }
        })
        .catch(() => {});
    }
  }, [token]);

  const login = async (identifier, password) => {
    setLoading(true);
    try {
      const res = await fetch('/api/auth/login', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ identifier, password })
      });
      const data = await res.json();
      if (!res.ok) throw new Error(data.detail || 'Login failed');

      setToken(data.token);
      setUser(data.user);
      localStorage.setItem('elevora_token', data.token);
      localStorage.setItem('elevora_user', JSON.stringify(data.user));
      return { success: true };
    } catch (err) {
      return { success: false, error: err.message };
    } finally {
      setLoading(false);
    }
  };

  const register = async (username, email, password) => {
    setLoading(true);
    try {
      const res = await fetch('/api/auth/register', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ username, email, password })
      });
      const data = await res.json();
      if (!res.ok) throw new Error(data.detail || 'Registration failed');

      // Auto login after registration
      return await login(username, password);
    } catch (err) {
      return { success: false, error: err.message };
    } finally {
      setLoading(false);
    }
  };

  const loginAsDemo = () => {
    const demoUser = {
      id: 1,
      username: 'demo_candidate',
      email: 'demo@elevora.com',
      full_name: 'Alex Johnson',
      target_role: 'Software Engineer'
    };
    setToken('1');
    setUser(demoUser);
    localStorage.setItem('elevora_token', '1');
    localStorage.setItem('elevora_user', JSON.stringify(demoUser));
  };

  const logout = () => {
    setUser(null);
    setToken(null);
    localStorage.removeItem('elevora_token');
    localStorage.removeItem('elevora_user');
    window.location.replace('/');
  };

  return (
    <AuthContext.Provider value={{ user, token, loading, login, register, loginAsDemo, logout, isAuthenticated: !!token }}>
      {children}
    </AuthContext.Provider>
  );
};

export const useAuth = () => useContext(AuthContext);
