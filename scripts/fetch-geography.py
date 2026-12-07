import urllib.request,urllib.parse,json,time
from pathlib import Path
root=Path('data/raw/geography')
queries={
'buildings':'way[building](37.41,126.76,37.72,127.19);',
'context':'(way[highway~"^(motorway|trunk|primary|secondary)$"](37.41,126.76,37.72,127.19);way[natural=water](37.41,126.76,37.72,127.19);relation[natural=water](37.41,126.76,37.72,127.19);way[waterway~"^(river|stream)$"](37.41,126.76,37.72,127.19);way[leisure=park](37.41,126.76,37.72,127.19);way[landuse=forest](37.41,126.76,37.72,127.19);way[bridge=yes][highway](37.41,126.76,37.72,127.19););'
}
for name,q in queries.items():
 if (root/(name+'.json')).exists():continue
 query='[out:json][timeout:180];'+q+'out tags geom;'
 (root/(name+'.overpass')).write_text(query)
 for host in ['https://overpass.kumi.systems/api/interpreter','https://overpass-api.de/api/interpreter','https://overpass.private.coffee/api/interpreter']:
  try:
   url=host+'?'+urllib.parse.urlencode({'data':query})
   r=urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'SeoulPetCareCityAcademic/1.0'}),timeout=220);b=r.read();data=json.loads(b)
   if 'remark' in data:raise ValueError(data['remark'])
   (root/(name+'.json')).write_bytes(b);print(name,len(b),len(data['elements']),host,flush=True);break
  except Exception as e:print(name,host,str(e)[:160],flush=True)
