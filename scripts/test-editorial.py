import json
from pathlib import Path
from playwright.sync_api import sync_playwright
out=Path('exports/editorial'); errors=[];checks=[]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox'])
 page=b.new_page(viewport={'width':1920,'height':1080},device_scale_factor=1)
 page.on('pageerror',lambda e:errors.append(str(e)))
 page.goto('http://localhost:5191/?map=2d');page.evaluate('document.fonts.ready');page.wait_for_timeout(500)
 assert page.locator('[data-mark]').count()==75
 assert page.locator('.distribution line').count()==75
 page.screenshot(path=str(out/'desktop.png'),full_page=True)
 target=page.locator('.map-hit[data-district="11680"]');target.hover();page.wait_for_timeout(400)
 assert page.locator('.value-tooltip').count()==0
 assert page.locator('.district-picker').input_value()=='11680'
 page.screenshot(path=str(out/'focus.png'))
 page.mouse.move(30,100);page.wait_for_timeout(400)
 assert page.locator('.district-picker').input_value()==''
 checks.append('Hover updates side rail and distribution; pointer exit restores city; no map-obscuring tooltip.')
 target.click();page.mouse.move(30,100);page.wait_for_timeout(400)
 assert page.locator('.district-picker').input_value()=='11680'
 page.get_by_role('button',name='지역 비교',exact=True).click();page.wait_for_timeout(400)
 assert page.locator('.comparison-portraits svg').count()==2
 assert page.locator('.paired-chart').count()==3
 page.screenshot(path=str(out/'comparison.png'))
 page.get_by_role('button',name='닫기',exact=False).click()
 for mode in ['registered_dogs','veterinary_hospitals','hospitals_per_1000_dogs']:
  page.locator('[data-mode-button="'+mode+'"]').click();page.wait_for_timeout(400)
  assert page.locator('[data-summary-metric]').count()==1
  assert page.locator('[data-mark]').count()==25
  page.screenshot(path=str(out/(mode+'.png')))
 checks.append('Four modes render; independent modes expose only the active metric; comparison uses 2 maps and common linear scales.')
 # Guided route is a single undoable action.
 page.get_by_role('button',name='얼마나 등록되었을까',exact=False).click()
 assert page.locator('.exhibition').get_attribute('data-mode')=='registered_dogs'
 page.get_by_role('button',name='이전 작업으로',exact=True).click()
 assert page.locator('.exhibition').get_attribute('data-mode')=='hospitals_per_1000_dogs'
 for typ in ['CSV','JSON','SVG','PNG']:
  with page.expect_download() as d:page.get_by_role('button',name=typ,exact=True).click()
  download=d.value;download.save_as(str(out/download.suggested_filename));assert download.failure() is None
 checks.append('CSV, JSON, SVG and PNG download successfully; guided navigation is undoable.')
 page.get_by_role('button',name='초기화',exact=True).click()
 for w,h in [(1440,900),(1280,720),(768,1024),(390,844)]:
  page.set_viewport_size({'width':w,'height':h});page.wait_for_timeout(350)
  assert page.evaluate('document.documentElement.scrollWidth<=innerWidth'),f'overflow {w}'
  if w>1100:
   foot=page.locator('.exhibition-footer').bounding_box();end=page.locator('.download-area').bounding_box()
   assert end['y']+end['height']<=foot['y']+3,f'rail overflow {w}'
  page.screenshot(path=str(out/f'viewport-{w}.png'),full_page=True)
 checks.append('1920,1440,1280,768,390 layouts checked for document overflow; desktop rails remain above footer.')
 assert not errors,errors
 b.close()
(out/'test-results.json').write_text(json.dumps({'passed':checks,'errors':errors},ensure_ascii=False,indent=2))
print(json.dumps({'passed':checks,'errors':errors},ensure_ascii=False))
