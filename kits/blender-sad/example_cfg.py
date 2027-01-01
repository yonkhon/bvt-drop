"""EXAMPLE: cfg.py of FOUR SEASONS"""
NAME = 'FourSeasons'; TITLE = ('NO ONE GETS', 'A HAPPY ENDING'); TITLE_OUT = 2.05; SEED = 7
WHO = dict(jake=dict(brow=(70, 42, 26), iris=(70, 120, 190)), hana=dict(brow=(84, 48, 30), iris=(176, 112, 40), lash=1), gramps=dict(brow=(150, 150, 156), iris=(90, 110, 130), old=1, thick=44), granny=dict(brow=(170, 168, 176), iris=(110, 90, 130), lash=1, round=1, old=1),
           c1=dict(brow=(30, 24, 30), iris=(80, 60, 40)), c2=dict(brow=(150, 70, 40), iris=(70, 120, 190), lash=1))
P = [("@h1", 1.05, -16, .10), ("In this city,", 1.10, -16, .50), ("no one gets a happy ending.", 1.10, -16, .20), ("And I'm no exception.", 1.08, -16.5, .40),
     ("Every love lasts four seasons.", 1.12, -16, .55), ("And when the last snow melts...", 1.12, -16, .25), ("one of you forgets.", 1.06, -16.5, .32),
     ("That old man still buys his wife a coffee,", 1.14, -16, .50), ("She thinks he's just a nice stranger.", 1.10, -16.5, .35),
     ("So I promised I'd never fall in love.", 1.14, -16, .60), ("Then Hana sat down next to me.", 1.10, -16, .45),
     ("In spring,", 1.10, -16, .70), ("she stole my fries.", 1.10, -16, .05), ("@h2", 1.08, -16, .12), ("In summer,", 1.10, -16, .50), ("she taught me to dance.", 1.08, -16, .08),
     ("And in autumn,", 1.08, -16, .95), ("she said it first.", 1.05, -16.5, .10), ("@h3", 1.04, -16, .40), ("Then it snowed.", 1.04, -16.5, 1.05),
     ("But if the last snow never melted,", 1.12, -16, .85), ("she'd never forget.", 1.10, -16, .06), ("So I hid a snowball in my freezer.", 1.10, -16, .35), ("And it worked!", 1.10, -15.5, .50), ("For eleven days.", 1.08, -16, .16),
     ("Then the power went out.", 1.06, -16.5, .85), ("@h4", 1.04, -16, 2.85), ("@h5", 1.02, -16.5, 2.75), ("And just like that,", 1.04, -16.5, .85), ("I was a stranger.", 1.0, -16.5, .20),
     ("That was six years ago.", 1.04, -16.5, 3.30), ("Every spring,", 1.08, -16, 1.10), ("I say hi again.", 1.08, -16, .06), ("And every year,", 1.10, -16, .40), ("she falls in love with me again.", 1.08, -16, .08), ("And every winter,", 1.06, -16.5, .50), ("I lose her again.", 1.02, -16.5, .16),
     ("But for four seasons...", 1.06, -16.5, .90), ("she knows my name.", 1.0, -16.5, .26), ("Hi, Hana.", 1.0, -15.5, 1.45)]
SIDET = {'@h1': ["Sorry...", "do", "I", "know", "you?"], '@h2': ["Too", "slow!"], '@h3': ["I", "love", "you,", "dummy."], '@h4': ["Jake?", "You're", "freezing..."], '@h5': ["Sorry...", "why", "are", "you", "holding", "my", "hand?"]}
SIDEW = {'@h1': [(.04, .87), (1.28, 1.46), (1.46, 1.61), (1.61, 1.81), (1.81, 2.1)], '@h2': [(.04, .37), (.37, 1.15)], '@h3': [(.04, .18), (.18, .44), (.44, .61), (.61, 1.08)], '@h4': [(.04, .82), (.82, 1.25), (1.25, 1.95)], '@h5': [(.04, .42), (.44, .81), (.81, .88), (.88, 1.10), (1.10, 1.42), (1.42, 1.56), (1.56, 1.98)]}
HL = {'happy', 'ending', 'exception', 'four', 'seasons', 'snow', 'melts', 'forgets', 'coffee', 'stranger', 'love', 'hana', 'spring', 'summer', 'autumn', 'fries', 'dance', 'first', 'snowed', 'never', 'forget', 'freezer', 'worked', 'eleven', 'power', 'out', 'six', 'years', 'again', 'winter', 'lose', 'knows', 'name', 'hi'}
VOICE = {f'h{i}': (150, 214, 255) for i in range(1, 6)}
