from playwright.sync_api import sync_playwright
from pathlib import Path
import json
out=Path('exports/fingerprint');out.mkdir(exist_ok=True);results=[]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']);g=b.new_page(viewport={'width':1920,'height':1080});errors=[];g.on('pageerror',lambda e:errors.append(str(e)))
 for c in ['A','B','C']:
  g.goto('http://localhost:5195/?design='+c);g.wait_for_selector('#fingerprint-chart');g.evaluate('document.fonts.ready');g.wait_for_timeout(900)
  g.screenshot(path=str(out/f'prototype-{c}-1920.png'))
  values=g.locator('[data-fingerprint-metric]').evaluate_all('(es)=>es.map(e=>({metric:e.dataset.fingerprintMetric,id:e.dataset.district,measure:+e.dataset.measure,target:+e.dataset.target}))')
  results.append({'design':c,'rendered_marks':len(values),'max_relative_error':max(abs(v['measure']-v['target'])/v['target'] for v in values),'page_errors':list(errors)})
 b.close();(out/'prototype-render-log.json').write_text(json.dumps(results,indent=2));print(json.dumps(results))
