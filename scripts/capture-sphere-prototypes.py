from playwright.sync_api import sync_playwright
from pathlib import Path
import json
out=Path('exports/sphere');out.mkdir(exist_ok=True);results=[]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--enable-unsafe-swiftshader','--use-gl=angle','--use-angle=swiftshader'])
 for concept in ['A','B','C']:
  g=b.new_page(viewport={'width':1920,'height':1080});errors=[];g.on('pageerror',lambda e:errors.append(str(e)))
  g.goto('http://localhost:5193/?prototype='+concept);g.wait_for_selector('.sphere-canvas[data-ready="true"]',timeout=120000);g.wait_for_timeout(1200);g.screenshot(path=str(out/f'prototype-{concept}-1920.png'))
  g.get_by_role('button',name='정면 보기',exact=True).click();g.wait_for_timeout(1000);g.screenshot(path=str(out/f'prototype-{concept}-front.png'))
  results.append({'concept':concept,'page_errors':errors,'viewport':'1920x1080','canvas_ready':True});g.close()
 b.close()
(out/'prototype-render-log.json').write_text(json.dumps(results,indent=2));print(json.dumps(results))
