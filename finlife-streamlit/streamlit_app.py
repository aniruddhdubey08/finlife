import json
from datetime import date, timedelta
from pathlib import Path

import pandas as pd
import plotly.graph_objects as go
import streamlit as st

from engine.financial_calculations import calculate_snapshot, project_savings
from engine.goals import analyze_goal
from engine.debt import debt_summary, simulate_debt
from engine.emergency import emergency_summary, simulate_emergency
from engine.simulation import run_scenario
from engine.resilience import resilience_score
from engine.anonymous import range_snapshot
from engine.validation import validate_finances
from data.demo import demo_profile
from services.ai import generate_insight, ask_local_ai

st.set_page_config(
    page_title="FINLIFE — AI Financial Life & Goal Planner",
    page_icon="💠",
    layout="wide",
    initial_sidebar_state="expanded",
)

DEFAULT = {
    "profile": {
        "name": "",
        "mode": "Personal",
        "income": [{"name": "Primary income", "amount": 45000, "type": "Regular"}],
        "essential_expenses": 18000,
        "flexible_expenses": 10000,
        "current_savings": 60000,
        "emergency_savings": 30000,
        "preferences": [],
    },
    "goals": [
        {"id": 1, "name": "Laptop", "target": 60000, "current": 15000,
         "target_date": (date.today() + timedelta(days=300)).isoformat(),
         "priority": "High", "monthly_contribution": 0}
    ],
    "debts": [
        {"id": 1, "name": "Education loan", "balance": 80000,
         "rate": 10.5, "minimum": 3000, "due_day": 10}
    ],
    "emergency": {"months_target": 3, "custom_months": 3},
    "saved_scenarios": [],
    "theme": "light",
}

def init_state():
    if "data" not in st.session_state:
        st.session_state.data = DEFAULT.copy()
    if "theme" not in st.session_state:
        st.session_state.theme = "light"

