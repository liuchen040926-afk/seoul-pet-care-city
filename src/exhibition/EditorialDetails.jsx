import React from 'react';
import {fmt} from '../model.mjs';
/** One common linear scale per metric. Every mark is an actual district observation. */
export function Distribution({rows,metric,district}){
 const max=Math.max(...rows.map(r=>r[metric.key])),selected=rows.find(r=>r.district_code===district);
 return <svg className="distribution" viewBox="0 0 220 32" role="img" aria-label={`${metric.short} 25구 분포${selected?' · '+selected.district_name_ko:''}`}>
 <path d="M4 23H216" stroke="currentColor" opacity=".18"/>
 {rows.map(r=><line key={r.district_code} x1={4+r[metric.key]/max*212} x2={4+r[metric.key]/max*212} y1={r.district_code===district?5:14} y2="23" stroke={metric.color} strokeWidth={r.district_code===district?2.5:1} opacity={district&&r.district_code!==district?.32:.65}/>)}
 {selected&&<circle cx={4+selected[metric.key]/max*212} cy="5" r="2.5" fill={metric.color}/>}
 </svg>;
}
export function ComparePortraits({rows,geo,pair,pathFor}){
 return <div className="comparison-portraits">{pair.map((code,i)=>{const row=rows.find(r=>r.district_code===code);return <div key={i}><span className="eyebrow">{i===0?'선택 지역':'비교 지역'}</span><h3>{row.district_name_ko}</h3><svg viewBox="-110 -85 220 170" aria-label={`${row.district_name_ko} 위치`}>{geo.features.map(f=><path key={f.properties.district_code} d={pathFor(f)} fill={f.properties.district_code===code?'#13213B':'#E9E9E6'} stroke="#F8F8F5" strokeWidth=".6"/>)}</svg></div>})}</div>;
}
export function PairedChart({rows,pair,metric}){
 const selected=pair.map(code=>rows.find(r=>r.district_code===code)),max=({registered_dogs:40000,veterinary_hospitals:100,hospitals_per_1000_dogs:2.5})[metric.key],x=v=>30+v/max*620;
 return <svg className="paired-chart" viewBox="0 0 680 88" role="img" aria-label={`${metric.short} 두 지역 비교 · 공통 척도`}>
 <path d="M30 68H650" stroke="#DCE2EA"/>
 {[0,.5,1].map(v=><g key={v}><path d={`M${x(max*v)} 64v8`} stroke="#AAB6C7"/><text x={x(max*v)} y="84" textAnchor="middle" fontSize="10" fill="#637086">{fmt(max*v,metric.key)}</text></g>)}
 <path d={`M${x(selected[0][metric.key])} 25H${x(selected[1][metric.key])}`} stroke={metric.color} strokeWidth="2"/>
 {selected.map((r,i)=><g key={r.district_code}><path d={`M${x(r[metric.key])} 25V60`} stroke={metric.color} strokeDasharray="2 3" opacity=".45"/><circle cx={x(r[metric.key])} cy="25" r="6" fill={i===0?metric.color:'#F8F8F5'} stroke={metric.color} strokeWidth="2"/><text x={x(r[metric.key])} y={i===0?11:49} fontSize="11" textAnchor="middle" fill="#13213B">{r.district_name_ko}</text></g>)}
 </svg>;
}
