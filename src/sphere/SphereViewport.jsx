import React,{useEffect,useRef,useState}from'react';
import{normaliseDataset,RULES}from'./mapping.mjs';
const fields={id:'district_code',label:'district_name_ko',metrics:{registered_dogs:'registered_dogs',veterinary_hospitals:'veterinary_hospitals',hospitals_per_1000_dogs:'hospitals_per_1000_dogs'}};
export default function SphereViewport({rows,metric,selected,hovered,onSelect,onHover,onChange,view,auto,quality,pose,concept,rules}){
 const orderSignature=rows.map(r=>r.district_code).join(',');
 const host=useRef(),api=useRef(),p=useRef(),lastPublished=useRef(),[ready,setReady]=useState(false),[error,setError]=useState('');p.current={rows,metric,selected,hovered,onSelect,onHover,onChange,view,auto,quality,pose};
 useEffect(()=>{const abort=new AbortController();let ended=false;Promise.all([import('../twin/scene.js'),document.fonts.ready]).then(async([m])=>{const value=p.current;return m.createScene(host.current,{signal:abort.signal,installation:{records:normaliseDataset(value.rows,fields),concept,rules,mode:value.metric.key,view:value.view},onSelect:c=>p.current.onSelect(c),onDoubleSelect:c=>p.current.onChange({selected:c,sphereView:'map',mapView:null}),onHover:c=>p.current.onHover(c),onCamera:v=>{lastPublished.current=v;p.current.onChange({mapView:v})},onAutoStop:()=>p.current.onChange({sphereAuto:false}),onReady:()=>{}})}).then(scene=>{if(!scene)return;if(ended){scene.destroy();return}api.current=scene;scene.setStyle('art');scene.setSelected(p.current.selected);scene.setQuality(p.current.quality==='low');scene.setAuto(p.current.auto);setReady(true)}).catch(e=>{if(!ended&&e.name!=='AbortError')setError('3D를 사용할 수 없습니다. 2D 보기로 전환해 주세요.')});return()=>{ended=true;abort.abort();api.current?.destroy();api.current=null;setReady(false)}},[concept]);
 useEffect(()=>{if(!api.current)return;api.current.setRecords(normaliseDataset(rows,fields));api.current.setMetric(metric.key)},[orderSignature,ready]);
 useEffect(()=>{api.current?.setMetric(metric.key)},[metric.key,ready]);
 useEffect(()=>{api.current?.setPreset(view)},[view,ready]);
 useEffect(()=>{api.current?.setSelected(selected)},[selected,ready]);
 useEffect(()=>{const key=metric.key==='combined'?'hospitals_per_1000_dogs':metric.key;api.current?.setActive(hovered||selected,key,Object.fromEntries(rows.map(r=>[r.district_code,r[key]])),RULES[key].color)},[hovered,selected,metric.key,ready]);
 useEffect(()=>{if(lastPublished.current===pose&&pose){lastPublished.current=null;return}api.current?.restore(pose)},[pose]);
 useEffect(()=>{api.current?.setAuto(auto)},[auto,ready]);useEffect(()=>{api.current?.setQuality(quality==='low')},[quality,ready]);
 return <div className="sphere-canvas-wrap"><div className="sphere-canvas" ref={host} data-ready={ready} data-concept={concept}/>{!ready&&<div className="sphere-progress" role="status">{error||'서울의 지형과 데이터를 구성하는 중'}{error&&<button onClick={()=>onChange({mapMode:'2d'})}>2D 보기</button>}</div>}<span className="sphere-canvas-hint">{view==='front'?'정사영 · 원근 왜곡 없이 비교':'드래그 회전 · 휠 확대 · 더블클릭 지역 집중'}</span></div>;
}
