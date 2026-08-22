def monthly_income(data):
    if data["profile"].get("mode") == "Anonymous":
        return (data["profile"].get("income_low", 0), data["profile"].get("income_high", 0))
    return sum(max(0, float(x.get("amount", 0))) for x in data["profile"].get("income", []))

def monthly_expenses(data):
    p=data["profile"]
    if p.get("mode") == "Anonymous":
        return (p.get("expense_low",0), p.get("expense_high",0))
    return max(0,float(p.get("essential_expenses",0))) + max(0,float(p.get("flexible_expenses",0)))

def calculate_snapshot(data):
    p=data["profile"]
    anonymous=p.get("mode")=="Anonymous"
    inc=monthly_income(data)
    exp=monthly_expenses(data)
    if anonymous:
        low_inc,high_inc=inc; low_exp,high_exp=exp
        cash=(low_inc-low_exp, high_inc-high_exp)
        savings=(p.get("savings_low",0),p.get("savings_high",0))
        return {"anonymous":True,"income":(low_inc,high_inc),"expenses":(low_exp,high_exp),"cash_flow":cash,
                "savings_rate":None,"savings":savings,"debt":sum(x["balance"] for x in data.get("debts",[]))}
    cash=inc-exp
    savings=p.get("current_savings",0)
    return {"anonymous":False,"income":inc,"expenses":exp,"cash_flow":cash,
            "savings_rate":(cash/inc*100 if inc else 0),"savings":savings,
            "debt":sum(max(0,x.get("balance",0)) for x in data.get("debts",[]))}

def project_savings(data, months):
    snap=calculate_snapshot(data)
    if snap["anonymous"]:
        low,high=snap["savings"]
        cash_low,cash_high=snap["cash_flow"]
        rows=[]
        for m in range(0,months+1):
            rows.append({"month":m,"savings":(max(0,low+cash_low*m)+max(0,high+cash_high*m))/2})
        import pandas as pd
        return pd.DataFrame(rows)
    return __import__("pandas").DataFrame([{"month":m,"savings":max(0,snap["savings"]+snap["cash_flow"]*m)} for m in range(months+1)])
