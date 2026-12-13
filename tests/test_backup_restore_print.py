"""Backup restore print. Run: python3 tests/test_backup_restore_print.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _env import *
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();cx=b.new_context(viewport={'width':390,'height':844},accept_downloads=True);pg=cx.new_page();errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(APP_URL);pg.wait_for_timeout(400)
    pg.click('#newSurv');pg.fill('[data-k="name"]','Allister');pg.click('#hdr');pg.click('[data-box="xp"][data-i="3"]')
    pg.click('#t-set');pg.fill('[data-k="name"]','Lumen');pg.click('#hdr')
    with pg.expect_download() as d: pg.click('#xJson')
    d.value.save_as(os.path.join(OUT,'bk.json'))
    with pg.expect_download() as d: pg.click('#xHtml')
    d.value.save_as(os.path.join(OUT,'pr.html'))
    pg2=b.new_context(viewport={'width':390,'height':844}).new_page();pg2.on('pageerror',lambda e:errs.append(str(e)))
    pg2.goto(APP_URL);pg2.wait_for_timeout(400);pg2.click('#t-set')
    pg2.set_input_files('#iFile',os.path.join(OUT,'bk.json'));pg2.click('#iGo');pg2.click('#iGo');pg2.wait_for_timeout(400)
    print(pg2.inner_text('#xMsg'),'|',pg2.inner_text('#hdr'))
    pg3=b.new_page();pg3.goto('file://'+os.path.join(OUT,'pr.html'));pg3.screenshot(path=os.path.join(OUT,'pr.png'))
    print(errs, d.value.suggested_filename)
