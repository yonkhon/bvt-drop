"""Kazoo Boy (26 Dec 2026): Shellport, a harbour town on a jade-green reef behind a giant sea wall. Everyone gets a war horn from the Great Shell; Jake got a
hot-pink kazoo: HORN 0, 'Kazoo Boy', thrown out to sleep on the black rocks outside the sea wall, where the Sea Titan climbs out every hundred years.
Rival Brock Hale (HORN 99, golden horn) blasts the gate open and throws him out. Hidden sign: he buzzes at a rock and it splits in half. Old Pearl, the
lighthouse keeper: "Loud isn't strong, Jake. Sharp is." P1 the only one without it / S1 the useless thing is secretly the strongest.
Props: props_kazoo.py (re-skins props_sling -> props_sky -> props_volt -> props_ice). Beats: KAZOO + SLING + SKY + VOLT + ICE. E7 loop ending (hook_rhyme)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import zth as Z
import props_volt as PV
import props_sky as PS
import props_sling as PSL
import props_kazoo as PL
import props_ice as PI
import props_gh as G
import words_kazoo as WT
import story
from story import clamp, ease
Z.setup(WT, hl={'horn', 'horn.', 'kazoo', 'kazoo.', 'titan', 'ocean', 'outside', 'wall', 'shell', 'bzzzt', 'pink', 'zero', 'zero.', 'brock', 'ninety-nine', 'blasted',
                'threw', 'slammed', 'laughed', 'rock', 'split', 'half', 'pearl', 'smiled', 'buzzed', 'rocks', 'boulders', 'cliff', 'stepped', 'puddle', 'golden',
                'cracked', 'fist', 'emma', 'ran', 'stood', 'wave', 'ship', 'burst', 'million', 'shells', 'flipped', 'max', 'stared', 'loud', 'sharp'})
Z.acol = lambda k=1.: (.85 * k, .16 * k, .48 * k)           # pink buzz light
Z.icol = lambda k=1.: (.22 * k, .55 * k, .75 * k)           # sky-blue Great Shell light
SD = dict(Z.DAY, L=(.45, .8, .5), sun=(.78, .74, .70), amb=.64, sky=(.55, .78, .9), gnd=(.32, .46, .42), top=(.22, .52, .74), mid=(.45, .74, .82), hor=(.80, .92, .86), fog=(.42, .62, .62), fogd=220., hy=-.05)
SS = dict(SD, shc=(0, 0, -20))
SX = dict(SD, sun=(.60, .62, .66), amb=.56, top=(.10, .16, .24), mid=(.24, .34, .42), hor=(.50, .56, .56), fog=(.30, .38, .42), fogd=200., shc=(0, 0, -40), shr=36.)     # the titan arrives (storm)
SN = dict(story.NIGHT_EXT, amb=.76, sun=(.74, .86, 1.0), sky=(.42, .6, .8), gnd=(.24, .34, .34), top=(.02, .08, .16), mid=(.08, .22, .34), hor=(.30, .48, .56), fog=(.14, .26, .32), fogd=170., shc=Z.opt(0, 0, 8))
Z.configure(set=PL.sets_ice, symbol=PL.glacier_heart, symbol_top=PL.heart_top, title='KAZOO\nBOY', crowd_fn=G.acrowd, hero_fn=PL.jake,
            hero_tag=('0', PI.ZEROH), rival=PL.viktor, rival_name='BROCK HALE', rival_tag=('99', PI.TOPH), rival_aura=0., rival_aura_col=PL.GOLD,
            rival_spark=PL.GOLD2, crowd_tags=False, crowd_tags_fn=lambda cam, sp, k=1., seed=0, h=.5: PI.btags_for(cam, sp, k, seed, h=h),
            tag_fn=PI.btag_, level_of=PI.blade_of, power=PL.PNK, mentor_tag=None, verdict_h=.42, rival_low_h=.42,
            day=SD, street=SS, night=SN, frost=SX, morn=SD, eve=SS, dusk=SS, monster_label='THE SEA TITAN', wall_sign='NO HORN? NO HOME!')
Z.emma = PL.emma
PI.ON[0] = True; Z.CFG.update(gift_col='#FF4AAA', gift_size=.1, gate_fill=(.9, 1.0, 1.2), gate_light=(1.5, 1.1, .2))
def _aura(b, o, t, k=1., col=PL.PNK, r=.8):                 # motes only
    c = tuple(float(v_) for v_ in o['root'][:3, 3])
    for i in range(18):
        a = t * 2.6 + i * .393; v = (i * .29 + t * 1.1) % 2.6; b_ = .035 + .03 * k; b.add((c[0] + story.math.sin(a) * r, c[1] + .1 + v, c[2] + story.math.cos(a) * r), (b_, b_ * 1.8, b_), col if i % 2 else PL.PNK2, mesh=story.SPH, emis=.4, fog=.1)
Z.aura = _aura
def _eyes(b, o, k=1., col=PL.PNK2):
    if k <= 0: return
    for sx in (-1, 1):
        b.addM(o['head'] @ Z.T((sx * .075, .245, .245)) @ Z.Sc((.075, .085, .02)), PL.PNK, mesh=story.SPH, emis=.55 * k, fog=0.); b.addM(o['head'] @ Z.T((sx * .075, .245, .258)) @ Z.Sc((.045, .055, .012)), '#FFE8F4', mesh=story.SPH, emis=.9 * k, fog=0.)
Z.glow_eyes = _eyes
story.OUTRO_LEN = 2.0
S = WT.SIDE
PLAN = [
 ('s01', 0.,                        'volt_hook',     {}),
 ('s02', 'a kazoo',                 'icicle_close',  dict(cx=-.35)),
 ('s03', 'every hundred',           'eater_tease',   {}),
 ('s03b', 'titan climbs',           'alt_cam',       dict(beat='eater_tease', push=.9, orbit=-.35, lift=.15)),
 ('s04', 'and anyone without',      'eater_tease',   dict(view=1)),
 ('s04b', 'outside the sea',        'alt_cam',       dict(beat='eater_tease', view=1, push=.86, orbit=.45, lift=.2)),
 ('s05', 'on my horn day',          'walk_up',       {}),
 ('s06', 'i touched',               'icicle_gift',   dict(cue='bzzzt')),
 ('s07', 'and bzzzt',               'alt_cam',       dict(beat='icicle_gift', cue='bzzzt', push=.9, orbit=.9, lift=.4)),
 ('s08', 'one pink kazoo',          'icicle_close',  dict(snap=0., cx=-.35)),
 ('s09', ('horn zero', 0),          'blade_zero',    dict(cue=('zero', 0), drip=('zero', 0))),
 ('s10', 'brock hale',              'kane_blast',    dict(cue='blasted', tag99='ninety-nine')),
 ('s10b', 'blasted the gate',       'alt_cam',       dict(beat='kane_blast', cue='blasted', tag99='ninety-nine', push=.98, orbit=-.3)),
 ('s11', 'and threw me',            'kane_shove',    dict(cue='threw')),
 ('s12', ('side', 0),               'kane_say',      dict(text="HORN ZERO? GO BUZZ\nAT THE CRABS,", dur=S[0]['dur'] * .7)),
 ('s12b', S[0]['at'] + S[0]['dur'] * .7, 'alt_cam',  dict(beat='kane_say', text="KAZOO BOY!", dur=S[0]['dur'] * .3, push=.74, orbit=.35, lift=-.45)),
 ('s13', 'the gate slammed',        'gate_slam',     dict(cue='slammed')),
 ('s14', 'the whole wall',          'wall_watch',    dict(react='happy', laugh=.9)),
 ('s15', 'that night',              'buzz_sign',     dict(view=0, cue='buzzed', hit='split')),
 ('s16', 'it split',                'buzz_sign',     dict(view=1, cue='buzzed', hit='split')),
 ('s17', 'old pearl',               'keeper_visit',  dict(label='OLD PEARL')),
 ('s17b', 'just smiled',            'alt_cam',       dict(beat='keeper_visit', push=.8, orbit=.4)),
 ('s18', ('side', 1),               'keeper_visit',  dict(text="LOUD ISN'T\nSTRONG, JAKE.", dur=S[1]['dur'] * .62)),
 ('s18b', S[1]['at'] + S[1]['dur'] * .62, 'alt_cam', dict(beat='keeper_visit', text="SHARP IS.", dur=S[1]['dur'] * .38, push=.8, orbit=-.35)),
 ('s19', 'so i buzzed',             'buzz_sign',     dict(view=0, cue=('buzzed', 1), hit='rocks')),
 ('s20', 'rocks',                   'buzz_sign',     dict(view=1, size=1, cue=('buzzed', 1), hit=('end', 'rocks'))),
 ('s21', 'boulders',                'buzz_sign',     dict(view=1, size=2, cue='boulders', hit=('end', 'boulders'))),
 ('s22', 'a whole cliff',           'buzz_sign',     dict(view=1, size=3, cue='a whole', hit='cliff')),
 ('s23', ('then the sea', 0),       'eater_hungry',  {}),
 ('s24', 'it stepped',              'over_wall',     dict(cue='wall like')),
 ('s25', 'brock blew',              'viktor_charge', {}),
 ('s26', 'golden horn',             'sword_shatter', dict(cue='golden horn', shat=('cracked', 0))),
 ('s27', 'every horn in',           'swords_fail',   {}),
 ('s27b', 'shellport cracked',      'alt_cam',       dict(beat='swords_fail', push=.85, orbit=-.7)),
 ('s28', 'then it raised',          'titan_fist',    dict(cue='right over emma')),
 ('s28b', 'right over emma',        'alt_cam',       dict(beat='titan_fist', cue='right over emma', push=1.15, orbit=-.12)),
 ('s29', 'everyone ran',            'titan_flee',    {}),
 ('s30', 'i stood',                 'alt_cam',       dict(beat='hero_front3', push=1.2, orbit=-.34)),
 ('s31', 'and buzzed',              'alt_cam',       dict(beat='grip_icicle', cue=('buzzed', 2), push=1.7, orbit=-.35, lift=.1)),
 ('s32', 'a pink wave',             'blade_rise',    dict(view=0, c1='wave')),
 ('s34', 'hit it',                  'one_swing',     dict(cue='hit')),
 ('s35', 'and the titan burst',     'titan_crumble', dict(cue='burst')),
 ('s35b', 'a million shells',       'hero_close3',   {}),
 ('s36', ('side', 2),               'emma_gasp2',    dict(text='JAKE?! WITH\nA KAZOO?!', dur=S[2]['dur'])),
 ('s37', 'my horn sign',            'blade_flip',    dict(cue='max')),
 ('s37b', 'flipped',                'alt_cam',       dict(beat='blade_flip', cue='max', push=.82, orbit=.42)),
 ('s37c', 'to max',                 'alt_cam',       dict(beat='blade_flip', cue='max', push=1.0, orbit=-.3)),
 ('s38', 'brock just stared',       'viktor_drop',   dict(cue='stared')),
 ('s39', 'pearl was right',         'sven_nod',      {}),
 ('s39b', "loud isn't strong",      'hook_rhyme',    {}),
 ('s40', WT.CUT,                    'black',         {}),
 ('s41', WT.OUT,                    'outro',         {}),
]
Z.SUB_TEXT()
Z.build(PLAN)
Z.finish(WT.TOTAL)
_A = WT.at; _NB = (round([x['t0'] for x in story.SH if x['name'] == 's05'][0] * 30) / 30 - .001, _A('bzzzt'))
_BIG = [(0., _A('every hundred')), (_A('one pink kazoo'), _A('brock hale'))]
def state(T_):
    PV.CS[0] = 1.25 if any(a <= T_ < b_ for a, b_ in _BIG) else 1.
    PS.BROKE[0] = float(_A('shellport cracked') + .5 <= T_ < _A('my horn sign'))
    PI.TIME[0] = T_; PI.HOLD[0] = not (_NB[0] <= T_ < _NB[1])
    PV.LIGHTS[0] = 1.; PV.BELLY[0] = 0; PV.GROW[0] = 1.; PV.BOW[0] = 0.; PV.MOUTH[0] = 0.
_BRIGHT = {'s03', 's03b'}                                   # vidIQ: the stakes shot was too dark on a phone
def _wrap(nm, f_):
    def g_(T_, u, d):
        state(T_); o = f_(T_, u, d)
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
