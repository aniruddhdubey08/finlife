import React, { useState } from 'react';
import { useFinance } from '../context/FinanceContext';
import { goalMetrics, goalProjection } from '../engine/goals';
import {
  Button,
  Card,
  Field,
  Progress,
  PageHeader,
  Empty,
  Notice,
} from '../components/UI';
import { ProjectionChart } from '../components/Chart';

const emptyForm = {
  name: '',
  targetAmount: '',
  currentAmount: '',
  targetDate: '',
  priority: 'medium',
};

export default function Goals() {
  const { data, addGoal, updateGoal, removeGoal } = useFinance();
  const [form, setForm] = useState(emptyForm);
  const [editingId, setEditingId] = useState(null);
  const [error, setError] = useState('');

  function resetForm() {
    setForm(emptyForm);
    setEditingId(null);
    setError('');
  }

  function saveGoal() {
    if (!form.name || Number(form.targetAmount) <= 0 || !form.targetDate) {
      setError('Add a name, positive target amount and future date.');
      return;
    }

    if (new Date(form.targetDate) <= new Date()) {
      setError('Target date must be in the future.');
      return;
    }

    const goalData = {
      name: form.name.trim(),
      targetAmount: Number(form.targetAmount),
      currentAmount: Number(form.currentAmount) || 0,
      targetDate: form.targetDate,
      priority: form.priority,
    };

    if (editingId) {
      updateGoal(editingId, goalData);
    } else {
      addGoal({
        ...goalData,
        id: crypto.randomUUID(),
      });
    }

    resetForm();
  }

  function startEditing(goal) {
    setEditingId(goal.id);
    setForm({
      name: goal.name,
      targetAmount: String(goal.targetAmount),
      currentAmount: String(goal.currentAmount),
      targetDate: goal.targetDate,
      priority: goal.priority || 'medium',
    });
    setError('');
    window.scrollTo({ top: 0, behavior: 'smooth' });
  }

  return (
    <div className="container">
      <PageHeader
        eyebrow="Goals"
        title="Give your plans a finish line."
        body="See the monthly contribution each goal would require and whether it fits your current cash flow."
      />

      <div className="two-panel">
        <Card>
          <div className="card-head">
            <div>
              <span className="eyebrow">{editingId ? 'Edit goal' : 'New goal'}</span>
              <h2>{editingId ? 'Update this goal' : 'Create a goal'}</h2>
            </div>
            {editingId && (
              <Button variant="secondary" onClick={resetForm}>
                Cancel
              </Button>
            )}
          </div>

          <Field
            label="Goal name"
            value={form.name}
            onChange={(event) =>
              setForm({ ...form, name: event.target.value })
            }
            placeholder="Laptop"
          />

          <div className="two-col">
            <Field
              label="Target amount"
              type="number"
              min="0"
              value={form.targetAmount}
              onChange={(event) =>
                setForm({ ...form, targetAmount: event.target.value })
              }
              placeholder="60000"
            />

            <Field
              label="Current amount"
              type="number"
              min="0"
              value={form.currentAmount}
              onChange={(event) =>
                setForm({ ...form, currentAmount: event.target.value })
              }
              placeholder="10000"
            />
          </div>

          <div className="two-col">
            <Field
              label="Target date"
              type="date"
              value={form.targetDate}
              onChange={(event) =>
                setForm({ ...form, targetDate: event.target.value })
              }
            />

            <label className="field">
              <span>Priority</span>
              <select
                value={form.priority}
                onChange={(event) =>
                  setForm({ ...form, priority: event.target.value })
                }
              >
                <option value="high">High</option>
                <option value="medium">Medium</option>
                <option value="low">Low</option>
              </select>
            </label>
          </div>

          {error && <p className="error">{error}</p>}

          <Button onClick={saveGoal}>
            {editingId ? 'Save goal changes' : 'Add goal'}
          </Button>
        </Card>

        <Card>
          <span className="eyebrow">How much is enough?</span>
          <h2>Based on your assumptions.</h2>
          <p>
            FinLife does not know your objectively correct financial number. It
            calculates the amount implied by your target, current amount and
            timeline.
          </p>
          <Notice>
            Extend the deadline, reduce the target, increase savings, reduce
            flexible expenses or increase income when a goal is too demanding.
          </Notice>
        </Card>
      </div>

      {data.goals.length === 0 ? (
        <Empty
          title="Create your first financial goal."
          body="Goals turn a monthly surplus into a concrete plan."
        />
      ) : (
        <div className="goal-grid">
          {data.goals.map((goal) => {
            const metrics = goalMetrics(goal, data);

            return (
              <Card className="goal-detail" key={goal.id}>
                <div className="card-head">
                  <div>
                    <span className="badge">{goal.priority}</span>
                    <h2>{goal.name}</h2>
                  </div>

                  <div className="card-actions">
                    <button
                      className="icon-btn"
                      onClick={() => startEditing(goal)}
                      aria-label={`Edit ${goal.name}`}
                      title="Edit goal"
                    >
                      ✎
                    </button>
                    <button
                      className="icon-btn danger"
                      onClick={() => removeGoal(goal.id)}
                      aria-label={`Delete ${goal.name}`}
                      title="Delete goal"
                    >
                      ×
                    </button>
                  </div>
                </div>

                <Progress value={metrics.progress} label="Progress" />

                <div className="metrics">
                  <span>
                    Remaining
                    <b>₹{Math.round(metrics.remaining).toLocaleString('en-IN')}</b>
                  </span>
                  <span>
                    Required / month
                    <b>₹{Math.round(metrics.required).toLocaleString('en-IN')}</b>
                  </span>
                  <span>
                    Available cash flow
                    <b>₹{Math.round(metrics.available).toLocaleString('en-IN')}</b>
                  </span>
                </div>

                <p className={metrics.realistic ? 'good' : 'warning'}>
                  {metrics.realistic
                    ? 'This goal appears realistic with your current reported cash flow.'
                    : `This goal needs about ₹${Math.round(metrics.shortfall).toLocaleString('en-IN')} more per month than your current available cash flow.`}
                </p>

                <ProjectionChart
                  data={goalProjection(goal, data)}
                  dataKey="amount"
                  label="Projected goal funding"
                />
              </Card>
            );
          })}
        </div>
      )}
    </div>
  );
}
