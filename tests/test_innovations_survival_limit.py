"""Innovations survival limit. Run: python3 tests/test_innovations_survival_limit.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _env import *
from playwright.sync_api import sync_playwright
U=STANDALONE_URL
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':390,'height':844});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(U);pg.wait_for_timeout(800)
    pg.click('#t-set');print(pg.evaluate("()=>document.querySelectorAll('.stats .stat')[0].innerText"));print(pg.inner_text('text=Survival limit: 1 base'))
    pg.click('#t-st');pg.fill('form[data-add="innov"] input','inner lantern');pg.click('form[data-add="innov"] .big');pg.wait_for_timeout(200)
    print(pg.evaluate("()=>[...document.querySelectorAll('.fal')].map(e=>e.innerText)"))
    pg.click('#t-set');pg.click('[data-pick="princ.conviction"][data-v="Barbaric"]');pg.wait_for_timeout(200)
    print(pg.inner_text('text=Survival limit: 1 base'))
    pg.click('#t-surv');pg.click('#newSurv');pg.fill('[data-k="name"]','Allister');pg.click('#hdr')
    print(pg.evaluate("()=>[...document.querySelectorAll('[data-satog].on')].map(e=>e.textContent)"))
    pg.select_option('.injPick','Broken hip');pg.wait_for_timeout(150)
    print('after broken hip',pg.evaluate("()=>[...document.querySelectorAll('[data-satog].on')].map(e=>e.textContent)"))
    pg.click('[data-satog="Encourage"]');print('encourage off',pg.evaluate("()=>[...document.querySelectorAll('[data-satog].on')].map(e=>e.textContent)"))
    print(errs);assert not errs, errs
