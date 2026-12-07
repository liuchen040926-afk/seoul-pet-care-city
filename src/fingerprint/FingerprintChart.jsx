import React,{useMemo}from'react';import * as d3 from'd3';
import{PALETTE,makeGeoModel,orientedGeo,makeUnit,pathOf,offsetContour,polar}from'./model.mjs';
import{fmt,aggregate}from'../model.mjs';
import rawGeo from'../../data/processed/geography/districts.geojson?raw';
import anchors from'../../data/processed/geography/district-anchors.json';
const model=makeGeoModel(JSON.parse(rawGeo),anchors),geo=model.geo;
export const geographicOrder=model.ids;
const innerPaths=Array.from({length:31},(_,i)=>pathOf(offsetContour(model,-i*5),true));const geoPaths=Object.fromEntries(geo.features.map(f=>[f.properties.district_code,model.path(f)]));
export default function FingerprintChart({rows,mode,selected,hovered,onSelect,onHover,rotation=0,scale=1,panX=0,panY=0,concept='A',water=[],limits,proof=false}){
 const active=hovered||selected,key=mode==='combined'?'hospitals_per_1000_dogs':mode,color=PALETTE[key],max=d3.max(rows,r=>r[key]),fill=d3.scaleLinear().domain([0,max]).range(['#F1F3F0',color]).interpolate(d3.interpolateLab),totals=aggregate(rows),ratio=totals.hospitals_per_1000_dogs;
 const signature=rows.map(r=>[r.district_code,r.registered_dogs,r.veterinary_hospitals,r.hospitals_per_1000_dogs].join(':')).join(';');
 const waterPaths=useMemo(()=>water.map(f=>({...f,d:model.path(f.geometry.type.includes('Polygon')?orientedGeo({type:'FeatureCollection',features:[f]}).features[0]:f)})),[water]);
 const units=useMemo(()=>rows.map((r,i)=>makeUnit(r,i,rows.length,model,concept,limits)),[signature,concept,limits]);
 const metricVisible=k=>mode==='combined'||mode===k;
 const events=(row)=>({role:'button',tabIndex:0,'aria-label':row.district_name_ko+' 선택',onClick:e=>{e.stopPropagation();onSelect(selected===row.district_code?null:row.district_code)},onKeyDown:e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();onSelect(selected===row.district_code?null:row.district_code)}},onPointerEnter:()=>onHover(row.district_code),onPointerLeave:()=>onHover(null),onFocus:()=>onHover(row.district_code),onBlur:()=>onHover(null)});
 const opacity=id=>active&&active!==id?.27:1;

 const connect=selected&&units.find(u=>u.id===selected),from=connect&&model.anchors[selected],to=connect&&(mode==='hospitals_per_1000_dogs'?connect.qPoint:mode==='veterinary_hospitals'?connect.blueContours.at(-1)[50]:connect.target);
 return <svg id="fingerprint-chart" className="fingerprint-svg" viewBox="-474 -474 948 948" xmlns="http://www.w3.org/2000/svg" data-concept={concept} data-mode={mode} data-bearing={rotation} data-scale={scale} aria-label="서울 25구 도시 데이터 지문"><title>SEOUL PET CARE CITY · CITY DATA FINGERPRINT</title><desc>실제 행정구역 윤곽을 기반으로 한 지리 순서와 데이터 단위. 보라색은 면적 또는 명시된 길이, 파란색은 독립 두께, 녹색은 도시 윤곽으로부터의 위치입니다. 각 수량의 척도는 독립입니다.</desc><defs><g id="fp-city-textures">{innerPaths.map((d,i)=><path key={i} d={d} fill="none" stroke="currentColor" strokeOpacity=".38" strokeWidth=".55"/>)}</g>{geo.features.map(f=><clipPath id={'district-clip-'+f.properties.district_code} key={f.properties.district_code}><path d={geoPaths[f.properties.district_code]}/></clipPath>)}<clipPath id="city-clip"><path d={geo.features.map(f=>model.path(f)).join('')}/></clipPath><linearGradient id="fingerprint-map-gradient"><stop stopColor="#F1F3F0"/><stop offset="1" stopColor={color}/></linearGradient></defs>
 <g className="fingerprint-world" transform={`translate(${panX} ${panY}) scale(${scale}) rotate(${rotation})`}>
 <circle r="408" fill="none" stroke="#D8DDE2" strokeWidth=".65"/>
 {units.map((u,i)=>{const r=rows[i],number=model.numbers[u.id];return <g key={u.id} data-district={u.id} data-fingerprint-unit={u.id} data-active={u.id===active} opacity={opacity(u.id)} {...events(r)}>
 <path d={pathOf([...u.dogPolygon,...u.bluePolygon],true)} fill="transparent" pointerEvents="none"/>
 {metricVisible('registered_dogs')&&<g data-fingerprint-metric="registered_dogs" data-district={u.id} data-value={r.registered_dogs} data-encoding={concept==='C'?'radial-thickness':'enclosed-area'} data-measure={concept==='C'?u.dogLength:u.measuredDogArea} data-target={concept==='C'?u.dogLength:u.dogArea}>
 <path className="quantity-area" d={u.dogPath} fill={PALETTE.registered_dogs} fillOpacity={concept==='B'?.13:.095} stroke={PALETTE.registered_dogs} strokeWidth=".7"/>
 {u.dogPaths.map((d,j)=><path key={j} d={d} fill="none" stroke={PALETTE.registered_dogs} strokeWidth={j===9?1.25:.85} strokeOpacity={.52+j*.04}/>)}</g>}
 {metricVisible('veterinary_hospitals')&&<g data-fingerprint-metric="veterinary_hospitals" data-district={u.id} data-value={r.veterinary_hospitals} data-encoding="radial-thickness" data-measure={u.measuredHospitalThickness} data-target={u.hospitalLength}>
 <path d={u.bluePath} fill={PALETTE.veterinary_hospitals} fillOpacity=".075" stroke={PALETTE.veterinary_hospitals} strokeWidth=".65"/>{u.bluePaths.map((d,j)=><path key={j} d={d} fill="none" stroke={PALETTE.veterinary_hospitals} strokeWidth={j===4?1.2:.8} strokeOpacity=".8"/>)}</g>}
 {metricVisible('hospitals_per_1000_dogs')&&<g data-fingerprint-metric="hospitals_per_1000_dogs" data-district={u.id} data-value={r.hospitals_per_1000_dogs} data-encoding="offset-position" data-measure={u.qRadius-u.qOffset} data-target={24*r.hospitals_per_1000_dogs/(limits?.ratio||2.5)}>
 <path d={pathOf(u.contour)} stroke={PALETTE.hospitals_per_1000_dogs} fill="none" strokeWidth="1.35"/><path d={`M${u.qPoint[0]},${u.qPoint[1]-2.7}l2.7,2.7l-2.7,2.7l-2.7,-2.7Z`} fill={r.hospitals_per_1000_dogs>=ratio?PALETTE.hospitals_per_1000_dogs:'#F8F8F5'} stroke={PALETTE.hospitals_per_1000_dogs} strokeWidth="1"/></g>}
 <path d={pathOf([polar(399,u.center),polar(408,u.center)])} stroke={u.id===active?'#13213B':'#AAB4BF'} strokeWidth={u.id===active?1.4:.65}/>
 <g transform={`translate(${u.label.join(' ')}) rotate(${-rotation})`}><text className="fp-district-name" textAnchor="middle" y="0" fontSize="14" fill="#263348" fontWeight={u.id===active?650:450}>{r.district_name_ko}</text><text textAnchor="middle" y="15" fontSize="9" fill="#7B8593">{number}</text></g>
 </g>})}
 {metricVisible('hospitals_per_1000_dogs')&&<path data-city-reference={ratio} d={pathOf(concept==='C'?Array.from({length:721},(_,i)=>polar(181+24*ratio/(limits?.ratio||2.5),i/720*Math.PI*2)):offsetContour(model,16+24*ratio/(limits?.ratio||2.5)),true)} fill="none" stroke="#72958A" strokeDasharray="2 3" strokeWidth=".8" opacity=".75" pointerEvents="none"/>}
 <g className="fingerprint-map" data-map-metric={key}>{geo.features.map(f=>{const r=rows.find(r=>r.district_code===f.properties.district_code),id=r.district_code;return <g key={id} opacity={opacity(id)} {...events(r)}><path className="fp-map-district" data-district={id} d={geoPaths[f.properties.district_code]} fill={fill(r[key])} stroke="#F8F8F5" strokeWidth="1.1"/><g clipPath={`url(#district-clip-${id})`} pointerEvents="none"><use href="#fp-city-textures" style={{color}}/></g></g>})}</g>
 <g className="fingerprint-water" clipPath="url(#city-clip)" pointerEvents="none">{waterPaths.map(f=><path key={f.id} d={f.d} fill={f.geometry.type.includes('Polygon')?'#F8F8F5':'none'} stroke="#A3BFCA" strokeWidth=".6" strokeOpacity=".7"/>)}</g>
 <g className="fp-map-labels" pointerEvents="none">{rows.map(r=>{const p=model.anchors[r.district_code];return <g key={r.district_code} transform={`translate(${p.join(' ')}) rotate(${-rotation})`} opacity={active&&active!==r.district_code?.35:1}><text textAnchor="middle" dominantBaseline="middle" fill="#0D1918" fontSize={active===r.district_code?15:11} fontWeight="600">{model.numbers[r.district_code]}</text></g>})}</g>
 {connect&&<g className="fp-selected-link" pointerEvents="none"><path key={selected+mode} className="fp-draw-link" pathLength="1" d={`M${from}C${from[0]*1.18},${from[1]*1.18} ${to[0]*.83},${to[1]*.83} ${to}`} fill="none" stroke="#263348" strokeWidth="1"/><circle cx={from[0]} cy={from[1]} r="3" fill="#F8F8F5" stroke="#263348"/><circle cx={to[0]} cy={to[1]} r="3" fill="#F8F8F5" stroke="#263348"/></g>}
 <g transform="translate(0 -402)" pointerEvents="none"><path d="M0-6V6M-3-2l3-4 3 4" stroke="#263348" strokeWidth=".8" fill="none"/><text transform={`rotate(${-rotation})`} y="-11" textAnchor="middle" fontSize="9" fill="#263348">N</text></g>
 </g>

 </svg>;
}
