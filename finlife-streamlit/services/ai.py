import json
import urllib.request

def generate_insight(data,snap):
    if snap["anonymous"]:
        low,high=snap["cash_flow"]
        return f"Your reported ranges imply monthly available cash of approximately ₹{max(0,low):,.0f}–₹{max(0,high):,.0f}. Because the range is wide, keep plans flexible and test scenarios before committing to a large goal."
    cash=snap["cash_flow"]
    debt=snap["debt"]
    if cash<=0:
        return "Your reported expenses currently consume all or more of your monthly income. Consider testing lower flexible spending, additional income, or a longer goal timeline before increasing commitments."
    if debt>cash*12:
        return f"You have {cash:,.0f} of monthly cash flow after reported expenses and {debt:,.0f} of debt. Compare faster debt repayment with emergency savings before committing most spare cash to goals."
    return f"You currently have ₹{cash:,.0f} of monthly cash flow after reported expenses. Your next planning opportunity is to balance goal contributions with an emergency buffer so an unexpected event does not derail the plan."

def ask_local_ai(question,data,snapshot):
    url=data.get("local_ai_url","http://localhost:11434/api/generate")
    payload={"model":"llama3.2","prompt":f"Answer using only these financial engine results. Do not calculate new numbers. Question: {question}\nData: {json.dumps(snapshot)}","stream":False}
    try:
        req=urllib.request.Request(url,data=json.dumps(payload).encode(),headers={"Content-Type":"application/json"})
        with urllib.request.urlopen(req,timeout=3) as r:
            result=json.loads(r.read().decode())
        return "Local AI: " + result.get("response","No response returned.")
    except Exception:
        return "Local AI is not connected. FINLIFE is still fully usable with deterministic calculations and the clearly labeled educational fallback insight."
