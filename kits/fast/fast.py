"""THE RENDERER (Chrome).  E = Eng(width); E.geo(name, Buf); E.tex(name, png); E.frame(things, cam, env, T, lights) -> BGR picture.  thing = (geometry, 4x4[, face texture, shadow 0/1, see-through 0-1, glow 0/1])"""
import os, base64, math, numpy as np, cv2, shutil, tempfile
from playwright.sync_api import sync_playwright
HERE = os.path.dirname(os.path.abspath(__file__))
class Eng:
    def __init__(s, w=1080):
        s.w = w; s.pw = sync_playwright().start(); A = ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--allow-file-access-from-files']
        try: s.b = s.pw.chromium.launch(args=A)
        except Exception: s.b = s.pw.chromium.launch(args=A, executable_path=next(filter(None, map(shutil.which, ('google-chrome', 'chromium', 'chromium-browser', 'google-chrome-stable')))))
        s.p = s.b.new_page(viewport=dict(width=w, height=w * 16 // 9)); s.msgs = []; s.p.on('pageerror', lambda e: s.msgs.append(str(e))); s.p.on('console', lambda m: s.msgs.append(m.text) if m.type == 'error' else None)
        s.p.goto(f'file://{HERE}/page.html?w={w}'); s.p.wait_for_function('window.ready===true', timeout=30000); s.G = set(); s.X = set()
    def geo(s, n, b):
        s.G.add(n)
        if b.n < 4000: return s.p.evaluate('([n,d])=>geo(n,d)', [n, b.out()])
        q = os.path.join(tempfile.gettempdir(), f'bvgeo_{os.getpid()}.bin'); L = b.big(q); s.p.evaluate('([n,u,L])=>geoFile(n,u,L)', [n, 'file://' + q, L]); os.remove(q)
    def tex(s, n, path): s.X.add(n); s.p.evaluate('([n,u])=>tex(n,u)', [n, 'data:image/png;base64,' + base64.b64encode(open(path, 'rb').read()).decode()])
    def frame(s, things, cam, env, T_=0., pl=()):
        o = []
        for x in things:
            x = tuple(x) + (None, None, None, 1, 1., 0)[len(x):]; assert x[0] in s.G, f'no geometry called {x[0]}'
            if x[2] and x[2] not in s.X: s.tex(x[2], f'{HERE}/f_{x[2]}.png')
            o.append([x[0], [round(float(v), 5) for v in np.asarray(x[1]).T.reshape(-1)], x[2], x[3], round(float(x[4]), 3), x[5]])
        f = np.array(cam['tgt'], float) - np.array(cam['eye'], float); f /= np.linalg.norm(f) + 1e-9; r = np.cross(f, (0, 0, 1)); r = r / np.linalg.norm(r) if np.linalg.norm(r) > 1e-3 else np.array((1., 0, 0)); u = np.cross(r, f); a = cam.get('roll', 0.); up = u * math.cos(a) + r * math.sin(a); c = dict(eye=[float(v) for v in cam['eye']], tgt=[float(v) for v in cam['tgt']], fov=float(cam.get('fov', 50)), up=[float(v) for v in up], sh=[float(v) for v in cam.get('sh', cam['tgt'])], sr=float(cam.get('sr', 26)))
        try: q = s.p.evaluate('o=>frame(o)', dict(obj=o, cam=c, env=env, t=float(T_), pl=[[float(v) if not isinstance(v, str) else v for v in l] for l in pl][:6]))
        except Exception as e: raise RuntimeError(str(e)[:500] + ' | '.join(s.msgs[-3:]))
        return cv2.imdecode(np.frombuffer(base64.b64decode(q.split(',', 1)[1]), np.uint8), cv2.IMREAD_COLOR)
    def close(s): s.b.close(); s.pw.stop()
def project(cam, p):
    """world point -> (x 0-1, y 0-1 from the top, distance); distance < 0 = behind the camera"""
    f = np.array(cam['tgt'], float) - np.array(cam['eye'], float); f /= np.linalg.norm(f); r = np.cross(f, (0, 0, 1)); r /= np.linalg.norm(r) + 1e-9; u = np.cross(r, f); a = cam.get('roll', 0.); u, r = u * math.cos(a) + r * math.sin(a), r * math.cos(a) - u * math.sin(a); d = np.array(p, float) - np.array(cam['eye'], float); z = d @ f; t = math.tan(math.radians(cam['fov']) / 2); return (.5 + (d @ r) / (z * t * 9 / 16) / 2, .5 - (d @ u) / (z * t) / 2, float(z)) if z > .05 else (0, 0, -1.)
