export const RULES={registered_dogs:{color:'#8D7BB5',limit:40000,base:35,span:8,height:7,label:'등록견 수',unit:'마리'},veterinary_hospitals:{color:'#729AB6',limit:100,base:28,span:5,height:2,label:'동물병원 수',unit:'개소'},hospitals_per_1000_dogs:{color:'#679C91',limit:2.5,base:21,span:5,height:-3,label:'1,000마리당 병원 수',unit:'개소'}};
export const angleAt=(i,n=25)=>Math.PI/15+(i+.5)*(2*Math.PI-2*Math.PI/15)/n;
export const encode=(key,value)=>{const r=RULES[key];return r.span*value/r.limit};
export function normaliseDataset(records,fields){return records.map(r=>({id:String(r[fields.id]),label:String(r[fields.label]),values:Object.fromEntries(Object.entries(fields.metrics).map(([key,column])=>[key,(()=>{const v=r[column];if(typeof v!=='number'||!Number.isFinite(v)||v<0)throw Error('Missing or invalid data: '+column);return v})()]))}))}
export const VIEWS={front:{position:[0,135,.001],target:[0,0,0]},sculpture:{position:[0,67,80],target:[0,2,0]},map:{position:[0,25,28],target:[0,0,0]}};
