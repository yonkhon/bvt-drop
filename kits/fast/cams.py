"""CAMERA: every function returns the cam dict for a shot.  k = ease(u / d) is usually the best clock.  bigger fov = wider.  Add sk=shk(u, hit_time, size) for a hit and hand=.03 for a hand-held feel, roll=.1 for a tilt."""
from geo import *
from people import clamp, ease, ramp, EZ, mix
from fx import noise
def V3(*p): return np.array(p if len(p) == 3 else p[0], float)
def lerp(a, b, k): return V3(a) + (V3(b) - V3(a)) * k
def shk(u, u0, a=.25, dec=7.): v = u - u0; q = 0. if v < 0 else a * math.exp(-v * dec); return np.array([q * math.sin(u * 71 + 1), q * math.sin(u * 83 + 2), q * math.sin(u * 97)])
def mv(eye, tgt, fov=50, roll=0., sk=None, hand=.015, t=0., sr=26, sh=None):
    """the plain camera.  sr = size of the shadow area in metres (small = sharp: 14 indoors, 26 street, 60+ flights), sh = its middle"""
    e = V3(eye) + hand * np.array([noise(t, 1), noise(t, 2), noise(t, 3)]); g = V3(tgt) + hand * np.array([noise(t, 4), noise(t, 5), noise(t, 6)])
    if sk is not None: e = e + sk; g = g + sk * .6
    return dict(eye=e, tgt=g, fov=fov, roll=roll, sr=sr, sh=V3(sh) if sh is not None else g)
def fr(F, *p): return (F @ np.array([*p, 1.]))[:3]                                                         # a point given in the frame F -> world
def orbit(c, r, a0, a1, h, k, fov=52, **o):
    """round the point c from angle a0 to a1 (0 = in front, at -y); h = height or (h0, h1); r = radius or (r0, r1)"""
    a = a0 + (a1 - a0) * k; r = mix(*r, k) if isinstance(r, tuple) else r; h = mix(*h, k) if isinstance(h, tuple) else h; return mv(V3(c) + (r * math.sin(a), -r * math.cos(a), h), c, fov, **o)
def push(e0, e1, tgt, k, fov=50, **o): return mv(lerp(e0, e1, k), tgt, fov, **o)
def whip(eye, t0, t1, u, u0, d=.16, fov=52, **o): return mv(eye, lerp(t0, t1, EZ['snap'](ramp(u, u0, u0 + d))), fov, **o)       # looks at t0, flies round to t1 at time u0
def snap(eye, tgt, f0, f1, u, u0, d=.10, **o): return mv(eye, tgt, mix(f0, f1, EZ['snap'](ramp(u, u0, u0 + d))), **o)            # sudden zoom from f0 to f1 degrees at u0
def dolly_zoom(eye, tgt, k, f0=30, f1=62, **o): f = mix(f0, f1, k); return mv(V3(tgt) + (V3(eye) - V3(tgt)) * math.tan(math.radians(f0 / 2)) / math.tan(math.radians(f / 2)), tgt, f, **o)
def lead(F, side=0., dist=5., h=1.3, tgt=(0, 0, 1.4), fov=58, **o): return mv(fr(F, side, -dist, h), fr(F, *tgt), fov, **o)      # runs ahead of someone who moves along -y of F and looks back
def chase(F, side=.6, dist=5., h=2.6, ahead=6., th=1.2, fov=62, **o): return mv(fr(F, side, dist, h), fr(F, 0, -ahead, th), fov, **o)   # follows from behind
def alongside(F, side=4., back=0., h=1.3, th=1.2, fov=56, **o): return mv(fr(F, side, back, h), fr(F, 0, -.6, th), fov, **o)
def _flat(v): return nrm(np.array(v, float) * (1, 1, 0))
def close(av, side=0., dist=2.1, up=0., fov=36, **o):
    """a face; side = angle round the body (0 = straight in front)"""
    M = av.M['tor']; h = av.at('head', 0, 0, .27); return mv(h + _flat(-M[:3, 1] * math.cos(side) + M[:3, 0] * math.sin(side)) * dist * av.size + (0, 0, up), h, fov, **o)
def medium(av, side=.3, dist=3.6, up=.05, fov=42, **o): M = av.M['root']; h = av.at('tor', 0, 0, .62); return mv(h + _flat(-M[:3, 1] * math.cos(side) + M[:3, 0] * math.sin(side)) * dist * av.size + (0, 0, up), h + (0, 0, .10), fov, **o)
def ots(a, b, side=.75, back=1.5, up=.35, fov=40, **o): p, q = a.at('head'), b.at('head'); d = _flat(q - p); return mv(p - d * back + np.cross(d, (0, 0, 1)) * side + (0, 0, up), q + (0, 0, -.12), fov, **o)   # over a's shoulder at b (side -.75 = the other shoulder)
def two(a, b, dist=5.4, side=1, h=0., fov=46, **o): p, q = a.at('tor', 0, 0, .55), b.at('tor', 0, 0, .55); c = (p + q) / 2; return mv(c + np.cross(_flat(q - p), (0, 0, 1)) * side * dist + (0, 0, h), c + (0, 0, .12), fov, **o)   # both, from the side
def pov(av, tgt, fov=64, **o): return mv(av.at('head', 0, -.30, .30), tgt, fov, **o)                       # what av sees
def top(p, h=7., fov=52, turn=0., **o): c = V3(p); return mv(c + (.4 * math.sin(turn), -.4 * math.cos(turn), h), c, fov, **o)