def inject_css():
    dark = st.session_state.theme == "dark"

    if dark:
        bg = "#08111f"
        card = "#101d30"
        text = "#eef4ff"
        muted = "#a9b6cc"
        border = "#243650"
        input_bg = "#0c1728"
    else:
        bg = "#f7f8fc"
        card = "#ffffff"
        text = "#15213a"
        muted = "#64708a"
        border = "#e7eaf2"
        input_bg = "#ffffff"

    st.markdown(
        f"""
        <style>

        :root {{
            --fl-bg: {bg};
            --fl-card: {card};
            --fl-text: {text};
            --fl-muted: {muted};
            --fl-border: {border};
            --fl-input: {input_bg};
            --fl-accent: #6d5dfc;
        }}

        /* ==============================
           MAIN APPLICATION
           ============================== */

        .stApp {{
            background: var(--fl-bg) !important;
            color: var(--fl-text) !important;
        }}

        .block-container {{
            max-width: 1400px;
            padding-top: 1.2rem;
        }}

        /* ==============================
           TEXT
           ============================== */

        .stApp p,
        .stApp li,
        .stApp label,
        .stApp span,
        .stApp div {{
            color: var(--fl-text);
        }}

        h1,
        h2,
        h3,
        h4,
        h5,
        h6 {{
            color: var(--fl-text) !important;
        }}

        [data-testid="stMarkdownContainer"] p,
        [data-testid="stMarkdownContainer"] li {{
            color: var(--fl-text) !important;
        }}

        [data-testid="stCaptionContainer"],
        [data-testid="stCaptionContainer"] p {{
            color: var(--fl-muted) !important;
        }}

        /* ==============================
           SIDEBAR
           ============================== */

        [data-testid="stSidebar"] {{
            background: var(--fl-card) !important;
            border-right: 1px solid var(--fl-border) !important;
        }}

        [data-testid="stSidebar"] p,
        [data-testid="stSidebar"] span,
        [data-testid="stSidebar"] label,
        [data-testid="stSidebar"] div {{
            color: var(--fl-text) !important;
        }}

        /* Radio navigation */

        [data-testid="stSidebar"] [data-testid="stRadio"] label {{
            color: var(--fl-text) !important;
        }}

        [data-testid="stSidebar"] [data-testid="stRadio"] label p {{
            color: var(--fl-text) !important;
        }}

        [data-testid="stSidebar"] [data-testid="stRadio"] span {{
            color: var(--fl-text) !important;
        }}

        /* Dark mode toggle */

        [data-testid="stSidebar"] [data-testid="stToggle"] label {{
            color: var(--fl-text) !important;
        }}

        [data-testid="stSidebar"] [data-testid="stToggle"] label p {{
            color: var(--fl-text) !important;
        }}

        /* ==============================
           WIDGET LABELS
           ============================== */

        [data-testid="stWidgetLabel"] {{
            color: var(--fl-text) !important;
        }}

        [data-testid="stWidgetLabel"] p {{
            color: var(--fl-text) !important;
        }}

        [data-testid="stWidgetLabel"] label {{
            color: var(--fl-text) !important;
        }}

        /* ==============================
           SLIDERS
           ============================== */

        [data-testid="stSlider"] label {{
            color: var(--fl-text) !important;
        }}

        [data-testid="stSlider"] label p {{
            color: var(--fl-text) !important;
        }}

        [data-testid="stSlider"] span {{
            color: var(--fl-text) !important;
        }}

        [data-testid="stSlider"] [role="slider"] {{
            background-color: var(--fl-accent) !important;
        }}

        /* ==============================
           TEXT INPUTS
           ============================== */

        [data-testid="stTextInput"] label {{
            color: var(--fl-text) !important;
        }}

        [data-testid="stTextInput"] input {{
            color: var(--fl-text) !important;
            background-color: var(--fl-input) !important;
            border-color: var(--fl-border) !important;
        }}

        [data-testid="stTextInput"] input::placeholder {{
            color: var(--fl-muted) !important;
        }}

        /* ==============================
           NUMBER INPUTS
           ============================== */

        [data-testid="stNumberInput"] label {{
            color: var(--fl-text) !important;
        }}

        [data-testid="stNumberInput"] input {{
            color: var(--fl-text) !important;
            background-color: var(--fl-input) !important;
            border-color: var(--fl-border) !important;
        }}

        /* ==============================
           TEXT AREA
           ============================== */

        [data-testid="stTextArea"] label {{
            color: var(--fl-text) !important;
        }}

        [data-testid="stTextArea"] textarea {{
            color: var(--fl-text) !important;
            background-color: var(--fl-input) !important;
            border-color: var(--fl-border) !important;
        }}

        /* ==============================
           SELECT BOX
           ============================== */

        [data-testid="stSelectbox"] label {{
            color: var(--fl-text) !important;
        }}

        [data-baseweb="select"] {{
            background-color: var(--fl-input) !important;
        }}

        [data-baseweb="select"] div,
        [data-baseweb="select"] span {{
            color: var(--fl-text) !important;
        }}

        /* Dropdown menu */

        [data-baseweb="popover"] {{
            background-color: var(--fl-card) !important;
        }}

        [data-baseweb="menu"] {{
            background-color: var(--fl-card) !important;
        }}

        [role="option"] {{
            color: var(--fl-text) !important;
            background-color: var(--fl-card) !important;
        }}

        [role="option"]:hover {{
            background-color: rgba(109, 93, 252, 0.15) !important;
        }}

        /* ==============================
           DATE INPUT
           ============================== */

        [data-testid="stDateInput"] label {{
            color: var(--fl-text) !important;
        }}

        [data-testid="stDateInput"] input {{
            color: var(--fl-text) !important;
            background-color: var(--fl-input) !important;
        }}

        /* ==============================
           RADIO BUTTONS
           ============================== */

        [data-testid="stRadio"] label {{
            color: var(--fl-text) !important;
        }}

        [data-testid="stRadio"] label p {{
            color: var(--fl-text) !important;
        }}

        /* ==============================
           CHECKBOX
           ============================== */

        [data-testid="stCheckbox"] label {{
            color: var(--fl-text) !important;
        }}

        [data-testid="stCheckbox"] label p {{
            color: var(--fl-text) !important;
        }}

        /* ==============================
           TOGGLE
           ============================== */

        [data-testid="stToggle"] label {{
            color: var(--fl-text) !important;
        }}

        [data-testid="stToggle"] label p {{
            color: var(--fl-text) !important;
        }}

        /* ==============================
           EXPANDERS
           ============================== */

        [data-testid="stExpander"] {{
            background: var(--fl-card) !important;
            border: 1px solid var(--fl-border) !important;
            border-radius: 18px;
        }}

        [data-testid="stExpander"] summary {{
            color: var(--fl-text) !important;
        }}

        [data-testid="stExpander"] summary p {{
            color: var(--fl-text) !important;
        }}

        [data-testid="stExpander"] div {{
            color: var(--fl-text);
        }}

        /* ==============================
           METRICS
           ============================== */

        [data-testid="stMetricLabel"] {{
            color: var(--fl-muted) !important;
        }}

        [data-testid="stMetricLabel"] p {{
            color: var(--fl-muted) !important;
        }}

        [data-testid="stMetricValue"] {{
            color: var(--fl-text) !important;
        }}

        [data-testid="stMetricDelta"] {{
            color: var(--fl-muted) !important;
        }}

        /* ==============================
           BUTTONS
           ============================== */

        .stButton > button,
        .stDownloadButton > button {{
            color: var(--fl-text) !important;
            background: var(--fl-card) !important;
            border: 1px solid var(--fl-border) !important;
            border-radius: 12px;
            min-height: 2.6rem;
        }}

        .stButton > button:hover,
        .stDownloadButton > button:hover {{
            border-color: var(--fl-accent) !important;
        }}

        /* ==============================
           ALERTS
           ============================== */

        [data-testid="stAlert"] {{
            color: var(--fl-text) !important;
        }}

        [data-testid="stAlert"] p {{
            color: var(--fl-text) !important;
        }}

        /* ==============================
           FINLIFE CARDS
           ============================== */

        .panel {{
            padding: 1.2rem;
            border: 1px solid var(--fl-border);
            border-radius: 20px;
            background: var(--fl-card);
        }}

        .metric {{
            padding: 1.1rem;
            border: 1px solid var(--fl-border);
            border-radius: 18px;
            background: var(--fl-card);
        }}

        .metric-label {{
            color: var(--fl-muted) !important;
            font-size: 0.78rem;
        }}

        .metric-value {{
            color: var(--fl-text) !important;
            font-size: 1.55rem;
            font-weight: 800;
        }}

        .fl-brand {{
            color: var(--fl-text) !important;
            font-size: 1.45rem;
            font-weight: 800;
        }}

        .fl-sub {{
            color: var(--fl-muted) !important;
            font-size: 0.82rem;
        }}

        /* ==============================
           HERO
           ============================== */

        .hero {{
            padding: 2.6rem 2.8rem;
            border: 1px solid var(--fl-border);
            border-radius: 28px;
            background:
                linear-gradient(
                    120deg,
                    rgba(109, 93, 252, 0.15),
                    rgba(34, 211, 238, 0.10) 45%,
                    rgba(255, 255, 255, 0.02)
                );
            box-shadow: 0 18px 50px rgba(0, 0, 0, 0.08);
        }}

        .hero h1 {{
            font-size: clamp(2.4rem, 6vw, 5rem);
            line-height: 0.95;
            margin: 0;
        }}

        .gradient {{
            background: linear-gradient(
                90deg,
                #2563eb,
                #7c3aed,
                #06b6d4
            );
            -webkit-background-clip: text;
            color: transparent !important;
        }}

        .eyebrow {{
            color: #8b7cff !important;
            font-weight: 800;
            text-transform: uppercase;
            letter-spacing: 0.12em;
            font-size: 0.75rem;
        }}

        .insight {{
            border-left: 4px solid #7c3aed;
            padding: 1rem 1.1rem;
            background: rgba(124, 58, 237, 0.08);
            border-radius: 12px;
        }}

        .insight p {{
            color: var(--fl-text) !important;
        }}

        /* ==============================
           MOBILE
           ============================== */

        @media (max-width: 768px) {{
            .hero {{
                padding: 1.8rem;
                border-radius: 20px;
            }}

            .hero h1 {{
                font-size: 3rem;
            }}

            .block-container {{
                padding-left: 1rem;
                padding-right: 1rem;
            }}
        }}

        </style>
        """,
        unsafe_allow_html=True,
    )

