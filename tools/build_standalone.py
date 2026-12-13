#!/usr/bin/env python3
"""Build a single-file copy of the app with the card list embedded (works offline, opened straight from Files/Finder).

Usage: python3 tools/build_standalone.py [out.html]   (default: build/lantern-ledger-standalone.html)
"""
import os, sys
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, 'build', 'lantern-ledger-standalone.html')
s = open(os.path.join(ROOT, 'index.html'), encoding='utf-8').read()
j = open(os.path.join(ROOT, 'cards.json'), encoding='utf-8').read().replace('<', '\\u003c')
i = s.rindex('<script>')
os.makedirs(os.path.dirname(out), exist_ok=True)
open(out, 'w', encoding='utf-8').write(s[:i] + '<script type="application/json" id="cardsData">' + j + '</script>\n' + s[i:])
print('wrote', out)
