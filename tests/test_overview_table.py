"""Overview table. Run: python3 tests/test_overview_table.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _env import *
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();errs=[]
    for vw,name in [((390,844),'ovp'),((1180,820),'ovw')]:
        cx=b.new_context(viewport={'width':vw[0],'height':vw[1]});pg=cx.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.goto(APP_URL);pg.wait_for_timeout(400)
        for n,inj in [('Allister','Dismembered arm'),('Mira',''),('Oak','Ruptured spleen')]:
            if pg.query_selector('#back'):pg.click('#back')
            pg.click('#newSurv');pg.fill('[data-k="name"]',n);pg.click('#hdr');pg.click('[data-tog="hunt"]')
            pg.click('[data-step="str"][data-d="1"]')
            if inj:pg.fill('form[data-add="inj"] input',inj);pg.click('form[data-add="inj"] .big')
        pg.click('#back');pg.click('[data-lv="ov"]');pg.wait_for_timeout(200);pg.screenshot(path=f'{OUT}/{name}.png')
        pg.click('tr[data-open]');print(pg.inner_text('#hdr'))
    print(errs);assert not errs, errs
