"""Settings of the example RUNAWAY BED (see cfg.py of the starter for what each line means)"""
NAME = 'Runaway Bed'; TITLE = None; TITLE_OUT = 0; HOLD = 1.34
WHO = dict(jake=dict(brow=(70, 42, 26), iris=(70, 120, 190)), baker=dict(brow=(196, 186, 170), iris=(90, 120, 80), thick=54), finch=dict(brow=(150, 150, 158), iris=(120, 90, 60), lash=1, round=1, old=1), fishy=dict(brow=(40, 30, 26), iris=(80, 100, 90), thick=52),
           clean=dict(brow=(90, 50, 34), iris=(90, 110, 70), lash=1), p1=dict(brow=(60, 40, 30), iris=(110, 80, 50)), p2=dict(brow=(170, 120, 50), iris=(70, 130, 170), lash=1), p3=dict(brow=(30, 24, 24), iris=(70, 50, 40)))
P = [("In this town,", 1.13, -16, .10), ("if you oversleep,", 1.13, -16, .05), ("your bed takes you to school.", 1.13, -16, .03), ("Mine has no brakes.", 1.10, -16, .40), ("MOOOVE!", 1., -13, .60), ("Past the baker!", 1.08, -15, .0), ("Through the fish market!", 1.10, -15, .43), ("Under Mrs Finch's washing!", 1.12, -15, .48),
     ("Don't look down. Don't look down.", 1., -15, 1.88), ("I looked down.", 1., -14, .16), ("AAAAAH!", 1.05, -13, .28), ("Here.", .95, -15, 1.65), ("@c1", 1., -15, .59), ("@c2", 1.05, -15, .0)]
SIDET = {'@c1': ['Jake.'], '@c2': ["It's", 'Sunday.']}; SIDEW = {'@c1': [(.12, .62)], '@c2': [(.15, .44), (.44, 1.01)]}
HL = {'brakes', 'sunday'}; VOICE = dict(c1=(160, 235, 205), c2=(160, 235, 205))
