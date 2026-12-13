"""Scan gear card. Run: python3 tests/test_scan_gear_card.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _env import *
SERVER=serve()
from playwright.sync_api import sync_playwright
import sys
img=sys.argv[1] if len(sys.argv)>1 else os.path.join(FIX,'card.jpg')
with sync_playwright() as p:
    b=p.chromium.launch();cx=b.new_context(viewport={'width':390,'height':844});pg=cx.new_page();errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('requestfailed',lambda r:None if 'fonts.g' in r.url else errs.append('FAIL '+r.url))
    pg.on('console',lambda m:errs.append('console '+m.text) if m.type=='error' else None)
    pg.goto(SERVER);pg.wait_for_timeout(500)
    pg.click('#newSurv');pg.fill('[data-k="name"]','Allister');pg.click('#hdr')
    pg.click('[data-gear="0"]')
    pg.set_input_files('#mpane .sbtn2 input',img)
    pg.wait_for_function("()=>!document.querySelector('#mpane .pbar.on')&&/Read|Found|Couldn|couldn/.test(document.querySelector('#scanMsg').textContent)",timeout=180000)
    print(pg.inner_text('#scanMsg'))
    print({k:pg.input_value(f'#mpane [data-k="gear.0.{k}"]') for k in ['n','kw','rules']} )
    for k in ['spd','acc','str']:
        el=pg.query_selector(f'#mpane [data-k="gear.0.{k}"]');print(k, el.input_value() if el else None)
    print(pg.inner_text('#mpane .gloss') if pg.query_selector('#mpane .gloss') else 'no gloss')
    pg.click('#mpane details summary');print(repr(pg.inner_text('#mpane pre.raw')));pg.screenshot(path=os.path.join(OUT,'scan.png'))
    import base64
    for i,u in enumerate(pg.evaluate('window.__crops||[]')):open(f'{OUT}/crop{i}.png','wb').write(base64.b64decode(u.split(',')[1]))
    print(errs[:8])
