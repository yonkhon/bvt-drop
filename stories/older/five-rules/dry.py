import sys; sys.argv=['x','y']
from film_rl import *
import traceback
bad=0
for s in story.SH:
    for f in (.02,.3,.6,.95):
        d=s['t1']-s['t0']
        try: story.FN[s['name']](s['t0']+d*f,d*f,d)
        except Exception as ex: bad+=1; print(s['name'],f,repr(ex)); traceback.print_exc(limit=-1); break
print('shots',len(story.SH),'bad',bad); print(' '.join(f"{s['name']}:{s['t1']-s['t0']:.2f}" for s in story.SH))
