from pathlib import Path
from playwright.sync_api import sync_playwright
R=Path(__file__).resolve().parents[1];out=R/'exports/nocturne-atlas'
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']);pg=b.new_page(viewport={'width':1920,'height':1080},accept_downloads=True);pg.goto('http://127.0.0.1:5179/',wait_until='networkidle')
 for shape,suffix in [('square',''),('a2','-a2'),('wide','-wide')]:
  pg.get_by_label('포스터 판형',exact=True).select_option(shape)
  for kind in ['SVG','PNG']:
   with pg.expect_download() as d:pg.locator('.download-area').get_by_role('button',name=kind,exact=True).click()
   d.value.save_as(out/f'poster-combined{suffix}.{kind.lower()}')
 pg.get_by_label('포스터 판형',exact=True).select_option('square')
 for mode in ['registered_dogs','veterinary_hospitals','hospitals_per_1000_dogs']:
  pg.locator('[data-mode-button="'+mode+'"]').click()
  for kind in ['SVG','PNG']:
   with pg.expect_download() as d:pg.locator('.download-area').get_by_role('button',name=kind,exact=True).click()
   d.value.save_as(out/f'poster-{mode}.{kind.lower()}')
 # Inspect the actual square SVG text extents after web fonts load.
 svg=(out/'poster-combined.svg').read_text();pg.set_content(svg);pg.evaluate('document.fonts.ready')
 labels=pg.locator('svg>g').first.locator('text').evaluate_all('(es)=>es.map(e=>({text:e.textContent,bottom:e.getBoundingClientRect().bottom}))')
 footer=pg.locator('svg>g').last.locator('text').first.bounding_box();assert max(x['bottom'] for x in labels)<footer['y']-10
 print('PASS actual square/A2/wide SVG/PNG exports; square legend and source text have visible separation.');b.close()
