from pathlib import Path
from playwright.sync_api import sync_playwright
import json,os
R=Path(__file__).resolve().parents[1];base='https://liuchen040926-afk.github.io/seoul-pet-care-city/'
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']);pg=b.new_page(viewport={'width':1920,'height':1080},accept_downloads=True,ignore_https_errors=True);errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));response=pg.goto(base+'?version=6.0.0',wait_until='networkidle');assert response.status==200;assert pg.locator('[data-mode-button]').count()==4;assert pg.locator('[data-mark]').count()==75;assert pg.locator('[data-symbol]').count()==0
 pg.screenshot(path=str(R/'exports/geometric-atlas/live-github-pages-1920x1080.png'))
 for mode in ['registered_dogs','veterinary_hospitals','hospitals_per_1000_dogs','combined']:
  pg.locator('[data-mode-button="'+mode+'"]').click();assert pg.locator('.map-district').count()==25;assert pg.locator('[data-summary-metric]').count()==(3 if mode=='combined' else 1)
 pg.get_by_label('선택 지역',exact=True).select_option('11680');assert pg.locator('[data-summary-metric="registered_dogs"] strong').inner_text()=='39,792'
 for kind in ['JSON','SVG']:
  with pg.expect_download() as d:pg.locator('.download-area').get_by_role('button',name=kind,exact=True).click()
  assert d.value.failure() is None
 for path in ['fonts/exhibit-regular.ttf','data/processed/seoul_pet_care.json','review/','review/poster-combined-a2.pdf']:
  status=pg.evaluate('async url=>(await fetch(url)).status',base+path);assert status==200,(path,status)
 assert not errors,errors
 (R/'exports/geometric-atlas/live-verification.json').write_text(json.dumps({'passed':True,'url':base,'commit':os.getenv('PUBLISHED_COMMIT',''),'checks':['Public HTTPS 200','Four modes and 25 real map districts','Gangnam exact verified value','Live SVG/JSON download','Local fonts and data return 200','Design review and A2 PDF return 200','No browser exceptions']},indent=2))
 print('PASS published GitHub Pages website, four modes, values, downloads, fonts, data and review/PDF.');b.close()
