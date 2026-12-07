"""Real OSM extraction. pip install --target /tmp/seoul-gis osmium shapely.
No building heights are inferred from floors. Keep complete local raw PBF outside deployment.
"""
import sys,json,math,re,hashlib,time
sys.path.insert(0,'/tmp/seoul-gis')
import osmium
from shapely.geometry import shape,Point,Polygon,mapping,LineString,box
from shapely import wkb
from shapely.ops import unary_union
from pathlib import Path
raw=Path('data/raw/geography');out=Path('data/processed/geography');out.mkdir(exist_ok=True)
legacy=json.loads(Path('data/processed/seoul_districts.geojson').read_text());districts=[(f['properties']['district_code'],shape(f['geometry'])) for f in legacy['features']];city=unary_union([g for c,g in districts]);region=box(126.76,37.41,127.19,37.72)
rows=json.loads(Path('data/processed/seoul_pet_care.json').read_text());names={r['district_name_ko']:r['district_code'] for r in rows};chunks={c:[] for c,g in districts};context=[];boundaries={};height_count=0;floors_count=0
factory=osmium.geom.WKBFactory()
def clean_coords(v):
 if isinstance(v,(tuple,list)):return [clean_coords(a) for a in v]
 return round(v,6)
def geometry(g):
 d=mapping(g);return {'type':d['type'],'coordinates':clean_coords(d['coordinates'])}
def find_code(g):
 p=g.representative_point()
 for c,d in districts:
  if d.covers(p):return c
 return None
def height(t):
 v=t.get('height','');m=re.fullmatch(r'\s*(\d+(?:\.\d+)?)\s*(m|meters|ft|\')?\s*',v)
 if not m:return None
 h=float(m[1])*(.3048 if m[2] in ['ft',"'"] else 1)
 return round(h,3) if 0<h<=1000 else None
def building(g,t,id):
 global height_count,floors_count
 if not g.is_valid or g.is_empty:return
 code=find_code(g)
 if not code:return
 h=height(t);levels=t.get('building:levels');height_count+=h is not None;floors_count+=levels is not None
 # Six decimal degrees ~0.1m coordinate rounding, not asserted survey accuracy.
 chunks[code].append({'id':id,'name':t.get('name:ko',t.get('name','')),'height_m':h,'height_source':'OSM height tag' if h else None,'levels':levels,'height_tag':t.get('height'),'area_deg2':round(g.area,12),'geometry':geometry(g)})
def context_way(g,t,id):
 kind='bridge' if t.get('bridge') and t.get('bridge')!='no' else 'road' if t.get('highway') else 'water' if t.get('natural')=='water' else 'river' if t.get('waterway') else 'park'
 context.append({'type':'Feature','id':id,'properties':{'kind':kind,'name':t.get('name:ko',t.get('name','')),'highway':t.get('highway'),'source':'OSM'},'geometry':geometry(g)})
class Extract(osmium.SimpleHandler):
 def way(self,w):
  t=dict(w.tags)
  wanted=t.get('building') or t.get('highway') in ['motorway','trunk','primary','secondary'] or t.get('bridge') or t.get('waterway') in ['river','stream'] or t.get('natural')=='water' or t.get('leisure')=='park' or t.get('landuse')=='forest'
  if not wanted:return
  try:
   p=w.nodes[0];
   if not region.covers(Point(p.lon,p.lat)):return
   g=wkb.loads(factory.create_linestring(w),hex=True)
   if not g.intersects(city):return
   if t.get('building'):
    if w.is_closed() and len(w.nodes)>3:building(Polygon(g.coords),t,'way/'+str(w.id))
   else:
    if w.is_closed() and (t.get('natural')=='water' or t.get('leisure')=='park' or t.get('landuse')=='forest'):g=Polygon(g.coords)
    context_way(g,t,'way/'+str(w.id))
  except (RuntimeError,ValueError,osmium.InvalidLocationError):return
 def area(self,a):
  t=dict(a.tags)
  if a.from_way():return
  wanted=t.get('building') or t.get('natural')=='water' or t.get('leisure')=='park' or (t.get('boundary')=='administrative' and t.get('admin_level')=='6')
  if not wanted:return
  try:
   g=wkb.loads(factory.create_multipolygon(a),hex=True)
   if not region.intersects(g) or not city.intersects(g):return
   if t.get('boundary')=='administrative':
    name=t.get('name:ko',t.get('name',''));code=names.get(name)
    if code and city.covers(g.representative_point()):boundaries[code]={'type':'Feature','properties':{'district_code':code,'district_name_ko':name,'osm_id':'relation/'+str(a.orig_id()),'source':'OpenStreetMap / Geofabrik'},'geometry':geometry(g)}
   elif t.get('building'):building(g,t,'relation/'+str(a.orig_id()))
   else:context_way(g,t,'relation/'+str(a.orig_id()))
  except (RuntimeError,ValueError):return
