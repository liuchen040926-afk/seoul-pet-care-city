import json,re
from pathlib import Path
out=Path('data/processed/geography');parts=json.loads((out/'building-parts-raw.json').read_text())
def h(v):
 m=re.fullmatch(r'\s*(\d+(?:\.\d+)?)\s*(m|meters|ft|\')?\s*',v or '')
 if not m:return None
 return round(float(m[1])*(.3048 if m[2] in ['ft',"'"] else 1),3)
added=0
for code,new in parts.items():
 target=out/(code+'.json');items=json.loads(target.read_text());ids={f['id'] for f in items}
 for f in new:
  if f['id'] in ids:continue
  tags=f['tags'];height=h(tags.get('height'));base=h(tags.get('min_height')) or 0
  if not height or height>1000 or base>=height:height=None;base=0
  coords=f['geometry']['coordinates'][0];area=abs(sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(coords,coords[1:]))/2)
  items.append({'id':f['id'],'name':f['name'],'height_m':height,'min_height_m':base,'height_source':'OSM height tag' if height else None,'levels':tags.get('building:levels'),'height_tag':tags.get('height'),'min_height_tag':tags.get('min_height'),'area_deg2':area,'geometry':f['geometry'],'is_building_part':True});added+=1
 target.write_text(json.dumps(items,ensure_ascii=False,separators=(',',':')))
print('Added actual building parts:',added)
