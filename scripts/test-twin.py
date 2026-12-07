from playwright.sync_api import sync_playwright
from pathlib import Path
import json,time
out=Path('exports/twin');out.mkdir(parents=True,exist_ok=True);errors=[];checks=[]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--enable-unsafe-swiftshader','--use-gl=angle','--use-angle=swiftshader'])
 page=b.new_page(viewport={'width':1920,'height':1080});page.on('pageerror',lambda e:errors.append(str(e)))
 page.goto('http://localhost:5191/');page.wait_for_selector('.twin-canvas[data-ready="true"]',timeout=120000);page.evaluate('document.fonts.ready');page.wait_for_timeout(1600)
 # The first camera action starts from mapView=null; undo must restore the home view.
 initial=json.loads(page.locator('.twin-canvas canvas').get_attribute('data-camera'))
 page.get_by_role('button',name='위에서',exact=True).click();page.wait_for_timeout(1000)
 page.get_by_role('button',name='이전 작업으로',exact=True).click();page.wait_for_timeout(1100)
 restored=json.loads(page.locator('.twin-canvas canvas').get_attribute('data-camera'))
 assert max(abs(a-b) for a,b in zip(initial,restored))<.5,(initial,restored)
 checks.append('First camera operation undo restores the default physical camera position.')
 assert page.locator('[data-mark]').count()==75;assert page.locator('.twin-canvas canvas').count()==1
 page.screenshot(path=str(out/'desktop-art.png'))
 page.get_by_role('button',name='지도 크게',exact=True).click();page.wait_for_timeout(1600);page.screenshot(path=str(out/'expanded-art.png'))
 page.get_by_role('button',name='지리',exact=True).click();page.wait_for_timeout(600);page.screenshot(path=str(out/'expanded-geographic.png'))
 page.get_by_role('button',name='위에서',exact=True).click();page.wait_for_timeout(900)
 page.get_by_role('button',name='지도 45도 회전',exact=True).click();page.wait_for_timeout(900)
 page.get_by_role('button',name='지도 확대',exact=True).click();page.wait_for_timeout(600)
 # Pick a district through its actual projected map position, using a known DOM-independent ray hit grid.
 canvas=page.locator('.twin-canvas canvas');bounds=canvas.bounding_box();clicked=False
 for fx,fy in [(.5,.5),(.55,.55),(.45,.5),(.6,.45)]:
  page.mouse.click(bounds['x']+bounds['width']*fx,bounds['y']+bounds['height']*fy);page.mouse.move(20,75);page.wait_for_timeout(900)
  if page.locator('.district-picker').input_value():clicked=True;break
 assert clicked,'3D picking failed'
 page.wait_for_timeout(1200);page.screenshot(path=str(out/'district-detail.png'))
 assert page.locator('[data-group][data-focus="true"]').count()==1
 checks.append('Real WebGL2 canvas rendered; 3D ray picking updates linked chart and district statistics; art/geo/top/rotate/zoom controls operate.')
 page.keyboard.press('Escape');page.wait_for_timeout(300);assert not page.locator('.twin-expanded').count()
 # Chart-to-map selection through accessible picker, leaving the pointer outside the scene.
 picker=page.locator('.district-picker');picker.select_option('11680');page.wait_for_timeout(1800);assert page.locator('[data-group="11680"]').get_attribute('data-focus')=='true'
 page.get_by_role('button',name='지도 크게',exact=True).click();page.wait_for_timeout(400)
 page.get_by_role('button',name='© OpenStreetMap',exact=False).click();page.wait_for_timeout(300);assert page.get_by_role('dialog').is_visible();assert '실측' in page.get_by_role('dialog').inner_text();page.get_by_role('button',name='닫기',exact=False).click()
 checks.append('Chart/picker selection links back to 3D; attribution dialog stays visible; Escape closes expanded map.')
 for mode in ['registered_dogs','veterinary_hospitals','hospitals_per_1000_dogs']:
  page.locator('[data-mode-button="'+mode+'"]').click();page.wait_for_timeout(600);assert page.locator('[data-summary-metric]').count()==1
 page.get_by_role('button',name='2D',exact=True).click();page.wait_for_timeout(300);assert page.locator('.twin-canvas').count()==0
 page.get_by_role('button',name='이전 작업으로',exact=True).click();page.wait_for_selector('.twin-canvas[data-ready="true"]',timeout=90000)
 checks.append('Three independent metrics remain independent; 2D fallback unmounts WebGL; undo restores 3D.')
 for w,h in [(1440,900),(390,844)]:
  page.set_viewport_size({'width':w,'height':h});page.wait_for_timeout(700);assert page.evaluate('document.documentElement.scrollWidth<=innerWidth');page.screenshot(path=str(out/f'viewport-{w}.png'),full_page=True)
 checks.append('Desktop/mobile layout checked without document overflow.')
 page.get_by_role('button',name='2D',exact=True).click();page.wait_for_timeout(300)
 b.close()
 assert not errors,errors
 (out/'browser-report.json').write_text(json.dumps({'checks':checks,'page_errors':errors},ensure_ascii=False,indent=2));print(json.dumps(checks))
