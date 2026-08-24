import React, { useEffect } from 'react';
import { Navigate, Route, Routes } from 'react-router-dom';
import { FinanceProvider } from './context/FinanceContext';
import Layout from './components/Layout';
import Home from './pages/Home';
import ProfileSetup from './pages/ProfileSetup';
import Dashboard from './pages/Dashboard';
import Goals from './pages/Goals';
import Debt from './pages/Debt';
import Emergency from './pages/Emergency';
import WhatIf from './pages/WhatIf';
import StressTest from './pages/StressTest';
import AIStrategy from './pages/AIStrategy';

export default function App() {
  useEffect(() => {
    const savedTheme = localStorage.getItem('finlife-theme');
    document.documentElement.dataset.theme = savedTheme === 'dark' ? 'dark' : 'light';
  }, []);

  return (
    <FinanceProvider>
      <Layout>
        <Routes>
          <Route path="/" element={<Home />} />
          <Route path="/profile" element={<ProfileSetup />} />
          <Route path="/dashboard" element={<Dashboard />} />
          <Route path="/goals" element={<Goals />} />
          <Route path="/debt" element={<Debt />} />
          <Route path="/emergency" element={<Emergency />} />
          <Route path="/what-if" element={<WhatIf />} />
          <Route path="/stress-test" element={<StressTest />} />
          <Route path="/ai-strategy" element={<AIStrategy />} />
          <Route path="*" element={<Navigate to="/" replace />} />
        </Routes>
      </Layout>
    </FinanceProvider>
  );
}
