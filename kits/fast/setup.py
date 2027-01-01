"""python3 setup.py: installs what is missing, unpacks the hair, checks the browser (about a minute)"""
import subprocess, sys, glob, importlib.util as iu, os
for mod, pkg in (('cv2', 'opencv-python-headless'), ('scipy', 'scipy'), ('PIL', 'pillow'), ('pocketsphinx', 'pocketsphinx'), ('playwright', 'playwright')):
    if iu.find_spec(mod) is None: print('installing', pkg, flush=True); r = subprocess.run([sys.executable, '-m', 'pip', 'install', '-q', '--break-system-packages', pkg]); r.returncode and print('FAILED', pkg)
import numpy as np
from PIL import Image
for f in glob.glob('hair_*.png'):
    b = np.array(Image.open(f)).ravel(); n, m = b[:8].view(np.uint32); lo, hi = b[8:32].copy().view(np.float32).reshape(2, 3); k = 3 * int(n) + 3 * int(m); s = b[32:32 + 2 * k]; s = (s[:k].astype(np.int64) << 8) + s[k:]
    q = np.cumsum(s[:3 * n].reshape(3, n), 1) % 65536; a, b1, c = s[3 * n:].reshape(3, m); a = np.cumsum(a) % 65536; v = (lo + q.T / 65535 * (hi - lo)).astype(np.float32); F = np.stack([a, (a + b1) % 65536, (a + c) % 65536], 1).astype(np.uint32); np.savez(f[:-4] + '.npz', v=v, f=F)
os.makedirs('dl', exist_ok=True); from fast import Eng
try: E = Eng(270); print('browser ok', E.msgs); E.close()
except Exception as e: print('BROWSER FAILED', repr(e)[:400], '-> try: python3 -m playwright install chromium')
print('hair', len(glob.glob('hair_*.npz')))
