export const sumBy=(items,key='amount')=>items.reduce((s,x)=>s+(Number(x[key])||0),0);
export function monthlyIncome(income){return sumBy(income,'monthly');}
export function monthlyExpenses(expenses){return sumBy(expenses,'monthly');}
export function cashFlow(data){return monthlyIncome(data.income)-monthlyExpenses(data.expenses)-sumBy(data.debts,'minimumPayment');}
export function savingsRate(data){const inc=monthlyIncome(data.income);return inc>0?Math.max(0,cashFlow(data)/inc):0;}
export function financialBuffer(data){return Math.max(0,(data.savings?.current||0)+(cashFlow(data)*2));}
export function netPosition(data){return (data.savings?.current||0)-sumBy(data.debts,'balance');}
export function snapshot(data){return {income:monthlyIncome(data.income),expenses:monthlyExpenses(data.expenses),cashFlow:cashFlow(data),savingsRate:savingsRate(data),savings:data.savings?.current||0,debt:sumBy(data.debts,'balance'),buffer:financialBuffer(data),netPosition:netPosition(data)}}
export function projectSavings(data,months=12,monthlyExtra=0){let v=data.savings?.current||0;const cf=cashFlow(data)+monthlyExtra;return Array.from({length:months+1},(_,i)=>{if(i>0)v=Math.max(0,v+cf);return {month:i,balance:Math.round(v)}})}
