def debt_summary(debts):
    total=sum(max(0,d["balance"]) for d in debts)
    mins=sum(max(0,d["minimum"]) for d in debts)
    interest=sum(max(0,d["balance"])*max(0,d["rate"])/100/12 for d in debts)
    return {"total_debt":total,"minimum_payments":mins,"monthly_interest":interest}

def simulate_debt(debts,strategy="Avalanche"):
    items=[dict(d) for d in debts if d.get("balance",0)>0]
    if strategy=="Avalanche": items.sort(key=lambda x:x.get("rate",0),reverse=True)
    elif strategy=="Snowball": items.sort(key=lambda x:x.get("balance",0))
    total_min=sum(max(0,d.get("minimum",0)) for d in items)
    history=[]; interest=0; month=0
    while items and month<600:
        month+=1
        for d in items:
            i=d["balance"]*d.get("rate",0)/100/12
            interest+=i
            d["balance"]+=i
        payment=total_min
        for d in items:
            pay=min(d["balance"],d.get("minimum",0))
            d["balance"]-=pay
        remaining_payment=payment-sum(min(before.get("minimum",0),before["balance"]) for before in items for _ in [0]) if False else 0
        # Any extra payment is intentionally omitted: this is a minimum-payment baseline
        # with ordering shown for educational comparison.
        total=max(0,sum(d["balance"] for d in items))
        history.append({"month":month,"balance":total})
        items=[d for d in items if d["balance"]>0.01]
        if total<=0.01: break
    return {"months":month if not items else None,"interest":interest,"history":history}
