from pathlib import Path
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[1]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']);page=b.new_page(viewport={'width':1920,'height':1080});page.emulate_media(reduced_motion='reduce')
 for key in ['registered_dogs','veterinary_hospitals','hospitals_per_1000_dogs']:
  page.goto('http://127.0.0.1:5176/?mode='+key,wait_until='networkidle');page.evaluate('document.fonts.ready');page.mouse.move(1850,1050)
  page.screenshot(path=str(ROOT/'exports/refinements'/f'final-{key}-1920x1080.png'))
 page.goto('http://127.0.0.1:5176/',wait_until='networkidle');page.evaluate('document.fonts.ready');page.mouse.move(1850,1050);page.screenshot(path=str(ROOT/'exports/refinements/round-3-1920x1080.png'))
 b.close();print('Final three-mode views and third-round capture saved.')
