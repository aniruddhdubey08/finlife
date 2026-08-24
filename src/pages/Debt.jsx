import React, { useState } from 'react';
import { useFinance } from '../context/FinanceContext';
import { debtStats, compareDebtStrategies } from '../engine/debt';
import {
  Button,
  Card,
  Field,
  PageHeader,
  Empty,
} from '../components/UI';
import { ProjectionChart } from '../components/Chart';

const emptyDebt = {
  name: '',
  balance: '',
  apr: '',
  minimumPayment: '',
};

export default function Debt() {
  const { data, addDebt, updateDebt, removeDebt } = useFinance();
  const [form, setForm] = useState(emptyDebt);
  const [editingId, setEditingId] = useState(null);
  const [extra, setExtra] = useState(0);
  const [error, setError] = useState('');

  function resetForm() {
    setForm(emptyDebt);
    setEditingId(null);
    setError('');
  }

  function saveDebt() {
    if (!form.name || Number(form.balance) <= 0 || Number(form.minimumPayment) <= 0) {
      setError('Enter a name, positive balance and positive minimum payment.');
      return;
    }

    const debtData = {
      name: form.name.trim(),
      balance: Number(form.balance),
      apr: Number(form.apr) || 0,
      minimumPayment: Number(form.minimumPayment),
    };

    if (editingId) {
      updateDebt(editingId, debtData);
    } else {
      addDebt({
        ...debtData,
        id: crypto.randomUUID(),
      });
    }

    resetForm();
  }

  function startEditing(debt) {
    setEditingId(debt.id);
    setForm({
      name: debt.name,
      balance: String(debt.balance),
      apr: String(debt.apr),
      minimumPayment: String(debt.minimumPayment),
    });
    setError('');
    window.scrollTo({ top: 0, behavior: 'smooth' });
  }

  const stats = debtStats(data.debts);
  const comparison = compareDebtStrategies(data.debts, Number(extra));

  return (
    <div className="container">
      <PageHeader
        eyebrow="Debt planner"
        title="Choose a payoff strategy."
        body="Every estimate below comes from the deterministic debt simulator—not AI."
      />

      <div className="two-panel">
        <Card>
          <div className="card-head">
            <div>
              <span className="eyebrow">{editingId ? 'Edit debt' : 'New debt'}</span>
              <h2>{editingId ? 'Update this debt' : 'Add a debt'}</h2>
            </div>
            {editingId && (
              <Button variant="secondary" onClick={resetForm}>
                Cancel
              </Button>
            )}
          </div>

          <Field
            label="Name"
            value={form.name}
            onChange={(event) => setForm({ ...form, name: event.target.value })}
            placeholder="Credit card"
          />

          <div className="two-col">
            <Field
              label="Balance"
              type="number"
              min="0"
              value={form.balance}
              onChange={(event) => setForm({ ...form, balance: event.target.value })}
              placeholder="80000"
            />
            <Field
              label="Annual interest %"
              type="number"
              min="0"
              value={form.apr}
              onChange={(event) => setForm({ ...form, apr: event.target.value })}
              placeholder="12"
            />
          </div>

          <Field
            label="Minimum payment"
            type="number"
            min="0"
            value={form.minimumPayment}
            onChange={(event) =>
              setForm({ ...form, minimumPayment: event.target.value })
            }
            placeholder="3000"
          />

          {error && <p className="error">{error}</p>}

          <Button onClick={saveDebt}>
            {editingId ? 'Save debt changes' : 'Add debt'}
          </Button>
        </Card>

        <Card>
          <span className="eyebrow">Current debt</span>
          <h2>₹{Math.round(stats.total).toLocaleString('en-IN')}</h2>
          <div className="metrics">
            <span>
              Minimum payments
              <b>₹{Math.round(stats.minimum).toLocaleString('en-IN')}</b>
            </span>
            <span>
              Monthly interest
              <b>₹{Math.round(stats.interest).toLocaleString('en-IN')}</b>
            </span>
          </div>
        </Card>
      </div>

      {data.debts.length === 0 ? (
        <Empty
          title="You don't have any debts added yet."
          body="Add a debt to compare payoff strategies."
        />
      ) : (
        <>
          <div className="debt-list">
            {data.debts.map((debt) => (
              <Card key={debt.id}>
                <div className="card-head">
                  <div>
                    <h3>{debt.name}</h3>
                    <p>
                      ₹{debt.balance.toLocaleString('en-IN')} · {debt.apr}% APR · ₹
                      {debt.minimumPayment.toLocaleString('en-IN')} minimum
                    </p>
                  </div>

                  <div className="card-actions">
                    <button
                      className="icon-btn"
                      onClick={() => startEditing(debt)}
                      aria-label={`Edit ${debt.name}`}
                      title="Edit debt"
                    >
                      ✎
                    </button>
                    <button
                      className="icon-btn danger"
                      onClick={() => removeDebt(debt.id)}
                      aria-label={`Delete ${debt.name}`}
                      title="Delete debt"
                    >
                      ×
                    </button>
                  </div>
                </div>
              </Card>
            ))}
          </div>

          <Card>
            <div className="card-head">
              <div>
                <span className="eyebrow">Strategy lab</span>
                <h2>Avalanche vs Snowball</h2>
              </div>
              <label className="field compact">
                <span>Extra monthly payment</span>
                <input
                  type="number"
                  min="0"
                  value={extra}
                  onChange={(event) => setExtra(event.target.value)}
                />
              </label>
            </div>

            <div className="strategy-grid">
              {[
                ['Avalanche', comparison.avalanche],
                ['Snowball', comparison.snowball],
                ['Minimum baseline', comparison.minimum],
              ].map(([name, result]) => (
                <div className="strategy" key={name}>
                  <b>{name}</b>
                  <strong>{result.months >= 600 ? '60+' : result.months} months</strong>
                  <span>
                    Estimated interest: ₹{result.totalInterest.toLocaleString('en-IN')}
                  </span>
                </div>
              ))}
            </div>

            <ProjectionChart
              data={comparison.avalanche.rows}
              label="Avalanche balance progression"
            />
          </Card>
        </>
      )}
    </div>
  );
}
