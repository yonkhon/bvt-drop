"""Squeegee Boy (29 Dec 2026): Glassport, a city of glass towers behind the Glass Wall. At nineteen the Glass Tower gives everyone a laser sword; Jake got
LIGHT 0 and one yellow squeegee and the lowest job: washing the OUTSIDE of the wall, out in the smog where the Smog Titan lives. Rival Zane Voltz (LIGHT 99,
red laser sword) slices the gate open and throws him out with a bucket. Hidden sign: he wipes the smog off the glass and a whole smog cloud vanishes.
Old Pearl, the last window washer: "Swords cut smog, Jake. Squeegees clean it." P5 the lowest job / S3 the lowest job taught him the one skill.
Props: props_wipe.py (an edited copy of props_fork, installed as sys.modules['props_kazoo']). Beats: KAZOO + SLING + SKY + VOLT + ICE. E7 loop, E8b frame 0,
E11 length (85-100 s final) with a longer training and a 4-shot hero moment."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import zth as Z
import props_volt as PV
import props_sky as PS
import props_sling as PSL
import props_wipe as PL
sys.modules['props_kazoo'] = PL
import props_ice as PI
import props_gh as G
import words_wipe as WT
import story
from story import clamp, ease
Z.setup(WT, hl={'laser', 'sword.', 'squeegee.', 'smog', 'titan.', 'outside', 'wall.', 'glass', 'tower', 'two', 'hundred', 'zero.', 'yellow', 'zane', 'voltz,',
                'ninety-nine,', 'sliced', 'threw', 'bucket.', 'slammed', 'yelled', 'squeegee', 'boy.', 'wiped', 'cloud', 'vanished.', 'pearl,', 'grinned.', 'washed',
                'ten', 'thousand', 'windows.', 'stroke', 'anything.', 'grew.', 'cloud.', 'storm.', 'mountain.', 'black.', 'rose', 'stepped', 'red', 'through...',
                'closed', 'flickered', 'fist', 'emma.', 'ran.', 'sister...', 'raised', 'stroke.', 'green', 'wipe', 'sky.', 'million', 'sparkles...', 'sun', 'max.',
                'stared', 'dead', 'swords', 'cut', 'squeegees', 'clean'})
Z.acol = lambda k=1.: (.42 * k, .95 * k, .08 * k)           # lime wipe light
Z.icol = lambda k=1.: (.90 * k, .25 * k, .70 * k)           # pink Glass Tower light
SD = dict(Z.DAY, L=(.35, .9, .3), sun=(.98, .95, .92), amb=.68, sky=(.52, .58, .86), gnd=(.40, .40, .48), top=(.18, .30, .72), mid=(.42, .52, .88), hor=(.78, .74, .90), fog=(.66, .66, .82), fogd=200., hy=-.05)
SS = dict(SD, shc=(0, 0, -20))
SX = dict(SD, sun=(.62, .52, .44), amb=.58, top=(.10, .07, .06), mid=(.28, .21, .17), hor=(.50, .40, .32), fog=(.36, .29, .23), fogd=120., shc=(0, 0, -40), shr=36.)     # the titan arrives
SN = dict(story.NIGHT_EXT, amb=.80, sun=(.80, .76, 1.0), sky=(.40, .36, .55), gnd=(.26, .24, .28), top=(.04, .03, .10), mid=(.14, .10, .22), hor=(.38, .28, .32), fog=(.26, .20, .22), fogd=150., shc=Z.opt(0, 0, 8))
Z.configure(set=PL.sets_ice, symbol=PL.glacier_heart, symbol_top=PL.heart_top, title='SQUEEGEE\nBOY', crowd_fn=G.acrowd, hero_fn=PL.jake,
            hero_tag=('0', PI.ZEROH), rival=PL.viktor, rival_name='ZANE VOLTZ', rival_tag=('99', PI.TOPH), rival_aura=0., rival_aura_col=PL.GOLD,
            rival_spark=PL.GOLD2, crowd_tags=False, crowd_tags_fn=lambda cam, sp, k=1., seed=0, h=.5: PI.btags_for(cam, sp, k, seed, h=h),
            tag_fn=PI.btag_, level_of=PI.blade_of, power=PL.PNK, mentor_tag=None, verdict_h=.42, rival_low_h=.42,
            day=SD, street=SS, night=SN, frost=SX, morn=SD, eve=SS, dusk=SS, monster_label='THE SMOG TITAN', wall_sign='LIGHT 0? WASH THE WALL!')
Z.emma = PL.emma
PI.ON[0] = True; Z.CFG.update(gift_col='#FFD000', gift_size=.1, gate_fill=(1.2, .9, 1.0), gate_light=(1.5, .2, .25))
def _aura(b, o, t, k=1., col=PL.PNK, r=.8):                 # motes only
    c = tuple(float(v_) for v_ in o['root'][:3, 3])
    for i in range(18):
        a = t * 2.6 + i * .393; v = (i * .29 + t * 1.1) % 2.6; b_ = .035 + .03 * k; b.add((c[0] + story.math.sin(a) * r, c[1] + .1 + v, c[2] + story.math.cos(a) * r), (b_, b_ * 1.8, b_), col if i % 2 else '#FFFFFF', mesh=story.SPH, emis=.4, fog=.1)
Z.aura = _aura
def _eyes(b, o, k=1., col=PL.PNK2):
    if k <= 0: return
    for sx in (-1, 1):
        b.addM(o['head'] @ Z.T((sx * .075, .245, .245)) @ Z.Sc((.075, .085, .02)), PL.PNK, mesh=story.SPH, emis=.55 * k, fog=0.); b.addM(o['head'] @ Z.T((sx * .075, .245, .258)) @ Z.Sc((.045, .055, .012)), '#F4FFE0', mesh=story.SPH, emis=.9 * k, fog=0.)
Z.glow_eyes = _eyes
story.OUTRO_LEN = 2.0
S = WT.SIDE
PLAN = [
 ('s01', 0.,                        'volt_hook',     dict(dist=3.4, up=.4, side=-14)),
 ('s02', 'a squeegee',              'icicle_close',  dict(cx=-.35)),
 ('s03', 'out in the',              'eater_tease',   {}),
 ('s03b', 'smog titan',             'alt_cam',       dict(beat='eater_tease', push=.9, orbit=-.35, lift=.15)),
 ('s04', 'and whoever',             'eater_tease',   dict(view=1)),
 ('s04b', 'wash the outside',       'alt_cam',       dict(beat='eater_tease', view=1, push=.86, orbit=.45, lift=.2)),
 ('s05', 'on my light',             'walk_up',       {}),
 ('s06', 'the glass tower',         'icicle_gift',   dict(cue='two hundred')),
 ('s07', 'all two',                 'alt_cam',       dict(beat='icicle_gift', cue='two hundred', push=.95, orbit=.45, lift=.3)),
 ('s09', ('light zero', 0),         'blade_zero',    dict(cue=('light zero', 0), drip='one yellow')),
 ('s08', 'one yellow',              'icicle_close',  dict(snap=0., cx=-.35)),
 ('s10', 'zane voltz',              'kane_blast',    dict(cue='sliced', tag99=('light ninety-nine', 0))),
 ('s10b', 'sliced the gate',        'alt_cam',       dict(beat='kane_blast', cue='sliced', tag99=('light ninety-nine', 0), push=.98, orbit=-.3)),
 ('s11', 'and threw',               'kane_shove',    dict(cue='threw')),
 ('s12', ('side', 0),               'kane_say',      dict(text="LIGHT ZERO? GO\nWASH THE SMOG,", dur=S[0]['dur'] * .66)),
 ('s12b', S[0]['at'] + S[0]['dur'] * .66, 'alt_cam', dict(beat='kane_say', text="SQUEEGEE BOY!", dur=S[0]['dur'] * .34, push=.74, orbit=.35, lift=-.45)),
 ('s13', 'the gate slammed',        'gate_slam',     dict(cue='slammed')),
 ('s14', 'and the whole wall',      'wall_watch',    dict(react='happy', laugh=.9)),
 ('s15', 'out there',               'buzz_sign',     dict(view=0, cue='wiped', hit='vanished')),
 ('s15b', 'i wiped the smog',       'alt_cam',       dict(beat='buzz_sign', view=0, cue='wiped', hit='vanished', push=1.12, orbit=.35)),
 ('s16', 'and a whole',             'buzz_sign',     dict(view=1, cue='wiped', hit='vanished')),
 ('s17', 'old pearl',               'keeper_visit',  dict(label='OLD PEARL')),
 ('s17b', 'washer grinned',         'alt_cam',       dict(beat='keeper_visit', push=.8, orbit=.4)),
 ('s18', ('side', 1),               'keeper_visit',  dict(text="SWORDS CUT\nSMOG, JAKE.", dur=S[1]['dur'] * .5, front=True)),
 ('s18b', S[1]['at'] + S[1]['dur'] * .5, 'alt_cam',  dict(beat='keeper_visit', text="SQUEEGEES\nCLEAN IT.", dur=S[1]['dur'] * .5, front=True, push=.95, orbit=.35)),
 ('s19', 'so i washed',             'buzz_sign',     dict(view=0, cue='washed', hit='windows')),
 ('s19b', 'ten thousand',           'alt_cam',       dict(beat='buzz_sign', view=0, cue='washed', hit='windows', push=.9, orbit=.4)),
 ('s19c', 'one clean stroke',       'buzz_sign',     dict(view=1, size=1, cue='stroke', hit='each')),
 ('s20', 'and it taught',           'icicle_close',  dict(cx=.35)),
 ('s20b', 'one stroke can',         'alt_cam',       dict(beat='buzz_sign', view=0, cue=('one stroke can', 0), hit='anything', push=1.1, orbit=-.3)),
 ('s21', 'my wipe grew',            'buzz_sign',     dict(view=0, cue='grew', hit='a smog cloud')),
 ('s22', 'a smog cloud',            'buzz_sign',     dict(view=1, size=1, cue='a smog cloud', hit=('end', 'a smog cloud'))),
 ('s22b', 'a smog storm',           'buzz_sign',     dict(view=1, size=2, cue='a smog storm', hit=('end', 'a smog storm'))),
 ('s22c', ('a whole smog', 1),      'buzz_sign',     dict(view=1, size=3, cue=('a whole smog', 1), hit='mountain')),
 ('s23', ('then the sky', 0),       'eater_hungry',  {}),
 ('s24', 'the smog titan rose',     'over_wall',     dict(cue='stepped over')),
 ('s24b', 'and stepped over',       'alt_cam',       dict(beat='over_wall', cue='stepped over', push=.9, orbit=.4, lift=.2)),
 ('s25', 'zane swung',              'viktor_charge', {}),
 ('s26', 'it went straight',        'sword_shatter', dict(cue='it went', shat='closed')),
 ('s26b', 'and the smog closed',    'alt_cam',       dict(beat='sword_shatter', cue='it went', shat='closed', push=1.1, orbit=-.4)),
 ('s27', ('then every sword', 0),   'swords_fail',   {}),
 ('s27b', 'flickered out',          'alt_cam',       dict(beat='swords_fail', push=.85, orbit=-.7)),
 ('s28', 'its fist',                'titan_fist',    dict(cue='right over')),
 ('s28b', 'right over emma',        'alt_cam',       dict(beat='titan_fist', cue='right over', push=1.15, orbit=-.12)),
 ('s29', 'zane ran',                'titan_flee',    {}),
 ('s30', 'i stepped',               'alt_cam',       dict(beat='hero_front3', push=1.2, orbit=-.34)),
 ('s31', 'and raised',              'alt_cam',       dict(beat='grip_icicle', cue='and raised', push=1.7, orbit=-.35, lift=.1)),
 ('s32', ('one stroke', 1),         'blade_rise',    dict(view=0, c1=('one stroke', 1))),
 ('s33b', 'as wide as',             'blade_rise',    dict(view=1, c1=('one stroke', 1))),
 ('s34', 'the titan wiped',         'one_swing',     dict(cue='wiped away')),
 ('s35', 'into a million',          'titan_crumble', dict(cue='a million')),
 ('s35b', 'and the sun',            'hero_close3',   {}),
 ('s36', ('side', 2),               'emma_gasp2',    dict(text='JAKE?! WITH A\nSQUEEGEE?!', dur=S[2]['dur'])),
 ('s37', 'my light went',           'blade_flip',    dict(cue='to max')),
 ('s37c', 'to max',                 'alt_cam',       dict(beat='blade_flip', cue='to max', push=1.0, orbit=-.3)),
 ('s38', 'zane just stared',        'viktor_drop',   dict(cue='stared')),
 ('s39b', 'pearl was right',        'hook_rhyme',    dict(dist=3.4, up=.4, side=-14)),
 ('s40', WT.CUT,                    'black',         {}),
 ('s41', WT.OUT,                    'outro',         {}),
]
Z.SUB_TEXT()
Z.build(PLAN)
Z.finish(WT.TOTAL)
_A = WT.at; _NB = (round([x['t0'] for x in story.SH if x['name'] == 's05'][0] * 30) / 30 - .001, _A('two hundred'))
_BIG = [(0., _A('out in the')), (_A('one yellow'), _A('zane voltz'))]
def state(T_):
    PV.CS[0] = 1.15 if (T_ < _A('out in the') or T_ >= _A('pearl was right')) else (1.3 if any(a <= T_ < b_ for a, b_ in _BIG) else 1.)
    PS.BROKE[0] = float(_A('flickered out') + .5 <= T_ < _A('my light went'))
    PI.TIME[0] = T_; PI.HOLD[0] = not (_NB[0] <= T_ < _NB[1])
    Z.CFG['rival_tag'] = ('2', PI.ICEH) if T_ >= _A('zane just stared') else ('99', PI.TOPH)
    PV.LIGHTS[0] = 1.; PV.BELLY[0] = 0; PV.GROW[0] = 1.; PV.BOW[0] = 0.; PV.MOUTH[0] = 0.
_BRIGHT = {'s03', 's03b'}                                   # the stakes shot reads too dark on a phone otherwise
def _wrap(nm, f_):
    def g_(T_, u, d):
        state(T_); o = f_(T_, u, d)
        if nm in _BRIGHT and isinstance(o, dict) and 'env' in o:
            o['env'] = dict(o['env'], amb=1.05, sun=(1.0, 1.0, 1.1), top=(.12, .14, .30), mid=(.30, .30, .46), hor=(.56, .50, .58), lights=list(o['env'].get('lights', [])) + [(Z.opt(0, 9, 18), 30., (1.0, .9, 1.2))])
        return o
    return g_
for _k, _f in list(story.FN.items()): story.FN[_k] = _wrap(_k, _f)
if __name__ == '__main__':
    if sys.argv[1] == 'measure':
        Z.measure(PLAN)
        print(' '.join(f"{s['name']}:{s['t0']:.1f}+{s['t1'] - s['t0']:.1f}" for s in story.SH))
    else: Z.run(sys.argv[1], sys.argv[2:])
