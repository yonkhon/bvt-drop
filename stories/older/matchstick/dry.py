import sys; sys.argv=['x','none']
from film import *
import traceback
bad=0
for s in SH:
    d=s['t1']-s['t0']
    for k in (0,.2,.45,.6,.8,.98):
        T=round((s['t0']+d*k)*24)/24; T=min(max(T,s['t0']),s['t1']-1/24)
        try: state(T); bpy.context.view_layer.update()
        except Exception as e: bad+=1; print(s['name'],k,repr(e)); traceback.print_exc(limit=-2); break
print('bad',bad)
