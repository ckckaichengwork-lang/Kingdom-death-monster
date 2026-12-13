"""Gear armor and overview. Run: python3 tests/test_gear_armor_and_overview.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _env import *
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':820,'height':1180});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(APP_URL);pg.wait_for_timeout(500)
    pg.click('#newSurv');pg.fill('[data-k="name"]','Allister');pg.click('#hdr')
    pg.click('[data-gear="0"]');pg.fill('#mpane [data-k="gear.0.n"]','Rawhide Whip');pg.click('[data-gt="weapon"]')
    for k,v in [('spd','3'),('acc','7+'),('str','1')]:pg.fill(f'#mpane [data-k="gear.0.{k}"]',v)
    pg.fill('#mpane [data-k="gear.0.rules"]','Provoke');pg.click('#mpane button.big[data-close]')
    pg.click('[data-gear="1"]');pg.fill('#mpane [data-k="gear.1.n"]','Rawhide Headband');pg.click('[data-gt="armor"]');pg.fill('#mpane [data-k="gear.1.arm"]','1');pg.click('[data-gloc="head"]');pg.click('#mpane button.big[data-close]')
    pg.click('[data-gear="2"]');pg.fill('#mpane [data-k="gear.2.n"]','Rawhide Vest');pg.click('[data-gt="armor"]');pg.fill('#mpane [data-k="gear.2.arm"]','1');pg.click('[data-gloc="body"]');pg.click('[data-gloc="waist"]');pg.click('#mpane button.big[data-close]')
    print(pg.evaluate("()=>[...document.querySelectorAll('.loc .arm output')].map(o=>o.textContent)"))
    print(pg.inner_text('.injmsg') if pg.query_selector('.injmsg') else '')
    pg.fill('[data-k="fa.0"]','Clutch Fighter');pg.click('#hdr');pg.wait_for_timeout(100)
    pg.click('[data-lv]') if False else None
    pg.evaluate("()=>{}")
    pg.fill('[data-k="faT.0"]','While you have 3 or more bleeding tokens, gain +1 strength and +1 accuracy.') if pg.query_selector('[data-k="faT.0"]') else print('no faT box')
    pg.click('#hdr');pg.click('#back');pg.click('[data-lv="ov"]');pg.wait_for_timeout(300)
    print(pg.inner_text('.ov tbody tr'))
    pg.evaluate("document.querySelector('.ovw').scrollLeft=420");pg.screenshot(path=os.path.join(OUT,'ov2.png'))
    print(errs);assert not errs, errs
