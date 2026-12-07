from playwright.sync_api import sync_playwright
from pathlib import Path
import json
out=Path('exports/restored-2d');errors=[];checks=[]
def ck(name,v):
 checks.append({'check':name,'pass':bool(v)});assert v,name
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox','--enable-webgl','--use-angle=swiftshader','--enable-unsafe-swiftshader']);g=b.new_page(viewport={'width':1920,'height':1080});g.on('pageerror',lambda e:errors.append(str(e)));g.goto('http://localhost:5195/',wait_until='domcontentloaded');g.wait_for_selector('#exhibition-chart');g.locator('.twin-canvas[data-ready="true"]').wait_for(timeout=90000);g.evaluate('document.fonts.ready');g.wait_for_timeout(1700)
 ck('default is original flat combined SVG',g.locator('#exhibition-chart').get_attribute('data-geometry')=='classic-integrated-radial');ck('75 original data marks retained',g.locator('[data-mark]').count()==75);ck('3D data sculpture removed',g.locator('.sphere-canvas').count()==0);ck('existing geographic city map retained',g.locator('.twin-canvas canvas').count()==1)
 g.screenshot(path=str(out/'combined-1920.png'))
 g.locator('[data-mode-button="registered_dogs"]').click();g.mouse.move(1900,40);g.wait_for_timeout(500);ck('single dogs 25 flat marks',g.locator('[data-mark]').count()==25);g.screenshot(path=str(out/'dogs-1920.png'))
 g.locator('[data-mode-button="veterinary_hospitals"]').click();g.mouse.move(1900,40);g.wait_for_timeout(500);ck('hospital bars have square ends',g.locator('[data-mark="veterinary_hospitals"]').first.get_attribute('rx')=='0');ck('single metric panel only',g.locator('[data-summary-metric]').count()==1);g.screenshot(path=str(out/'hospitals-1920.png'))
 g.locator('[data-mode-button="hospitals_per_1000_dogs"]').click();g.wait_for_timeout(500);ck('single ratio 25 nodes',g.locator('[data-mark="hospitals_per_1000_dogs"]').count()==25);g.screenshot(path=str(out/'ratio-1920.png'))
 g.get_by_label('이전 작업으로',exact=True).click();ck('back restores previous data mode',g.locator('.exhibition').get_attribute('data-mode')=='veterinary_hospitals')
 g.get_by_role('button',name='지역 찾기',exact=True).click();g.get_by_label('자치구 검색',exact=True).fill('강남');g.locator('.search-results button').click();ck('search updates selection',g.get_by_label('선택 지역',exact=True).input_value()=='11680')
 ck('no JavaScript errors',not errors);b.close()
(out/'test-results.json').write_text(json.dumps({'checks':checks,'errors':errors},ensure_ascii=False,indent=2));print(json.dumps(checks,ensure_ascii=False))
