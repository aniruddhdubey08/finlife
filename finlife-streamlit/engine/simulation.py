from engine.financial_calculations import calculate_snapshot

def run_scenario(data,scenario,amount,duration,income_change=0):
    snap=calculate_snapshot(data)
    base=snap["cash_flow"] if not isinstance(snap["cash_flow"],tuple) else sum(snap["cash_flow"])/2
    delta=0
    if scenario=="Save more each month": delta=-amount
    elif scenario=="Income falls": delta=-amount
    elif scenario=="Increase income": delta=amount
    elif scenario=="Increase expenses": delta=-amount
    elif scenario=="Major purchase": delta=0
    elif scenario=="Lose income temporarily": delta=-base
    elif scenario in ["Unexpected medical expense","Device replacement","Family emergency","Large repair"]: delta=0
    elif scenario=="Rent increase": delta=-amount
    elif scenario=="Sudden recurring expense": delta=-amount
    delta += income_change
    months=list(range(0,duration+1))
    baseline=[max(0,snap["savings"]+base*m) for m in months] if not isinstance(snap["savings"],tuple) else [max(0,sum(snap["savings"])/2+base*m) for m in months]
    scenario_series=[]
    one_time=amount if scenario in ["Major purchase","Unexpected medical expense","Device replacement","Family emergency","Large repair"] else 0
    start=baseline[0]-one_time
    for m in months:
        if scenario=="Lose income temporarily":
            v=start + (base+delta)*min(m,duration) + base*max(0,m-duration)
        else:
            v=start + (base+delta)*m
        scenario_series.append(max(0,v))
    final=base+delta
    return {"baseline_cash_flow":base,"scenario_cash_flow":final,"savings_difference":scenario_series[-1]-baseline[-1],
            "months":months,"baseline_series":baseline,"scenario_series":scenario_series,
            "recovery_months":max(0,int(abs(one_time)/(base if base>0 else 1))) if one_time else 0,
            "goal_delay":max(0,int(abs(one_time)/(base if base>0 else 1))) if one_time else 0}
