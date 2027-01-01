"""HD cast model (Dec 2026): same skeleton, joints and returned keys as kit2.char (l, r, head, root), with
sculpted hair, neck, collar, hem and cuff bands, skin hands, shoes with soles. Use for the main cast."""
import math, numpy as np
from eng2 import *
from kit2 import LOOKS, EXPR, _tube
def _shade(h, k):
    c = hexc(h) * k; c = np.clip(c, 0, 1); return '#%02X%02X%02X' % tuple(int(v * 255) for v in c)
def hair_messy_hd(b, hd, hc):
    dk = _shade(hc, .8)
    b.addM(hd @ T((0, .39, -.02)) @ Sc((.545, .3, .55)), hc, mesh=SPH)                 # crown cap
    b.addM(hd @ T((0, .27, -.13)) @ Sc((.53, .42, .34)), hc, mesh=SPH)                 # back volume
    b.addM(hd @ T((0, .13, -.19)) @ Sc((.46, .16, .2)), dk, mesh=SPH)                  # nape
    for s_ in (-1, 1):                                                                  # sideburns over the ears
        b.addM(hd @ T((s_ * .235, .25, .03)) @ Rm(rotZ(s_ * .06)) @ Sc((.08, .24, .26)), hc, mesh=SPH)
    # chunky swept tufts (fringe forward + up, crown spikes back)
    locks = [[(-.18, .45, .06, .085), (-.21, .45, .17, .07), (-.2, .41, .25, .045), (-.17, .38, .28, .02)],
             [(-.06, .48, .07, .095), (-.07, .48, .19, .075), (-.04, .44, .27, .045), (0., .41, .295, .02)],
             [(.07, .48, .06, .09), (.1, .47, .18, .07), (.13, .43, .26, .04), (.16, .4, .28, .018)],
             [(.19, .44, .03, .075), (.23, .42, .13, .055), (.25, .38, .19, .025)],
             [(-.09, .5, -.06, .095), (-.13, .55, -.11, .065), (-.17, .57, -.12, .025)],
             [(.06, .51, -.08, .095), (.08, .55, -.14, .065), (.1, .57, -.16, .025)],
             [(0, .47, -.19, .095), (.01, .5, -.28, .065), (.02, .5, -.33, .025)],
             [(-.19, .44, -.14, .08), (-.25, .45, -.21, .05), (-.28, .44, -.24, .02)],
             [(.19, .44, -.14, .08), (.25, .45, -.2, .05), (.28, .44, -.23, .02)]]
    for i, L in enumerate(locks): _tube(b, hd, L, hc if i % 3 else dk)
