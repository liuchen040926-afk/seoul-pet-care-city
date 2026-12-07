from playwright.sync_api import sync_playwright
from pathlib import Path
import json
out=Path('exports/sphere')
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox','--enable-unsafe-swiftshader','--use-gl=angle','--use-angle=swiftshader']);g=b.new_page(viewport={'width':1920,'height':1080});g.goto('http://localhost:5193/');g.wait_for_selector('.sphere-canvas[data-ready="true"]',timeout=90000);g.wait_for_timeout(1000);g.screenshot(path=str(out/'final-B-sculpture.png'))
 metrics={'draw_calls':g.locator('.sphere-canvas canvas').get_attribute('data-draw-calls'),'triangles':g.locator('.sphere-canvas canvas').get_attribute('data-triangles'),'canvas':g.locator('.sphere-canvas').bounding_box(),'environment':'Chromium software WebGL2; no claim about all real laptop GPUs'}
 g.get_by_role('button',name='정면 보기',exact=True).click();g.wait_for_timeout(1000);g.screenshot(path=str(out/'final-B-front.png'));assert g.locator('.sphere-canvas canvas').get_attribute('data-visible-labels')=='25'
 for mode in ['registered_dogs','veterinary_hospitals','hospitals_per_1000_dogs']:
  g.locator('[data-mode-button="'+mode+'"]').click();g.wait_for_timeout(250);g.screenshot(path=str(out/('mode-'+mode+'.png')))
 g.locator('[data-mode-button="combined"]').click();g.locator('.district-picker').select_option('11680');g.get_by_role('button',name='지도 집중 보기',exact=True).click();g.wait_for_timeout(1700);g.screenshot(path=str(out/'final-B-map-focus.png'));g.get_by_role('button',name='시점 복원',exact=True).click();g.wait_for_timeout(800)
 g.get_by_role('button',name='전체 화면',exact=True).click();g.wait_for_timeout(500);g.screenshot(path=str(out/'final-immersive.png'));g.get_by_role('button',name='전체 화면 나가기',exact=True).click();g.wait_for_timeout(250)
 for w,h in [(1440,900),(390,844)]:
  g.set_viewport_size({'width':w,'height':h});g.wait_for_timeout(400);g.screenshot(path=str(out/f'final-{w}.png'),full_page=True)
 g.close();q=b.new_page(viewport={'width':1920,'height':1080});q.goto('http://localhost:5193/?case=registration-2022');q.wait_for_selector('.sphere-canvas[data-ready="true"]',timeout=90000);q.wait_for_timeout(700);q.screenshot(path=str(out/'transfer-case-2022.png'));b.close();(out/'render-profile.json').write_text(json.dumps(metrics,indent=2));print(json.dumps(metrics))
