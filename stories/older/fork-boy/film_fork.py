"""Fork Boy (28 Dec 2026): Coralhold, a town on the sea floor behind the Reef Wall. The Tide Stone ranks all three hundred nineteen-year-olds:
everyone gets a trident, rank 1 a golden one; Jake ranked dead last: RANK 300 and an orange fork, 'Fork Boy', kicked out to sleep on the seabed above the
trench where the Abyss Titan sleeps. Rival Dax Marlow (RANK 1, golden trident) blasts the gate open and kicks him out. Hidden sign: he twirls his fork and
a rock twists in half. Old Moss, the net mender: "Tridents push the sea, Jake. Forks twist it." P2 ranked at the very bottom / S4 the old forgotten way.
Props: props_fork.py (an edited copy of props_mag, installed as sys.modules['props_kazoo']). Beats: KAZOO + SLING + SKY + VOLT + ICE. E7 loop, E8b frame 0."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import zth as Z
import props_volt as PV
import props_sky as PS
import props_sling as PSL
import props_fork as PL
sys.modules['props_kazoo'] = PL
import props_ice as PI
import props_gh as G
import words_fork as WT
import story
from story import clamp, ease
Z.setup(WT, hl={'golden', 'trident.', 'fork.', 'trench', 'abyss', 'titan.', 'last', 'reef', 'wall.', 'tide', 'stone', 'three', 'hundred.', 'orange', 'dax', 'marlow,',
                'one,', 'blasted', 'kicked', 'crashed', 'chanted', 'fork', 'boy.', 'twirled', 'rock', 'twisted', 'half.', 'moss,', 'smiled.', 'rocks.', 'boulders.',
                'shipwreck.', 'green.', 'step.', 'snapped', 'toothpick.', 'cracked.', 'fist', 'emma', 'ran', 'sister...', 'whirlpool', 'mountain', 'swallowed',
                'spun', 'million', 'shells.', 'number', 'one.', 'stared', 'broken', 'tridents', 'push', 'sea.', 'forks', 'twist'})
Z.acol = lambda k=1.: (.95 * k, .45 * k, .06 * k)           # orange whirl light
Z.icol = lambda k=1.: (.20 * k, .80 * k, .85 * k)           # aqua Tide Stone light
SD = dict(Z.DAY, L=(.35, .9, .3), sun=(.82, .86, .84), amb=.70, sky=(.30, .62, .80), gnd=(.30, .40, .44), top=(.03, .20, .40), mid=(.08, .42, .60), hor=(.26, .66, .74), fog=(.14, .44, .56), fogd=150., hy=-.05)
SS = dict(SD, shc=(0, 0, -20))
SX = dict(SD, sun=(.46, .52, .66), amb=.56, top=(.04, .04, .14), mid=(.10, .14, .30), hor=(.22, .30, .44), fog=(.10, .16, .28), fogd=140., shc=(0, 0, -40), shr=36.)     # the titan arrives
SN = dict(story.NIGHT_EXT, amb=.78, sun=(.66, .86, 1.0), sky=(.30, .5, .7), gnd=(.20, .26, .32), top=(.01, .04, .12), mid=(.05, .14, .30), hor=(.16, .34, .48), fog=(.06, .14, .26), fogd=150., shc=Z.opt(0, 0, 8))
Z.configure(set=PL.sets_ice, symbol=PL.glacier_heart, symbol_top=PL.heart_top, title='FORK\nBOY', crowd_fn=G.acrowd, hero_fn=PL.jake,
            hero_tag=('0', PI.ZEROH), rival=PL.viktor, rival_name='DAX MARLOW', rival_tag=('1', PI.TOPH), rival_aura=0., rival_aura_col=PL.GOLD,
            rival_spark=PL.GOLD2, crowd_tags=False, crowd_tags_fn=lambda cam, sp, k=1., seed=0, h=.5: PI.btags_for(cam, sp, k, seed, h=h),
            tag_fn=PI.btag_, level_of=PI.blade_of, power=PL.PNK, mentor_tag=None, verdict_h=.42, rival_low_h=.42,
            day=SD, street=SS, night=SN, frost=SX, morn=SD, eve=SS, dusk=SS, monster_label='THE ABYSS TITAN', wall_sign='RANK 300? NO HOME!')
Z.emma = PL.emma
PI.ON[0] = True; Z.CFG.update(gift_col='#FF7A00', gift_size=.1, gate_fill=(.9, 1.0, 1.2), gate_light=(1.5, 1.1, .2))
def _aura(b, o, t, k=1., col=PL.PNK, r=.8):                 # motes only
    c = tuple(float(v_) for v_ in o['root'][:3, 3])
    for i in range(18):
        a = t * 2.6 + i * .393; v = (i * .29 + t * 1.1) % 2.6; b_ = .035 + .03 * k; b.add((c[0] + story.math.sin(a) * r, c[1] + .1 + v, c[2] + story.math.cos(a) * r), (b_, b_ * 1.8, b_), col if i % 2 else PL.PNK2, mesh=story.SPH, emis=.4, fog=.1)
Z.aura = _aura
def _eyes(b, o, k=1., col=PL.PNK2):
    if k <= 0: return
    for sx in (-1, 1):
        b.addM(o['head'] @ Z.T((sx * .075, .245, .245)) @ Z.Sc((.075, .085, .02)), PL.PNK, mesh=story.SPH, emis=.55 * k, fog=0.); b.addM(o['head'] @ Z.T((sx * .075, .245, .258)) @ Z.Sc((.045, .055, .012)), '#FFF0D8', mesh=story.SPH, emis=.9 * k, fog=0.)
Z.glow_eyes = _eyes
story.OUTRO_LEN = 2.0
S = WT.SIDE
PLAN = [
 ('s01', 0.,                        'volt_hook',     dict(dist=3.4, up=.4, side=-14)),
 ('s02', 'a fork',                  'icicle_close',  dict(cx=-.35)),
 ('s03', 'down in the',             'eater_tease',   {}),
 ('s03b', 'abyss titan',            'alt_cam',       dict(beat='eater_tease', push=.9, orbit=-.35, lift=.15)),
 ('s04', 'and whoever',             'eater_tease',   dict(view=1)),
 ('s04b', 'sleep outside',          'alt_cam',       dict(beat='eater_tease', view=1, push=.86, orbit=.45, lift=.2)),
 ('s05', 'on my tide',              'walk_up',       {}),
 ('s06', 'the tide stone',          'icicle_gift',   dict(cue='three hundred')),
 ('s07', 'all three',               'alt_cam',       dict(beat='icicle_gift', cue='three hundred', push=.95, orbit=.45, lift=.3)),
 ('s09', ('rank three', 0),         'blade_zero',    dict(cue=('rank three', 0), drip='one orange')),
 ('s08', 'one orange',              'icicle_close',  dict(snap=0., cx=-.35)),
 ('s10', 'dax marlow',              'kane_blast',    dict(cue='blasted', tag99=('rank one', 0))),
 ('s10b', 'blasted the gate',       'alt_cam',       dict(beat='kane_blast', cue='blasted', tag99=('rank one', 0), push=.98, orbit=-.3)),
 ('s11', 'and kicked',              'kane_shove',    dict(cue='kicked')),
 ('s12', ('side', 0),               'kane_say',      dict(text="RANK 300? GO\nEAT SOUP,", dur=S[0]['dur'] * .66)),
 ('s12b', S[0]['at'] + S[0]['dur'] * .66, 'alt_cam', dict(beat='kane_say', text="FORK BOY!", dur=S[0]['dur'] * .34, push=.74, orbit=.35, lift=-.45)),
 ('s13', 'the gate crashed',        'gate_slam',     dict(cue='crashed')),
 ('s14', 'and the whole wall',      'wall_watch',    dict(react='happy', laugh=.9)),
 ('s15', 'that night',              'buzz_sign',     dict(view=0, cue='twirled', hit='twisted')),
 ('s16', 'and a rock',              'buzz_sign',     dict(view=1, cue='twirled', hit='twisted')),
 ('s17', 'old moss',                'keeper_visit',  dict(label='OLD MOSS')),
 ('s17b', 'mender smiled',          'alt_cam',       dict(beat='keeper_visit', push=.8, orbit=.4)),
 ('s18', ('side', 1),               'keeper_visit',  dict(text="TRIDENTS PUSH\nTHE SEA, JAKE.", dur=S[1]['dur'] * .55, front=True)),
 ('s18b', S[1]['at'] + S[1]['dur'] * .55, 'alt_cam', dict(beat='keeper_visit', text="FORKS TWIST IT.", dur=S[1]['dur'] * .45, front=True, push=.95, orbit=.35)),
 ('s19', 'so i twirled',            'buzz_sign',     dict(view=0, cue=('twirled', 1), hit='rocks')),
 ('s20', 'rocks',                   'buzz_sign',     dict(view=1, size=1, cue=('twirled', 1), hit=('end', 'rocks'))),
 ('s21', 'boulders',                'buzz_sign',     dict(view=1, size=2, cue='boulders', hit=('end', 'boulders'))),
 ('s22', 'a whole shipwreck',       'buzz_sign',     dict(view=1, size=3, cue='a whole', hit='shipwreck')),
 ('s23', ('then the trench', 0),    'eater_hungry',  {}),
 ('s24', 'the abyss titan climbed', 'over_wall',     dict(cue='wall like')),
 ('s25', 'dax raised',              'viktor_charge', {}),
 ('s26', 'it snapped',              'sword_shatter', dict(cue='it snapped', shat='snapped')),
 ('s27', 'then every trident',      'swords_fail',   {}),
 ('s27b', 'the wall cracked',       'alt_cam',       dict(beat='swords_fail', push=.85, orbit=-.7)),
 ('s28', 'its fist',                'titan_fist',    dict(cue='emma stood')),
 ('s28b', 'right where emma',       'alt_cam',       dict(beat='titan_fist', cue='emma stood', push=1.15, orbit=-.12)),
 ('s29', 'dax ran',                 'titan_flee',    {}),
 ('s30', 'i jumped',                'alt_cam',       dict(beat='hero_front3', push=1.2, orbit=-.34)),
 ('s31', 'and twirled',             'alt_cam',       dict(beat='grip_icicle', cue='and twirled', push=1.7, orbit=-.35, lift=.1)),
 ('s32', 'an orange whirlpool',     'blade_rise',    dict(view=0, c1='whirlpool')),
 ('s34', 'swallowed it',            'one_swing',     dict(cue='swallowed')),
 ('s35', 'the titan spun',          'titan_crumble', dict(cue='spun')),
 ('s35b', 'a million shells',       'hero_close3',   {}),
 ('s36', ('side', 2),               'emma_gasp2',    dict(text='JAKE?! WITH\nA FORK?!', dur=S[2]['dur'])),
 ('s37', 'my rank',                 'blade_flip',    dict(cue='number')),
 ('s37c', 'to number one',          'alt_cam',       dict(beat='blade_flip', cue='number', push=1.0, orbit=-.3)),
 ('s38', 'dax stared',              'viktor_drop',   dict(cue='stared')),
 ('s39', 'moss was right',          'sven_nod',      {}),
 ('s39b', 'tridents push',          'hook_rhyme',    dict(dist=3.4, up=.4, side=-14)),
 ('s40', WT.CUT,                    'black',         {}),
 ('s41', WT.OUT,                    'outro',         {}),
]
Z.SUB_TEXT()
Z.build(PLAN)
Z.finish(WT.TOTAL)
_A = WT.at; _NB = (round([x['t0'] for x in story.SH if x['name'] == 's05'][0] * 30) / 30 - .001, _A('three hundred'))
_BIG = [(0., _A('down in the')), (_A('one orange'), _A('dax marlow'))]
def state(T_):
    PV.CS[0] = 1.15 if (T_ < _A('down in the') or T_ >= _A('tridents push')) else (1.3 if any(a <= T_ < b_ for a, b_ in _BIG) else 1.)
    PS.BROKE[0] = float(_A('the wall cracked') + .5 <= T_ < _A('my rank'))
    PI.TIME[0] = T_; PI.HOLD[0] = not (_NB[0] <= T_ < _NB[1])
    Z.CFG['rival_tag'] = ('2', PI.ICEH) if T_ >= _A('dax stared') else ('1', PI.TOPH)
    PV.LIGHTS[0] = 1.; PV.BELLY[0] = 0; PV.GROW[0] = 1.; PV.BOW[0] = 0.; PV.MOUTH[0] = 0.
_BRIGHT = {'s03', 's03b'}                                   # vidIQ: the stakes shot was too dark on a phone
def _bubbles(b, cam, T_):
    """underwater: small bubbles drifting up between the camera and the subject (every shot)"""
    e = story.np.array(cam['eye'], story.np.float32); g = story.np.array(cam['tgt'], story.np.float32); f = g - e; L = float(story.np.linalg.norm(f)) or 1.; f /= L
    r = story.np.cross(f, [0, 1, 0]); r /= (story.np.linalg.norm(r) or 1.)
    for i in range(14):
        a = (i * .618) % 1.; dd = 1.2 + (i * .37 % 1.) * max(1., L - .6); x = (a - .5) * 1.4 * dd * .9; v = (T_ * (.35 + .1 * (i % 3)) + i * .29) % 1.
        p = e + f * dd + r * (x + .05 * story.math.sin(T_ * 3 + i)); y = p[1] - .9 * dd * .6 + 1.8 * dd * .6 * v; s_ = .018 + .012 * (i % 3) + .004 * dd
        b.add((float(p[0]), float(y), float(p[2])), (s_, s_, s_), '#E8FCFF', mesh=story.SPH, emis=.35, fog=.2)
def _wrap(nm, f_):
    def g_(T_, u, d):
        state(T_); o = f_(T_, u, d)
        if isinstance(o, dict) and o.get('dyn') is not None and o.get('cam'): _bubbles(o['dyn'], o['cam'], T_)
        if nm in _BRIGHT and isinstance(o, dict) and 'env' in o:
            o['env'] = dict(o['env'], amb=1.05, sun=(1.0, 1.05, 1.2), top=(.08, .2, .36), mid=(.2, .4, .56), hor=(.46, .64, .72), lights=list(o['env'].get('lights', [])) + [(Z.opt(0, 9, 18), 30., (.9, .9, 1.3))])
        return o
    return g_
for _k, _f in list(story.FN.items()): story.FN[_k] = _wrap(_k, _f)
if __name__ == '__main__':
    if sys.argv[1] == 'measure':
        Z.measure(PLAN)
        print(' '.join(f"{s['name']}:{s['t0']:.1f}+{s['t1'] - s['t0']:.1f}" for s in story.SH))
    else: Z.run(sys.argv[1], sys.argv[2:])
