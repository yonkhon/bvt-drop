"""python3 tile.py out.jpg cols s01:0,s01:.2,...  -> stills at half size in one picture"""
import sys; out,cols,lst=sys.argv[1],int(sys.argv[2]),sys.argv[3]; sys.argv=['x','y']
from film_ml import *
import film_ml as F_M
e=story.engine(); ims=[]
for a in lst.split(','):
    nm,uu=a.split(':'); s=[x for x in story.SH if x['name']==nm][0]; T_=s['t0']+float(uu); fr=story.frame(e,s,T_,int(T_*30)); cv2.putText(fr,f'{nm} {float(uu):.2f}',(24,1890),cv2.FONT_HERSHEY_SIMPLEX,2.,(255,0,255),5); ims.append(cv2.resize(fr,(432,768),interpolation=cv2.INTER_AREA))
while len(ims)%cols: ims.append(np.zeros_like(ims[0]))
cv2.imwrite(out,cv2.cvtColor(np.vstack([np.hstack(ims[k:k+cols]) for k in range(0,len(ims),cols)]),cv2.COLOR_RGB2BGR),[cv2.IMWRITE_JPEG_QUALITY,86]); e.close()
