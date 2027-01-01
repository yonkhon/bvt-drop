"""Fridge Boy (27 Dec 2026): Ironhaven, a steel scrapyard town behind a riveted iron wall. Everyone gets a giant magnet from the Iron Star; Jake got a tiny
red fridge magnet: PULL 0, 'Fridge Boy', thrown out to sleep in the scrapyard outside the wall, where the Iron Titan wakes every hundred years.
Rival Rex Calder (PULL 99, chrome magnet) rips the gate open and throws him out. Hidden sign: his magnet can't lift a paperclip, but a scrap car folds in
half. Old Gus, the scrapyard keeper: "Paperclips can't feel it, Jake. Giants can." P3 the useless power / S5 too big to measure.
Props: props_mag.py (a re-skin copy of props_kazoo, installed as sys.modules['props_kazoo']). Beats: KAZOO + SLING + SKY + VOLT + ICE. E7 loop ending."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import zth as Z
import props_volt as PV
import props_sky as PS
import props_sling as PSL
import props_mag as PL
sys.modules['props_kazoo'] = PL
import props_ice as PI
import props_gh as G
import words_mag as WT
import story
from story import clamp, ease
Z.setup(WT, hl={'giant', 'magnet', 'magnet.', 'fridge', 'titan', 'scrapyard', 'outside', 'wall', 'star', 'plink', 'red', 'zero', 'zero.', 'rex', 'ninety-nine', 'ripped',
                'threw', 'clanged', 'chanted', 'paperclip', 'folded', 'half', 'gus', 'laugh', 'pulled', 'cars', 'trucks', 'ship', 'stepped', 'fence', 'chrome',
                'snapped', 'fist', 'emma', 'ran', 'sister', 'wave', 'tower', 'apart', 'million', 'bolts', 'max', 'stared', 'empty', 'paperclips', 'giants'})
Z.acol = lambda k=1.: (.92 * k, .14 * k, .10 * k)           # red pull light
Z.icol = lambda k=1.: (.45 * k, .30 * k, .85 * k)           # violet Iron Star light
SD = dict(Z.DAY, L=(.45, .8, .5), sun=(.78, .74, .70), amb=.64, sky=(.58, .70, .92), gnd=(.40, .42, .48), top=(.24, .44, .82), mid=(.50, .66, .90), hor=(.86, .89, .96), fog=(.52, .58, .70), fogd=220., hy=-.05)
SS = dict(SD, shc=(0, 0, -20))
SX = dict(SD, sun=(.60, .62, .66), amb=.56, top=(.12, .12, .22), mid=(.28, .28, .42), hor=(.52, .50, .60), fog=(.32, .32, .44), fogd=200., shc=(0, 0, -40), shr=36.)     # the titan arrives (storm)
SN = dict(story.NIGHT_EXT, amb=.76, sun=(.74, .86, 1.0), sky=(.42, .6, .8), gnd=(.28, .30, .36), top=(.03, .05, .16), mid=(.12, .16, .36), hor=(.36, .40, .58), fog=(.16, .18, .32), fogd=170., shc=Z.opt(0, 0, 8))
Z.configure(set=PL.sets_ice, symbol=PL.glacier_heart, symbol_top=PL.heart_top, title='FRIDGE\nBOY', crowd_fn=G.acrowd, hero_fn=PL.jake,
            hero_tag=('0', PI.ZEROH), rival=PL.viktor, rival_name='REX CALDER', rival_tag=('99', PI.TOPH), rival_aura=0., rival_aura_col=PL.GOLD,
            rival_spark=PL.GOLD2, crowd_tags=False, crowd_tags_fn=lambda cam, sp, k=1., seed=0, h=.5: PI.btags_for(cam, sp, k, seed, h=h),
            tag_fn=PI.btag_, level_of=PI.blade_of, power=PL.PNK, mentor_tag=None, verdict_h=.42, rival_low_h=.42,
            day=SD, street=SS, night=SN, frost=SX, morn=SD, eve=SS, dusk=SS, monster_label='THE IRON TITAN', wall_sign='NO MAGNET? NO HOME!')
Z.emma = PL.emma
PI.ON[0] = True; Z.CFG.update(gift_col='#FF2A2A', gift_size=.1, gate_fill=(.9, 1.0, 1.2), gate_light=(1.5, 1.1, .2))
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
 ('s02', 'a fridge magnet',         'icicle_close',  dict(cx=-.35)),
 ('s03', 'every hundred',           'eater_tease',   {}),
 ('s03b', 'titan wakes',            'alt_cam',       dict(beat='eater_tease', push=.9, orbit=-.35, lift=.15)),
 ('s04', 'and anyone without',      'eater_tease',   dict(view=1)),
 ('s04b', 'sleeps outside',         'alt_cam',       dict(beat='eater_tease', view=1, push=.86, orbit=.45, lift=.2)),
 ('s05', 'on my magnet day',        'walk_up',       {}),
 ('s06', 'i touched',               'icicle_gift',   dict(cue='plink')),
 ('s07', 'and plink',               'alt_cam',       dict(beat='icicle_gift', cue='plink', push=.9, orbit=.9, lift=.4)),
 ('s08', 'one tiny red',            'icicle_close',  dict(snap=0., cx=-.35)),
 ('s09', ('pull zero', 0),          'blade_zero',    dict(cue=('zero', 0), drip=('zero', 0))),
 ('s10', 'rex calder',              'kane_blast',    dict(cue='ripped', tag99='ninety-nine')),
 ('s10b', 'ripped the gate',        'alt_cam',       dict(beat='kane_blast', cue='ripped', tag99='ninety-nine', push=.98, orbit=-.3)),
 ('s11', 'and threw me',            'kane_shove',    dict(cue='threw')),
 ('s12', ('side', 0),               'kane_say',      dict(text="PULL ZERO? GO STICK\nTO A FRIDGE,", dur=S[0]['dur'] * .72)),
 ('s12b', S[0]['at'] + S[0]['dur'] * .72, 'alt_cam', dict(beat='kane_say', text="FRIDGE BOY!", dur=S[0]['dur'] * .28, push=.74, orbit=.35, lift=-.45)),
 ('s13', 'the gate clanged',        'gate_slam',     dict(cue='clanged')),
 ('s14', 'and the whole wall',      'wall_watch',    dict(react='happy', laugh=.9)),
 ('s15', 'that night',              'buzz_sign',     dict(view=0, cue='paperclip', hit='folded')),
 ('s15b', "couldn't lift",          'alt_cam',       dict(beat='buzz_sign', view=0, cue='paperclip', hit='folded', push=1.1, orbit=.35)),
 ('s16', 'but a scrap',             'buzz_sign',     dict(view=1, cue='paperclip', hit='folded')),
 ('s17', 'old gus',                 'keeper_visit',  dict(label='OLD GUS')),
 ('s17b', "didn't laugh",           'alt_cam',       dict(beat='keeper_visit', push=.8, orbit=.4)),
 ('s18', ('side', 1),               'keeper_visit',  dict(text="PAPERCLIPS CAN'T\nFEEL IT, JAKE.", dur=S[1]['dur'] * .64)),
 ('s18b', S[1]['at'] + S[1]['dur'] * .64, 'alt_cam', dict(beat='keeper_visit', text="GIANTS CAN.", dur=S[1]['dur'] * .36, push=.8, orbit=-.35)),
 ('s19', 'so i pulled',             'buzz_sign',     dict(view=0, cue=('pulled', 0), hit='cars')),
 ('s20', 'cars',                    'buzz_sign',     dict(view=1, size=1, cue=('pulled', 0), hit=('end', 'cars'))),
 ('s21', 'trucks',                  'buzz_sign',     dict(view=1, size=2, cue='trucks', hit=('end', 'trucks'))),
 ('s22', 'a whole ship',            'buzz_sign',     dict(view=1, size=3, cue='a whole', hit='ship')),
 ('s23', ('then the iron', 0),      'eater_hungry',  {}),
 ('s24', 'it stepped',              'over_wall',     dict(cue='wall like')),
 ('s25', 'rex raised',              'viktor_charge', {}),
 ('s26', 'chrome magnet',           'sword_shatter', dict(cue='chrome magnet', shat=('snapped', 0))),
 ('s27', 'every magnet in',         'swords_fail',   {}),
 ('s27b', 'ironhaven snapped',      'alt_cam',       dict(beat='swords_fail', push=.85, orbit=-.7)),
 ('s28', 'then it raised',          'titan_fist',    dict(cue='right over emma')),
 ('s28b', 'right over emma',        'alt_cam',       dict(beat='titan_fist', cue='right over emma', push=1.15, orbit=-.12)),
 ('s29', 'rex ran',                 'titan_flee',    {}),
 ('s30', 'i stepped',               'alt_cam',       dict(beat='hero_front3', push=1.2, orbit=-.34)),
 ('s31', 'and pulled',              'alt_cam',       dict(beat='grip_icicle', cue=('pulled', 1), push=1.7, orbit=-.35, lift=.1)),
 ('s32', 'a red wave',              'blade_rise',    dict(view=0, c1='wave')),
 ('s34', 'hit it',                  'one_swing',     dict(cue='hit')),
 ('s35', 'and the titan flew',      'titan_crumble', dict(cue='flew')),
 ('s35b', 'a million bolts',        'hero_close3',   {}),
 ('s36', ('side', 2),               'emma_gasp2',    dict(text='JAKE?! WITH A\nFRIDGE MAGNET?!', dur=S[2]['dur'])),
 ('s37', 'my sign',                 'blade_flip',    dict(cue='max')),
 ('s37c', 'to max',                 'alt_cam',       dict(beat='blade_flip', cue='max', push=1.0, orbit=-.3)),
 ('s38', 'rex just stared',         'viktor_drop',   dict(cue='stared')),
 ('s39', 'gus was right',           'sven_nod',      {}),
 ('s39b', "paperclips can't",       'hook_rhyme',    {}),
 ('s40', WT.CUT,                    'black',         {}),
 ('s41', WT.OUT,                    'outro',         {}),
]
Z.SUB_TEXT()
Z.build(PLAN)
Z.finish(WT.TOTAL)
_A = WT.at; _NB = (round([x['t0'] for x in story.SH if x['name'] == 's05'][0] * 30) / 30 - .001, _A('plink'))
_BIG = [(0., _A('every hundred')), (_A('one tiny red'), _A('rex calder'))]
def state(T_):
    PV.CS[0] = 1.25 if any(a <= T_ < b_ for a, b_ in _BIG) else 1.
    PS.BROKE[0] = float(_A('ironhaven snapped') + .5 <= T_ < _A('my sign'))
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
