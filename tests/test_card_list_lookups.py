"""Card list lookups. Run: python3 tests/test_card_list_lookups.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _env import *
from playwright.sync_api import sync_playwright
U=STANDALONE_URL
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':820,'height':1180});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(U);pg.wait_for_timeout(800)
    pg.click('#newSurv');pg.fill('[data-k="name"]','Allister');pg.click('#hdr')
    pg.click('[data-gear="0"]');pg.fill('#mpane [data-k="gear.0.n"]','rawhide whip');pg.press('#mpane [data-k="gear.0.n"]','Tab');pg.wait_for_timeout(200)
    print([pg.input_value(f'#mpane [data-k="gear.0.{k}"]') for k in ['n','spd','acc','str','kw','rules']])
    print(pg.inner_text('#glossBox'))
    pg.click('#mpane button.big[data-close]')
    pg.click('[data-gear="1"]');pg.fill('#mpane [data-k="gear.1.n"]','Rawhide Vest');pg.press('#mpane [data-k="gear.1.n"]','Tab');pg.wait_for_timeout(200)
    print(pg.evaluate("()=>[...document.querySelectorAll('#mpane .affr .chip.on')].map(b=>b.textContent)"))
    pg.click('#mpane button.big[data-close]')
    print(pg.evaluate("()=>[...document.querySelectorAll('.loc .arm output')].map(o=>o.textContent)"))
    pg.fill('[data-k="fa.0"]','clutch fighter');pg.press('[data-k="fa.0"]','Tab');pg.wait_for_timeout(200)
    print(pg.input_value('[data-k="fa.0"]'),'|',pg.input_value('[data-k="faT.0"]'))
    pg.fill('[data-k="dis.0"]','aichmophobia');pg.press('[data-k="dis.0"]','Tab');pg.wait_for_timeout(200)
    print(pg.input_value('[data-k="dis.0"]'))
    pg.fill('.aiPick','Blind');pg.press('.aiPick','Tab');pg.wait_for_timeout(200);print(pg.input_value('[data-k="abil"]'))
    pg.click('#back');pg.click('[data-lv="ov"]');pg.wait_for_timeout(200);print(pg.inner_text('.ov tbody tr')[:600])
    print(errs);assert not errs, errs
