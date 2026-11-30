from pathlib import Path
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[1]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']);page=b.new_page(viewport={'width':1920,'height':1080})
 page.emulate_media(reduced_motion='reduce')
 for key in ['registered_dogs','veterinary_hospitals','hospitals_per_1000_dogs']:
  page.goto('http://127.0.0.1:5176/?mode='+key,wait_until='networkidle');page.evaluate('document.fonts.ready');page.mouse.move(1850,1050)
  overlap=page.locator('.map-label').evaluate_all('''es=>es.flatMap((e,i)=>es.slice(i+1).filter(f=>{const a=e.getBoundingClientRect(),b=f.getBoundingClientRect();return a.left<b.right&&a.right>b.left&&a.top<b.bottom&&a.bottom>b.top}).map(f=>[e.textContent,f.textContent]))''')
  print(key,'map label overlaps',overlap)
  page.screenshot(path=str(root/'exports/refinements'/f'final-{key}-1920x1080.png'))
 page.goto('http://127.0.0.1:5176/',wait_until='networkidle')
 for w,h in [(1440,900),(2560,1440),(768,1024),(390,844)]:
  page.set_viewport_size({'width':w,'height':h});page.screenshot(path=str(root/'exports'/f'final-{w}.png'),full_page=True)
  print(w,'body overflow',page.evaluate('document.documentElement.scrollWidth>innerWidth'))
 b.close()
