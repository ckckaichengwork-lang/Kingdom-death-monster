"""Scan fighting art. Run: python3 tests/test_scan_fighting_art.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _env import *
SERVER=serve()
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':390,'height':844});errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(SERVER);pg.wait_for_timeout(500)
    pg.click('#newSurv');pg.fill('[data-k="name"]','Allister');pg.click('#hdr')
    pg.set_input_files('.sbtn2 .faScan',os.path.join(FIX,'fa.jpg'))
    pg.wait_for_function("()=>/Added|Couldn|couldn/.test(document.querySelector('#faMsg').textContent)",timeout=180000)
    print(pg.inner_text('#faMsg'));print(pg.input_value('[data-k="fa.0"]'));print(pg.input_value('[data-k="faT.0"]'))
    pg.locator('#faMsg').scroll_into_view_if_needed();pg.screenshot(path=os.path.join(OUT,'fa.png'))
    pg.click('[data-tog="hunt"]');pg.click('#t-sd');pg.click('details:has(summary:text("Fighting arts")) summary');print(pg.inner_text('.fal'))
    print(errs);assert not errs, errs
