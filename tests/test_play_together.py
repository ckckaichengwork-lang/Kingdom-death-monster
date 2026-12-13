"""Play together. Run: python3 tests/test_play_together.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _env import *
from playwright.sync_api import sync_playwright
U=APP_URL
with sync_playwright() as p:
    b=p.chromium.launch();errs=[]
    A=b.new_context(viewport={'width':390,'height':844});B=b.new_context(viewport={'width':390,'height':844})
    # BroadcastChannel is per-context; use same context with two pages instead
    cx=b.new_context(viewport={'width':390,'height':844});cx.add_init_script(path=FAKEPEER)
    h=cx.new_page();g=cx.new_page()
    for pg in (h,g):pg.on('pageerror',lambda e:errs.append(str(e)))
    h.goto(U);h.wait_for_timeout(500)
    h.click('#newSurv');h.fill('[data-k="name"]','Allister');h.click('#hdr');h.wait_for_timeout(700)
    h.click('#t-set');h.click('#netHost');h.wait_for_timeout(400)
    code=h.inner_text('.net .code');print('code',code,h.inner_text('#netStatus'))
    g.goto(U);g.wait_for_timeout(500)
    # guest has own save
    g.click('#newSurv');g.fill('[data-k="name"]','GuestOwn');g.click('#hdr');g.wait_for_timeout(700)
    g.click('#t-set');g.fill('#netCode',code);g.click('#netJoinF .big');g.wait_for_timeout(800)
    print('guest',g.inner_text('#netStatus'));g.click('#t-surv');g.wait_for_timeout(200)
    print('guest sees',g.inner_text('.slist'))
    g.click('[data-open]');g.click('[data-step="str"][data-d="1"]');g.wait_for_timeout(900)
    h.click('#t-surv');h.wait_for_timeout(300);print('host sees str',h.inner_text('.stats'))
    h.click('[data-step="acc"][data-d="1"]');h.wait_for_timeout(900)
    print('guest sees',g.inner_text('.stats'))
    print('host header',h.inner_text('#sync'))
    g.click('#back');g.click('#t-set');g.click('#netStop');g.wait_for_timeout(300);g.click('#t-surv');print('guest after leave',g.inner_text('.slist'))
    print(errs);assert not errs, errs
