from playwright.sync_api import sync_playwright
from pathlib import Path
import json
out=Path('exports/twin')
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox'])
 page=b.new_page(viewport={'width':1440,'height':900});outside=[]
 def route(r):
  if not r.request.url.startswith('http://localhost:5191/'):
   outside.append(r.request.url);r.abort()
  else:r.continue_()
 page.route('**/*',route)
 page.add_init_script("const get=HTMLCanvasElement.prototype.getContext;HTMLCanvasElement.prototype.getContext=function(t,...a){if(t==='webgl'||t==='webgl2'||t==='experimental-webgl')return null;return get.call(this,t,...a)}")
 page.goto('http://localhost:5191/');page.get_by_role('button',name='2D 지도 사용',exact=True).wait_for(timeout=30000);page.get_by_role('button',name='2D 지도 사용',exact=True).click();assert page.locator('.twin-canvas').count()==0
 assert page.locator('.map-district').count()==25
 page.locator('.map-hit[data-district="11680"]').click();page.mouse.move(20,75);assert page.locator('.district-picker').input_value()=='11680'
 page.screenshot(path=str(out/'webgl-disabled-fallback.png'))
 assert not outside,outside
 report={'forced_no_webgl':'PASS, fallback to original 2D remains interactive','external_runtime_requests':outside,'runtime_data':'Local snapshots only; no live map provider/key required'}
 (out/'fallback-report.json').write_text(json.dumps(report,indent=2));print(json.dumps(report));b.close()
