"""Storage tab. Run: python3 tests/test_storage_tab.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _env import *
from playwright.sync_api import sync_playwright
U=STANDALONE_URL
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':390,'height':844});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(U);pg.wait_for_timeout(800)
    pg.click('#t-st');pg.wait_for_timeout(200)
    for n in ['Monster Bone','Monster Bone','Monster Hide','???','Lion Claw']:
        pg.click(f'#app [data-rs="{n}"][data-d="1"] >> nth=-1');pg.wait_for_timeout(50)
    pg.fill('#resAdd input','crab spider');pg.click('#resAdd .big');pg.wait_for_timeout(100)
    print(pg.inner_text('#app .sec >> nth=0')[:500])
    pg.click('[data-tog="locs.Bone Smith"]');pg.click('[data-tog="locs.Skinnery"]');pg.wait_for_timeout(100)
    pg.click('details.cr >> nth=0 >> summary');print(pg.inner_text('details.cr >> nth=0')[:700])
    pg.screenshot(path=os.path.join(OUT,'st.png'),full_page=True)
    pg.click('#t-set');print('settlement has innov?', 'Innovations' in pg.inner_text('#app'))
    print(errs);assert not errs, errs
