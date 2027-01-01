"""Jake as the masked king of the seventh throne (Part 2 look, owner-approved 7-8 Dec 2026: MORE WHITE THAN GOLD, dim gold).
king(b, p, yaw, t, sit=1., hand=0..1 raised right hand, mask=1., k=1., glow=1., lean=0.,
     tears=0..1 glowing drops sliding from the mask's eye slits, grip=0..1 both gloved hands on the mask edges (pulling),
     robe=None colour override (the dark 'evil god' vision), face=None look overrides (e.g. young Grandpa's hair), crack=0..1 cracks on the mask,
     chest=0..1 his own light in his chest, head=(yaw,pitch,roll), expr (face under the mask when mask=0), tug=0..1 shake while straining)
p = seat base when sitting (approved: (SEVEN[0], SEVEN[1] + 1.05, SEVEN[2] + .35), yaw 0).
White hooded robe with thin dim pale-gold trim, a smooth steel-blue mask with dark eye slits (faint glow), white gloves, thin circlet.
Returns dict(head=, l=, r=, G=) world matrices (hands for light roots, head for bubbles)."""
import math
from eng2 import B, T, Sc, Rm, rotX, rotY, rotZ, CYL, SPH, RBOX
import story
from story import char, blink
from gods import _xadd
ROBE = '#FCFCFA'; GOLDC = '#B8A27A'; MASK = '#61718C'; MASKD = '#46526A'
KING_LOOK = dict(skin='#F7F4EE', hair='#F3F0E8', hs='short', top=ROBE, top2=GOLDC, tpat=None, pants=ROBE, ppat=None, sleeves='long')
def king(b, p, yaw, t, sit=1., hand=0., mask=1., k=1., glow=1., lean=0., tears=0., grip=0., robe=None, face=None, crack=0., chest=0.,
         head=(0., 0., 0.), expr='neutral', tug=0., trim=None):
    tmp = B(); RB = robe or ROBE; TR = trim or GOLDC
    L = dict(KING_LOOK, top=RB, pants=RB); L.update(face or {})
    if grip > 0:
        ga = (-.35 + (-2.65 + .35) * grip, .3 + (-.42 - .3) * grip)
        arms = {'r': ga, 'l': ga}
    else:
        arms = {'r': (-2.5 * hand - .35 * (1 - hand), .25 * hand + .3 * (1 - hand)), 'l': (-.35, .3)}
    hh = (head[0] + .05 * tug * math.sin(t * 31), head[1] + .03 * tug * math.sin(t * 23), head[2] + .04 * tug * math.sin(t * 27))
    o = char(tmp, (0, 0, 0), 0., L, sit=sit, arms=arms, expr=expr if mask <= 0 else 'neutral', blink=0. if mask > 0 else blink(t, 2), lean=lean, head=hh)
    if story.CHAR_LOG: story.CHAR_LOG[-1] = ((float(p[0]), float(p[1]) - .45 * sit, float(p[2])), 'king', float(sit), 0.)
    hd = o['head']
    # hood: a soft shell around the head, open at the front, draping to the shoulders
    hz = -.05 if mask > 0 else -.15                                                       # unmasked: hood pushed back so the face shows
    tmp.addM(hd @ T((0, .26, hz)) @ Sc((.66, .72, .62)), RB, mesh=RBOX)
    tmp.addM(hd @ T((0, -.06, hz - .01)) @ Sc((.92, .34, .62)), RB, mesh=RBOX)
    tmp.addM(hd @ T((0, .47, .02)) @ Sc((.58, .04, .58)), TR, mesh=CYL)                 # thin circlet over the hood
    for sx in (-1, 1): tmp.addM(hd @ T((sx * .3, .16, .25)) @ Sc((.03, .5, .03)), TR)   # hood edge trim
    if mask > 0:   # the mask covers the face (mask 0..1.15 also pops it on: scaled)
        ms = min(1.15, mask)
        M0 = hd @ T((0, .22, .2)) @ Sc((ms, ms, ms))
        tmp.addM(M0 @ Sc((.5, .52, .17)), MASK, mesh=SPH)                                  # rounded face mask
        tmp.addM(M0 @ T((0, 0, .072)) @ Sc((.045, .14, .03)), MASKD, mesh=SPH)              # nose ridge
        for sx in (-1, 1): tmp.addM(M0 @ T((sx * .12, -.07, .062)) @ Sc((.08, .04, .02)), MASKD, mesh=SPH)   # cheekbones
        for sx in (-1, 1):
            tmp.addM(M0 @ T((sx * .1, .08, .085)) @ Rm(rotZ(sx * .15)) @ Sc((.12, .035, .02)), '#14161C')   # eye slits
            tmp.addM(M0 @ T((sx * .1, .08, .09)) @ Rm(rotZ(sx * .15)) @ Sc((.07, .015, .01)), '#FFE6A0', emis=.6 * glow)
        tmp.addM(M0 @ T((0, -.14, .075)) @ Sc((.12, .018, .02)), MASKD)                     # closed mouth line
        if crack > 0:
            for (x0, y0, a, L_) in ((.05, .17, -.5, .16), (.12, .02, .7, .14), (-.04, -.05, -.3, .12), (-.14, .14, .9, .1)):
                tmp.addM(M0 @ T((x0, y0, .088)) @ Rm(rotZ(a)) @ Sc((.012, L_ * crack, .01)), '#14161C')
        if tears > 0:   # glowing drops sliding down from the eye slits + a wet streak
            for sx, ph in ((-1, 0.), (1, .45)):
                f = (t * .7 + ph) % 1.
                tmp.addM(M0 @ T((sx * .1, .05 - f * .3, .095)) @ Sc((.04, .06, .03)), '#BFE6FF', mesh=SPH, emis=1.1 * tears, fog=.1)
                tmp.addM(M0 @ T((sx * .1, -.04, .088)) @ Sc((.022, .17, .01)), '#9FD8FF', emis=.6 * tears, fog=.1)
    # robe body: a long tunic over the torso and legs, thin gold line down the front
    tmp.add((0, 1.08, .0), (.86, .78, .48), RB, mesh=RBOX)
    if sit:
        tmp.add((0, .62, .42), (.84, .16, .9), RB, mesh=RBOX); tmp.add((0, .3, .86), (.84, .7, .16), RB, mesh=RBOX)
        tmp.add((0, .3, .95), (.04, .66, .02), TR)
    else:
        tmp.add((0, .5, 0), (.84, 1.0, .46), RB, mesh=RBOX); tmp.add((0, .5, .24), (.04, .96, .02), TR)
    tmp.add((0, 1.08, .245), (.03, .74, .02), TR)
    tmp.add((0, 1.2, .245), (.26, .025, .02), TR)
    tmp.add((0, 1.43, .05), (.78, .04, .5), TR, mesh=RBOX)                         # collar / mantle edge
    tmp.add((0, 1.0, -.27), (.95, 1.3, .06), RB)                                    # back drape
    if chest > 0:   # his light, glowing in his chest
        tmp.add((0, 1.12, .27), (.16 * chest, .16 * chest, .06), '#FFF4C4', mesh=SPH, emis=1.4, fog=.2)
        tmp.add((0, 1.12, .26), (.28 * chest, .28 * chest, .04), '#FFD45A', mesh=SPH, emis=.6, fog=.2)
    for kk in ('l', 'r'):   # gloves
        if kk in o: tmp.addM(o[kk] @ Sc((.2, .22, .2)), '#FFFFFF' if not robe else RB, mesh=SPH)
    G = T(p) @ Rm(rotY(yaw)) @ Sc((k, k, k)); _xadd(b, tmp, G)
    return dict(head=G @ hd, l=G @ o['l'] if 'l' in o else None, r=G @ o['r'] if 'r' in o else None, G=G)
