import React, {
  createContext,
  useContext,
  useEffect,
  useMemo,
  useState,
} from 'react';
import { cloneDemo } from '../data/demo';

const FinanceContext = createContext(null);
const STORAGE_KEY = 'finlife-data-v1';

export const emptyFinanceData = {
  profile: {
    name: '',
    mode: 'personal',
  },
  income: [],
  expenses: [],
  savings: {
    current: 0,
    emergency: 0,
    goal: 0,
  },
  debts: [],
  goals: [],
  preferences: {
    priority: 'balanced',
  },
  events: [],
  savedScenarios: [],
};

function loadStoredData() {
  try {
    const stored = localStorage.getItem(STORAGE_KEY);

    if (!stored) {
      return emptyFinanceData;
    }

    return {
      ...emptyFinanceData,
      ...JSON.parse(stored),
    };
  } catch {
    return emptyFinanceData;
  }
}

export function FinanceProvider({ children }) {
  const [data, setData] = useState(loadStoredData);

  useEffect(() => {
    localStorage.setItem(STORAGE_KEY, JSON.stringify(data));
  }, [data]);

  const actions = useMemo(
    () => ({
      update: (patch) => {
        setData((current) => ({
          ...current,
          ...patch,
        }));
      },

      reset: () => {
        setData(emptyFinanceData);
      },

      demo: () => {
        setData(cloneDemo());
      },

      addGoal: (goal) => {
        setData((current) => ({
          ...current,
          goals: [...current.goals, goal],
        }));
      },

      updateGoal: (goalId, patch) => {
        setData((current) => ({
          ...current,
          goals: current.goals.map((goal) =>
            goal.id === goalId ? { ...goal, ...patch } : goal,
          ),
        }));
      },

      removeGoal: (goalId) => {
        setData((current) => ({
          ...current,
          goals: current.goals.filter((goal) => goal.id !== goalId),
        }));
      },

      addDebt: (debt) => {
        setData((current) => ({
          ...current,
          debts: [...current.debts, debt],
        }));
      },

      updateDebt: (debtId, patch) => {
        setData((current) => ({
          ...current,
          debts: current.debts.map((debt) =>
            debt.id === debtId ? { ...debt, ...patch } : debt,
          ),
        }));
      },

      removeDebt: (debtId) => {
        setData((current) => ({
          ...current,
          debts: current.debts.filter((debt) => debt.id !== debtId),
        }));
      },

      saveScenario: (scenario) => {
        setData((current) => ({
          ...current,
          savedScenarios: [...current.savedScenarios, scenario],
        }));
      },
    }),
    [],
  );

  return (
    <FinanceContext.Provider value={{ data, ...actions }}>
      {children}
    </FinanceContext.Provider>
  );
}

export function useFinance() {
  return useContext(FinanceContext);
}