def money(v):
    return f"₹{v:,.0f}"

def save_data():
    st.session_state.data["theme"] = st.session_state.theme

def load_demo():
    st.session_state.data = json.loads(json.dumps(demo_profile()))
    st.session_state.theme = "light"

def sidebar():
    with st.sidebar:
        st.markdown('<div class="fl-brand">💠 FINLIFE</div><div class="fl-sub">AI Financial Life & Goal Planner</div>', unsafe_allow_html=True)
        st.divider()
        pages = ["Home", "Dashboard", "Goals", "Debt", "Emergency", "What-If Lab", "Stress Test", "AI Strategy", "Edit Plan"]
        page = st.radio("Navigate", pages, label_visibility="collapsed")
        st.divider()
        theme = st.toggle("🌙 Dark mode", value=st.session_state.theme == "dark")
        st.session_state.theme = "dark" if theme else "light"
        if st.button("🎭 Load demo data", use_container_width=True):
            load_demo()
            st.rerun()
        export = json.dumps(st.session_state.data, indent=2, default=str)
        st.download_button("⬇️ Export plan", export, "finlife-plan.json", "application/json", use_container_width=True)
        uploaded = st.file_uploader("Restore plan", type=["json"], label_visibility="collapsed")
        if uploaded:
            try:
                st.session_state.data = json.load(uploaded)
                st.rerun()
            except Exception:
                st.error("That file is not a valid FINLIFE plan.")
        st.caption("Educational planning tool. Estimates only; not professional financial advice.")
    return page

