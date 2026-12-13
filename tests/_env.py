"""Shared paths for the browser tests. Tests open the app straight from disk (file://) except the scanner tests,
which need a tiny local web server so the bundled OCR files in ocr/ can load."""
import functools, http.server, os, subprocess, sys, threading, urllib.parse
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..'))
OUT = os.path.join(HERE, 'out'); os.makedirs(OUT, exist_ok=True)
FIX = os.path.join(HERE, 'fixtures')
FAKEPEER = os.path.join(HERE, 'fakepeer.js')
APP_URL = 'file://' + urllib.parse.quote(os.path.join(ROOT, 'index.html'))
STANDALONE = os.path.join(ROOT, 'build', 'lantern-ledger-standalone.html')
if not os.path.exists(STANDALONE) or os.path.getmtime(STANDALONE) < max(os.path.getmtime(os.path.join(ROOT, f)) for f in ('index.html', 'cards.json')):
    subprocess.run([sys.executable, os.path.join(ROOT, 'tools', 'build_standalone.py'), STANDALONE], check=True, stdout=subprocess.DEVNULL)
STANDALONE_URL = 'file://' + urllib.parse.quote(STANDALONE)

def serve():
    """Serve the repo root on a free port in a background thread; returns the URL of index.html."""
    h = functools.partial(http.server.SimpleHTTPRequestHandler, directory=ROOT)
    h.log_message = lambda *a, **k: None
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), h)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return f'http://127.0.0.1:{srv.server_address[1]}/index.html'
