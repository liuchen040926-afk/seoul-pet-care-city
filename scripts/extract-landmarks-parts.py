# Separate lightweight pass to retain node landmarks and explicitly mapped building parts.
import runpy,sys,json
sys.path.insert(0,'/tmp/seoul-gis');import osmium
from pathlib import Path
from shapely.geometry import Point,Polygon,shape
from shapely import wkb
from shapely.ops import unary_union
out=Path('data/processed/geography');geo=json.loads((out/'districts.geojson').read_text());districts=[(f['properties']['district_code'],shape(f['geometry'])) for f in geo['features']];factory=osmium.geom.WKBFactory();landmarks=[];parts={c:[] for c,g in districts}
def code(lon,lat):
 p=Point(lon,lat)
 for c,g in districts:
  if g.covers(p):return c
 return None
exact={'롯데월드타워','Lotte World Tower','N서울타워','N Seoul Tower','63빌딩','경복궁','국회의사당'}
class H(osmium.SimpleHandler):
 def node(self,n):
  name=n.tags.get('name:ko',n.tags.get('name',''))
  if name not in exact:return
  c=code(n.lon,n.lat)
  if c:landmarks.append({'id':'node/'+str(n.id),'name':name,'district_code':c,'coordinates':[n.lon,n.lat],'height_m':None})
 def way(self,w):
  if not w.tags.get('building:part') or not w.is_closed():return
  try:
   n=w.nodes[0]
   if not(126.76<=n.lon<=127.19 and 37.41<=n.lat<=37.72):return
   c=code(n.lon,n.lat)
   if not c:return
   t=dict(w.tags);coords=[[round(n.lon,6),round(n.lat,6)] for n in w.nodes];name=t.get('name:ko',t.get('name',''));parts[c].append({'id':'way/'+str(w.id),'name':name,'geometry':{'type':'Polygon','coordinates':[coords]},'tags':t})
   if name in exact:landmarks.append({'id':'way/'+str(w.id),'name':name,'district_code':c,'coordinates':coords[0],'height_m':None})
  except (RuntimeError,ValueError,osmium.InvalidLocationError):return
H().apply_file('/workspace/seoul-geography-research/south-korea-20261207.osm.pbf',locations=True,idx='flex_mem')
(out/'landmark-nodes.json').write_text(json.dumps(landmarks,ensure_ascii=False));(out/'building-parts-raw.json').write_text(json.dumps(parts,ensure_ascii=False));print('landmarks',landmarks,'part count',sum(len(v) for v in parts.values()),flush=True)
