"""Download original ODbL source outside the deployment tree; never publish a credential."""
import urllib.request,json,hashlib,argparse
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('--output',default='/workspace/seoul-geography-research/south-korea-20261207.osm.pbf');a=p.parse_args();target=Path(a.output);target.parent.mkdir(parents=True,exist_ok=True)
url='https://download.geofabrik.de/asia/south-korea-latest.osm.pbf'
if not target.exists():
 with urllib.request.urlopen(url,timeout=180) as r,target.open('wb') as f:
  while b:=r.read(1024*1024):f.write(b)
h=hashlib.sha256()
with target.open('rb') as f:
 while b:=f.read(1024*1024):h.update(b)
print(json.dumps({'path':str(target),'source':url,'bytes':target.stat().st_size,'sha256':h.hexdigest(),'license':'ODbL 1.0; OpenStreetMap contributors'}))
