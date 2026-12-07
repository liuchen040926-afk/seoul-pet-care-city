import sys,json
sys.path.insert(0,'/tmp/seoul-gis')
from pathlib import Path
import shapely
from shapely.geometry import shape,Polygon
from shapely.ops import unary_union
from shapely.prepared import prep
base=Path('data/processed/geography');d=json.loads((base/'terrain.json').read_text());geo=json.loads((base/'districts.geojson').read_text());city=unary_union([shape(f['geometry']) for f in geo['features']]);ready=prep(city);w,s,e,n=d['bbox'];W=d['width'];H=d['height'];v=[];indices=[];lookup={}
def elevation(x,y):
 xx=max(0,min(W-1,(x-w)/(e-w)*(W-1)));yy=max(0,min(H-1,(n-y)/(n-s)*(H-1)));i=min(W-2,int(xx));j=min(H-2,int(yy));a=xx-i;b=yy-j;k=j*W+i;z=d['elevations_m'];return (1-a)*(1-b)*z[k]+a*(1-b)*z[k+1]+(1-a)*b*z[k+W]+a*b*z[k+W+1]
def add(points):
 # Geographic rings CCW become correct upward-facing triangles after the north/south axis flip.
 for x,y in points:
  key=(round(x,9),round(y,9))
  if key not in lookup:lookup[key]=len(v);v.append([*key,round(elevation(x,y),4)])
  indices.append(lookup[key])
for j in range(H-1):
 for i in range(W-1):
  lon=lambda a:w+(e-w)*a/(W-1);lat=lambda b:n-(n-s)*b/(H-1)
  a=(lon(i),lat(j));b=(lon(i+1),lat(j));c=(lon(i),lat(j+1));z=(lon(i+1),lat(j+1))
  for points in [[a,c,b],[b,c,z]]:
   triangle=Polygon(points)
   if ready.covers(triangle):add(points);continue
   if not ready.intersects(triangle):continue
   clipped=triangle.intersection(city)
   polys=[clipped] if clipped.geom_type=='Polygon' else list(clipped.geoms) if clipped.geom_type=='MultiPolygon' else []
   for poly in polys:
    for t in shapely.constrained_delaunay_triangles(poly).geoms:
     coords=list(t.exterior.coords)[:3]
     # Ensure same geographic CCW orientation as original upward mesh.
     area=sum(p[0]*q[1]-q[0]*p[1] for p,q in zip(coords,coords[1:]+coords[:1]))
     if area<0:coords.reverse()
     add(coords)
obj={'vertices':v,'indices':indices,'crs':'EPSG:4326','elevation_unit':'metres','exact_vector_boundary_clip':True,'source':'Original 161×161 DEM grid intersected with OSM district union; new edge vertex heights bilinearly sampled, no terrain exaggeration'}
(base/'terrain-city-mesh.json').write_text(json.dumps(obj,separators=(',',':')));r=json.loads((base/'clipping-report.json').read_text());r.update({'exact_vector_terrain_clip':True,'mesh_vertices':len(v),'mesh_triangles':len(indices)//3,'coast_edge_note':'Terrain triangles intersected with exact vector boundary; boundary edge elevations interpolated from original DEM.'});(base/'clipping-report.json').write_text(json.dumps(r,indent=2));print(json.dumps(r))