def header(title, subtitle=""):
    st.markdown(f"## {title}")
    if subtitle:
        st.markdown(f'<div class="small">{subtitle}</div>', unsafe_allow_html=True)

def metrics(snapshot):
    cols = st.columns(6)
    values = [
        ("Monthly income", money(snapshot["income"])),
        ("Expenses", money(snapshot["expenses"])),
        ("Cash flow", money(snapshot["cash_flow"])),
        ("Savings rate", f'{snapshot["savings_rate"]:.1f}%'),
        ("Savings", money(snapshot["savings"])),
        ("Total debt", money(snapshot["debt"])),
    ]
    for col, (label, value) in zip(cols, values):
        col.markdown(f'<div class="metric"><div class="metric-label">{label}</div><div class="metric-value">{value}</div></div>', unsafe_allow_html=True)

def dashboard():
    d = st.session_state.data
    snap = calculate_snapshot(d)
    header("Your Financial Snapshot", "A deterministic view of your current plan.")
    metrics(snap)
    st.write("")
    left, right = st.columns([1.35, 1])
    with left:
        st.markdown('<div class="panel">', unsafe_allow_html=True)
        st.subheader("Savings projection")
        months = st.slider("Projection horizon", 3, 36, 12)
        series = project_savings(d, months)
        fig = go.Figure()
        fig.add_trace(go.Scatter(x=series["month"], y=series["savings"], mode="lines+markers", name="Projected savings"))
        fig.update_layout(height=320, margin=dict(l=10,r=10,t=10,b=10), paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)")
        st.plotly_chart(fig, use_container_width=True)
        st.markdown("</div>", unsafe_allow_html=True)
    with right:
        res = resilience_score(d)
        st.markdown('<div class="panel">', unsafe_allow_html=True)
        st.subheader("Financial Resilience")
        st.metric("Resilience indicator", f'{res["score"]}/100')
        st.progress(res["score"] / 100)
        st.write(res["label"])
        st.caption(res["methodology"])
        st.markdown("</div>", unsafe_allow_html=True)
        st.write("")
        st.markdown(f'<div class="insight"><b>AI Insight</b><br>{generate_insight(d, snap)}</div>', unsafe_allow_html=True)

    st.subheader("Goals")
    if d["goals"]:
        cols = st.columns(min(3, len(d["goals"])))
        for col, goal in zip(cols, d["goals"]):
            a = analyze_goal(goal, snap["cash_flow"])
            with col:
                st.markdown(f'<div class="panel"><b>{goal["name"]}</b><br><span class="small">{money(goal["current"])} of {money(goal["target"])}</span></div>', unsafe_allow_html=True)
                st.progress(min(a["progress"] / 100, 1))
                st.caption(f'{a["progress"]:.0f}% • {money(a["required_monthly"])} / month required')

