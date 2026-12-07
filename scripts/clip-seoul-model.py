import sys,json
from pathlib import Path
sys.path.insert(0,'/tmp/seoul-gis')
from shapely.geometry import shape,mapping,Point
from shapely.ops import unary_union
from shapely.prepared import prep
base=Path('data/processed/geography');geo=json.loads((base/'districts.geojson').read_text());city=unary_union([shape(f['geometry']) for f in geo['features']]);prepared=prep(city)
source=json.loads((base/'context.geojson').read_text());clipped=[]
for f in source['features']:
 g=shape(f['geometry'])
 if not g.is_valid:g=g.buffer(0) if g.geom_type in ['Polygon','MultiPolygon'] else g
 try:g=g.intersection(city)
 except:continue
 if g.is_empty or g.geom_type=='GeometryCollection':continue
 clipped.append({**f,'geometry':mapping(g)})
(base/'context-clipped.geojson').write_text(json.dumps({'type':'FeatureCollection','features':clipped},ensure_ascii=False,separators=(',',':')))
dem=json.loads((base/'terrain.json').read_text());w,s,e,n=dem['bbox'];mask=[]
# Keep triangle centroid only if it lies inside Seoul, eliminating the rectangular terrain base.
for j in range(dem['height']-1):
 for i in range(dem['width']-1):
  for tx,ty in [(1/3,1/3),(2/3,2/3)]:mask.append(1 if prepared.covers(Point(w+(e-w)*(i+tx)/(dem['width']-1),n-(n-s)*(j+ty)/(dem['height']-1))) else 0)
(base/'terrain-city-mask.json').write_text(json.dumps(mask,separators=(',',':')))
report={'boundary_source':'OSM 25 district union','context_before':len(source['features']),'context_after':len(clipped),'terrain_triangles':len(mask),'inside_triangles':sum(mask),'rectangular_base':False,'map_projection':'unchanged','map_deformation':False,'coast_edge_note':'DEM raster triangles produce grid-resolution boundary; exact vector border overlays it.'}
(base/'clipping-report.json').write_text(json.dumps(report,indent=2));print(json.dumps(report))
