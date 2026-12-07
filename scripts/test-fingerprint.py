from playwright.sync_api import sync_playwright
from pathlib import Path
import json,math
out=Path('exports/fingerprint');checks=[];errors=[]
def check(name,condition):
 checks.append({'check':name,'pass':bool(condition)})
 if not condition: raise AssertionError(name)
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']);page=b.new_page(viewport={'width':1920,'height':1080},accept_downloads=True);page.on('pageerror',lambda e:errors.append(str(e)))
 page.goto('http://localhost:5195/');page.wait_for_selector('[data-fingerprint-unit]');page.evaluate('document.fonts.ready');page.wait_for_timeout(500)
 check('25 geographic units and 75 encoded marks',page.locator('[data-fingerprint-unit]').count()==25 and page.locator('[data-fingerprint-metric]').count()==75)
 check('real map 25 regions and loaded rivers',page.locator('.fp-map-district').count()==25 and page.locator('.fingerprint-water path').count()>0)
 check('no default connector',page.locator('.fp-selected-link').count()==0)
 page.locator('[data-fingerprint-unit="11680"] .quantity-area').click(force=True);page.mouse.move(1800,900);page.wait_for_timeout(200)
 check('selected district has exactly one connector',page.locator('.fp-selected-link').count()==1)
 check('map and outer unit share selected ID',page.locator('[data-fingerprint-unit="11680"]').get_attribute('data-active')=='true')
 page.get_by_role('button',name='등록견 수',exact=True).first.click();page.mouse.move(1800,900);page.wait_for_timeout(300)
 check('single dog mode has 25 dog-only marks',page.locator('[data-fingerprint-metric]').count()==25 and page.locator('[data-fingerprint-metric="registered_dogs"]').count()==25)
 page.screenshot(path=str(out/'mode-dogs-1920.png'))
 for key,label,filename in [('veterinary_hospitals','동물병원 수','hospitals'),('hospitals_per_1000_dogs','1,000마리당 병원 수','ratio')]:
  page.get_by_role('button',name=label,exact=True).first.click();page.wait_for_timeout(300);check('single mode '+key,page.locator('[data-fingerprint-metric]').count()==25 and page.locator('[data-fingerprint-metric="'+key+'"]').count()==25);page.screenshot(path=str(out/f'mode-{filename}-1920.png'))
 page.get_by_role('button',name='전체 데이터',exact=True).first.click();page.wait_for_timeout(200)
 # Rotate around stage center using a deliberate quarter arc in empty outer space.
 svg=page.locator('#fingerprint-chart');box=svg.bounding_box();cx=box['x']+box['width']/2;cy=box['y']+box['height']/2;r=min(box['width'],box['height'])*.44
 page.mouse.move(cx+r,cy);page.mouse.down()
 for i in range(1,16):a=i/15*.65;page.mouse.move(cx+r*math.cos(a),cy+r*math.sin(a))
 page.mouse.up();page.wait_for_timeout(500)
 angle=float(svg.get_attribute('data-bearing'));check('drag changes planar bearing',abs(angle)>10)
 matrix=page.locator('.fingerprint-world').evaluate('(e)=>{const m=e.getCTM();return [m.a,m.b,m.c,m.d]}');check('rotation stays a similarity without perspective',abs(matrix[0]-matrix[3])<.0001 and abs(matrix[1]+matrix[2])<.0001)
 label=page.locator('.fp-district-name').first.evaluate('(e)=>{const m=e.getCTM();return [m.b,m.c]}');check('district labels stay upright',max(abs(x) for x in label)<.0001)
 page.get_by_role('button',name='북쪽 정렬',exact=True).click();page.wait_for_timeout(400);check('north reset works',float(svg.get_attribute('data-bearing'))==0)
 page.mouse.move(cx,cy);page.mouse.wheel(0,-220);page.wait_for_timeout(650);check('wheel zoom works',float(svg.get_attribute('data-scale'))>1)
 page.get_by_role('button',name='원래 보기',exact=True).click();page.wait_for_timeout(400);check('view reset works',float(svg.get_attribute('data-scale'))==1)
 page.get_by_role('button',name='SVG',exact=True).click()
 with page.expect_download() as d:
  page.get_by_role('button',name='CSV',exact=True).click()
 d.value.save_as(str(out/'download-check.csv'));check('CSV download works',(out/'download-check.csv').stat().st_size>100)
 with page.expect_download() as d:page.get_by_role('button',name='JSON',exact=True).click()
 d.value.save_as(str(out/'download-check.json'));check('JSON download works',(out/'download-check.json').stat().st_size>100)
 with page.expect_download(timeout=30000) as d:page.get_by_role('button',name='SVG',exact=True).click()
 d.value.save_as(str(out/'SEOUL_CITY_FINGERPRINT.svg'));check('self-contained vector poster downloaded',(out/'SEOUL_CITY_FINGERPRINT.svg').stat().st_size>50000)
 with page.expect_download(timeout=30000) as d:page.get_by_role('button',name='PNG',exact=True).click()
 d.value.save_as(str(out/'SEOUL_CITY_FINGERPRINT.png'));check('high resolution PNG downloaded',(out/'SEOUL_CITY_FINGERPRINT.png').stat().st_size>50000)
 page.get_by_role('button',name='초기화',exact=True).click();page.mouse.move(1850,50);page.wait_for_timeout(350);page.screenshot(path=str(out/'final-1920.png'))
 page.goto('http://localhost:5195/?case=registration-2022');page.wait_for_selector('[data-fingerprint-unit]');check('official 2022 transfer case renders 75 marks',page.locator('[data-fingerprint-metric]').count()==75);page.screenshot(path=str(out/'transfer-2022-1920.png'))
 page.goto('http://localhost:5195/');page.wait_for_selector('#fingerprint-chart');page.set_viewport_size({'width':390,'height':844});page.wait_for_timeout(500);page.screenshot(path=str(out/'mobile-390.png'),full_page=True);check('mobile has no horizontal page overflow',page.evaluate('document.documentElement.scrollWidth<=innerWidth+1'))
 check('no browser JavaScript errors',not errors);b.close()
(out/'browser-test-results.json').write_text(json.dumps({'checks':checks,'errors':errors},ensure_ascii=False,indent=2));print(json.dumps(checks,ensure_ascii=False))
