#!/usr/bin/env python3
"""Run every browser test. Needs: pip install playwright pillow && python3 -m playwright install chromium"""
import glob, os, subprocess, sys, time
HERE = os.path.dirname(os.path.abspath(__file__))
subprocess.run([sys.executable, os.path.join(HERE, 'make_fixtures.py')], check=True, stdout=subprocess.DEVNULL)
fails = []
for f in sorted(glob.glob(os.path.join(HERE, 'test_*.py'))):
    t = time.time(); r = subprocess.run([sys.executable, f], capture_output=True, text=True, timeout=600)
    ok = r.returncode == 0
    print(f"{'PASS' if ok else 'FAIL'}  {os.path.basename(f):42s} {time.time()-t:5.1f}s")
    if not ok:
        fails.append(f); print((r.stdout + r.stderr)[-1500:])
print(f"\n{len(fails)} failed" if fails else "\nall passed")
sys.exit(1 if fails else 0)
