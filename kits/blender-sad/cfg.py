"""Everything about THIS film that is not a shot: names, faces, script, captions.  Read by faces.py, prep.py, words.py, post.py and finish.py."""
NAME = 'Starter'                                       # name of the finished file
TITLE = ('THIS IS', 'A TEST')                          # two short lines over the first seconds, or None
TITLE_OUT = 2.05                                       # when they leave
SEED = 7                                               # petals, leaves, snow: change it when one sits on a face in frame 0
# faces: brow / iris colours (RGB); lash=1 lashes, round=1 round glasses, freck=1 freckles, old=1 wrinkles, thick=brow width
WHO = dict(jake=dict(brow=(70, 42, 26), iris=(70, 120, 190)), hana=dict(brow=(84, 48, 30), iris=(176, 112, 40), lash=1))
# script in order: (words exactly as spoken, tempo, loudness dBFS, pause before it in seconds); '@name' = another voice's clip dl/name.mp3
P = [('In this city,', 1.10, -16, .10), ('no one gets a happy ending.', 1.10, -16, .20), ('@h1', 1.05, -16, .4)]
SIDET = {'@h1': ['Too', 'slow!']}                      # its words for the captions
SIDEW = {'@h1': [(.04, .37), (.37, 1.15)]}             # (start, end) of each word inside its clip, in raw seconds
HL = {'happy', 'ending', 'city'}                       # words shown in yellow
VOICE = dict(h1=(150, 214, 255))                       # caption colour of the other voices (RGB)
