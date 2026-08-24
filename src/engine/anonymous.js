export const rangeMid=r=>({min:Number(r?.min||0),max:Number(r?.max||0),mid:(Number(r?.min||0)+Number(r?.max||0))/2});
export function anonymousCashFlow(data){const i=rangeMid(data.incomeRange),e=rangeMid(data.expenseRange);return {min:i.min-e.max,max:i.max-e.min,mid:i.mid-e.mid}}
