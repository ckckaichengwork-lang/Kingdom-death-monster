"""Turn order ambush. Run: python3 tests/test_turn_order_ambush.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _env import *
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':390,'height':844});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(APP_URL);pg.wait_for_timeout(500)
    pg.click('#newSurv');pg.fill('[data-k="name"]','Allister');pg.click('#hdr');pg.click('[data-tog="hunt"]');pg.click('#back')
    pg.click('#t-sd');pg.click('[data-view="table"]')
    lab=lambda:pg.inner_text('.sec .mute >> nth=0')+' | tokens '+pg.inner_text('.tct button >> nth=0').replace('\n',' ')+' '+pg.inner_text('.tct button >> nth=1').replace('\n',' ')
    pg.click('[data-first="survivors"]');print(lab())
    pg.click('#nextTurn');print(lab())
    pg.click('#nextTurn');print(lab())
    pg.click('#nextTurn');print(lab())
    pg.click('[data-first="monster"]');pg.click('#newShow');pg.click('#newShow');print('new, monster first:',lab())
    pg.click('#nextTurn');print(lab());pg.click('#nextTurn');print(lab())
    pg.click('[data-first="survivors"]');pg.click('#newShow');pg.click('#newShow');print('new, ambush:',lab())
    pg.click('[data-view="display"]');print(pg.inner_text('.dtop').replace('\n',' '))
    print(errs);assert not errs, errs
