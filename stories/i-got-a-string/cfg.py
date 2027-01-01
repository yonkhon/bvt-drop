"""I GOT A STRING: names, faces, script, captions."""
NAME = 'i-got-a-string'
TITLE = None
TITLE_OUT = 2.0
HOLD = 2.3
WHO = dict(jake=dict(brow=(70, 42, 26), iris=(70, 120, 190)), mia=dict(brow=(84, 48, 30), iris=(90, 130, 80), lash=1), dex=dict(brow=(30, 24, 24), iris=(150, 60, 40), thick=52), teach=dict(brow=(150, 150, 160), iris=(90, 90, 120), round=1, old=1), kid=dict(brow=(190, 140, 80), iris=(80, 140, 200), lash=1, freck=1))
P = [('In this town,', 1.21, -16, .03), ('everyone is born with a balloon.', 1.21, -16, .05),
     ('Dex has a whale.', 1.21, -16, .08), ('Mia has a star.', 1.21, -16, .10), ('Even the dog has one.', 1.21, -16, .12),
     ('And me?', 1.13, -16, .12), ('I got a string.', 1.06, -16, .30), ('@d1', 1.14, -15.5, .36),
     ('Everyone floats to school.', 1.21, -16, .22), ('I take the bus.', 1.21, -16, .12), ('The bus floats too.', 1.14, -16, .44),
     ('And you never, ever let go.', 1.21, -16, .30), ('My teacher let go once.', 1.21, -16, .10), ('In nineteen ninety-four.', 1.21, -16, .08), ('He still looks up.', 1.1, -16, .34),
     ('But nobody knows this.', 1.19, -16.5, .30), ('One night, I pulled my string.', 1.19, -16.5, .12), ('And the moon moved.', 1.1, -16.5, .45),
     ('The sea ran after it, like a puppy.', 1.21, -16, .40), ('Right through the town.', 1.21, -16, .12), ('Everyone blamed the puppy.', 1.12, -16, .42),
     ('So I never pulled it again.', 1.21, -16, .30),
     ('Then came Balloon Day.', 1.21, -16, .20), ('Everyone has to fly.', 1.21, -16, .08), ('I tied my string to a melon.', 1.21, -16, .12), ('Nope.', 1.08, -16, .40),
     ('I tied it to a seagull.', 1.21, -16, .22), ('That worked!', 1.21, -16, .12), ('For four seconds.', 1.12, -16, .36),
     ('Then it saw a fish.', 1.21, -16, .16), ('The string went tight.', 1.21, -16, .14), ('It pulled the moon.', 1.21, -16, .14), ('Hard.', 1.1, -16, .16), ('And the sea stood up.', 1.1, -16, .40),
     ('A wave, as big as a mountain.', 1.15, -16, .60), ('Everyone flew up.', 1.19, -16, .22), ('But the wave went up too.', 1.19, -16, .16),
     ('Dex hit the clock tower.', 1.21, -16, .22), ('And his whale went...', 1.15, -16, .14), ('He flew around the town three times.', 1.21, -16, 1.05), ('And landed in the soup.', 1.12, -16, .22),
     ('Mia gave her star to a little kid.', 1.19, -16, .55), ('So now she was down here.', 1.19, -16, .16), ('With me.', 1.1, -16, .16), ('@m1', 1.08, -15, .25),
     ('I looked at my string.', 1.12, -16.5, .30), ('If I pulled it, everyone would know.', 1.15, -16.5, .18), ('The flood was me.', 1.08, -16.5, .22), ('I pulled it anyway.', 1.1, -16, .95),
     ('See, I do have a balloon.', 1.05, -16.5, 1.30), ("It's just very far away.", 1.02, -16.5, .45),
     ('And then I ran!', 1.19, -15.5, 4.7), ('Straight at the wave!', 1.19, -15.5, .12), ('With the moon behind me!', 1.19, -15.5, .12),
     ('I swung it once.', 1.19, -15.5, .55), ('I swung it twice.', 1.19, -15.5, .30), ('And I threw it, back over the sea!', 1.14, -15.5, .30),
     ('The wave stopped.', 1.1, -16, .95), ('It turned around.', 1.1, -16, .40), ('And it ran after the moon.', 1.15, -16, .25), ('Good boy.', 1.05, -16, .70),
     ('Now nobody laughs at my string.', 1.19, -16, 1.10), ('Everyone wants to hold it.', 1.19, -16, .12), ('So yesterday, I let Dex hold it.', 1.19, -16, .22), ('Just for one second.', 1.12, -16, .16), ('He let go.', 1.04, -16, .75), ('@d2', 1.0, -17, .55)]
SIDET = {'@d1': ["Where's", 'the', 'rest', 'of', 'it?'], '@d2': ['Oops.'], '@m1': ['Jake!', 'Run!']}
SIDEW = {'@d1': [(0.0, 0.85), (0.85, 0.98), (0.98, 1.47), (1.47, 1.66), (1.66, 2.03)], '@d2': [(0.15, 0.68)], '@m1': [(0.0, 0.56), (0.89, 1.45)]}
HL = {'balloon', 'whale', 'star', 'string', 'bus', 'moon', 'puppy', 'melon', 'nope', 'seagull', 'wave', 'soup', 'go'}
VOICE = dict(d1=(255, 150, 130), d2=(255, 150, 130), m1=(160, 235, 205))
