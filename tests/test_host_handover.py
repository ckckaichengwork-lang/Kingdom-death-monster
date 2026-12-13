"""Host handover. Run: python3 tests/test_host_handover.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _env import *
from playwright.sync_api import sync_playwright
U=APP_URL
with sync_playwright() as p:
    b=p.chromium.launch();errs=[]
    cx=b.new_context(viewport={'width':390,'height':844});cx.add_init_script(path=FAKEPEER)
    h=cx.new_page();g=cx.new_page()
    for pg in (h,g):pg.on('pageerror',lambda e:errs.append(str(e)))
    h.goto(U);h.wait_for_timeout(500);h.click('#newSurv');h.fill('[data-k="name"]','Allister');h.click('#hdr');h.wait_for_timeout(700);h.click('#back')
    h.click('#t-set');h.click('#netHost');h.wait_for_timeout(400);code=h.inner_text('.net .code')
    g.goto(U);g.wait_for_timeout(500);g.click('#t-set');g.fill('#netCode',code);g.click('#netJoinF .big');g.wait_for_timeout(800)
    g.click('#netTake');g.click('#netTake');g.wait_for_timeout(7000)
    print('G:',g.inner_text('.net h2'),'|',g.inner_text('.net .code'))
    print('H:',h.inner_text('.net h2'),'|',h.inner_text('#netStatus'))
    g.click('#t-surv');g.click('[data-open]');g.click('[data-step="str"][data-d="1"]');g.wait_for_timeout(900)
    h.click('#t-surv');h.click('[data-open]');print('H str after G edit:',h.evaluate("()=>[...document.querySelectorAll('.stats .stat output')].map(o=>o.textContent).join(',')"))
    print(errs);assert not errs, errs
