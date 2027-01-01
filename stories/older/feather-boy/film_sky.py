"""Feather Boy (23 Dec 2026): Skyhold, a city on floating islands. Everyone gets a storm hammer from the Sky Stone; Jake got a feather: GRAV 0. Outside the wall
is the Edge, where the Cloud Titan climbs up first; rival Dax Thorne (GRAV 99) smashes the gate open and throws him out there. Hidden sign: he lets go of the
feather and it floats, and the pebbles float with it. Old Tobin: "Heavy things fall, Jake. Light things lift." P3 the useless power / S5 too big to measure.
Props: props_sky.py (re-skins props_volt + props_ice). Beats: SKY + VOLT + ICE. E7 loop ending: hook_rhyme repeats frame 0's framing."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import zth as Z
import props_volt as PV
import props_sky as PS
import props_ice as PI
import props_gh as G
import words_sky as WT
import story
from story import clamp, ease
Z.setup(WT, hl={'hammer', 'hammer.', 'feather', 'feather.', 'titan', 'edge', 'outside', 'stone', 'thunder', 'floof', 'little', 'zero', 'zero.', 'dax', 'ninety-nine', 'smashed',
                'threw', 'slammed', 'laughed', 'fall', 'floated', 'pebble', 'emma', 'tobin', 'tall', 'bounced', 'storm', 'rock', 'climbed', 'fence', 'shattered', 'broke',
                'fist', 'ran', 'sixty', 'purple', 'sweep', 'blew', 'clouds', 'shook', 'cracked', 'flipped', 'max', 'stared', 'lift', 'nobody', 'anymore'})
Z.acol = lambda k=1.: (.42 * k, .15 * k, .70 * k)           # lilac feather light
Z.icol = lambda k=1.: (.45 * k, .50 * k, .68 * k)          # storm light
SD = dict(Z.DAY, L=(.45, .8, .5), sun=(.70, .67, .60), amb=.60, sky=(.72, .86, 1.05), gnd=(.55, .58, .5), top=(.22, .5, 1.0), mid=(.5, .76, 1.0), hor=(.9, .95, 1.0), fog=(.76, .86, 1.0), fogd=260., hy=-.05)
SS = dict(SD, shc=(0, 0, -20))
SX = dict(SD, sun=(.56, .58, .70), amb=.56, top=(.24, .28, .42), mid=(.44, .49, .64), hor=(.76, .74, .78), fog=(.56, .59, .7), fogd=220., shc=(0, 0, -40), shr=36.)     # storm
SN = dict(story.NIGHT_EXT, amb=.74, sun=(.78, .82, 1.08), sky=(.42, .5, .9), gnd=(.28, .3, .4), top=(.04, .08, .26), mid=(.14, .22, .52), hor=(.42, .48, .8), fog=(.22, .28, .52), fogd=180., shc=Z.opt(0, 0, 8))
Z.configure(set=PS.sets_ice, symbol=PS.glacier_heart, symbol_top=PS.heart_top, title='FEATHER\nBOY', crowd_fn=G.acrowd, hero_fn=PS.jake,
            hero_tag=('0', PI.ZEROH), rival=PS.viktor, rival_name='DAX THORNE', rival_tag=('99', PI.TOPH), rival_aura=0., rival_aura_col=PS.CRM,
            rival_spark=PS.CRM2, crowd_tags=False, crowd_tags_fn=lambda cam, sp, k=1., seed=0, h=.5: PI.btags_for(cam, sp, k, seed, h=h),
            tag_fn=PI.btag_, level_of=PI.blade_of, power=PS.LIL, mentor_tag=None, verdict_h=.42, rival_low_h=.42,
            day=SD, street=SS, night=SN, frost=SX, morn=SD, eve=SS, dusk=SS, monster_label='THE CLOUD TITAN', wall_sign='NO HAMMER? NO HOME!')
Z.emma = PS.emma
PI.ON[0] = True; Z.CFG.update(gift_col='#FFFFFF', gift_size=.09, gate_fill=(.75, .70, .98), gate_light=(1.1, .25, .35))
def _aura(b, o, t, k=1., col=PS.LIL, r=.8):                 # motes only
    c = tuple(float(v_) for v_ in o['root'][:3, 3])
    for i in range(18):
        a = t * 2.6 + i * .393; v = (i * .29 + t * 1.1) % 2.6; b_ = .035 + .03 * k; b.add((c[0] + story.math.sin(a) * r, c[1] + .1 + v, c[2] + story.math.cos(a) * r), (b_, b_ * 1.8, b_), col if i % 2 else PS.LIL2, mesh=story.SPH, emis=.3, fog=.1)
Z.aura = _aura
def _eyes(b, o, k=1., col=PS.LIL2):                          # small glowing eyes, no white flares across the face
    if k <= 0: return
    for sx in (-1, 1):
        b.addM(o['head'] @ Z.T((sx * .075, .245, .245)) @ Z.Sc((.075, .085, .02)), '#B25CFF', mesh=story.SPH, emis=.55 * k, fog=0.); b.addM(o['head'] @ Z.T((sx * .075, .245, .258)) @ Z.Sc((.045, .055, .012)), '#FBEFFF', mesh=story.SPH, emis=.9 * k, fog=0.)
Z.glow_eyes = _eyes
story.OUTRO_LEN = 2.0
S = WT.SIDE
PLAN = [
 ('s01', 0.,                        'volt_hook',     {}),
 ('s02', 'a feather',               'icicle_close',  dict(cx=-.35)),
 ('s03', 'below our',               'eater_tease',   {}),
 ('s04', 'and anyone without',      'eater_tease',   dict(view=1)),
 ('s04b', 'where it climbs',        'alt_cam',       dict(beat='eater_tease', view=1, push=.86, orbit=.45, lift=.2)),
 ('s05', 'on my sky day',           'walk_up',       {}),
 ('s06', 'i touched',               'icicle_gift',   dict(cue='floof')),
 ('s07', 'everyone waited',         'crowd_wait',    {}),
 ('s08', 'and floof',               'alt_cam',       dict(beat='icicle_gift', cue='floof', push=.82, orbit=1.95, lift=.6)),
 ('s09', 'one little feather',      'icicle_close',  dict(snap=0., cx=-.35)),
 ('s10', 'grav zero',               'blade_zero',    dict(cue='zero', drip='zero')),
 ('s11', 'dax thorne',              'kane_blast',    dict(cue='smashed', tag99='ninety-nine')),
 ('s11b', 'with one swing',         'alt_cam',       dict(beat='kane_blast', cue='smashed', tag99='ninety-nine', push=.98, orbit=-.3)),
 ('s12', 'and threw me',            'kane_shove',    dict(cue='threw')),
 ('s13', ('side', 0),               'kane_say',      dict(text="GRAV ZERO? ENJOY THE\nEDGE, FEATHER BOY.", dur=S[0]['dur'] * .58)),
 ('s13b', S[0]['at'] + S[0]['dur'] * .58, 'alt_cam', dict(beat='kane_say', text="TRY NOT TO\nBLOW AWAY!", dur=S[0]['dur'] * .42, push=.74, orbit=.35, lift=-.45)),
 ('s14', 'the gate slammed',        'gate_slam',     dict(cue='slammed')),
 ('s15', 'the whole city laughed',  'wall_watch',    dict(react='happy', laugh=.9)),
 ('s16', 'that night',              'feather_float', dict(cue="didn't")),
 ('s17', 'it floated',              'feather_float', dict(view=1, cue='every pebble')),
 ('s17b', 'and every pebble',       'alt_cam',       dict(beat='feather_float', view=1, cue='every pebble', push=.8, orbit=-.4)),
 ('s18', 'my sister emma',          'gate_visit',    dict(label='EMMA')),
 ('s19', 'and old tobin',           'gate_visit',    dict(who='wick', label='OLD TOBIN')),
 ('s20', ('side', 1),               'gate_visit',    dict(who='wick', text='HEAVY THINGS FALL, JAKE.', dur=S[1]['dur'] * .56)),
 ('s20b', S[1]['at'] + S[1]['dur'] * .57, 'alt_cam', dict(beat='gate_visit', who='wick', text='LIGHT THINGS LIFT.', dur=S[1]['dur'] * .43, push=.8, orbit=-.35)),
 ('s21', 'so i trained',            'breath_train',  {}),
 ('s22', 'night ten',               'breath_train',  dict(mode='tall', cue='grew', label='NIGHT 10')),
 ('s22b', 'as tall as',             'alt_cam',       dict(beat='breath_train', mode='tall', cue='grew', push=1.05, orbit=-.9)),
 ('s23', 'night fifty',             'breath_train',  dict(mode='shield', cue='the cloud titan reached', label='NIGHT 50')),
 ('s23b', 'and bounced',            'alt_cam',       dict(beat='breath_train', mode='shield', cue='the cloud titan reached', push=.85, orbit=-.3)),
 ('s24', 'night one hundred',       'breath_train',  dict(mode='lamps', cue='every rock', label='NIGHT 100')),
 ('s24b', 'every rock',             'breath_train',  dict(mode='lamps', cue='every rock')),
 ('s25', 'then the cloud titan',    'eater_hungry',  {}),
 ('s26', 'it stepped',              'over_wall',     dict(cue='wall like')),
 ('s27', 'like it was',             'titan_march',   dict(view=0, z0=-74., z1=-66.)),
 ('s28', 'dax swung',               'viktor_charge', {}),
 ('s29', 'at its foot',             'sword_shatter', dict(cue='at its foot', shat='shattered')),
 ('s30', 'every hammer in',         'swords_fail',   {}),
 ('s30b', 'every hammer broke',      'alt_cam',       dict(beat='swords_fail', push=.85, orbit=-.7)),
 ('s31', 'then it raised',          'titan_fist',    dict(cue='right over emma')),
 ('s31b', 'right over emma',        'alt_cam',       dict(beat='titan_fist', cue='right over emma', push=1.15, orbit=-.12)),
 ('s32', 'everyone ran',            'titan_flee',    {}),
 ('s33', 'i ran at',                'hero_walk2',    {}),
 ('s34', 'i stood',                 'alt_cam',       dict(beat='hero_front3', push=1.2, orbit=-.34)),
 ('s35', 'and held up',             'alt_cam',       dict(beat='grip_icicle', cue=('feather', 4), push=1.7, orbit=-.35, lift=.1)),
 ('s36', 'and out of',              'blade_rise',    dict(view=0, c1='grew')),
 ('s37', 'sixty meters',            'blade_rise',    dict(view=1, c1='grew')),
 ('s38', 'glowing purple',          'alt_cam',       dict(beat='blade_rise', view=1, c1='grew', push=.72, orbit=.62)),
 ('s38b', ('end', 'glowing purple'), 'blade_rise',    dict(view=2, c1='grew')),
 ('s39', 'one sweep',               'one_swing',     dict(cue='sweep')),
 ('s40', 'and the titan blew',      'titan_crumble', dict(cue='blew')),
 ('s41', ('side', 2),               'emma_gasp2',    dict(text='JAKE?! YOU BEAT THE TITAN\nWITH A FEATHER?!', dur=S[2]['dur'])),
 ('s42', 'my grav sign',            'blade_flip',    dict(cue='max')),
 ('s42b', 'and flipped',            'alt_cam',       dict(beat='blade_flip', cue='max', push=.82, orbit=.42)),
 ('s43', 'dax just stared',         'viktor_drop',   dict(cue='stared')),
 ('s44', 'tobin was right',         'sven_nod',      {}),
 ('s44b', "and that's why",         'hook_rhyme',    {}),
 ('s45', WT.CUT,                    'black',         {}),
 ('s46', WT.OUT,                    'outro',         {}),
]
Z.SUB_TEXT()
Z.build(PLAN)
Z.finish(WT.TOTAL)
_A = WT.at; _NB = (round([x['t0'] for x in story.SH if x['name'] == 's05'][0] * 30) / 30 - .001, _A('floof'))
_BIG = [(0., _A('below our')), (_A('one little feather'), _A('grav zero'))]
def state(T_):
    PV.CS[0] = 1.35 if any(a <= T_ < b_ for a, b_ in _BIG) else 1.
    PS.BROKE[0] = float(_A('every hammer broke') + .5 <= T_ < _A('my grav sign'))
    PI.TIME[0] = T_; PI.HOLD[0] = not (_NB[0] <= T_ < _NB[1])
    PV.LIGHTS[0] = 1.; PV.BELLY[0] = 0; PV.GROW[0] = 1.; PV.BOW[0] = 0.; PV.MOUTH[0] = 0.
def _wrap(nm, f_):
    def g_(T_, u, d):
        state(T_); return f_(T_, u, d)
    return g_
for _k, _f in list(story.FN.items()): story.FN[_k] = _wrap(_k, _f)
if __name__ == '__main__':
    if sys.argv[1] == 'measure':
        Z.measure(PLAN)
        print(' '.join(f"{s['name']}:{s['t0']:.1f}+{s['t1'] - s['t0']:.1f}" for s in story.SH))
    else: Z.run(sys.argv[1], sys.argv[2:])
