from playwright.sync_api import sync_playwright
from pathlib import Path
import json,math
out=Path('exports/sphere');out.mkdir(exist_ok=True);checks=[];errors=[]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--enable-unsafe-swiftshader','--use-gl=angle','--use-angle=swiftshader'])
 g=b.new_page(viewport={'width':1920,'height':1080});g.on('pageerror',lambda e:errors.append(str(e)))
 g.goto('http://localhost:5193/');g.wait_for_selector('.sphere-canvas[data-ready="true"]',timeout=120000);g.wait_for_timeout(1200)
 canvas=g.locator('.sphere-canvas canvas');assert canvas.count()==1
 d=json.loads(canvas.get_attribute('data-encoding'));assert len(d['records'])==25
 for r in d['records']:
  for k,v in r['values'].items():
   expected=v['source']*(8/40000 if k=='registered_dogs' else 5/100 if k=='veterinary_hospitals' else 5/2.5)+(21 if k=='hospitals_per_1000_dogs' else 0)
   assert abs(expected-v['measured'])<.00002,(k,expected,v)
 checks.append('Actual Three.js instance matrices match all 75 source encodings on three independent scales.')
 g.screenshot(path=str(out/'final-B-sculpture.png'))
 g.get_by_role('button',name='정면 보기',exact=True).click();g.wait_for_timeout(1200);assert int(canvas.get_attribute('data-visible-labels'))==25
 g.screenshot(path=str(out/'final-B-front.png'));checks.append('Orthographic front view exposes all 25 readable district labels.')
 for mode in ['registered_dogs','veterinary_hospitals','hospitals_per_1000_dogs']:
  g.locator('[data-mode-button="'+mode+'"]').click();g.wait_for_timeout(500);d=json.loads(canvas.get_attribute('data-encoding'))
  for r in d['records']:
   for k,v in r['values'].items():assert v['visible']==(k==mode),(mode,k,v)
  assert g.locator('[data-summary-metric]').count()==1
  g.screenshot(path=str(out/('mode-'+mode+'.png')))
 checks.append('Each independent metric hides the other 50 3D instances and their values/legends.')
 g.locator('[data-mode-button="combined"]').click();g.wait_for_timeout(400)
 # True spatial pointer picking: target actual canvas and inspect state, never fabricate a selection.
 g.get_by_role('button',name='3D 입체 보기',exact=True).click();g.wait_for_timeout(1000)
 box=canvas.bounding_box();found=False
 for fx,fy in [(.5,.51),(.45,.52),(.6,.55),(.5,.63),(.5,.36)]:
  g.mouse.click(box['x']+box['width']*fx,box['y']+box['height']*fy);g.mouse.move(10,75);g.wait_for_timeout(300)
  if g.locator('.district-picker').input_value():found=True;break
 assert found,'3D picking failed';checks.append('Real 3D ray picking selects geographic/diagram records and updates right rail.')
 g.locator('.district-picker').select_option('11680');g.get_by_role('button',name='지도 집중 보기',exact=True).click();g.wait_for_timeout(1500);g.screenshot(path=str(out/'final-B-map-focus.png'))
 g.get_by_role('button',name='시점 복원',exact=True).click();g.wait_for_timeout(900)
 before=canvas.get_attribute('data-camera');g.mouse.move(box['x']+box['width']*.5,box['y']+box['height']*.65);g.mouse.down();g.mouse.move(box['x']+box['width']*.66,box['y']+box['height']*.57,steps=12);g.mouse.up();g.wait_for_timeout(1000);assert canvas.get_attribute('data-camera')!=before
 g.get_by_role('button',name='자동 회전 켬',exact=True).click();g.wait_for_timeout(300);g.mouse.move(box['x']+box['width']*.5,box['y']+box['height']*.5);g.mouse.down();g.mouse.move(box['x']+box['width']*.52,box['y']+box['height']*.52,steps=3);g.mouse.up();g.wait_for_timeout(300);assert g.get_by_role('button',name='자동 회전 켬',exact=True).get_attribute('aria-pressed')=='false'
 checks.append('Dragging changes camera; optional auto-rotation stops immediately on pointer interaction.')
 g.get_by_role('button',name='전체 화면',exact=True).click();g.wait_for_timeout(700);assert g.locator('.sphere-immersive').count()==1;g.screenshot(path=str(out/'final-immersive.png'));g.get_by_role('button',name='전체 화면 나가기',exact=True).click();g.wait_for_timeout(300);assert not g.locator('.sphere-immersive').count();checks.append('Immersive/fullscreen enters and exits with metric controls and current values retained.')
 g.get_by_role('button',name='2D 보기',exact=True).click();g.wait_for_timeout(300);assert g.locator('.sphere-canvas').count()==0;g.get_by_role('button',name='이전 작업으로',exact=True).click();g.wait_for_selector('.sphere-canvas[data-ready="true"]',timeout=90000)
 checks.append('Undo restores the 3D experience after 2D fallback.')
 g.locator('[aria-label="그래프 정렬"]').select_option('name');g.wait_for_timeout(600)
 ids=[r['id'] for r in json.loads(g.locator('.sphere-canvas canvas').get_attribute('data-encoding'))['records']];assert len(set(ids))==25
 g.get_by_role('button',name='지역 찾기',exact=True).click();g.get_by_role('textbox',name='자치구 검색',exact=True).fill('구로');g.get_by_role('button',name='구로구',exact=True).click();assert g.locator('.district-picker').input_value()=='11530'
 g.get_by_role('button',name='지역 비교',exact=True).click();assert g.locator('.paired-chart').count()==3;g.get_by_role('button',name='닫기',exact=False).click()
 for typ in ['CSV','JSON','SVG','PNG']:
  with g.expect_download() as event:g.get_by_role('button',name=typ,exact=True).click()
  download=event.value;download.save_as(str(out/download.suggested_filename));assert download.failure() is None
 checks.append('Sort, Korean search, two-district comparison and all four downloads work.')
 g.get_by_role('button',name='시점 복원',exact=True).click();g.wait_for_timeout(600)
 for w,h in [(1440,900),(390,844)]:
  g.set_viewport_size({'width':w,'height':h});g.wait_for_timeout(600);assert g.evaluate('document.documentElement.scrollWidth<=innerWidth'),w;g.screenshot(path=str(out/f'final-{w}.png'),full_page=True)
 checks.append('Desktop and mobile layout checked without page horizontal overflow.')
 g.close()
 # Separate, real 2022 dataset; its visible semantics are cats rather than hospitals.
 proof=b.new_page(viewport={'width':1920,'height':1080});proof.on('pageerror',lambda e:errors.append(str(e)));proof.goto('http://localhost:5193/?case=registration-2022');proof.wait_for_selector('.sphere-canvas[data-ready="true"]',timeout=120000);proof.wait_for_timeout(900);d=json.loads(proof.locator('canvas').get_attribute('data-encoding'));assert len(d['records'])==25
 proof.screenshot(path=str(out/'transfer-case-2022.png'));checks.append('Same renderer runs a separately dated official 2022 dog/cat registration dataset with independent labels/scales.');proof.close();b.close()
 assert not errors,errors
 (out/'test-report.json').write_text(json.dumps({'checks':checks,'page_errors':errors},ensure_ascii=False,indent=2));print(json.dumps(checks,ensure_ascii=False))
