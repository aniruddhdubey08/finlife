# FINLIFE — AI Financial Life & Goal Planner

Local-first React/Vite financial planning prototype.

## Run

```bash
npm install
npm run dev
```

Open the local Vite URL shown in the terminal.

## Included

- Student / Personal / Anonymous profile flow
- LocalStorage persistence and reset
- Demo profile
- Dashboard with deterministic calculations
- Goal planner
- Debt planner with avalanche / snowball / minimum simulations
- Emergency fund planner and emergency-event simulation
- What-If scenario lab and saved scenarios
- Financial stress testing
- Resilience indicator with visible methodology inputs
- AI Strategy UI with a clearly labelled rule-based fallback
- Optional local AI HTTP adapter at `http://127.0.0.1:11435/api/finlife`
- Responsive premium fintech UI

FinLife is an educational planning tool. Calculations are estimates based on entered assumptions and are not professional financial, investment, tax, legal, or credit advice.

## Editing saved information

FinLife now supports editing after setup:

- **Edit plan** in the top navigation opens the saved profile, income, expenses, savings, emergency savings, and primary goal.
- **Goals** can be edited individually with the pencil button.
- **Debts** can be edited individually with the pencil button.
- Saving profile changes preserves existing goals and debts.
- All changes continue to persist in browser `localStorage`.
