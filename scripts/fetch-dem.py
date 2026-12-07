import math,json,urllib.request,concurrent.futures,hashlib
from pathlib import Path
from PIL import Image
raw=Path('data/raw/geography/dem');raw.mkdir(exist_ok=True)
z=10
bbox=[126.76,37.41,127.19,37.72]
def tile(lon,lat):return ((lon+180)/360*2**z,(1-math.asinh(math.tan(math.radians(lat)))/math.pi)/2*2**z)
x0,y1=tile(bbox[0],bbox[1]);x1,y0=tile(bbox[2],bbox[3])
coords=[(x,y) for x in range(int(x0),int(x1)+1) for y in range(int(y0),int(y1)+1)]
def get(xy):
 x,y=xy;p=raw/f'{z}-{x}-{y}.png';u=f'https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{z}/{x}/{y}.png'
 if not p.exists():p.write_bytes(urllib.request.urlopen(u,timeout=35).read())
 return xy,Image.open(p).convert('RGB')
imgs=dict(concurrent.futures.ThreadPoolExecutor(6).map(get,coords));n=161;values=[]
for j in range(n):
 lat=bbox[3]-(bbox[3]-bbox[1])*j/(n-1)
 for i in range(n):
  lon=bbox[0]+(bbox[2]-bbox[0])*i/(n-1);x,y=tile(lon,lat);im=imgs[int(x),int(y)];r,g,b=im.getpixel((min(255,int((x%1)*256)),min(255,int((y%1)*256))))
  values.append(round(r*256+g+b/256-32768,2))
obj={'bbox':bbox,'width':n,'height':n,'elevations_m':values,'vertical_exaggeration':1,'crs':'EPSG:4326','source':'AWS Terrain Tiles / Mapzen Terrarium','tile_zoom':z,'tile_pixels':256,'sample_spacing_note':'161×161 display grid; oversampling does not increase source accuracy','collected':'2026-12-07'}
Path('data/processed/geography/terrain.json').write_text(json.dumps(obj,separators=(',',':')));print('DEM tiles',coords,'elevation range',min(values),max(values),flush=True)
