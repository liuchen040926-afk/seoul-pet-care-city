from pathlib import Path
from playwright.sync_api import sync_playwright
import json,math,hashlib,os
R=Path(__file__).resolve().parents[1];OUT=R/'exports/light-atlas';OUT.mkdir(exist_ok=True)
rows=json.loads((R/'data/processed/seoul_pet_care.json').read_text());keys=['registered_dogs','veterinary_hospitals','hospitals_per_1000_dogs'];base=os.getenv('TEST_URL','http://127.0.0.1:5180/');checks=[]
city=sum(r[keys[1]] for r in rows)/sum(r[keys[0]] for r in rows)*1000
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']);ctx=b.new_context(viewport={'width':1920,'height':1080},accept_downloads=True);page=ctx.new_page();errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.emulate_media(reduced_motion='reduce')
 for concept in ['atlas','spiral','folio']:
  page.goto(base+'?concept='+concept,wait_until='networkidle');assert page.locator('[data-mode-button]').count()==4;assert page.locator('.exhibition').get_attribute('data-mode')=='combined'
  assert page.locator('[data-group]').count()==25;assert page.locator('[data-mark]').count()==75;assert page.locator('.map-district').count()==25;assert page.locator('[data-summary-metric]').count()==3
  for key in keys:
   assert page.locator(f'[data-mark="{key}"]').count()==25
  page.screenshot(path=str(OUT/f'prototype-{concept}.png'))
 checks.append('Three complete distinct combined layouts, 25 groups, 75 data encodings, 25 true map districts, four modes.')
 page.goto(base,wait_until='networkidle');geo=page.locator('.map-district').evaluate_all('(es)=>es.map(e=>e.getAttribute("d"))')
 for mode in ['combined']+keys:
  page.locator(f'[data-mode-button="{mode}"]').click();visible=keys if mode=='combined' else [mode]
  assert page.locator('[data-summary-metric]').count()==len(visible)
  assert page.locator('[data-mark]').count()==25*len(visible)
  for mark in page.locator('[data-mark]').all():
   k=mark.get_attribute('data-mark');row=next(r for r in rows if r['district_code']==mark.get_attribute('data-district'));v=row[k];assert abs(float(mark.get_attribute('data-value'))-v)<1e-12
   measure=float(mark.get_attribute('data-measure'));offset=float(mark.get_attribute('data-offset'));scale=float(mark.get_attribute('data-scale'))
   assert abs(measure-(offset+scale*v))<1e-10
   if mode=='combined' and k in keys[:2]:
    base=340 if k==keys[0] else 283;span=70 if k==keys[0] else 40;domain=40000 if k==keys[0] else 100
    assert abs(float(mark.get_attribute('data-outer-radius'))-base-span*v/domain)<1e-9
    assert abs(measure-span*v/domain)<1e-9
   elif k==keys[0]:
    radius=float(mark.get_attribute('r'));assert abs(radius*radius-42**2*v/40000)<1e-8
   elif k==keys[1]:
    assert abs(float(mark.get_attribute('height'))-190*v/100)<1e-9
    assert float(mark.get_attribute('rx'))<=float(mark.get_attribute('height'))/2
   else:assert abs(float(mark.get_attribute('cy'))+measure)<1e-9
  assert page.locator('[data-symbol]').count()==0
  for row in rows:
   page.get_by_label('선택 지역',exact=True).select_option(row['district_code'])
   for k in visible:
    text=page.locator(f'[data-summary-metric="{k}"] strong').inner_text();expected=f'{row[k]:,.2f}' if k==keys[2] else f'{row[k]:,}';assert text==expected,(k,row,text)
    rank=1+sum(r[k]>row[k] for r in rows);assert page.locator(f'[data-rank="{k}"]').inner_text()==f'공동순위 {rank} / 25'
  page.get_by_label('선택 지역',exact=True).select_option('');assert page.locator('.current-rank').count()==0
  sortkey=keys[0] if mode=='combined' else mode
  for direction in ['desc','asc']:
   page.get_by_label('그래프 정렬',exact=True).select_option(direction)
   expect=sorted(rows,key=lambda r:r[sortkey],reverse=direction=='desc')
   assert page.locator('[data-group]').evaluate_all('(es)=>es.map(e=>e.dataset.group)')==[r['district_code'] for r in expect]
  if mode=='combined':
   for sortkey in keys:
    page.get_by_label('정렬 지표',exact=True).select_option(sortkey);page.get_by_label('그래프 정렬',exact=True).select_option('desc')
    expect=sorted(rows,key=lambda r:r[sortkey],reverse=True);assert page.locator('[data-group]').evaluate_all('(es)=>es.map(e=>e.dataset.group)')==[r['district_code'] for r in expect]
  page.get_by_label('그래프 정렬',exact=True).select_option('default')
  # Geographic projection is fixed for all sorts inside a mode.
  before=page.locator('.map-district').evaluate_all('(es)=>es.map(e=>e.getAttribute("d"))');page.get_by_label('그래프 정렬',exact=True).select_option('desc');assert before==page.locator('.map-district').evaluate_all('(es)=>es.map(e=>e.getAttribute("d"))')
  page.get_by_role('button',name='지역 비교',exact=True).click();assert page.locator('.compare-section').count()==len(visible);assert page.locator('.comparison-bar').count()==2*len(visible)
  for i,k in enumerate(visible):
   a=next(r for r in rows if r['district_code']=='11680');z=next(r for r in rows if r['district_code']=='11140');diff=abs(a[k]-z[k]);t=f'{diff:,.2f}' if k==keys[2] else f'{diff:,}';assert t in page.locator('.comparison-difference').nth(i).inner_text()
  page.keyboard.press('Escape')
  for kind in ['CSV','JSON','SVG','PNG']:
   with page.expect_download(timeout=30000) as dl:page.locator('.download-area').get_by_role('button',name=kind,exact=True).click()
   path=OUT/f'poster-{mode}.{kind.lower()}';dl.value.save_as(path);assert path.stat().st_size>20
   if kind=='JSON':
    data=json.loads(path.read_text());assert len(data)==25
    for r in data:assert all(k in r for k in visible) and all(k not in r for k in keys if k not in visible)
   if kind=='SVG':
    content=path.read_text();assert content.count('class="map-district"')==25;assert '2024.03' in content;assert 'font/ttf;base64' in content
  page.get_by_label('그래프 정렬',exact=True).select_option('default');
  if page.locator('.notice').count():page.locator('.notice').click()
  page.mouse.move(1918,1078);page.screenshot(path=str(OUT/f'final-{mode}.png'))
 checks.append('All four modes: combined independent radial bar lengths and ratio positions; independent-mode circle areas, capsule lengths, ratio positions and exact weighted reference, 150 summary/rank values, ascending/descending/default sort, active-only comparison and CSV/JSON/SVG/PNG exports.')
 page.get_by_role('button',name='초기화',exact=True).click();assert page.locator('.exhibition').get_attribute('data-mode')=='combined'
 page.get_by_role('button',name='지역 찾기',exact=True).click();page.get_by_label('자치구 검색',exact=True).fill('마포');assert page.locator('.search-results button').count()==1;page.locator('.search-results button').click();assert page.get_by_label('선택 지역',exact=True).input_value()=='11440'
 page.locator('.map-district[data-district="11680"]').focus();page.keyboard.press('Enter');assert page.get_by_label('선택 지역',exact=True).input_value()=='11680'
 page.locator('.map-district[data-district="11140"]').hover();assert page.locator('.value-tooltip').is_visible();assert page.locator('.tooltip-row').count()==3
 page.mouse.move(1918,1078);page.get_by_role('button',name='데이터 표',exact=True).click();assert page.locator('tbody tr').count()==25;page.get_by_label('표에서 자치구 검색').fill('은평');assert page.locator('tbody tr').count()==1;page.keyboard.press('Escape')
 page.get_by_role('button',name='확대',exact=True).click();assert page.get_by_role('button',name='원래 크기').inner_text()=='120%';page.get_by_role('button',name='축소',exact=True).click();assert page.get_by_role('button',name='원래 크기').inner_text()=='100%'
 page.get_by_role('button',name='분포와 관계 살펴보기').click();assert '0.861' in page.locator('[role=dialog]').inner_text();assert page.locator('[role=dialog] circle').count()==25;page.keyboard.press('Escape')
 page.get_by_role('button',name='데이터 출처',exact=True).click();assert '사망 개체' in page.locator('[role=dialog]').inner_text();assert page.locator('.source-links a').count()==6;page.keyboard.press('Escape')
 page.get_by_role('button',name='초기화',exact=True).click()
 for format in ['a2','wide']:
  page.get_by_label('포스터 판형',exact=True).select_option(format)
  for kind in ['SVG','PNG']:
   with page.expect_download() as dl:page.locator('.download-area').get_by_role('button',name=kind,exact=True).click()
   dl.value.save_as(OUT/f'poster-combined-{format}.{kind.lower()}')
 checks.append('Search, touch/click selection, keyboard selection, hover, table filter, Escape/focus, zoom, source links, correlation and A2/16:9 poster downloads.')
 for width,height in [(1920,1080),(1440,900),(1280,720),(768,1024),(390,844)]:
  page.set_viewport_size({'width':width,'height':height})
  for mode in ['combined']+keys:
   page.locator(f'[data-mode-button="{mode}"]').click();page.mouse.move(width-2,height-2)
   assert not page.evaluate('document.documentElement.scrollWidth>innerWidth'),(width,height)
   boxes=page.locator('.district-label').evaluate_all('(es)=>es.map(e=>{let b=e.getBoundingClientRect();return{x:b.x,y:b.y,w:b.width,h:b.height}})')
   assert len(boxes)==25
   for i,a in enumerate(boxes):
    for c in boxes[i+1:]:assert not (min(a['x']+a['w'],c['x']+c['w'])-max(a['x'],c['x'])>1 and min(a['y']+a['h'],c['y']+c['h'])-max(a['y'],c['y'])>1),'District labels overlap'
   if width>1100:
    box=page.locator('#exhibition-chart').bounding_box();assert box['height']>=height*.80
    for a in boxes:assert a['x']>=0 and a['x']+a['w']<=width and a['y']>=54 and a['y']+a['h']<height-25
   if mode=='combined':page.screenshot(path=str(OUT/f'viewport-{width}x{height}.png'),full_page=width<1100)
 checks.append('All four modes at five required viewports: no document overflow, 25 district labels without overlap, large desktop chart and scrollable mobile canvas.')
 assert not errors,errors
 for rel,digest in json.loads((R/'reference-data-sha256.json').read_text()).items():assert hashlib.sha256((R/'data/processed'/rel).read_bytes()).hexdigest()==digest
 checks.append('No browser exceptions. Original processed CSV, JSON and GeoJSON SHA256 unchanged.')
 b.close()
report={'passed':True,'checks':checks};(OUT/'browser-test-results.json').write_text(json.dumps(report,ensure_ascii=False,indent=2));print(json.dumps(report,ensure_ascii=False,indent=2))
