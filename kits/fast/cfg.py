"""Everything about THIS film that is not a shot: names, faces, script, captions.  Read by faces.py, prep.py, words.py, post.py and finish.py."""
NAME = 'Starter'                                       # name of the finished file
TITLE = None                                           # two short lines over the first seconds, ('LINE ONE', 'LINE TWO'), or None
TITLE_OUT = 2.0                                        # when they leave
HOLD = .5                                              # seconds of picture after the last word
# faces: brow / iris colours (RGB); lash=1 lashes, round=1 round glasses, freck=1 freckles, old=1 wrinkles, thick=brow width
WHO = dict(jake=dict(brow=(70, 42, 26), iris=(70, 120, 190)), mia=dict(brow=(84, 48, 30), iris=(90, 130, 80), lash=1), dex=dict(brow=(30, 24, 24), iris=(150, 60, 40), thick=52))
# script in order: (words exactly as spoken, tempo, loudness dBFS, pause before it in seconds); '@name' = another voice's clip dl/name.mp3
P = [('In this town,', 1.12, -16, .10), ('no one is ever late.', 1.12, -16, .10), ('@h1', 1.05, -16, .3)]
SIDET = {'@h1': ['Too', 'slow!']}                      # its words for the captions
SIDEW = {'@h1': [(.04, .37), (.37, 1.15)]}             # (start, end) of each word inside its clip, in raw seconds
HL = {'late'}                                          # words shown in yellow (lower case, no full stop)
VOICE = dict(h1=(160, 235, 205))                       # caption colour of the other voices (RGB)
