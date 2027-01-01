"""Adult (19-21) versions of the Blockville cast: longer legs/torso, slightly smaller head, adult outfits."""
import inspect, math, kit2
from eng2 import *
LEG, TH, HS = .98, .86, .9
src = inspect.getsource(kit2._char).replace('def char(', 'def _adult(')
for a, b_ in [('T((side*.18,.72,0))', 'T((side*.18,%g,0))' % LEG),
              ('T((0,-.36,0))@Sc((.355,.72,.355))', 'T((0,%g,0))@Sc((.34,%g,.34))' % (-LEG/2, LEG)),
              ('torso=root@T((0,.72,0))', 'torso=root@T((0,%g,0))' % LEG),
              ('T((0,.36,0))@Sc((.72,.72,.36))', 'T((0,%g,0))@Sc((.74,%g,.38))' % (TH/2, TH)),
              ('T((side*.54,.6,0))', 'T((side*.55,%g,0))' % (TH - .12)),
              ('T((0,-.22,0))@Sc((.355,.72,.355))', 'T((0,-.3,0))@Sc((.3,.86,.3))'),
              ('T((0,-.6,.0))', 'T((0,-.72,.0))'),
              ('T((0,.74,0))@Rm(rotY(hy))@Rm(rotX(hp))@Rm(rotZ(hr))', 'T((0,%g,0))@Rm(rotY(hy))@Rm(rotX(hp))@Rm(rotZ(hr))@Sc((%g,%g,%g))' % (TH + .02, HS, HS, HS))]:
    assert a in src, a; src = src.replace(a, b_)
g = dict(vars(kit2)); exec(src, g); _adult = g['_adult']
LOOKS = {
 'jake': dict(skin='#F2C9A0', hair='#2B1D16', hs='messy', top='#E7E2DA', top2='#3B3F4A', tpat='knitstripes', pants='#2A2F3A', ppat=None, sleeves='long'),
 'emma': dict(skin='#F2C9A0', hair='#C9461E', hs='pony', top='#1F2230', top2='#000000', tpat=None, pants='#1D1D22', ppat=None, sleeves='long', tie='#E8E2D6'),
 'ivy': dict(skin='#F4D2B4', hair='#3B2418', hs='bob', top='#F5C518', top2='#000000', tpat=None, pants='#3A4A6A', ppat=None, sleeves='long', tie='#FFD23F'),
 'man': dict(skin='#E2B48E', hair='#1A1A1E', hs='short', top='#1E1F24', top2='#000000', tpat=None, pants='#18191E', ppat=None, sleeves='long'),
 'mira': dict(skin='#F4D2B4', hair='#2A1C22', hs='long2', top='#EDE3D2', top2='#000000', tpat=None, pants='#2B2B33', ppat=None, sleeves='long', tie='#D8343C'),
}
def _coat(b, root, col, long=False, collar=None):
    t = root @ T((0, LEG, 0))
    for s in (-1, 1):   # open front panels + sides
        b.addM(t @ T((s * .25, TH/2 - (.18 if long else 0), .2)) @ Sc((.26, TH + (.36 if long else .02), .03)), col, mesh=RBOX)
        b.addM(t @ T((s * .385, TH/2 - (.18 if long else 0), 0)) @ Sc((.03, TH + (.36 if long else .02), .4)), col, mesh=RBOX)
    b.addM(t @ T((0, TH/2 - (.18 if long else 0), -.2)) @ Sc((.78, TH + (.36 if long else .02), .03)), col, mesh=RBOX)
    if collar: 
        for s in (-1, 1): b.addM(t @ T((s * .2, TH - .03, .19)) @ Rm(rotZ(s * .5)) @ Sc((.22, .14, .04)), collar, mesh=RBOX)
def bob_hair(b, hd, hc, clip=None):
    """chin-length bob with a straight fringe; clip = hair-clip colour (right side)"""
    b.addM(hd @ T((0, .43, -.02)) @ Sc((.54, .25, .54)), hc, mesh=SPH)
    b.addM(hd @ T((0, .24, -.07)) @ Sc((.54, .46, .5)), hc, mesh=CYL)
    for s_ in (-1, 1): b.addM(hd @ T((s_ * .235, .17, .05)) @ Sc((.11, .4, .3)), hc, mesh=RBOX)
    b.addM(hd @ T((0, .02, -.1)) @ Sc((.56, .14, .4)), hc, mesh=RBOX)
    b.addM(hd @ T((0, .405, .2)) @ Rm(rotX(-.25)) @ Sc((.46, .12, .1)), hc, mesh=RBOX)      # straight fringe above the eyes
    if clip: b.addM(hd @ T((.2, .36, .17)) @ Rm(rotZ(-.6)) @ Sc((.16, .05, .05)), clip, mesh=RBOX, emis=.15)
def raincoat(b, root, col, hood=None, open_=True):
    _coat(b, root, col, long=True, collar=col)
    t = root @ T((0, LEG, 0))
    for s in (-1, 1): b.addM(t @ T((s * .2, TH * .45, .215)) @ Sc((.08, .05, .02)), '#E8E2D6', mesh=SPH)   # toggles
    if hood: b.addM(t @ T((0, TH + .02, -.24)) @ Sc((.62, .22, .2)), hood, mesh=RBOX)
def person(b, pos, yaw, who, **kw):
    L = LOOKS[who]
    try:
        import story; story.CHAR_LOG.append((tuple(map(float, pos)), who, float(kw.get('sit', 0.)), float(kw.get('jump', 0.))))
    except Exception: pass
    o = _adult(b, pos, yaw, L, **kw); root = o['root']
    if L['hs'] == 'bob': bob_hair(b, o['head'], L['hair'], L.get('tie'))
    if who == 'jake':   # open dark-olive jacket over the striped tee
        _coat(b, root, '#3E4A3A', collar='#3E4A3A')
    elif who == 'emma': # long camel coat, black top
        _coat(b, root, '#B98A55', long=True, collar='#9C7242')
    elif who == 'mira': # cream knit + long red scarf + charcoal coat
        _coat(b, root, '#3A3A44', long=True, collar='#3A3A44')
        t = root @ T((0, LEG, 0))
        b.addM(t @ T((0, TH + .01, 0)) @ Sc((.5, .14, .42)), '#D8343C', mesh=RBOX)
        b.addM(t @ T((.12, TH - .3, .21)) @ Rm(rotZ(-.05)) @ Sc((.14, .55, .05)), '#D8343C', mesh=RBOX)
        b.addM(t @ T((.12, TH - .6, .215)) @ Sc((.15, .05, .06)), '#F2E6D8', mesh=RBOX)
    elif who == 'ivy':  # yellow raincoat over a white tee, yellow hair clip
        raincoat(b, root, '#F5C518', hood='#E0B010')
        t = root @ T((0, LEG, 0)); b.addM(t @ T((0, TH / 2 + .05, .19)) @ Sc((.26, TH - .1, .03)), '#F4F1EA', mesh=RBOX)   # white tee between the coat panels
    elif who == 'man':  # long black coat, dark scarf
        _coat(b, root, '#141418', long=True, collar='#26262C')
        t = root @ T((0, LEG, 0)); b.addM(t @ T((0, TH + .01, 0)) @ Sc((.5, .12, .42)), '#3A3A44', mesh=RBOX)
    return o