def home():
    st.markdown("""
    <div class="hero">
      <div class="eyebrow">Plan Today • Prepare Tomorrow • Live Your Goals</div>
      <h1><span class="gradient">FINLIFE</span></h1>
      <h2>AI Financial Life & Goal Planner</h2>
      <p style="font-size:1.15rem;max-width:760px">Understand your money, plan your goals, and explore what could happen when life changes.</p>
    </div>
    """, unsafe_allow_html=True)
    st.write("")
    c1,c2,c3 = st.columns(3)
    modes = [
        ("🎓 Student", "Irregular income, pocket money, scholarships, freelance work and zero-income months."),
        ("💰 Personal", "Salary, multiple income sources, expenses, savings, debt and long-term goals."),
        ("🕶️ Anonymous", "Use ranges instead of exact financial figures and see uncertainty-aware outcomes.")
    ]
    for c,(title,desc) in zip((c1,c2,c3),modes):
        with c:
            st.markdown(f'<div class="panel"><h3>{title}</h3><p class="small">{desc}</p></div>', unsafe_allow_html=True)
    st.write("")
    st.subheader("What happens if you save more?")
    extra = st.slider("Extra monthly savings", 0, 15000, 3000, 500)
    snap = calculate_snapshot(st.session_state.data)
    months = 12
    current = max(0, snap["savings"] + snap["cash_flow"] * months)
    scenario = max(0, snap["savings"] + (snap["cash_flow"] + extra) * months)
    st.info(f"After {months} months, the simple projection changes from **{money(current)}** to **{money(scenario)}** — based on the assumptions entered.")
    st.warning("FinLife is an educational financial planning tool. Calculations are estimates and are not professional financial, investment, tax, legal, or credit advice.")

def edit_plan():
    d = st.session_state.data
    header("Edit Your Plan", "You can return here whenever your financial situation changes.")
    p = d["profile"]
    with st.form("profile"):
        name = st.text_input("Name (optional)", p.get("name",""))
        mode = st.selectbox("Planning mode", ["Student","Personal","Anonymous"], index=["Student","Personal","Anonymous"].index(p.get("mode","Personal")))
        if mode == "Anonymous":
            low_income = st.number_input("Income range — low", min_value=0.0, value=float(p.get("income_low", 20000)))
            high_income = st.number_input("Income range — high", min_value=0.0, value=float(p.get("income_high", 30000)))
            low_exp = st.number_input("Expense range — low", min_value=0.0, value=float(p.get("expense_low", 15000)))
            high_exp = st.number_input("Expense range — high", min_value=0.0, value=float(p.get("expense_high", 20000)))
            low_save = st.number_input("Savings range — low", min_value=0.0, value=float(p.get("savings_low", 5000)))
            high_save = st.number_input("Savings range — high", min_value=0.0, value=float(p.get("savings_high", 15000)))
        else:
            income = st.number_input("Monthly income", min_value=0.0, value=float(sum(x["amount"] for x in p.get("income",[]))))
            essential = st.number_input("Essential expenses", min_value=0.0, value=float(p.get("essential_expenses",0)))
            flexible = st.number_input("Flexible expenses", min_value=0.0, value=float(p.get("flexible_expenses",0)))
            savings = st.number_input("Current savings", min_value=0.0, value=float(p.get("current_savings",0)))
            emergency = st.number_input("Emergency savings", min_value=0.0, value=float(p.get("emergency_savings",0)))
        submitted = st.form_submit_button("Save changes", type="primary")
    if submitted:
        p["name"], p["mode"] = name, mode
        if mode == "Anonymous":
            p.update({"income_low":low_income,"income_high":high_income,"expense_low":low_exp,"expense_high":high_exp,"savings_low":low_save,"savings_high":high_save})
        else:
            p.update({
                "income":[{"name":"Primary income","amount":income,"type":"Regular"}],
                "essential_expenses":essential,"flexible_expenses":flexible,
                "current_savings":savings,"emergency_savings":emergency
            })
        st.success("Your plan was updated.")
        st.rerun()

