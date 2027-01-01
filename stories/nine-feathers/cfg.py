"""NINE FEATHERS: names, faces, script, captions"""
NAME = 'NineFeathers'; TITLE = ("AN ANGEL CAN'T", 'LOVE A DEVIL'); TITLE_OUT = 1.95; SEED = 7
WHO = dict(jake=dict(brow=(70, 42, 26), iris=(70, 120, 190)), faye=dict(brow=(40, 26, 20), iris=(196, 128, 44), lash=1, freck=1),
           ana=dict(brow=(168, 120, 60), iris=(80, 140, 170), lash=1), dev=dict(brow=(30, 24, 30), iris=(110, 76, 40)))
P = [("@f1", 1.0, -15.5, .06), ("That was Faye.", 1.08, -16, .20), ("She's an angel.", 1.10, -16, .20), ("I'm a devil.", 1.08, -16, .30),
     ("In this town,", 1.10, -16, .34), ("you're born with wings,", 1.12, -16, .12), ("or you're born with horns.", 1.12, -16, .14),
     ("And when an angel loves a devil,", 1.10, -16, .29), ("she loses one feather every day.", 1.06, -16, .16),
     ("They say our horns fall off if we ever do one truly good thing.", 1.14, -16, .35), ("Nobody's ever seen it.", 1.12, -16, .24),
     ("So I stayed away from angels.", 1.14, -16, .31), ("Then one fell through my roof.", 1.10, -16, .28), ("@f2", 1.14, -16, .80),
     ("Worst flyer in the whole town.", 1.14, -16, .28), ("She toasted marshmallows on my horns.", 1.12, -16, .22), ("She took me flying.", 1.10, -16, .28), ("@f3", 1.12, -15.5, .08), ("And we hit a washing line.", 1.12, -16, .75),
     ("Nobody ever held my hand before.", 1.06, -16, .70), ("She never let go.", 1.04, -16, .26),
     ("Then I hung up her coat.", 1.08, -16, 1.02), ("The pockets were full of feathers.", 1.06, -16.5, .53), ("She'd been hiding them.", 1.06, -16.5, .30), ("She had nine left.", 1.04, -16.5, .50), ("After that, she'd never fly again.", 1.10, -16.5, .30),
     ("So I told her it was all a joke.", 1.08, -16.5, .50), ("That I never even liked her.", 1.06, -16.5, .26), ("She believed me.", 1.04, -16.5, .36), ("She flew home.", 1.02, -16.5, .45),
     ("And my horns fell off.", 1.0, -16.5, 2.6),
     ("But now, every morning, there's a white feather on my window.", 1.12, -16, 1.35), ("She never stopped loving me.", 1.02, -16, .75),
     ("Today was number nine.", 1.08, -16, .80), ("And I know Faye.", 1.10, -16, .34), ("She'll try to fly here anyway.", 1.10, -16, .16),
     ("So I put every mattress in town on my roof.", 1.12, -16, .45), ("This time, I'll catch her.", 1.06, -16, .28), ("And I'll tell her why I let her say", 1.04, -16, .55)]
SIDET = {'@f1': ['You', 'really', 'are', 'a', 'devil.'], '@f2': ['Sorry!', 'Sorry.', 'Is', 'this', 'your', 'ceiling?'], '@f3': ["I've", 'totally', 'got', 'this!']}
SIDEW = {'@f1': [(0.12, 0.34), (0.34, 0.72), (0.72, 1.13), (1.13, 1.2), (1.2, 1.94)], '@f2': [(0.15, 0.85), (1.27, 1.84), (2.2, 2.29), (2.29, 2.48), (2.48, 2.6), (2.6, 3.12)], '@f3': [(0.15, 0.39), (0.39, 1.04), (1.04, 1.34), (1.34, 1.8)]}
HL = {'faye', 'angel', 'devil', 'wings', 'horns', 'feather', 'feathers', 'good', 'roof', 'flying', 'marshmallows', 'hand', 'never', 'coat', 'nine', 'joke', 'off', 'loving', 'mattress', 'catch', 'fly'}
VOICE = {f'f{i}': (150, 236, 224) for i in range(1, 4)}
LENGTH = 78.25                                         # whole bars of the song (words.py), or leave it out: end of the voice + .42 s
LAST = {"And I'll tell her why I let her say"}          # prep.py: take the last time these words were spoken
