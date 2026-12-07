// All geographic layers use WGS84 lon/lat and the same locally normalised Mercator plane.
const R=6378137,LON0=126.978,LAT0=37.5665,C=Math.cos(LAT0*Math.PI/180);
const mx=v=>R*v*Math.PI/180,my=v=>R*Math.log(Math.tan(Math.PI/4+v*Math.PI/360));
export const project=([lon,lat])=>[(mx(lon)-mx(LON0))*C/1000,-(my(lat)-my(LAT0))*C/1000];
export function elevation(data,lon,lat){const [w,s,e,n]=data.bbox,x=Math.max(0,Math.min(data.width-1,(lon-w)/(e-w)*(data.width-1))),y=Math.max(0,Math.min(data.height-1,(n-lat)/(n-s)*(data.height-1))),i=Math.min(data.width-2,Math.floor(x)),j=Math.min(data.height-2,Math.floor(y)),a=x-i,b=y-j,k=j*data.width+i,v=data.elevations_m;return ((1-a)*(1-b)*v[k]+a*(1-b)*v[k+1]+(1-a)*b*v[k+data.width]+a*b*v[k+data.width+1])/1000}
export function ringsOf(geometry){return geometry.type==='Polygon'?[geometry.coordinates]:geometry.type==='MultiPolygon'?geometry.coordinates:[]}
export function boundsOf(feature){const p=ringsOf(feature.geometry).flat(2).map(project);return {minX:Math.min(...p.map(v=>v[0])),maxX:Math.max(...p.map(v=>v[0])),minZ:Math.min(...p.map(v=>v[1])),maxZ:Math.max(...p.map(v=>v[1]))}}