def goals_page():
    d = st.session_state.data
    header("Goals", "Create, edit and track multiple goals.")
    if d["goals"]:
        for i,g in enumerate(d["goals"]):
            a = analyze_goal(g, calculate_snapshot(d)["cash_flow"])
            with st.expander(f'🎯 {g["name"]} — {a["progress"]:.0f}%'):
                c1,c2,c3 = st.columns(3)
                g["name"] = c1.text_input("Name", g["name"], key=f"gn{i}")
                g["target"] = c2.number_input("Target", min_value=0.0, value=float(g["target"]), key=f"gt{i}")
                g["current"] = c3.number_input("Current", min_value=0.0, value=float(g["current"]), key=f"gc{i}")
                g["priority"] = st.selectbox("Priority", ["High","Medium","Low"], index=["High","Medium","Low"].index(g.get("priority","Medium")), key=f"gp{i}")
                g["target_date"] = st.date_input("Target date", value=date.fromisoformat(g["target_date"]), key=f"gd{i}").isoformat()
                if st.button("Save goal", key=f"gs{i}"):
                    st.success("Goal saved.")
                    st.rerun()
                if st.button("Delete goal", key=f"gx{i}"):
                    d["goals"].pop(i); st.rerun()
                st.progress(min(a["progress"]/100,1))
                st.caption(f'Required monthly contribution: {money(a["required_monthly"])} • {a["status"]}')
    st.divider()
    with st.form("new_goal"):
        st.subheader("Add a goal")
        n = st.text_input("Goal name")
        t = st.number_input("Target amount", min_value=1.0, value=30000.0)
        c = st.number_input("Current amount", min_value=0.0, value=0.0)
        td = st.date_input("Target date", value=date.today()+timedelta(days=180))
        pr = st.selectbox("Priority", ["High","Medium","Low"])
        if st.form_submit_button("Create goal", type="primary"):
            d["goals"].append({"id":max([x["id"] for x in d["goals"]], default=0)+1,"name":n or "New goal","target":t,"current":c,"target_date":td.isoformat(),"priority":pr,"monthly_contribution":0})
            st.success("Goal created.")
            st.rerun()

def debt_page():
    d = st.session_state.data
    header("Debt Planner", "Compare avalanche, snowball and minimum-payment strategies.")
    summary = debt_summary(d["debts"])
    c1,c2,c3 = st.columns(3)
    c1.metric("Total debt", money(summary["total_debt"]))
    c2.metric("Minimum payments", money(summary["minimum_payments"]))
    c3.metric("Monthly interest", money(summary["monthly_interest"]))
    strategy = st.radio("Strategy", ["Avalanche","Snowball","Minimum"], horizontal=True)
    sim = simulate_debt(d["debts"], strategy)
    st.info(f'Estimated payoff: {sim["months"]} months • Estimated interest: {money(sim["interest"])}')
    if sim["history"]:
        df = pd.DataFrame(sim["history"])
        fig = go.Figure()
        for name in df["month"].unique():
            pass
        fig.add_trace(go.Scatter(x=df["month"], y=df["balance"], mode="lines", name=strategy))
        fig.update_layout(height=320, margin=dict(l=10,r=10,t=10,b=10), paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)")
        st.plotly_chart(fig, use_container_width=True)
    for i, debt in enumerate(d["debts"]):
        with st.expander(f'💳 {debt["name"]} — {money(debt["balance"])}'):
            c1,c2,c3 = st.columns(3)
            debt["name"] = c1.text_input("Name", debt["name"], key=f"dn{i}")
            debt["balance"] = c2.number_input("Balance", min_value=0.0, value=float(debt["balance"]), key=f"db{i}")
            debt["rate"] = c3.number_input("Annual interest %", min_value=0.0, value=float(debt["rate"]), key=f"dr{i}")
            debt["minimum"] = st.number_input("Minimum payment", min_value=0.0, value=float(debt["minimum"]), key=f"dm{i}")
            if st.button("Save debt", key=f"ds{i}"):
                st.success("Debt updated."); st.rerun()
            if st.button("Delete debt", key=f"dx{i}"):
                d["debts"].pop(i); st.rerun()
    with st.form("new_debt"):
        st.subheader("Add debt")
        n=st.text_input("Debt name")
        b=st.number_input("Balance", min_value=0.0, value=10000.0)
        r=st.number_input("Annual interest %", min_value=0.0, value=10.0)
        m=st.number_input("Minimum payment", min_value=0.0, value=500.0)
        if st.form_submit_button("Add debt", type="primary"):
            d["debts"].append({"id":max([x["id"] for x in d["debts"]],default=0)+1,"name":n or "Debt","balance":b,"rate":r,"minimum":m,"due_day":10})
            st.rerun()

def emergency_page():
    d=st.session_state.data
    header("Emergency Planning", "Estimate a reserve using essential monthly expenses.")
    target = st.selectbox("Target coverage", ["1 month","3 months","6 months","Custom"])
    months = {"1 month":1,"3 months":3,"6 months":6,"Custom":st.slider("Custom months",1,24,3)}[target]
    d["emergency"]["months_target"]=months
    e=emergency_summary(d, months)
    c1,c2,c3=st.columns(3)
    c1.metric("Target",money(e["target"]))
    c2.metric("Current",money(e["current"]))
    c3.metric("Coverage",f'{e["coverage"]:.1f} months')
    st.progress(min(e["coverage"]/max(months,1),1))
    expense=st.number_input("Simulate unexpected expense",min_value=0.0,value=10000.0,step=1000.0)
    result=simulate_emergency(d,expense)
    st.info(f'After the event: savings {money(result["savings"])} • emergency coverage {result["coverage"]:.1f} months')

