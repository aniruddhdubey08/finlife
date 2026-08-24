import {snapshot} from './financialCalculations';
import {emergencyMetrics} from './emergency';
export function resilience(data){const s=snapshot(data),e=emergencyMetrics(data,3);const coverage=Math.min(1,e.coverage/6),cash=s.income>0?Math.min(1,Math.max(0,s.cashFlow/s.income)):0,debt=s.income>0?Math.max(0,1-(s.debt/s.income/12)):1,stability=data.income.some(x=>x.stability==='irregular')?0.55:0.85,buffer=Math.min(1,s.buffer/(s.expenses*6||1)),score=Math.round((coverage*.25+cash*.2+debt*.2+stability*.15+buffer*.2)*100);return {score,coverage,cash,debt,stability,buffer}}
