"""Injury picker. Run: python3 tests/test_injury_picker.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _env import *
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':390,'height':844});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(APP_URL);pg.wait_for_timeout(400)
    pg.click('#newSurv');pg.fill('[data-k="name"]','Allister');pg.click('#hdr')
    pg.select_option('.injPick','Broken arm');pg.wait_for_timeout(200)
    print(pg.inner_text('.injmsg'))
    print(pg.evaluate("()=>[...document.querySelectorAll('.stat output')].slice(0,6).map(o=>o.textContent)"))
    pg.click('[data-rm="inj"]');pg.wait_for_timeout(200);print(pg.inner_text('.injmsg'))
    print(pg.evaluate("()=>[...document.querySelectorAll('.stat output')].slice(0,6).map(o=>o.textContent)"),errs)
