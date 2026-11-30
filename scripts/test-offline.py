from pathlib import Path
from playwright.sync_api import sync_playwright
import json
R=Path(__file__).resolve().parents[1]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']);c=b.new_context(offline=True,accept_downloads=True,viewport={'width':1440,'height':900});pg=c.new_page();err=[];pg.on('pageerror',lambda e:err.append(str(e)));pg.set_content((R/'exports/SEOUL_PET_CARE_CITY_REDESIGN.html').read_text(),wait_until='load');assert pg.locator('[data-mark]').count()==75
 for mode in ['registered_dogs','veterinary_hospitals','hospitals_per_1000_dogs','combined']:
  pg.locator('[data-mode-button="'+mode+'"]').click();assert pg.locator('.map-district').count()==25
 for kind in ['JSON','SVG','PNG']:
  with pg.expect_download() as d:pg.locator('.download-area').get_by_role('button',name=kind,exact=True).click()
  assert d.value.failure() is None
 pg.get_by_role('button',name='데이터 출처',exact=True).click();assert pg.get_by_role('link',name='원문 PDF',exact=True).get_attribute('href').startswith('blob:');assert not err
 print('PASS offline combined/three independent modes, map and original PDF, JSON/SVG/PNG export.');b.close()
