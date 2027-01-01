"""The Rank Zero rebuilt on the zth template (test + example of a daily film file)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import zth as Z
import words_rz as WT
Z.setup(WT, hl={'tower', 'nothing', 'zero', 'zeros', 'dark', 'kade', 'ninety-nine', 'emma', 'flickered', 'statue', 'lantern', 'trial', 'gold',
                'lightning', 'glow', 'eyes', 'exploded', 'gone', 'took', 'drank', 'power', 'hungry'})
Z.configure(title='THE RANK\nZERO')      # everything else = the v5 defaults
PLAN = [
 ('s01', 0.,                        'hook',          {}),
 ('s02', 'every morning',           'world_aerial',  {}),
 ('s03', 'rank numbers',            'crowd_tags',    dict(cue='floated')),
 ('s04', 'the higher',              'rich_poor',     dict(cue='higher')),
 ('s05', 'gold ranks',              'skyline',       {}),
 ('s06', 'red ranks',               'street_life',   {}),
 ('s07', 'and zeros',               'outcast_place', dict(cue='zeros')),
 ('s08', 'on my nineteenth',        'walk_up',       {}),
 ('s09', 'the whole city',          'touch',         dict(cue='watched')),
 ('s10', 'it went',                 'symbol_dark',   dict(cue='dark')),
 ('s11', 'zero',                    'verdict',       dict(cue='zero')),
 ('s12', 'kade laughed',            'rival_intro',   {}),
 ('s13', ('side', 0),               'rival_taunt',   dict(text='A ZERO? GO BACK TO\nTHE DARK, RAT.')),
 ('s14', 'rank ninety-nine',        'rival_low',     dict(cue='ninety-nine')),
 ('s15', 'then everyone',           'crowd_laugh',   dict(cue=('laughed', 1))),
 ('s16', 'that night',              'night_talk',    dict(talk_from='emma', talk_to='forget it')),
 ('s17', "but i couldn't",          'angry_close',   dict(cue='angry')),
 ('s18', 'every light',             'flicker_wide',  dict(cue='flickered')),
 ('s19', 'and it got',              'statue',        dict(turn='turned', look='look', cut='statue')),
 ('s20', 'a dead lantern',          'lantern',       dict(cue='lit')),
 ('s21', 'nobody else',             'emma_shock',    {}),
 ('s22', 'then came',               'trial_wide',    dict(label='THE TOWER TRIAL', cue='trial')),
 ('s23', 'anyone can',              'stands_gold',   dict(cue=('gold', 1))),
 ('s24', 'i signed',                'faceoff',       dict(cue=('kade', 1))),
 ('s25', ('side', 1),               'rival_charge',  dict(text="LET'S SEE WHAT\nNOTHING CAN DO.")),
 ('s26', 'he hit',                  'attack',        dict(cue='hit')),
 ('s27', 'gold fire',               'barrage',       {}),
 ('s28', 'lightning',               'lightning',     dict(cue='lightning', scream='screamed')),
 ('s29', 'but the light',           'absorb',        dict(cue='into')),
 ('s30', 'my hand',                 'glow',          dict(hand='hand', glow='glow', eyes='eyes', eyes_cut=('then', 2))),
 ('s31', ('side', 2),               'emma_bubble',   dict(text='JAKE... YOUR EYES.')),
 ('s32', 'then the ground',         'ground_crack',  dict(cue='ground')),
 ('s33', 'the crown tower cracked', 'symbol_explode',dict(crack='cracked', boom='exploded')),
 ('s34', 'every rank',              'tags_vanish',   dict(cue=('dark', 1))),
 ('s35', "kade's",                  'rival_tag_gone',dict(cue='gone')),
 ('s36', "that's when",             'realize',       {}),
 ('s37', 'the tower never',         'flashback_wide',{}),
 ('s38', ('every morning', 1),      'flashback_close',{}),
 ('s39', 'i was a zero',            'hero_rise',     dict(cue='only')),
 ('s40', 'but the tower',           'look_down',     {}),
 ('s41', ('under the city', 1),     'creature_reveal',dict(label='500 YEARS', label_cue='five')),
 ('s42', 'and with',                'creature_close',dict(cue='hungry')),
 ('s43', 'it opened',               'creature_eyes', dict(cue='opened')),
 ('s44', WT.CUT,                    'black',         {}),
]
Z.build(PLAN)
Z.finish(WT.TOTAL)
if __name__ == '__main__':
    if sys.argv[1] == 'measure': Z.measure(PLAN)
    else: Z.run(sys.argv[1], sys.argv[2:])
