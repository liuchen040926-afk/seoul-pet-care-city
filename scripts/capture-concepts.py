from pathlib import Path
from playwright.sync_api import sync_playwright
from PIL import Image
root=Path(__file__).resolve().parents[1]
base='http://127.0.0.1:5176/'
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
 page=b.new_page(viewport={'width':1920,'height':1080},device_scale_factor=1)
 errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
 for concept in ['orbit','sector','ribbon']:
  for mode in ['registered_dogs','veterinary_hospitals','hospitals_per_1000_dogs']:
   page.goto(base+f'?concept={concept}&mode={mode}&revision=1',wait_until='networkidle');page.evaluate('document.fonts.ready');page.mouse.move(1850,1050)
   assert page.locator('[data-mark]').count()==25
   page.screenshot(path=str(root/'exports/concepts'/f'{concept}-{mode}-1920x1080.png'))
 for revision in [1,2,3]:
  page.goto(base+f'?concept=sector&revision={revision}',wait_until='networkidle');page.mouse.move(1850,1050)
  page.screenshot(path=str(root/'exports/refinements'/f'round-{revision}-1920x1080.png'))
 assert not errors,errors
 b.close()
canvas=Image.new('RGB',(1800,1080),'#D9DDD4')
for i,c in enumerate(['orbit','sector','ribbon']):
 im=Image.open(root/'exports/concepts'/f'{c}-registered_dogs-1920x1080.png');im.thumbnail((600,338));canvas.paste(im,(i*600,0))
 for j,m in enumerate(['veterinary_hospitals','hospitals_per_1000_dogs'],1):
  im=Image.open(root/'exports/concepts'/f'{c}-{m}-1920x1080.png');im.thumbnail((600,338));canvas.paste(im,(i*600,j*360))
canvas.save(root/'exports/concepts/comparison-sheet.png')
print('Captured all three concepts in all three modes and three refinement stages.')
