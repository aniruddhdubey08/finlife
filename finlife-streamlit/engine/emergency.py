from engine.financial_calculations import monthly_expenses, calculate_snapshot

def emergency_summary(data, months):
    p=data["profile"]
    exp=monthly_expenses(data)
    if isinstance(exp,tuple): exp=sum(exp)/2
    current=float(p.get("emergency_savings",0))
    target=max(0,exp*months)
    return {"target":target,"current":current,"coverage":current/exp if exp else 0,"remaining":max(0,target-current)}

def simulate_emergency(data,expense):
    snap=calculate_snapshot(data)
    p=data["profile"]
    current=float(p.get("emergency_savings",0))
    after=max(0,current-expense)
    exp=monthly_expenses(data)
    if isinstance(exp,tuple): exp=sum(exp)/2
    return {"savings":after,"coverage":after/exp if exp else 0}
