import React, { useEffect, useState } from 'react';
import { useNavigate, useSearchParams } from 'react-router-dom';
import {
  Button,
  Card,
  Field,
  PageHeader,
  Notice,
} from '../components/UI';
import { useFinance } from '../context/FinanceContext';

const STEPS = ['Profile', 'Income', 'Expenses', 'Savings', 'First goal'];

function firstValue(items, fallback = '') {
  return items?.[0]?.monthly ?? fallback;
}

function firstGoal(data) {
  return data.goals?.[0] ?? null;
}

export default function ProfileSetup() {
  const [params] = useSearchParams();
  const navigate = useNavigate();
  const { data, update } = useFinance();

  const existingGoal = firstGoal(data);
  const isEditing = Boolean(
    data.profile?.name ||
      data.income?.length ||
      data.expenses?.length ||
      data.savings?.current ||
      data.goals?.length,
  );

  const [step, setStep] = useState(0);
  const [mode, setMode] = useState(params.get('mode') || data.profile.mode || 'personal');
  const [name, setName] = useState(data.profile.name || '');
  const [income, setIncome] = useState(String(firstValue(data.income, '')));
  const [essential, setEssential] = useState(
    String(
      data.expenses?.find((expense) => expense.essential)?.monthly ?? '',
    ),
  );
  const [flex, setFlex] = useState(
    String(
      data.expenses?.find((expense) => !expense.essential)?.monthly ?? '',
    ),
  );
  const [savings, setSavings] = useState(String(data.savings.current || ''));
  const [emergency, setEmergency] = useState(
    String(data.savings.emergency || ''),
  );
  const [goal, setGoal] = useState(existingGoal?.name || '');
  const [goalAmount, setGoalAmount] = useState(
    String(existingGoal?.targetAmount || ''),
  );
  const [goalDate, setGoalDate] = useState(existingGoal?.targetDate || '');
  const [error, setError] = useState('');

  useEffect(() => {
    if (params.get('mode')) {
      setMode(params.get('mode'));
    }
  }, [params]);

  function finish() {
    if (goal && (!Number(goalAmount) || Number(goalAmount) <= 0)) {
      setError('Enter a positive target amount for your goal.');
      return;
    }

    if (goalDate && new Date(goalDate) <= new Date()) {
      setError('Target date must be in the future.');
      return;
    }

    const incomeValue = Number(income) || 0;
    const essentialValue = Number(essential) || 0;
    const flexValue = Number(flex) || 0;
    const savingsValue = Number(savings) || 0;
    const emergencyValue = Number(emergency) || 0;

    const nextIncome = incomeValue
      ? [
          {
            id: data.income?.[0]?.id || crypto.randomUUID(),
            name: mode === 'student' ? 'Main income' : 'Primary income',
            monthly: incomeValue,
            stability: mode === 'student' ? 'irregular' : 'stable',
          },
        ]
      : [];

    const nextExpenses = [
      ...(essentialValue
        ? [
            {
              id:
                data.expenses?.find((expense) => expense.essential)?.id ||
                crypto.randomUUID(),
              name: 'Essential expenses',
              monthly: essentialValue,
              essential: true,
            },
          ]
        : []),
      ...(flexValue
        ? [
            {
              id:
                data.expenses?.find((expense) => !expense.essential)?.id ||
                crypto.randomUUID(),
              name: 'Flexible expenses',
              monthly: flexValue,
              essential: false,
            },
          ]
        : []),
    ];

    let nextGoals = data.goals || [];

    if (goal) {
      const goalData = {
        name: goal,
        targetAmount: Number(goalAmount) || 0,
        currentAmount: existingGoal?.currentAmount || 0,
        targetDate: goalDate,
        priority: existingGoal?.priority || 'high',
      };

      if (existingGoal) {
        nextGoals = nextGoals.map((item) =>
          item.id === existingGoal.id ? { ...item, ...goalData } : item,
        );
      } else {
        nextGoals = [
          ...nextGoals,
          {
            id: crypto.randomUUID(),
            ...goalData,
          },
        ];
      }
    }

    update({
      profile: {
        ...data.profile,
        name,
        mode,
      },
      income: nextIncome,
      expenses: nextExpenses,
      savings: {
        ...data.savings,
        current: savingsValue,
        emergency: emergencyValue,
      },
      goals: nextGoals,
    });

    navigate('/dashboard');
  }

  function continueStep() {
    setError('');
    if (step < STEPS.length - 1) {
      setStep((current) => current + 1);
      return;
    }

    finish();
  }

  return (
    <div className="container">
      <PageHeader
        eyebrow={isEditing ? 'Edit your plan' : 'Setup'}
        title={isEditing ? 'Update your financial picture.' : 'Build your starting picture.'}
        body={
          isEditing
            ? 'Change any of your saved information and save it. Your existing goals and debts stay intact.'
            : 'A few focused steps. You can edit everything later.'
        }
      />

      <div className="stepper">
        {STEPS.map((stepName, index) => (
          <div className={index === step ? 'current' : ''} key={stepName}>
            <span>{index + 1}</span>
            {stepName}
          </div>
        ))}
      </div>

      <Card className="setup-card">
        {step === 0 && (
          <>
            <h2>How should FinLife think about you?</h2>

            <div className="choice-grid">
              {[
                ['student', '🎓', 'Student', 'Irregular income and personal goals'],
                ['personal', '💰', 'Personal', 'Conventional income, expenses and obligations'],
                ['anonymous', '🕶️', 'Anonymous', 'Use ranges instead of exact numbers'],
              ].map(([value, icon, title, description]) => (
                <button
                  key={value}
                  className={mode === value ? 'choice selected' : 'choice'}
                  onClick={() => setMode(value)}
                  type="button"
                >
                  <b>
                    {icon} {title}
                  </b>
                  <span>{description}</span>
                </button>
              ))}
            </div>

            <Field
              label="Name (optional)"
              value={name}
              onChange={(event) => setName(event.target.value)}
              placeholder="Your name"
            />
          </>
        )}

        {step === 1 && (
          <>
            <h2>Tell us about income.</h2>
            <p className="muted">Zero or irregular income is okay.</p>

            <Field
              label={
                mode === 'student'
                  ? 'Typical monthly income'
                  : 'Typical monthly income'
              }
              type="number"
              min="0"
              value={income}
              onChange={(event) => setIncome(event.target.value)}
              placeholder="45000"
            />

            {mode === 'anonymous' && (
              <Notice>
                Anonymous mode can be expanded to range-based inputs. This
                prototype keeps exact values out of external services and stores
                planning data only in your browser.
              </Notice>
            )}
          </>
        )}

        {step === 2 && (
          <>
            <h2>What leaves your account?</h2>

            <Field
              label="Essential monthly expenses"
              type="number"
              min="0"
              value={essential}
              onChange={(event) => setEssential(event.target.value)}
              placeholder="20000"
            />

            <Field
              label="Flexible monthly expenses"
              type="number"
              min="0"
              value={flex}
              onChange={(event) => setFlex(event.target.value)}
              placeholder="8000"
            />
          </>
        )}

        {step === 3 && (
          <>
            <h2>Where are you starting?</h2>

            <Field
              label="Current savings"
              type="number"
              min="0"
              value={savings}
              onChange={(event) => setSavings(event.target.value)}
              placeholder="60000"
            />

            <Field
              label="Emergency savings"
              type="number"
              min="0"
              value={emergency}
              onChange={(event) => setEmergency(event.target.value)}
              placeholder="30000"
            />
          </>
        )}

        {step === 4 && (
          <>
            <h2>{isEditing ? 'Update your primary goal.' : 'Give your money a destination.'}</h2>

            <Field
              label="Primary goal"
              value={goal}
              onChange={(event) => setGoal(event.target.value)}
              placeholder="Laptop"
            />

            <div className="two-col">
              <Field
                label="Target amount"
                type="number"
                min="0"
                value={goalAmount}
                onChange={(event) => setGoalAmount(event.target.value)}
                placeholder="60000"
              />

              <Field
                label="Target date"
                type="date"
                value={goalDate}
                onChange={(event) => setGoalDate(event.target.value)}
              />
            </div>

            <Notice>
              Saving changes here does not delete your other goals or debts.
              Use the Goals and Debt pages to edit individual items.
            </Notice>
          </>
        )}

        {error && <p className="error">{error}</p>}

        <div className="setup-actions">
          {step > 0 && (
            <Button
              variant="secondary"
              onClick={() => {
                setError('');
                setStep((current) => current - 1);
              }}
            >
              Back
            </Button>
          )}

          <Button onClick={continueStep}>
            {step < STEPS.length - 1
              ? 'Continue'
              : isEditing
                ? 'Save changes'
                : 'Open my dashboard'}
          </Button>
        </div>
      </Card>
    </div>
  );
}
