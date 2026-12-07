import urllib.request,urllib.parse,json,concurrent.futures
from pathlib import Path
root=Path('data/raw/geography')
filters={'roads':'way[highway~"^(motorway|trunk|primary|secondary)$"]','water':'way[natural=water]','rivers':'way[waterway~"^(river|stream)$"]','parks':'way[leisure=park]','forests':'way[landuse=forest]','bridges':'way[bridge=yes][highway]','water_relations':'relation[natural=water]'}
def go(item):
 name,f=item;q='[out:json][timeout:100];'+f+'(37.41,126.76,37.72,127.19);out tags geom;'
 (root/(name+'.overpass')).write_text(q)
 for h in ['https://overpass.kumi.systems/api/interpreter','https://overpass.private.coffee/api/interpreter']:
  try:
   u=h+'?'+urllib.parse.urlencode({'data':q});b=urllib.request.urlopen(u,timeout=120).read();d=json.loads(b)
   if 'remark'in d:raise ValueError(d['remark'])
   (root/(name+'.json')).write_bytes(b);return name,len(d['elements']),len(b)
  except Exception as e:err=str(e)
 return name,err
for r in concurrent.futures.ThreadPoolExecutor(3).map(go,filters.items()):print(r,flush=True)
