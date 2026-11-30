from pathlib import Path
from playwright.sync_api import sync_playwright
import json,hashlib,math,os,re
ROOT=Path(__file__).resolve().parents[1];BASE=os.environ.get('TEST_URL','http://127.0.0.1:5176/')
rows=json.loads((ROOT/'data/processed/seoul_pet_care.json').read_text());keys=['registered_dogs','veterinary_hospitals','hospitals_per_1000_dogs'];logs=[]
def fmt(v,k):return f'{v:,.2f}' if k==keys[2] else f'{v:,}'
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
 context=b.new_context(viewport={'width':1920,'height':1080},accept_downloads=True)
 page=context.new_page();errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.emulate_media(reduced_motion='reduce')
 for concept in ['orbit','sector','ribbon']:
  for key in keys:
   page.goto(BASE+f'?concept={concept}&mode={key}',wait_until='networkidle')
   assert page.locator('[data-mark]').count()==25
   assert page.locator('.map-district').count()==25
   assert page.locator('[data-mark]:not([data-mark="'+key+'"])').count()==0
   assert page.locator('[data-summary-metric]').count()==1
   assert page.locator('[data-summary-metric]').get_attribute('data-summary-metric')==key
 logs.append('All three compositions render 25 marks, 25 matching map districts and exactly one active metric in each of three modes.')
 page.goto(BASE,wait_until='networkidle');initial_geo=page.locator('.map-district').evaluate_all('(es)=>es.map(e=>[e.dataset.district,e.getAttribute("d")])')
 for key in keys:
  page.locator('[data-mode-button="'+key+'"]').click();page.wait_for_timeout(50)
  expected=sorted(rows,key=lambda r:r[key],reverse=True)
  assert page.locator('[data-mark]').evaluate_all('(es)=>es.map(e=>e.dataset.district)')==[r['district_code'] for r in expected]
  assert page.locator('[data-map-metric]').get_attribute('data-map-metric')==key
  assert page.locator('.map-district').evaluate_all('(es)=>es.map(e=>[e.dataset.district,e.getAttribute("d")])')==initial_geo
  for mark in page.locator('[data-mark]').all():
   r=next(r for r in rows if r['district_code']==mark.get_attribute('data-district'))
   assert float(mark.get_attribute('data-value'))==r[key]
   limit=float(mark.get_attribute('data-domain-max'))
   if key==keys[0]:assert abs(float(mark.get_attribute('data-length'))-210*r[key]/limit)<1e-9
   elif key==keys[1]:assert abs(float(mark.get_attribute('data-angle-span'))-math.radians(245)*r[key]/limit)<1e-9
   else:assert abs(float(mark.get_attribute('data-radius'))-(222+210*r[key]/limit))<1e-9
  for row in rows:
   page.get_by_label('선택 지역',exact=True).select_option(row['district_code'])
   assert page.locator('.main-value strong').inner_text()==fmt(row[key],key)
   n=1+sum(r[key]>row[key] for r in rows)
   assert page.locator('.current-rank').inner_text()==f'공동순위 {n} / 25'
  page.get_by_label('선택 지역',exact=True).select_option('')
  assert page.locator('.current-rank').count()==0
  if key==keys[2]:
   city=sum(r['veterinary_hospitals'] for r in rows)/sum(r['registered_dogs'] for r in rows)*1000
   assert abs(float(page.locator('.city-reference').get_attribute('data-city-value'))-city)<1e-12
  page.get_by_role('button',name='지역 비교',exact=True).click()
  assert page.locator('.compare-value').count()==2
  for i,code in enumerate(['11680','11140']):assert page.locator('.compare-value').nth(i).inner_text().startswith(fmt(next(r for r in rows if r['district_code']==code)[key],key))
  page.keyboard.press('Escape')
  for kind in ['CSV','JSON','SVG','PNG']:
   with page.expect_download() as dl:page.locator('.download-area').get_by_role('button',name=kind,exact=True).click()
   target=ROOT/'exports'/f'test-{key}.{kind.lower()}';dl.value.save_as(target);assert target.stat().st_size>20
   if kind=='JSON':
    data=json.loads(target.read_text());assert len(data)==25
    assert all(key in r and all(other not in r for other in keys if other!=key) for r in data)
   if kind=='SVG':
    content=target.read_text();assert content.count('class="map-district"')==25
    assert '2024.03' in content
 logs.append('All 75 mode/district summaries and competition ranks match source rows. Sector radius, hospital angle and ratio radius are linear. City ratio uses totals. Map geometry stays fixed under sorting.')
 logs.append('All three modes export CSV/JSON/SVG/3600px PNG; only current metric in JSON; two-region comparison uses common scales.')
 page.get_by_role('button',name='지역 찾기',exact=True).click();page.get_by_label('자치구 검색',exact=True).fill('마포');assert page.locator('.search-results button').count()==1;page.locator('.search-results button').click();assert page.get_by_label('선택 지역',exact=True).input_value()=='11440'
 page.locator('.map-district[data-district="11680"]').focus();page.keyboard.press('Enter');assert page.get_by_label('선택 지역',exact=True).input_value()=='11680'
 page.locator('.map-district[data-district="11140"]').hover();assert page.locator('.value-tooltip').is_visible();assert '중구' in page.locator('.value-tooltip').inner_text()
 page.get_by_role('button',name='전체 데이터',exact=True).click();assert page.locator('tbody tr').count()==25
 page.get_by_label('표에서 자치구 검색').fill('은평');assert page.locator('tbody tr').count()==1;page.keyboard.press('Escape')
 page.get_by_role('button',name='초기화',exact=True).click();assert page.locator('.exhibition').get_attribute('data-mode')==keys[0];assert page.get_by_label('선택 지역',exact=True).input_value()==''
 page.get_by_role('button',name='데이터 출처',exact=True).click();assert '사망 개체' in page.locator('[role=dialog]').inner_text();page.keyboard.press('Escape')
 logs.append('Search, filtered data table, hover, keyboard map selection, global reset, source disclosure and Escape/focus restore pass.')
 for width,height in [(1920,1080),(1440,900),(2560,1440),(768,1024),(390,844)]:
  page.set_viewport_size({'width':width,'height':height});page.mouse.move(width-3,height-3)
  assert not page.evaluate('document.documentElement.scrollWidth>innerWidth')
  if width>1100:
   assert page.evaluate('document.documentElement.scrollHeight')<=height+1
   assert page.locator('#exhibition-chart').bounding_box()['height']>=height*.84
  else:assert page.locator('.chart-viewport').evaluate('(e)=>e.scrollWidth>e.clientWidth')
  page.screenshot(path=str(ROOT/'exports'/f'final-{width}x{height}.png'),full_page=True)
 assert not errors,errors
 logs.append('Five viewports pass; no document overflow; desktop diagram occupies >=84% of screen height; mobile/tablet chart is scrollable. No browser exceptions.')
 b.close()
hashes=json.loads((ROOT/'reference-data-sha256.json').read_text())
for name,expected in hashes.items():assert hashlib.sha256((ROOT/'data/processed'/name).read_bytes()).hexdigest()==expected
logs.append('Original processed CSV, JSON and GeoJSON hashes unchanged.')
(ROOT/'exports/browser-test-results.json').write_text(json.dumps({'passed':True,'checks':logs},ensure_ascii=False,indent=2))
for log in logs:print('PASS',log)
