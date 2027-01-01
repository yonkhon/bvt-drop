import sys; sys.argv=['x','y']
from film_rl import *
n=[(s['name'],round((s['t1']-s['t0'])*30)) for s in story.SH]; tot=sum(b for a,b in n); a=[];b=[];sa=sb=0
for nm,k in n:
    if sa<=sb: a.append(nm); sa+=k
    else: b.append(nm); sb+=k
open('halfA.txt','w').write(','.join(a)); open('halfB.txt','w').write(','.join(b)); print(tot,sa,sb)
