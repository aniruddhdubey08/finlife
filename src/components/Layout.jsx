import React from 'react';
import { useNavigate } from 'react-router-dom';
import Navbar from './Navbar';
import { useFinance } from '../context/FinanceContext';

export default function Layout({ children }) {
  const { reset } = useFinance();
  const navigate = useNavigate();

  function resetData() {
    if (!window.confirm('Delete all local FinLife data?')) {
      return;
    }

    reset();
    navigate('/');
  }

  return (
    <>
      <Navbar />
      <main>{children}</main>

      <footer>
        <div>
          <b>FinLife</b>
          <span>Plan for your goals. Prepare for real life.</span>
        </div>

        <div className="footer-actions">
          <button onClick={resetData}>Reset local data</button>
          <small>
            Local-first prototype · No financial data is sent to external
            services.
          </small>
        </div>
      </footer>
    </>
  );
}
