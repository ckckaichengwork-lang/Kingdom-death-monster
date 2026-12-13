"""Survivors and showdown. Run: python3 tests/test_survivors_and_showdown.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _env import *
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();errs=[]
    cx=b.new_context(viewport={'width':390,'height':844});pg=cx.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(APP_URL);pg.wait_for_timeout(500)
    for n in ['Allister','Mira','Oak','Vex']:
        pg.click('#back') if pg.query_selector('#back') else None
        pg.click('#newSurv');pg.fill('[data-k="name"]',n);pg.click('#hdr');pg.click('[data-tog="hunt"]')
    pg.click('[data-gear="0"]');pg.fill('#modal [data-k="gear.0.n"]','Founding Stone');pg.click('#modal button.big[data-close]')
    pg.screenshot(path=os.path.join(OUT,'p1.png'))
    pg.click('#t-sd');pg.click('#nextTurn');pg.click('#nextTurn');pg.wait_for_timeout(200)
    pg.screenshot(path=os.path.join(OUT,'p2.png'),full_page=True)
    ctx=pg.context.storage_state()
    pg.wait_for_timeout(800);w=cx.new_page();w.set_viewport_size({'width':1180,'height':820});w.on('pageerror',lambda e:errs.append(str(e)))
    w.goto(APP_URL);w.wait_for_timeout(500)
    w.click('#t-sd');w.screenshot(path=os.path.join(OUT,'w1.png'))
    w.click('#t-surv');w.click('[data-open]');w.screenshot(path=os.path.join(OUT,'w2.png'))
    print(errs);assert not errs, errs
