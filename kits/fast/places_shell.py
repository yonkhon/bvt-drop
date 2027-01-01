"""the four walls of a room (used by places.py and extra1.py)"""
from geo import *
WOOD = dict(pt=(3, 2.4, 0, 0), c2='#7A4E2E')
def shell(b, W, D, H, wall, floor='#C98E56', trim='#FFF7E8', low='#6FAE9E', front=False, win=((-1, (0.,)),), door=None):
    """four walls, floor and ceiling; win = [(side -1 left / 1 right / 2 back, (positions))]; door = x of a doorway in the back wall; the front wall (-y) only with front=True"""
    b.box((W, D, .2), T(0, 0, -.1), floor, **WOOD); b.box((W, D, .1), T(0, 0, H + .05), '#FFF7E8')
    def side(L, M, holes, dr):
        """wall of length L along local x, the room on local -y"""
        hs = sorted([(h - .8, h + .8, 1.05, 2.75) for h in holes] + ([(dr - .62, dr + .62, 0., 2.35)] if dr is not None else [])); x = -L / 2
        for a, c, z0, z1 in hs + [(L / 2, L / 2, 0, 0)]:
            if a > x: w = a - x; m = x + w / 2; b.box((w, .16, H - 1.), M @ T(m, .08, 1. + (H - 1.) / 2), wall); b.box((w, .16, 1.), M @ T(m, .08, .5), low); b.box((w, .06, .08), M @ T(m, -.02, 1.02), trim); b.box((w, .05, .14), M @ T(m, -.02, .07), trim)
            if c > a:
                m = (a + c) / 2; w = c - a; z1 < H and b.box((w, .16, H - z1), M @ T(m, .08, (H + z1) / 2), wall)
                if z0 > 0: b.box((w, .16, z0), M @ T(m, .08, z0 / 2), low); b.box((w, .04, z1 - z0), M @ T(m, .13, (z0 + z1) / 2), '#BFE9FA', pt=(13, 0, 0, 0), c2='#25306A'); [b.box((.08, .12, z1 - z0), M @ T(x_, .04, (z0 + z1) / 2), trim) for x_ in (a, m, c)]; [b.box((w, .12, .08), M @ T(m, .04, z), trim) for z in (z0, (z0 + z1) / 2, z1)]; b.box((w + .3, .26, .06), M @ T(m, -.06, z0 - .04), trim)
                else: [b.box((.10, .24, z1), M @ T(x_, .04, z1 / 2), trim) for x_ in (a, c)]; b.box((w + .2, .24, .10), M @ T(m, .04, z1 + .05), trim)
            x = c
    g = {s: h for s, h in win}; side(W, T(0, D / 2, 0), g.get(2, ()), door); side(D, T(-W / 2, 0, 0) @ RZ(PI / 2), g.get(-1, ()), None); side(D, T(W / 2, 0, 0) @ RZ(-PI / 2), g.get(1, ()), None); front and side(W, T(0, -D / 2, 0) @ RZ(PI), (), None)