p=Path('/workspace/seoul-geography-research/south-korea-20261207.osm.pbf')
if '--reuse' in sys.argv:
 for code in chunks:chunks[code]=json.loads((out/(code+'.json')).read_text())
 context=json.loads((out/'context.geojson').read_text())['features']
 existing=json.loads((out/'districts.geojson').read_text())['features'];boundaries={f['properties']['district_code']:f for f in existing if 'osm_id' in f['properties']}
 height_count=sum(f['height_m'] is not None for fs in chunks.values() for f in fs);floors_count=sum(f['levels'] is not None for fs in chunks.values() for f in fs)
else:
 print('Extracting PBF',flush=True);Extract().apply_file(str(p),locations=True,idx='flex_mem')
summary=[];overview={}
for code,features in chunks.items():
 # Every LOD observation is a real footprint. Most prominent known heights, then largest actual footprints.
 ranked=sorted(features,key=lambda f:(f['height_m'] or 0,f['area_deg2']),reverse=True)
 overview[code]=ranked[:350]
 (out/(code+'.json')).write_text(json.dumps(features,ensure_ascii=False,separators=(',',':')))
 summary.append({'district_code':code,'footprints':len(features),'height_tag_count':sum(f['height_m'] is not None for f in features),'levels_tag_count':sum(f['levels'] is not None for f in features),'overview_lod':len(overview[code])})
(out/'buildings-overview.json').write_text(json.dumps(overview,ensure_ascii=False,separators=(',',':')))
(out/'context.geojson').write_text(json.dumps({'type':'FeatureCollection','features':context},ensure_ascii=False,separators=(',',':')))
if len(boundaries)==25:(out/'districts.geojson').write_text(json.dumps({'type':'FeatureCollection','features':list(boundaries.values())},ensure_ascii=False,separators=(',',':')))
else:(out/'districts.geojson').write_text(json.dumps(legacy,ensure_ascii=False,separators=(',',':')))
landmarks=[]
for code,fs in chunks.items():
 for f in fs:
  if f['name'] in ['롯데월드타워','Lotte World Tower','N서울타워','N Seoul Tower','63빌딩','경복궁','국회의사당']:
   g=shape(f['geometry']);point=g.representative_point();landmarks.append({'id':f['id'],'name':f['name'],'district_code':code,'height_m':f['height_m'],'coordinates':[point.x,point.y]})
landmarks=list({l['name']:l for l in sorted(landmarks,key=lambda x:x['height_m'] or 0)}.values())
meta={'landmarks':landmarks,'collected':'2026-12-07','snapshot':'OSM replication 2026-12-06T21:21:20Z; Geofabrik download 2026-12-07; not survey date','bbox':[126.76,37.41,127.19,37.72],'crs':'EPSG:4326','osm_districts_found':len(boundaries),'district_boundary_source':'OSM 2026-12-07' if len(boundaries)==25 else 'existing KOSTAT 2013 simplified, not high-precision','districts':summary,'total_buildings':sum(len(x) for x in chunks.values()),'height_tag_count':height_count,'building_part_records':sum(f.get('is_building_part',False) for fs in chunks.values() for f in fs),'count_note':'Footprint records include mapped building parts; not unique physical building count','levels_tag_count':floors_count,'context_features':len(context),'context_types':{k:sum(f['properties']['kind']==k for f in context) for k in ['road','bridge','water','river','park']},'height_policy':'Only explicit parseable OSM height tags are extruded. Floors are not converted into height. Missing heights remain flat footprints. OSM height is contributor-reported, not independently surveyed.','raw_pbf_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'raw_pbf_bytes':p.stat().st_size,'source_url':'https://download.geofabrik.de/asia/south-korea-latest.osm.pbf','license':'ODbL 1.0','dem':'AWS/Mapzen Terrarium; native tile at z10 ~120m/px at Seoul; no exaggeration'}
(out/'manifest.json').write_text(json.dumps(meta,ensure_ascii=False,indent=2));print(json.dumps(meta,ensure_ascii=False),flush=True)
