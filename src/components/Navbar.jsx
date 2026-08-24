import React, { useState } from 'react';
import { Menu, Moon, Sparkles, Sun, X } from 'lucide-react';
import { NavLink, useNavigate } from 'react-router-dom';

const links = [
  ['/dashboard', 'Dashboard'],
  ['/goals', 'Goals'],
  ['/debt', 'Debt'],
  ['/emergency', 'Emergency'],
  ['/what-if', 'What-If'],
  ['/stress-test', 'Stress Test'],
  ['/ai-strategy', 'AI Strategy'],
];

export default function Navbar() {
  const [open, setOpen] = useState(false);
  const navigate = useNavigate();
  const [darkMode, setDarkMode] = useState(() => localStorage.getItem('finlife-theme') === 'dark');

  function toggleDarkMode() {
    setDarkMode((current) => {
      const next = !current;
      document.documentElement.dataset.theme = next ? 'dark' : 'light';
      localStorage.setItem('finlife-theme', next ? 'dark' : 'light');
      return next;
    });
  }

  return (
    <header className="nav">
      <button className="brand" onClick={() => navigate('/')}>
        <span className="logo">
          <Sparkles size={18} />
        </span>
        FinLife
      </button>

      <button
        className="mobile-menu"
        onClick={() => setOpen((current) => !current)}
        aria-label="Toggle navigation"
      >
        {open ? <X /> : <Menu />}
      </button>

      <nav className={open ? 'open' : ''}>
        {links.map(([to, label]) => (
          <NavLink
            key={to}
            to={to}
            onClick={() => setOpen(false)}
            className={({ isActive }) => (isActive ? 'active' : '')}
          >
            {label}
          </NavLink>
        ))}
      </nav>

      <div className="nav-tools">
        <button
          className="theme-toggle"
          onClick={toggleDarkMode}
          aria-label={darkMode ? 'Switch to light mode' : 'Switch to dark mode'}
          title={darkMode ? 'Switch to light mode' : 'Switch to dark mode'}
        >
          {darkMode ? <Sun size={18} /> : <Moon size={18} />}
          <span>{darkMode ? 'Light' : 'Dark'}</span>
        </button>
        <button className="nav-cta" onClick={() => navigate('/profile')}>
          Edit plan
        </button>
      </div>
    </header>
  );
}
