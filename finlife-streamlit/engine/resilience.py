from engine.financial_calculations import calculate_snapshot
from engine.emergency import emergency_summary

def resilience_score(data):
    snap=calculate_snapshot(data)
    cash=snap["cash_flow"] if not isinstance(snap["cash_flow"],tuple) else sum(snap["cash_flow"])/2
    emergency=emergency_summary(data,3)
    debt=snap["debt"]
    score=50
    score += min(25,max(-20,cash/(max(snap["income"] if isinstance(snap["income"],(int,float)) else 1,1))*25))
    score += min(20, emergency["coverage"]*5)
    score -= min(20, debt/(max((snap["income"] if isinstance(snap["income"],(int,float)) else 1),1))*10)
    score=int(max(0,min(100,score)))
    label="Strong buffer" if score>=75 else "Building resilience" if score>=50 else "Needs attention"
    return {"score":score,"label":label,"methodology":"Educational indicator using cash flow, emergency coverage and debt burden. It is not a credit score."}
