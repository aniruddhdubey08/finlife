def validate_finances(data):
    errors=[]
    p=data.get("profile",{})
    if p.get("mode")!="Anonymous":
        if p.get("essential_expenses",0)<0 or p.get("flexible_expenses",0)<0: errors.append("Expenses cannot be negative.")
        if any(x.get("amount",0)<0 for x in p.get("income",[])): errors.append("Income cannot be negative.")
    for g in data.get("goals",[]):
        if g.get("target",0)<0 or g.get("current",0)<0: errors.append("Goal amounts cannot be negative.")
    for d in data.get("debts",[]):
        if d.get("balance",0)<0 or d.get("minimum",0)<0: errors.append("Debt amounts cannot be negative.")
    return errors
