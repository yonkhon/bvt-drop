import sys; sys.argv=['x','none']
import film_sling as F, story, traceback
bad=0
for s in story.SH:
    a=round(s['t0']*30); b=round(s['t1']*30)
    for f in range(a,b,3):
        T_=f/30
        try: o=story.FN[s['name']](T_,T_-s['t0'],s['t1']-s['t0'])
        except Exception as e: bad+=1; print(s['name'],round(T_-s['t0'],2),repr(e)); break
print('bad shots',bad)
