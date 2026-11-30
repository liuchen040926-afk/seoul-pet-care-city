from pathlib import Path
from playwright.sync_api import sync_playwright
R=Path(__file__).resolve().parents[1]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']);page=b.new_page(viewport={'width':1920,'height':1080});page.on('pageerror',lambda e:print('BROWSER ERROR',e))
 for c in ['radial','bloom','constellation']:
  page.goto('http://127.0.0.1:5176/?concept='+c,wait_until='networkidle');page.screenshot(path=str(R/f'exports/symbol-atlas/prototype-{c}.png'))
 for key in ['combined','registered_dogs','veterinary_hospitals','hospitals_per_1000_dogs']:
  page.goto('http://127.0.0.1:5176/?mode='+key,wait_until='networkidle');page.screenshot(path=str(R/f'exports/symbol-atlas/final-{key}.png'))
 b.close()
