"""Gameplay helpers. Run: python3 tests/test_gameplay_helpers.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _env import *
from playwright.sync_api import sync_playwright
U=STANDALONE_URL
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':390,'height':844});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(U);pg.wait_for_timeout(800)
    for n in ['Allister','Mira']:
        if pg.query_selector('#back'):pg.click('#back')
        pg.click('#newSurv');pg.fill('[data-k="name"]',n);pg.click('#hdr');pg.click('[data-tog="hunt"]')
        pg.click('[data-gear="0"]');pg.fill('#mpane [data-k="gear.0.n"]','Bone Axe');pg.press('#mpane [data-k="gear.0.n"]','Tab');pg.wait_for_timeout(100);pg.click('#mpane button.big[data-close]')
        pg.click('[data-gear="1"]');pg.fill('#mpane [data-k="gear.1.n"]','Rawhide Pants');pg.press('#mpane [data-k="gear.1.n"]','Tab');pg.wait_for_timeout(100);pg.click('#mpane button.big[data-close]')
    pg.click('#back');pg.click('#t-sd');pg.click('[data-view="table"]')
    pg.click('.mpk summary');pg.click('[data-mn="White Lion"]');pg.click('[data-ml="2"]');print(pg.inner_text('.mpk'))
    pg.click('#mLoad');pg.click('#mLoad');pg.wait_for_timeout(200)
    print('MON:',pg.inner_text('#app .sec >> nth=0')[:400].replace('\n',' | '))
    pg.click('[data-atk] >> nth=0');pg.wait_for_timeout(100);print('ATK:',pg.inner_text('#mpane .calc').replace('\n',' '),'|',pg.inner_text('#mpane p.mute >> nth=0'))
    pg.click('[data-pt="kd"]');print('KD:',pg.inner_text('#mpane .calc').replace('\n',' '));pg.click('[data-pt="kd"]')
    pg.click('[data-proll="atk"]');print(pg.inner_text('#mpane').split('Roll')[-1][:200].replace('\n',' '))
    if pg.query_selector('[data-proll="wnd"]'):
        pg.click('[data-proll="wnd"]');pg.click('[data-papply="wnd"]');print('after wounds AI/disc:',pg.evaluate("()=>[...document.querySelectorAll('.mrow .stat output')].slice(0,2).map(o=>o.textContent)"))
    pg.click('[data-pclose]')
    pg.click('[data-dmgp] >> nth=0');pg.click('[data-ploc="legs"]')
    for i in range(3):pg.click('[data-pdm="1"]')
    pg.click('[data-papply="dmg"]');print('DMG:',pg.inner_text('#mpane .gloss').replace('\n',' | '))
    if pg.query_selector('.sev'):print('SEV:',pg.inner_text('.sev').replace('\n',' | '));pg.click('[data-papply="sev"]');print('APPLIED:',pg.inner_text('#mpane .gloss').replace('\n',' | '))
    pg.click('[data-pundo]');print('UNDO:',pg.inner_text('#mpane .gloss'))
    pg.click('[data-ploc="brain"]');pg.click('[data-papply="dmg"]');print('BRAIN:',pg.inner_text('#mpane .gloss').replace('\n',' | '),'| sev' if pg.query_selector('.sev') else '')
    pg.click('[data-pclose]')
    pg.click('[data-view="display"]');pg.set_viewport_size({'width':1180,'height':820});pg.wait_for_timeout(200);pg.screenshot(path=os.path.join(OUT,'d2.png'))
    pg.set_viewport_size({'width':390,'height':844});pg.click('[data-view="table"]')
    pg.click('#endShow');pg.click('[data-aw="1"]');pg.click('[data-ad] >> nth=1');pg.click('#aftGo');pg.wait_for_timeout(200)
    print('AFTER:',pg.inner_text('#app .sec >> nth=1').replace('\n',' | ')[:400])
    pg.click('#t-set');pg.wait_for_timeout(200);print('SET:',pg.inner_text('#app').split('Settlement name')[0][:700].replace('\n',' | '))
    pg.click('details[data-ph="hunt"] summary');pg.click('[data-chk="hunt.0"]');print('chk on:',pg.evaluate("()=>document.querySelectorAll('[data-chk].on').length"))
    pg.click('#t-sd');pg.fill('#rq','bleed');print('RULES:',pg.inner_text('#rlist')[:300].replace('\n',' | '))
    pg.click('[data-rr="arms"]');print(pg.inner_text('.rules .gloss'))
    print(errs);assert not errs, errs
