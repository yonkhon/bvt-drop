"""Slingshot Boy (25 Dec 2026): Glowroot, a wooden town in a forest of giant glowing trees. Everyone gets a light bow from the Elder Tree; Jake got a
slingshot: AIM 0, the crow chaser who sleeps outside the log wall. Beyond it are the Dark Woods, where the Thorn Giant walks out every hundred years; rival
Ronan Vale (AIM 99, golden bow) blasts the gate open and throws him out there. Hidden sign: one pebble, 200 m, in the dark, knocks the acorn out of a crow's
beak. Old Fen: "Light misses in the dark, Jake. Your eye doesn't." P5 the lowest job / S3 the lowest job taught him the skill that saves everyone.
Props: props_sling.py (re-skins props_sky + props_volt + props_ice). Beats: SLING + SKY + VOLT + ICE. E7 loop ending: hook_rhyme repeats frame 0's framing."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import zth as Z
import props_volt as PV
import props_sky as PS
import props_sling as PL
import props_ice as PI
import props_gh as G
import words_sling as WT
import story
from story import clamp, ease
Z.setup(WT, hl={'bow', 'bow.', 'slingshot', 'slingshot.', 'giant', 'thorn', 'woods', 'outside', 'tree', 'glow', 'twang', 'little', 'zero', 'zero.', 'ronan', 'ninety-nine', 'blasted',
                'threw', 'banged', 'laughter', 'crow', 'pebble', 'orange', 'acorn', 'emma', 'fen', 'fire', 'storm', 'burning', 'lantern', 'fence', 'snapped', 'twig',
                'fist', 'ran', 'fireball', 'house', 'shot', 'blew', 'leaves', 'shook', 'cracked', 'flipped', 'max', 'stared', 'dark', 'eye', 'right'})
Z.acol = lambda k=1.: (.85 * k, .36 * k, .07 * k)           # orange stone light
Z.icol = lambda k=1.: (.22 * k, .55 * k, .70 * k)           # cyan Elder Tree light
SD = dict(Z.DAY, L=(.45, .8, .5), sun=(.74, .68, .72), amb=.64, sky=(.55, .64, 1.0), gnd=(.36, .44, .40), top=(.06, .12, .36), mid=(.2, .32, .66), hor=(.62, .52, .80), fog=(.30, .36, .62), fogd=210., hy=-.05)
SS = dict(SD, shc=(0, 0, -20))
SX = dict(SD, sun=(.58, .56, .70), amb=.56, top=(.10, .08, .24), mid=(.30, .24, .50), hor=(.62, .44, .62), fog=(.36, .30, .52), fogd=200., shc=(0, 0, -40), shr=36.)     # the giant arrives
SN = dict(story.NIGHT_EXT, amb=.74, sun=(.78, .82, 1.08), sky=(.42, .5, .9), gnd=(.26, .32, .34), top=(.03, .07, .22), mid=(.12, .2, .46), hor=(.36, .42, .74), fog=(.18, .24, .46), fogd=170., shc=Z.opt(0, 0, 8))
Z.configure(set=PL.sets_ice, symbol=PL.glacier_heart, symbol_top=PL.heart_top, title='SLINGSHOT\nBOY', crowd_fn=G.acrowd, hero_fn=PL.jake,
            hero_tag=('0', PI.ZEROH), rival=PL.viktor, rival_name='RONAN VALE', rival_tag=('99', PI.TOPH), rival_aura=0., rival_aura_col=PL.GOLD,
            rival_spark=PL.GOLD2, crowd_tags=False, crowd_tags_fn=lambda cam, sp, k=1., seed=0, h=.5: PI.btags_for(cam, sp, k, seed, h=h),
            tag_fn=PI.btag_, level_of=PI.blade_of, power=PL.ORG, mentor_tag=None, verdict_h=.42, rival_low_h=.42,
            day=SD, street=SS, night=SN, frost=SX, morn=SD, eve=SS, dusk=SS, monster_label='THE THORN GIANT', wall_sign='NO BOW? NO HOME!')
Z.emma = PL.emma
PI.ON[0] = True; Z.CFG.update(gift_col='#FF8A2A', gift_size=.1, gate_fill=(.9, .85, 1.2), gate_light=(1.5, 1.05, .2))
def _aura(b, o, t, k=1., col=PL.ORG, r=.8):                 # motes only
    c = tuple(float(v_) for v_ in o['root'][:3, 3])
    for i in range(18):
        a = t * 2.6 + i * .393; v = (i * .29 + t * 1.1) % 2.6; b_ = .035 + .03 * k; b.add((c[0] + story.math.sin(a) * r, c[1] + .1 + v, c[2] + story.math.cos(a) * r), (b_, b_ * 1.8, b_), col if i % 2 else PL.ORG2, mesh=story.SPH, emis=.4, fog=.1)
Z.aura = _aura
def _eyes(b, o, k=1., col=PL.ORG2):                          # small glowing eyes, no white flares across the face
    if k <= 0: return
    for sx in (-1, 1):
        b.addM(o['head'] @ Z.T((sx * .075, .245, .245)) @ Z.Sc((.075, .085, .02)), '#FF7A1A', mesh=story.SPH, emis=.55 * k, fog=0.); b.addM(o['head'] @ Z.T((sx * .075, .245, .258)) @ Z.Sc((.045, .055, .012)), '#FFF0D0', mesh=story.SPH, emis=.9 * k, fog=0.)
Z.glow_eyes = _eyes
story.OUTRO_LEN = 2.0
S = WT.SIDE
PLAN = [
 ('s01', 0.,                        'volt_hook',     {}),
 ('s02', 'a slingshot',             'icicle_close',  dict(cx=-.35)),
 ('s03', 'every hundred',           'eater_tease',   {}),
 ('s03b', 'dark woods',              'alt_cam',       dict(beat='eater_tease', push=.9, orbit=-.35, lift=.15)),
 ('s04', 'and anyone without',      'eater_tease',   dict(view=1)),
 ('s04b', 'where it steps',         'alt_cam',       dict(beat='eater_tease', view=1, push=.86, orbit=.45, lift=.2)),
 ('s05', 'on my bow day',           'walk_up',       {}),
 ('s06', 'i touched',               'icicle_gift',   dict(cue='twang')),
 ('s07', 'everyone waited',         'crowd_wait',    {}),
 ('s08', 'and twang',               'alt_cam',       dict(beat='icicle_gift', cue='twang', push=.82, orbit=1.95, lift=.6)),
 ('s09', 'one little slingshot',    'icicle_close',  dict(snap=0., cx=-.35)),
 ('s10', 'aim zero',                'blade_zero',    dict(cue='zero', drip='zero')),
 ('s11', 'ronan vale',              'kane_blast',    dict(cue='blasted', tag99='ninety-nine')),
 ('s11b', 'with one arrow',         'alt_cam',       dict(beat='kane_blast', cue='blasted', tag99='ninety-nine', push=.98, orbit=-.3)),
 ('s12', 'and threw me',            'kane_shove',    dict(cue='threw')),
 ('s13', ('side', 0),               'kane_say',      dict(text="AIM ZERO? GO CHASE\nCROWS, PEBBLE BOY.", dur=S[0]['dur'] * .64)),
 ('s13b', S[0]['at'] + S[0]['dur'] * .64, 'alt_cam', dict(beat='kane_say', text="TRY NOT TO\nHIT YOURSELF!", dur=S[0]['dur'] * .36, push=.74, orbit=.35, lift=-.45)),
 ('s14', 'the gate banged',         'gate_slam',     dict(cue='banged')),
 ('s15', 'laughter rolled',         'wall_watch',    dict(react='happy', laugh=.9)),
 ('s16', 'that night',              'sling_sign',    dict(view=1, cue='flicked', hit='knocked')),
 ('s16b', 'two hundred',             'alt_cam',       dict(beat='sling_sign', view=1, cue='flicked', hit='knocked', push=.85, orbit=-.3, lift=.3)),
 ('s17', 'i flicked',               'sling_sign',    dict(view=0, cue='flicked', hit='knocked')),
 ('s17b', 'and knocked',            'sling_sign',    dict(view=1, cue='flicked', hit='knocked')),
 ('s18', 'my sister emma',          'gate_visit',    dict(label='EMMA')),
 ('s19', 'and old fen',             'gate_visit',    dict(who='wick', label='OLD FEN')),
 ('s19b', 'the last crow',           'alt_cam',       dict(beat='gate_visit', who='wick', label='OLD FEN', push=.85, orbit=.3)),
 ('s20', ('side', 1),               'gate_visit',    dict(who='wick', text='LIGHT MISSES IN\nTHE DARK, JAKE.', dur=S[1]['dur'] * .6)),
 ('s20b', S[1]['at'] + S[1]['dur'] * .6, 'alt_cam', dict(beat='gate_visit', who='wick', text="YOUR EYE DOESN'T.", dur=S[1]['dur'] * .4, push=.8, orbit=-.35)),
 ('s21', 'so i trained',            'breath_train',  {}),
 ('s22', 'after one week',          'breath_train',  dict(mode='tall', cue='caught', label='WEEK 1')),
 ('s22b', 'caught fire',            'alt_cam',       dict(beat='breath_train', mode='tall', cue='caught', push=1.05, orbit=-.9)),
 ('s23', 'after one month',         'breath_train',  dict(mode='shield', cue='the thorn giant reached', label='MONTH 1')),
 ('s23b', 'and a storm',            'alt_cam',       dict(beat='breath_train', mode='shield', cue='the thorn giant reached', push=.85, orbit=-.3)),
 ('s24', 'by the end',              'breath_train',  dict(mode='lamps', cue='lit', label='END OF SUMMER')),
 ('s24b', 'every lantern',          'breath_train',  dict(mode='lamps', cue='lit')),
 ('s25', 'then the thorn giant',    'eater_hungry',  {}),
 ('s26', 'it stepped',              'over_wall',     dict(cue='wall like')),
 ('s27', 'like it was',             'titan_march',   dict(view=0, z0=-74., z1=-66.)),
 ('s28', 'ronan charged',           'viktor_charge', {}),
 ('s29', 'his golden bow',          'sword_shatter', dict(cue='his golden bow', shat='snapped')),
 ('s30', 'every bow in',            'swords_fail',   {}),
 ('s30b', 'every bow snapped',      'alt_cam',       dict(beat='swords_fail', push=.85, orbit=-.7)),
 ('s31', 'then it raised',          'titan_fist',    dict(cue='right over emma')),
 ('s31b', 'right over emma',        'alt_cam',       dict(beat='titan_fist', cue='right over emma', push=1.15, orbit=-.12)),
 ('s32', 'everyone ran',            'titan_flee',    {}),
 ('s33', 'i ran at',                'hero_walk2',    {}),
 ('s34', 'i stood',                 'alt_cam',       dict(beat='hero_front3', push=1.2, orbit=-.34)),
 ('s35', 'and pulled back',         'alt_cam',       dict(beat='grip_icicle', cue=('slingshot', 2), push=1.7, orbit=-.35, lift=.1)),
 ('s36', 'and my stone',            'blade_rise',    dict(view=0, c1='burst')),
 ('s37', 'as big as',               'blade_rise',    dict(view=1, c1='burst')),
 ('s38', 'glowing orange',          'alt_cam',       dict(beat='blade_rise', view=1, c1='burst', push=.72, orbit=.62)),
 ('s38b', ('end', 'glowing orange'), 'blade_rise',   dict(view=2, c1='burst')),
 ('s39', ('one shot', 1),           'one_swing',     dict(cue=('shot', 1))),
 ('s40', 'and the giant blew',      'titan_crumble', dict(cue='blew')),
 ('s41', ('side', 2),               'emma_gasp2',    dict(text='JAKE?! YOU BEAT THE GIANT\nWITH A SLINGSHOT?!', dur=S[2]['dur'])),
 ('s42', 'my aim sign',             'blade_flip',    dict(cue='max')),
 ('s42b', 'and flipped',            'alt_cam',       dict(beat='blade_flip', cue='max', push=.82, orbit=.42)),
 ('s42c', 'to max',                  'alt_cam',       dict(beat='blade_flip', cue='max', push=1.0, orbit=-.3)),
 ('s43', 'ronan just stared',       'viktor_drop',   dict(cue='stared')),
 ('s44', 'fen was right',           'sven_nod',      {}),
 ('s44b', 'my eye',                 'hook_rhyme',    {}),
 ('s45', WT.CUT,                    'black',         {}),
 ('s46', WT.OUT,                    'outro',         {}),
]
Z.SUB_TEXT()
Z.build(PLAN)
Z.finish(WT.TOTAL)
_A = WT.at; _NB = (round([x['t0'] for x in story.SH if x['name'] == 's05'][0] * 30) / 30 - .001, _A('twang'))
_BIG = [(0., _A('every hundred')), (_A('one little slingshot'), _A('aim zero'))]
def state(T_):
    PV.CS[0] = 1.35 if any(a <= T_ < b_ for a, b_ in _BIG) else 1.
    PS.BROKE[0] = float(_A('every bow snapped') + .5 <= T_ < _A('my aim sign'))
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