def what_if_page():
    d=st.session_state.data
    header("What-If Lab", "Explore changes without overwriting your current plan.")
    scenario=st.selectbox("Scenario",["Save more each month","Income falls","Increase income","Increase expenses","Major purchase","Lose income temporarily"])
    amount=st.number_input("Change amount",min_value=0.0,value=3000.0,step=500.0)
    duration=st.slider("Duration (months)",1,24,12)
    result=run_scenario(d,scenario,amount,duration)
    c1,c2,c3=st.columns(3)
    c1.metric("Current cash flow",money(result["baseline_cash_flow"]))
    c2.metric("Scenario cash flow",money(result["scenario_cash_flow"]))
    c3.metric("Savings difference",money(result["savings_difference"]))
    df=pd.DataFrame({"month":result["months"],"current":result["baseline_series"],"scenario":result["scenario_series"]})
    fig=go.Figure()
    fig.add_trace(go.Scatter(x=df["month"],y=df["current"],mode="lines",name="Current plan"))
    fig.add_trace(go.Scatter(x=df["month"],y=df["scenario"],mode="lines",name="Scenario"))
    fig.update_layout(height=360,margin=dict(l=10,r=10,t=10,b=10),paper_bgcolor="rgba(0,0,0,0)",plot_bgcolor="rgba(0,0,0,0)")
    st.plotly_chart(fig,use_container_width=True)
    name=st.text_input("Save this scenario as",value=scenario)
    if st.button("Save scenario"):
        d["saved_scenarios"].append({"name":name,"scenario":scenario,"amount":amount,"duration":duration})
        st.success("Scenario saved.")

def stress_page():
    d=st.session_state.data
    header("Financial Stress Test","Test adverse events before they happen.")
    event=st.selectbox("Event",["Unexpected medical expense","Device replacement","Temporary income loss","Rent increase","Family emergency","Large repair","Sudden recurring expense"])
    one=st.number_input("One-time cost",min_value=0.0,value=10000.0,step=1000.0)
    recurring=st.number_input("Recurring monthly cost",min_value=0.0,value=0.0,step=500.0)
    income_change=st.number_input("Monthly income change",value=0.0,step=1000.0)
    duration=st.slider("Duration",1,12,2)
    result=run_scenario(d,event,one+recurring,duration,income_change=income_change)
    st.subheader("Before vs after")
    c1,c2,c3,c4=st.columns(4)
    c1.metric("Cash flow",money(result["scenario_cash_flow"]),money(result["scenario_cash_flow"]-result["baseline_cash_flow"]))
    c2.metric("Savings impact",money(result["savings_difference"]))
    c3.metric("Recovery months",result["recovery_months"])
    c4.metric("Goal delay",f'{result["goal_delay"]} months')

def ai_page():
    d=st.session_state.data
    snap=calculate_snapshot(d)
    header("AI Strategy","The AI layer explains deterministic engine results; it does not calculate them.")
    st.markdown(f'<div class="insight"><b>Rule-based fallback insight</b><br>{generate_insight(d,snap)}</div>',unsafe_allow_html=True)
    st.write("")
    question=st.text_area("Ask about your plan",placeholder="Can I afford my laptop goal? What happens if I lose income for two months?")
    if st.button("Analyze question",type="primary") and question.strip():
        local = ask_local_ai(question,d,snap)
        st.write(local)
    st.caption("Local AI is optional. If no local model is connected, FINLIFE clearly labels and uses the rule-based educational fallback.")

def main():
    init_state()
    inject_css()
    page=sidebar()
    if page=="Home": home()
    elif page=="Dashboard": dashboard()
    elif page=="Goals": goals_page()
    elif page=="Debt": debt_page()
    elif page=="Emergency": emergency_page()
    elif page=="What-If Lab": what_if_page()
    elif page=="Stress Test": stress_page()
    elif page=="AI Strategy": ai_page()
    elif page=="Edit Plan": edit_plan()
    save_data()

if __name__ == "__main__":
    main()