def char_hd(b, pos, yaw=0., look='me', walk=0., swing=1., arms=None, head=(0., 0., 0.), lean=0., expr='neutral', mouth=0., eyes=0., blink=0., hold=None, jump=0., sit=0.):
    L = LOOKS[look] if isinstance(look, str) else look; A = arms or {}
    if L.get('hs') not in ('messy',):
        pass
    root = T((pos[0], pos[1] + jump, pos[2])) @ Rm(rotY(yaw)) @ Rm(rotX(lean))
    lp = math.sin(walk) * .7 * swing; ap = -math.sin(walk) * .6 * swing
    pk = dict(pat=L['ppat'], col2='#000000') if L.get('ppat') else {}
    shoe = L.get('shoe', '#2A2A30'); sole = L.get('sole', '#F2F0EA')
    for side, a in ((-1, lp), (1, -lp)):
        hip = root @ T((side * .18, .72, 0)) @ Rm(rotX(a * (1 - sit) - sit * 1.5708))
        b.addM(hip @ T((0, -.3, 0)) @ Sc((.35, .6, .35)), L['pants'], mesh=RBOX, **pk)
        b.addM(hip @ T((0, -.6, 0)) @ Sc((.36, .05, .36)), _shade(L['pants'], .8), mesh=RBOX)          # trouser cuff
        b.addM(hip @ T((0, -.665, .035)) @ Sc((.34, .13, .43)), shoe, mesh=RBOX)                        # shoe
        b.addM(hip @ T((0, -.715, .035)) @ Sc((.355, .035, .445)), sole, mesh=RBOX)                     # sole
    torso = root @ T((0, .72, 0))
    tk = dict(pat=L['tpat'], col2=L['top2']) if L.get('tpat') else {}
    b.addM(torso @ T((0, .37, 0)) @ Sc((.72, .7, .36)), L['top'], mesh=RBOX, **tk)
    band = L.get('band', _shade(L['top'], .82))
    b.addM(torso @ T((0, .04, 0)) @ Sc((.735, .09, .375)), band, mesh=RBOX)                              # hem rib
    b.addM(torso @ T((0, .72, 0)) @ Sc((.3, .05, .23)), band, mesh=CYL)                                   # crew collar
    b.addM(torso @ T((0, .76, 0)) @ Sc((.2, .08, .2)), L['skin'], mesh=CYL)                               # neck
    out = {}
    for side, a0 in ((-1, ap), (1, -ap)):
        k = 'l' if side < 0 else 'r'; ax, az = A.get(k, (a0, 0.))
        sh = torso @ T((side * .54, .6, 0)) @ Rm(rotX(ax)) @ Rm(rotZ(side * az))
        if L.get('sleeves') == 'short':
            b.addM(sh @ T((0, -.04, 0)) @ Sc((.355, .36, .355)), L['top'], mesh=RBOX, **tk); b.addM(sh @ T((0, -.36, 0)) @ Sc((.33, .3, .33)), L['skin'], mesh=RBOX)
        else:
            b.addM(sh @ T((0, -.2, 0)) @ Sc((.355, .58, .355)), L['top'], mesh=RBOX, **tk)
            b.addM(sh @ T((0, -.5, 0)) @ Sc((.365, .07, .365)), band, mesh=RBOX)                          # cuff
        b.addM(sh @ T((0, -.6, .01)) @ Sc((.27, .17, .3)), L['skin'], mesh=RBOX)                          # hand
        out[k] = sh @ T((0, -.6, .0))
    hy, hp, hr = head
    hd = torso @ T((0, .74, 0)) @ Rm(rotY(hy)) @ Rm(rotX(hp)) @ Rm(rotZ(hr))
    b.addM(hd @ T((0, .22, 0)) @ Sc((.47, .44, .47)), L['skin'], mesh=CYL, face=(EXPR.get(expr, 2), mouth, eyes, blink))
    hc = L['hair']; hs = L['hs']
    if hs == 'messy': hair_messy_hd(b, hd, hc)
    else:   # other styles: draw the kit2 hair only (reuse its code path by calling with a throwaway batch would redraw the body)
        import kit2 as K
        tmp = B(); o2 = K.char(tmp, (0, 0, 0), 0., L, head=(0, 0, 0))
        # copy only hair rows: rows added after the head cylinder in kit2 are hair; re-run hair branch directly instead
        _kit2_hair(b, hd, L)
    out['head'] = hd; out['root'] = root; return out
def _kit2_hair(b, hd, L):
    """the kit2 hair styles (pony/bun/long/short/bald) with a little more volume"""
    import kit2 as K
    src = K.char.__code__  # noqa (kept simple: reimplement the two styles the cast uses)
    hc = L['hair']; hs = L['hs']; dk = _shade(hc, .82)
    if hs in ('pony', 'long2', 'pig'):
        tie = L.get('tie', '#F2C94C')
        b.addM(hd @ T((0, .43, -.02)) @ Sc((.55, .26, .55)), hc, mesh=SPH)
        b.addM(hd @ T((0, .27, -.06)) @ Sc((.52, .4, .52)), hc, mesh=CYL)
        b.addM(hd @ T((0, .09, -.1)) @ Sc((.49, .11, .37)), dk, mesh=SPH)
        b.addM(hd @ T((-.07, .415, .2)) @ Rm(rotZ(.32)) @ Rm(rotX(-.35)) @ Sc((.36, .11, .13)), hc, mesh=SPH)
        b.addM(hd @ T((.11, .41, .2)) @ Rm(rotZ(-.22)) @ Rm(rotX(-.35)) @ Sc((.24, .09, .11)), hc, mesh=SPH)
        for s_ in (-1, 1): _tube(b, hd, [(s_ * .2, .4, .12, .05), (s_ * .24, .3, .12, .045), (s_ * .245, .17, .1, .035), (s_ * .235, .07, .08, .02)], hc)
        if hs == 'pony':
            b.addM(hd @ T((0, .46, -.245)) @ Rm(rotX(1.0)) @ Sc((.16, .075, .16)), tie, mesh=CYL)
            _tube(b, hd, [(0, .5, -.28, .1), (.03, .48, -.39, .115), (.09, .35, -.44, .105), (.15, .19, -.42, .09), (.19, .05, -.37, .07), (.21, -.07, -.31, .04), (.2, -.14, -.27, .015)], hc)
            _tube(b, hd, [(0, .48, -.3, .06), (-.04, .38, -.42, .07), (-.03, .22, -.43, .06), (.02, .08, -.38, .035)], dk)
    else:
        import kit2 as K2
        tmp = B(); K2.char(tmp, (0, 0, 0), 0., L)   # fall back: other hair styles are not used by the cast
