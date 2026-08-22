def range_snapshot(profile):
    return {
        "income": (profile.get("income_low",0), profile.get("income_high",0)),
        "expenses": (profile.get("expense_low",0), profile.get("expense_high",0)),
        "savings": (profile.get("savings_low",0), profile.get("savings_high",0)),
        "cash_flow": (profile.get("income_low",0)-profile.get("expense_high",0),
                      profile.get("income_high",0)-profile.get("expense_low",0)),
    }
