"""Table display. Run: python3 tests/test_table_display.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _env import *
from playwright.sync_api import sync_playwright
U=STANDALONE_URL
with sync_playwright() as p:
    b=p.chromium.launch();cx=b.new_context(viewport={'width':390,'height':844});pg=cx.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(U);pg.wait_for_timeout(700)
    data=[('Allister','Rawhide Whip','Clutch Fighter','Aichmophobia'),('Mira','Cat Gut Bow','Tumble',''),('Oak','Bone Axe','Berserker','Hyperactive'),('Vex','Founding Stone','','')]
    for n,g,f,d in data:
        if pg.query_selector('#back'):pg.click('#back')
        pg.click('#newSurv');pg.fill('[data-k="name"]',n);pg.click('#hdr');pg.click('[data-tog="hunt"]')
        pg.click('[data-gear="0"]');pg.fill('#mpane [data-k="gear.0.n"]',g);pg.press('#mpane [data-k="gear.0.n"]','Tab');pg.wait_for_timeout(100);pg.click('#mpane button.big[data-close]')
        pg.click('[data-gear="1"]');pg.fill('#mpane [data-k="gear.1.n"]','Rawhide Headband');pg.press('#mpane [data-k="gear.1.n"]','Tab');pg.wait_for_timeout(100);pg.click('#mpane button.big[data-close]')
        if f:pg.fill('[data-k="fa.0"]',f);pg.press('[data-k="fa.0"]','Tab');pg.wait_for_timeout(100)
        if d:pg.fill('[data-k="dis.0"]',d);pg.press('[data-k="dis.0"]','Tab');pg.wait_for_timeout(100)
        pg.click('[data-step="survival"][data-d="1"]')
    pg.select_option('.injPick','Broken arm');pg.wait_for_timeout(100)
    pg.click('#back');pg.screenshot(path=os.path.join(OUT,'ph.png'))
    pg.click('#t-sd');pg.click('[data-view="table"]');pg.click('#nextTurn');pg.click('#nextTurn');pg.wait_for_timeout(700)
    pg.click('[data-view="display"]');pg.wait_for_timeout(300)
    for w,h,nm in [(1280,800,'disp_l'),(1024,768,'disp_i')]:
        pg.set_viewport_size({'width':w,'height':h});pg.wait_for_timeout(200);pg.screenshot(path=f'{OUT}/{nm}.png',full_page=True)
    print(errs);assert not errs, errs
