from playwright.sync_api import sync_playwright
import math
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']);pg=b.new_page()
 for w,h in [(1920,1080),(1440,900),(1280,720)]:
  pg.set_viewport_size({'width':w,'height':h});pg.goto('http://127.0.0.1:5180/',wait_until='networkidle')
  for k in ['combined','registered_dogs','veterinary_hospitals','hospitals_per_1000_dogs']:
   pg.locator('[data-mode-button="'+k+'"]').click()
   for c in ['', '11680']:
    pg.get_by_label('선택 지역',exact=True).select_option(c);footer=pg.locator('.exhibition-footer').bounding_box()['y']
    for selector in ['.rail-actions','.download-area']:
     a=pg.locator(selector).bounding_box();assert a['y']+a['height']<=footer+1,(w,h,k,c,selector,a,footer)
 for concept,maxR,maxL in [('atlas',0,0),('spiral',24,52),('folio',21,60)]:
  pg.goto('http://127.0.0.1:5180/?concept='+concept,wait_until='networkidle')
  for e in pg.locator('[data-mark]').all():
   key=e.get_attribute('data-mark');v=float(e.get_attribute('data-value'))
   if concept=='atlas':
    if key in ['registered_dogs','veterinary_hospitals']:
     span,domain=(70,40000) if key=='registered_dogs' else (40,100);assert abs(float(e.get_attribute('data-measure'))-span*v/domain)<1e-9
    continue
   if key=='registered_dogs':assert abs(float(e.get_attribute('r'))**2-maxR**2*v/40000)<1e-8
   if key=='veterinary_hospitals':assert abs(float(e.get_attribute('height'))-maxL*v/100)<1e-9
 print('PASS 24 desktop layout/scope combinations; controls stay above footer; all three prototypes use true area and total-length scales.')
 b.close()
