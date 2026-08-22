# FINLIFE — AI Financial Life & Goal Planner

FINLIFE is a local-first educational financial planning application rebuilt for Streamlit Community Cloud.

## Features

- Student, Personal and Anonymous modes
- Editable financial profile
- Multiple goals with progress and required monthly contribution
- Debt planner with avalanche/snowball/minimum-payment views
- Emergency fund planning and event simulation
- What-If Lab
- Financial Stress Test
- Financial Resilience indicator
- AI Strategy with clearly separated deterministic calculations and educational fallback
- Optional local AI endpoint
- Demo data
- Import/export plan JSON
- Light/dark theme
- Interactive Plotly charts
- No paid API required

## Local run

```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

pip install -r requirements.txt
streamlit run streamlit_app.py
```

## GitHub + Streamlit Community Cloud

Push this repository to GitHub. In Streamlit Community Cloud choose:

- Repository: your FINLIFE repository
- Branch: `main`
- Main file: `streamlit_app.py`

Community Cloud reads `requirements.txt` and installs the declared Python dependencies.

## Important

This is an educational planning tool. Calculations are estimates based on the information and assumptions entered. It is not professional financial, investment, tax, legal, or credit advice.

No exact financial data is sent to a cloud AI provider by this application. The optional local AI connector is designed for a locally running model such as Ollama. The rule-based fallback is explicitly labeled and is not presented as AI.
