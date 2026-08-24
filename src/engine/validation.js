export function positive(value,label){if(Number(value)<0)return `${label} cannot be negative.`;if(!Number.isFinite(Number(value)))return `${label} must be a valid number.`;return ''}
export function validateGoal(g){if(g.targetAmount<=0)return 'Target amount must be greater than zero.';if(new Date(g.targetDate)<=new Date())return 'Target date must be in the future.';return ''}
