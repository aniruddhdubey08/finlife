from datetime import date, timedelta
def demo_profile():
    return {
        "profile":{
            "name":"Demo User","mode":"Personal",
            "income":[{"name":"Salary","amount":45000,"type":"Regular"}],
            "essential_expenses":18000,"flexible_expenses":10000,
            "current_savings":60000,"emergency_savings":30000,"preferences":["Build emergency buffer"]
        },
        "goals":[
            {"id":1,"name":"Laptop","target":60000,"current":15000,"target_date":(date.today()+timedelta(days=240)).isoformat(),"priority":"High","monthly_contribution":0},
            {"id":2,"name":"Travel","target":40000,"current":10000,"target_date":(date.today()+timedelta(days=330)).isoformat(),"priority":"Medium","monthly_contribution":0},
        ],
        "debts":[{"id":1,"name":"Education loan","balance":80000,"rate":10.5,"minimum":3000,"due_day":10}],
        "emergency":{"months_target":3,"custom_months":3},
        "saved_scenarios":[],
        "theme":"light"
    }
