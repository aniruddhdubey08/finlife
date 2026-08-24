from datetime import date
from math import ceil

def analyze_goal(goal, cash_flow):
    target=float(goal.get("target",0)); current=float(goal.get("current",0))
    remaining=max(0,target-current)
    try:
        target_date=date.fromisoformat(goal["target_date"])
        months=max(1,ceil((target_date-date.today()).days/30.44))
    except Exception:
        months=1
    required=remaining/months
    progress=(current/target*100) if target else 0
    realistic=required <= max(0,cash_flow)
    status="On track" if realistic else "Needs adjustment"
    return {"remaining":remaining,"required_monthly":required,"progress":progress,"months":months,
            "realistic":realistic,"status":status}
