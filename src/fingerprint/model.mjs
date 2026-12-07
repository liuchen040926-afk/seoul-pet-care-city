import * as d3 from'd3';
export const PALETTE={registered_dogs:'#8874AD',veterinary_hospitals:'#648EA9',hospitals_per_1000_dogs:'#568D81'};
export const TAU=Math.PI*2,GAP=.036;
export const polar=(r,a)=>[Math.sin(a)*r,-Math.cos(a)*r];
export function orientedGeo(geo){const ring=(r,outer)=>{let area=0;for(let i=1;i<r.length;i++)area+=r[i-1][0]*r[i][1]-r[i][0]*r[i-1][1];return (outer?area>0:area<0)?[...r].reverse():r};return{...geo,features:geo.features.map(f=>({...f,geometry:{...f.geometry,coordinates:f.geometry.type==='Polygon'?f.geometry.coordinates.map((r,i)=>ring(r,i===0)):f.geometry.coordinates.map(p=>p.map((r,i)=>ring(r,i===0)))}}))}}
export function makeGeoModel(input,anchors){
 const geo=orientedGeo(input);
 const projection=d3.geoMercator().fitExtent([[-177,-166],[177,162]],geo),path=d3.geoPath(projection),segments=[];
 for(const f of geo.features){const polys=f.geometry.type==='Polygon'?[f.geometry.coordinates]:f.geometry.coordinates;for(const rings of polys)for(const ring of rings){const pts=ring.map(projection);for(let i=1;i<pts.length;i++)segments.push([pts[i-1],pts[i]])}}
 const cross=(a,b)=>a[0]*b[1]-a[1]*b[0],cache=[];
 for(let i=0;i<720;i++){const a=i/720*TAU,dir=polar(1,a);let far=0;for(const[p,q]of segments){const s=[q[0]-p[0],q[1]-p[1]],den=cross(dir,s);if(Math.abs(den)<1e-9)continue;const t=cross(p,s)/den,u=cross(p,dir)/den;if(t>0&&u>=0&&u<=1)far=Math.max(far,t)}cache.push(far||100)}
 // Smooth the graphic descriptor only; the actual map paths remain untouched.
 const rawEnvelope=[...cache];for(let i=0;i<720;i++){let sum=0,weight=0;for(let k=-10;k<=10;k++){const w=Math.exp(-k*k/32);sum+=rawEnvelope[(i+k+720)%720]*w;weight+=w}cache[i]=sum/weight}
 const envelope=a=>{const i=((a%TAU+TAU)%TAU)/TAU*720,j=Math.floor(i),t=i-j;return cache[j]*(1-t)+cache[(j+1)%720]*t};
 const projected=Object.fromEntries(Object.entries(anchors).map(([id,p])=>[id,projection(p)]));
 const bearing=p=>(Math.atan2(p[0],-p[1])+TAU)%TAU;
 const ids=Object.keys(projected).sort((a,b)=>bearing(projected[a])-bearing(projected[b]));
 return{geo,projection,path,envelope,anchors:projected,ids,numbers:Object.fromEntries(ids.map((id,i)=>[id,String(i+1).padStart(2,'0')])),bearing};
}
export const polygonArea=pts=>Math.abs(pts.reduce((s,p,i)=>{const q=pts[(i+1)%pts.length];return s+p[0]*q[1]-q[0]*p[1]},0)/2);
export function makeUnit(row,index,count,model,concept='A',limits={dog:40000,hospital:100,ratio:2.5}){
 const step=(TAU-.30)/count,center=.15+(index+.5)*step,a0=center-step/2+GAP/2,a1=center+step/2-GAP/2,width=a1-a0;
 const dog=row.registered_dogs,hospital=row.veterinary_hospitals,ratio=row.hospitals_per_1000_dogs;
 const dogArea=concept==='B'?5000*dog/limits.dog:8500*dog/limits.dog;
 const e=a=>concept==='C'?165:model.envelope(a),dogBase=a=>e(a)+(concept==='C'?117:102),blueBase=a=>e(a)+54,qBase=a=>e(a)+16;
 const profile=a=>Math.sin(Math.PI*(a-a0)/width)**2;
 const purple=(a,f=1)=>concept==='C'?dogBase(a)+90*dog/limits.dog*f:Math.sqrt(dogBase(a)**2+(concept==='B'?4:2)*dogArea/width*f*(concept==='B'?profile(a):1));
 const blue=(a,f=1)=>blueBase(a)+32*hospital/limits.hospital*f*(concept==='B'?.32+.68*profile(a):1);
 const qRadius=a=>qBase(a)+24*ratio/limits.ratio;
 function curve(fn,steps=100){return Array.from({length:steps+1},(_,j)=>{const a=a0+(a1-a0)*j/steps;return polar(fn(a),a)})}
 function band(inside,outside){return [...curve(outside),...curve(inside).reverse()]}
 const dogPolygon=band(dogBase,a=>purple(a)),bluePolygon=band(blueBase,a=>blue(a));
 const dogContours=Array.from({length:10},(_,i)=>curve(a=>purple(a,(i+1)/10))),blueContours=Array.from({length:5},(_,i)=>curve(a=>blue(a,(i+1)/5)));return{id:row.district_code,center,a0,a1,width,dogArea,dogPolygon,bluePolygon,dogPath:pathOf(dogPolygon,true),bluePath:pathOf(bluePolygon,true),dogPaths:dogContours.map(p=>pathOf(p)),bluePaths:blueContours.map(p=>pathOf(p)),dogContours,blueContours,dogInner:curve(dogBase),blueInner:curve(blueBase),qPoint:polar(qRadius(center),center),qBasePoint:polar(qBase(center),center),qRadius:qRadius(center),qOffset:qBase(center),hospitalLength:32*hospital/limits.hospital,dogLength:90*dog/limits.dog,measuredDogArea:polygonArea(dogPolygon),measuredHospitalThickness:Math.hypot(...polar(blue(center),center))-blueBase(center),contour:curve(qRadius),target:polar(purple(center),center),label:polar(432,center)};
}
export function pathOf(points,close=false){return d3.line()(points)+(close?'Z':'')}
export function offsetContour(model,offset){return Array.from({length:721},(_,i)=>{const a=i/720*TAU;return polar(Math.max(0,model.envelope(a)+offset),a)})}
