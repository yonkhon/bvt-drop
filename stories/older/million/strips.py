"""3 moments of every shot: python3 strips.py  -> st_1.jpg, st_2.jpg, ..."""
import sys; sys.argv=['x','y']
from film_ml import *
e=story.engine(); ims=[]
for s in story.SH:
    d=s['t1']-s['t0']
    for f in (.12,.5,.9):
        T_=s['t0']+d*f; fr=story.frame(e,s,T_,int(T_*30)); cv2.putText(fr,f"{s['name']} {d*f:.2f}/{d:.2f}",(24,1890),cv2.FONT_HERSHEY_SIMPLEX,1.8,(255,0,255),5); ims.append(cv2.resize(fr,(270,480),interpolation=cv2.INTER_AREA))
e.close(); n=27
for k in range(0,len(ims),n):
    g=ims[k:k+n]
    while len(g)%9: g.append(np.zeros_like(g[0]))
    cv2.imwrite(f'st_{k//n+1}.jpg',cv2.cvtColor(np.vstack([np.hstack(g[j:j+9]) for j in range(0,len(g),9)]),cv2.COLOR_RGB2BGR),[cv2.IMWRITE_JPEG_QUALITY,85])
print(len(ims))
