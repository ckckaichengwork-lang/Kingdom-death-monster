"""Wounds drain ai deck. Run: python3 tests/test_wounds_drain_ai_deck.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _env import *
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':390,'height':844});errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(APP_URL);pg.wait_for_timeout(500)
    pg.click('#t-sd');pg.click('[data-view="table"]')
    v=lambda:pg.evaluate("()=>[...document.querySelectorAll('.mrow .stat output')].slice(0,2).map(o=>o.textContent).join(' / ')")
    for i in range(3):pg.click('[data-step="ai"][data-d="1"] >> nth=0')
    print('start ai/wounds',v())
    pg.click('[data-step="disc"][data-d="1"] >> nth=0');print('wound +',v())
    pg.click('[data-step="disc"][data-d="1"] >> nth=0');pg.click('[data-step="disc"][data-d="1"] >> nth=0');print('two more',v())
    pg.click('[data-step="disc"][data-d="1"] >> nth=0');print('empty deck',v(),pg.inner_text('.log summary'))
    pg.click('[data-step="disc"][data-d="-1"] >> nth=0');print('wound −',v())
    print(errs);assert not errs, errs
