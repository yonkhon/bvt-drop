"""Candle Boy (22 Dec 2026): Voltara, a neon city behind a giant wall. Everyone gets lightning from the Storm Tower; Jake got a candle: VOLT 0. Outside the wall
lives the Night Eater; no lightning = you sleep out there with it. Rival Kane Rook (VOLT 99) shoves him out as the bait. Hidden sign: the Night Eater is scared of
his candle. Old Wick: "Lightning flashes once, Jake. A flame can grow." P1 the only one without it / S4 the old forgotten way. Props: props_volt.py, beats: VOLT + ICE."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import zth as Z
import props_volt as PV
import props_ice as PI
import props_gh as G
import words_volt as WT
import story
from story import clamp, ease
Z.setup(WT, hl={'lightning', 'candle', 'candle.', 'eater', 'outside', 'tower', 'boom', 'pfff', 'tiny', 'flame', 'zero', 'zero.', 'kane', 'ninety-nine', 'blasted', 'shoved', 'slammed', 'red', 'eyes', 'closer',
                'stopped', 'scared', 'emma', 'wick', 'breath', 'tall', 'shield', 'lamp', 'hungry', 'curb', 'bolt', 'swallowed', 'favorite', 'food', 'bigger', 'lights', 'ran', 'one', 'mouth', 'hundred',
                'throat', 'growing', 'lantern', 'million', 'sparks', 'home', 'max', 'roared', 'fizzle', 'grow', 'back'})
Z.acol = lambda k=1.: (2.1 * k, 1.15 * k, .4 * k)          # candle fire
Z.icol = lambda k=1.: (.75 * k, .6 * k, 1.3 * k)           # violet city light
VD = dict(Z.DAY, L=(.45, .75, .6), sun=(1.0, .86, .98), amb=.92, sky=(.78, .66, 1.0), gnd=(.4, .32, .56), top=(.34, .24, .82), mid=(.86, .46, .92), hor=(1.0, .72, .66), fog=(.72, .5, .86), fogd=210., hy=-.05)
VS = dict(VD, shc=(0, 0, -20))
VX = dict(VD, sun=(.8, .68, .95), amb=.84, top=(.2, .12, .5), mid=(.62, .3, .72), hor=(1.0, .5, .5), fog=(.52, .32, .66), fogd=230., shc=(0, 0, -40), shr=36.)     # crisis
VN = dict(story.NIGHT_EXT, amb=.88, sun=(.74, .7, 1.05), sky=(.46, .4, .86), gnd=(.24, .2, .42), top=(.08, .06, .3), mid=(.26, .17, .55), hor=(.62, .34, .72), fog=(.24, .17, .46), fogd=170., shc=Z.opt(0, 0, 8))
Z.configure(set=PV.sets_ice, symbol=PV.glacier_heart, symbol_top=PI.heart_top, title='CANDLE\nBOY', crowd_fn=G.acrowd, hero_fn=PV.jake,
            hero_tag=('0', PI.ZEROH), rival=PV.viktor, rival_name='KANE ROOK', rival_tag=('99', PI.TOPH), rival_aura=0., rival_aura_col='#9BFF2E',
            rival_spark='#D8FF8A', crowd_tags=False, crowd_tags_fn=lambda cam, sp, k=1., seed=0, h=.5: PI.btags_for(cam, sp, k, seed, h=h),
            tag_fn=PI.btag_, level_of=PI.blade_of, power=PV.FLM, mentor_tag=None, verdict_h=.42, rival_low_h=.42,
            day=VD, street=VS, night=VN, frost=VX, morn=VD, eve=VS, dusk=VS)
Z.emma = PV.emma
PI.ON[0] = True; Z.CFG.update(gift_col='#C9C4DA', gift_size=.09)
def _aura(b, o, t, k=1., col=PV.FLM, r=.8):                # motes only (no glowing ground disc)
    c = tuple(float(v_) for v_ in o['root'][:3, 3])
    for i in range(18):
        a = t * 2.6 + i * .393; v = (i * .29 + t * 1.1) % 2.6; b_ = .05 + .05 * k; b.add((c[0] + story.math.sin(a) * r, c[1] + .1 + v, c[2] + story.math.cos(a) * r), (b_, b_ * 1.8, b_), col if i % 2 else PV.FLM2, mesh=story.SPH, emis=.8, fog=.1)
Z.aura = _aura
story.OUTRO_LEN = 2.0
S = WT.SIDE
PLAN = [
 ('s01', 0.,                        'volt_hook',     {}),
 ('s02', 'a candle',                'icicle_close',  dict(cx=-.35)),
 ('s03', 'and outside our',         'eater_tease',   {}),
 ('s04', 'no lightning you',        'eater_tease',   dict(view=1)),
 ('s05', 'on my storm day',         'walk_up',       {}),
 ('s06', 'i put my',                'icicle_gift',   dict(cue='pfff')),
 ('s07', 'everyone waited',         'crowd_wait',    {}),
 ('s08', 'and pfff',                'alt_cam',       dict(beat='icicle_gift', cue='pfff', push=.62, orbit=-1.15)),
 ('s09', 'one tiny flame',          'icicle_close',  dict(snap=0., cx=-.35)),
 ('s10', 'volt zero',               'blade_zero',    dict(cue='zero', drip='zero')),
 ('s11', 'kane rook',               'kane_blast',    dict(cue='blasted', tag99='ninety-nine')),
 ('s12', 'and shoved me',           'kane_shove',    dict(cue='shoved')),
 ('s13', ('side', 0),               'kane_say',      dict(text="VOLT ZERO? CONGRATS,\nCANDLE BOY.", dur=2.95)),
 ('s13b', S[0]['at'] + 3.0,         'alt_cam',       dict(beat='kane_say', text="YOU'RE THE BAIT!", dur=S[0]['dur'] - 3.0, push=.74, orbit=.35, lift=-.45)),
 ('s14', 'the gate slammed',        'gate_slam',     dict(cue='slammed')),
 ('s15', 'the whole city watched',  'wall_watch',    {}),
 ('s16', 'that night',              'night_eyes',    dict(cue='opened')),
 ('s17', 'they came closer',        'night_eyes',    dict(view=1)),
 ('s18', 'then they saw',           'night_eyes',    dict(view=2)),
 ('s19', 'and they stopped',        'night_eyes',    dict(view=3)),
 ('s20', 'it was scared',           'night_eyes',    dict(view=4)),
 ('s21', "but the city didn't",     'wall_watch',    dict(react='happy', laugh=.8)),
 ('s22', 'they put me',             'gate_slam',     dict(cue='every night', label='NIGHT 2')),
 ('s23', 'my sister emma',          'gate_visit',    dict(label='EMMA')),
 ('s24', 'and old wick',            'gate_visit',    dict(who='wick', label='OLD WICK')),
 ('s25', 'whispered through',       'alt_cam',       dict(beat='gate_visit', who='wick', push=.72, orbit=-.35)),
 ('s26', ('side', 1),               'gate_visit',    dict(who='wick', text='LIGHTNING FLASHES ONCE, JAKE.\nA FLAME CAN GROW.', dur=S[1]['dur'])),
 ('s27', 'so i practiced',          'breath_train',  {}),
 ('s28', 'night ten',               'breath_train',  dict(mode='tall', cue='my flame grew', label='NIGHT 10')),
 ('s28b', 'as tall as',             'alt_cam',       dict(beat='breath_train', mode='tall', cue='my flame grew', push=1.05, orbit=-.9)),
 ('s29', 'night fifty',             'breath_train',  dict(mode='shield', cue='it wrapped', label='NIGHT 50')),
 ('s29b', 'like a shield',          'alt_cam',       dict(beat='breath_train', mode='shield', cue='it wrapped', push=.85, orbit=-.3)),
 ('s30', 'night one hundred',       'breath_train',  dict(mode='lamps', cue='every dead lamp', label='NIGHT 100')),
 ('s30b', 'every dead lamp',        'breath_train',  dict(mode='lamps', cue='every dead lamp')),
 ('s31', 'then the night eater',    'eater_hungry',  {}),
 ('s32', 'it stepped',              'over_wall',     dict(cue='wall like')),
 ('s33', 'like it was',             'titan_march',   dict(view=0, z0=-74., z1=-66.)),
 ('s34', 'kane threw',              'kane_throw',    dict(cue='right at its')),
 ('s35', 'and it opened',           'swallow',       dict(cue='and swallowed')),
 ('s36', 'and swallowed',           'alt_cam',       dict(beat='swallow', cue='and swallowed', push=.95, orbit=-.5)),
 ('s37', 'it was never',            'kane_shock',    {}),
 ('s38', 'lightning was its',       'eater_grin',    {}),
 ('s39', 'every bolt they',         'bolts_feed',    {}),
 ('s40', 'street by street',        'lights_out',    {}),
 ('s41', 'then it leaned',          'lean_emma',     dict(cue='right over emma')),
 ('s41b', 'right over emma',        'alt_cam',       dict(beat='lean_emma', cue='right over emma', push=.95, orbit=-.35)),
 ('s42', 'everyone ran',            'titan_flee',    {}),
 ('s43', 'i walked the',            'hero_walk2',    {}),
 ('s44', 'one guy',                 'hero_front3',   {}),
 ('s45', 'one candle',              'candle_insert', {}),
 ('s46', ('the night eater opened'), 'mouth_over',   dict(cue=('opened', 2))),
 ('s47', 'and i took',              'breath_in',     {}),
 ('s48', 'my flame shot',           'blade_rise',    dict(view=0, c1='shot')),
 ('s49', 'a hundred meters',        'blade_rise',    dict(view=1, c1='shot')),
 ('s50', 'then i aimed',            'fire_aim',      dict(cue='right down')),
 ('s51', 'it tried to',             'fire_struggle', {}),
 ('s52', "but you can't",           'fire_struggle', dict(view=1)),
 ('s53', 'that keeps growing',      'alt_cam',       dict(beat='fire_struggle', push=.8, orbit=-.5)),
 ('s54', 'it lit up',               'lantern_fill',  {}),
 ('s55', 'and burst into',          'eater_burst',   dict(cue='burst')),
 ('s56', 'every light it',          'lights_out',    dict(home=True)),
 ('s57', ('side', 2),               'emma_gasp2',    dict(text='JAKE?! YOU BEAT THE NIGHT EATER\nWITH A CANDLE?!', dur=S[2]['dur'])),
 ('s58', 'and the number',          'blade_flip',    dict(cue='max')),
 ('s59', 'you could hear',          'candle_insert', dict(calm=True)),
 ('s60', 'then the whole city',     'town_cheer2',   dict(cue='roared')),
 ('s60b', 'roared',                 'town_cheer2',   dict(cue='roared', view=1)),
 ('s61', 'kane tried',              'kane_fizzle',   dict(cue='fizzle')),
 ('s62', 'old wick was',            'sven_nod',      {}),
 ('s63', 'lightning flashes',       'hero_close3',   {}),
 ('s63b', 'a flame can',            'alt_cam',       dict(beat='hero_close3', push=.8, orbit=-.7)),
 ('s64', 'then far out',            'candle_sting',  {}),
 ('s65', 'the dark',                'candle_sting',  dict(view=1)),
 ('s66', 'something lit',           'candle_sting',  dict(view=2, cue='lit a candle')),
 ('s67', WT.CUT,                    'black',         {}),
 ('s68', WT.OUT,                    'outro',         {}),
]
PLAN = [(n, ('the dark', 1) if t == 'the dark' else t, b, k) for n, t, b, k in PLAN]
Z.SUB_TEXT()
Z.build(PLAN)
Z.finish(WT.TOTAL)
_A = WT.at; _NB = (round([x['t0'] for x in story.SH if x['name'] == 's05'][0] * 30) / 30 - .001, _A('pfff'))
T_OUT0, T_OUT1 = _A('street by street') - .1, WT.ate('lights went out') + .1; T_HOME = _A('every light it'); T_SW = _A('and swallowed'); T_FEED = _A('every bolt they'); T_LEAN = _A('then it leaned')
def state(T_):
    PV.CS[0] = 1.3 if T_ < WT.at('and outside our') or WT.at('one tiny flame') <= T_ < WT.at('kane rook') else 1.
    PI.TIME[0] = T_; PI.HOLD[0] = not (_NB[0] <= T_ < _NB[1])
    lk = 1. - clamp((T_ - T_OUT0) / (T_OUT1 - T_OUT0))
    if T_ >= T_HOME: lk = clamp((T_ - T_HOME) / 1.1)
    PV.LIGHTS[0] = lk; PV.BELLY[0] = 3 if T_ < T_SW + .6 else 9 + 9 * clamp((T_ - T_FEED) / 1.5); PV.GROW[0] = 1. + .06 * clamp((T_ - T_SW - .4) / .4) + .16 * ease((T_ - T_FEED) / 1.7)
    PV.BOW[0] = .12 + .5 * ease((T_ - T_LEAN) / .9); PV.MOUTH[0] = .35
    k = .35 + .65 * lk; Z.CFG['frost'] = dict(VX, amb=.72 + .12 * lk, mid=tuple(c * (.5 + .5 * lk) for c in VX['mid']), hor=tuple(c * (.55 + .45 * lk) for c in VX['hor'])) if T_ < T_HOME else VS
_street = {n for n, t, bt, kw in PLAN if Z.XPLACE.get(kw.get('beat', bt)) == 'street'}
def _wrap(nm, f_):
    def g_(T_, u, d):
        state(T_); o = f_(T_, u, d)
        if nm in _street and 'dyn' in o: PV.neon(o['dyn'], PV.LIGHTS[0], near=(o['cam']['eye'][2] + o['cam']['tgt'][2]) / 2)
        return o
    return g_
for _k, _f in list(story.FN.items()): story.FN[_k] = _wrap(_k, _f)
if __name__ == '__main__':
    if sys.argv[1] == 'measure':
        Z.measure(PLAN)
        print(' '.join(f"{s['name']}:{s['t0']:.1f}+{s['t1'] - s['t0']:.1f}" for s in story.SH))
    else: Z.run(sys.argv[1], sys.argv[2:])
