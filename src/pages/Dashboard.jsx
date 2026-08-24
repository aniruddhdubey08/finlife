import React from 'react';
import { ArrowRight, Plus } from 'lucide-react';
import { Link } from 'react-router-dom';
import { useFinance } from '../context/FinanceContext';
import { snapshot, projectSavings } from '../engine/financialCalculations';
import { resilience } from '../engine/resilience';
import { goalMetrics } from '../engine/goals';
import { StatCard, Card, Progress, PageHeader, Button, Notice } from '../components/UI';
import { ProjectionChart } from '../components/Chart';
import { ruleBasedInsight } from '../services/ai';

export default function Dashboard() {
  const { data } = useFinance();
  const financialSnapshot = snapshot(data);
  const resilienceScore = resilience(data);
  const projection = projectSavings(data, 12, 0);

  return (
    <div className="container">
      <PageHeader
        eyebrow="Financial snapshot"
        title={`Good to see you${data.profile.name ? `, ${data.profile.name}` : ''}.`}
        body="Your numbers, organized into one planning view."
        action={
          <div className="header-actions">
            <Link className="btn secondary" to="/profile">
              Edit financial info
            </Link>
            <Link className="btn primary" to="/goals">
              Create a goal <Plus size={17} />
            </Link>
          </div>
        }
      />

      {data.profile.mode === 'anonymous' && (
        <Notice>
          Anonymous mode: use ranges to reduce precision. This prototype keeps
          your planning data in browser storage.
        </Notice>
      )}

      <div className="stats-grid">
        <StatCard
          label="Monthly income"
          value={`₹${Math.round(financialSnapshot.income).toLocaleString('en-IN')}`}
        />
        <StatCard
          label="Monthly expenses"
          value={`₹${Math.round(financialSnapshot.expenses).toLocaleString('en-IN')}`}
        />
        <StatCard
          label="Cash flow"
          value={`₹${Math.round(financialSnapshot.cashFlow).toLocaleString('en-IN')}`}
          accent={financialSnapshot.cashFlow >= 0 ? 'teal' : 'orange'}
        />
        <StatCard
          label="Savings rate"
          value={`${Math.round(financialSnapshot.savingsRate * 100)}%`}
          accent="purple"
        />
        <StatCard
          label="Current savings"
          value={`₹${Math.round(financialSnapshot.savings).toLocaleString('en-IN')}`}
        />
        <StatCard
          label="Total debt"
          value={`₹${Math.round(financialSnapshot.debt).toLocaleString('en-IN')}`}
          accent="orange"
        />
      </div>

      <div className="dashboard-grid">
        <Card>
          <div className="card-head">
            <div>
              <span className="eyebrow">Projection</span>
              <h2>Your savings path</h2>
            </div>
            <span className="badge">12 months</span>
          </div>
          <ProjectionChart data={projection} />
        </Card>

        <Card>
          <div className="card-head">
            <div>
              <span className="eyebrow">Resilience</span>
              <h2>Financial buffer</h2>
            </div>
            <strong className="score">{resilienceScore.score}</strong>
          </div>

          <Progress
            value={resilienceScore.score}
            label="Educational resilience indicator"
          />

          <ul className="mini-list">
            <li>Emergency coverage: {Math.round(resilienceScore.coverage * 100)}%</li>
            <li>Cash-flow strength: {Math.round(resilienceScore.cash * 100)}%</li>
            <li>Debt burden: {Math.round(resilienceScore.debt * 100)}%</li>
            <li>Buffer: {Math.round(resilienceScore.buffer * 100)}%</li>
          </ul>

          <Link className="text-link" to="/stress-test">
            Stress-test your plan <ArrowRight size={15} />
          </Link>
        </Card>
      </div>

      <div className="dashboard-grid">
        <Card>
          <div className="card-head">
            <div>
              <span className="eyebrow">Goals</span>
              <h2>Progress</h2>
            </div>
            <Link to="/goals" className="text-link">
              View all
            </Link>
          </div>

          {data.goals.length ? (
            data.goals.slice(0, 3).map((goal) => {
              const metrics = goalMetrics(goal, data);

              return (
                <div className="goal-row" key={goal.id}>
                  <div>
                    <b>{goal.name}</b>
                    <small>
                      ₹{Math.round(goal.currentAmount).toLocaleString('en-IN')} / ₹
                      {Math.round(goal.targetAmount).toLocaleString('en-IN')}
                    </small>
                  </div>
                  <Progress value={metrics.progress} />
                </div>
              );
            })
          ) : (
            <p className="muted">Create your first goal to see progress here.</p>
          )}
        </Card>

        <Card className="insight-card">
          <div className="ai-label">● AI Insight · Rule-based fallback</div>
          <h2>A useful next thought</h2>
          <p>{ruleBasedInsight(financialSnapshot)}</p>
          <small>
            Local AI is not connected. Calculations remain deterministic and
            separate from this explanation.
          </small>
          <Link className="text-link" to="/ai-strategy">
            Explore AI Strategy <ArrowRight size={15} />
          </Link>
        </Card>
      </div>

      <section className="quick">
        <Link to="/what-if">
          What-If Lab <ArrowRight size={16} />
        </Link>
        <Link to="/debt">
          Debt Planner <ArrowRight size={16} />
        </Link>
        <Link to="/emergency">
          Emergency Planning <ArrowRight size={16} />
        </Link>
        <Link to="/stress-test">
          Stress Test <ArrowRight size={16} />
        </Link>
      </section>
    </div>
  );
}
