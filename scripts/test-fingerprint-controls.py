from playwright.sync_api import sync_playwright
from pathlib import Path
import json
out=Path('exports/fingerprint');results=[]
def ck(s,v):
 assert v,s
 results.append({'check':s,'pass':True})
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']);g=b.new_page(viewport={'width':1920,'height':1080});g.goto('http://localhost:5195/');g.wait_for_selector('#fingerprint-chart')
 g.get_by_role('button',name='지역 찾기',exact=True).click();g.get_by_label('자치구 검색',exact=True).fill('송파');g.locator('.search-results button').click();g.mouse.move(1900,30);ck('search selects district',g.get_by_label('선택 지역',exact=True).input_value()=='11710')
 g.get_by_label('이전 작업으로',exact=True).click();ck('undo restores search dialog',g.get_by_role('dialog').count()==1);g.get_by_label('닫기',exact=True).click()
 g.get_by_role('button',name='지역 비교',exact=True).click();g.get_by_label('비교 지역 1',exact=True).select_option('11680');g.get_by_label('비교 지역 2',exact=True).select_option('11710');ck('comparison changes both districts',g.locator('.compare-section').count()==3 and g.locator('.compare-value').count()==6);g.screenshot(path=str(out/'comparison-1920.png'));g.get_by_label('닫기',exact=True).click()
 g.get_by_label('그래프 정렬',exact=True).select_option('name');ck('all units survive sorting',g.locator('[data-fingerprint-unit]').count()==25);names=g.locator('.fp-district-name').all_text_contents();ck('name sorting applied',names[0]=='강남구');g.get_by_label('이전 작업으로',exact=True).click();ck('undo restores geographic sort',g.get_by_label('그래프 정렬',exact=True).input_value()=='default')
 g.get_by_role('button',name='데이터 표',exact=True).click();ck('table has 25 data rows',g.locator('tbody tr').count()==25);g.get_by_label('표에서 자치구 검색',exact=True).fill('강남');ck('table filters district',g.locator('tbody tr').count()==1);g.get_by_label('닫기',exact=True).click()
 g.get_by_role('button',name='전체 화면',exact=True).click();g.wait_for_timeout(400);ck('fullscreen exhibition expands',g.locator('.sphere-immersive').count()==1);g.screenshot(path=str(out/'fullscreen-1920.png'));g.get_by_role('button',name='전체 화면 나가기',exact=True).click()
 g.get_by_role('button',name='지도 출처',exact=True).click();ck('flat map provenance replaces old 3D copy','OpenStreetMap의 실제 서울' in g.get_by_role('dialog').inner_text());g.get_by_label('닫기',exact=True).click()
 g.set_viewport_size({'width':1440,'height':900});g.screenshot(path=str(out/'laptop-1440.png'));ck('1440 layout has no page overflow',g.evaluate('document.documentElement.scrollWidth<=innerWidth+1'))
 # Two actual CDP touch points exercise pointer bookkeeping and pinch.
 g.set_viewport_size({'width':1920,'height':1080});s=g.locator('#fingerprint-chart').bounding_box();x=s['x']+s['width']/2;y=s['y']+s['height']/2;cdp=g.context.new_cdp_session(g)
 cdp.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[{'x':x-70,'y':y,'id':1},{'x':x+70,'y':y,'id':2}]})
 cdp.send('Input.dispatchTouchEvent',{'type':'touchMove','touchPoints':[{'x':x-110,'y':y-20,'id':1},{'x':x+110,'y':y+20,'id':2}]})
 cdp.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]});g.wait_for_timeout(400);ck('two finger pinch zooms actual SVG',float(g.locator('#fingerprint-chart').get_attribute('data-scale'))>1.2)
 b.close()
(out/'controls-test-results.json').write_text(json.dumps(results,ensure_ascii=False,indent=2));print(json.dumps(results,ensure_ascii=False))
