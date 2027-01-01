"""python3 sheets.py out.jpg n s07 s08 ... : n frames of each finished shot in a row"""
import sys,cv2,numpy as np
out,n,names=sys.argv[1],int(sys.argv[2]),sys.argv[3:]; rows=[]
for nm in names:
    c=cv2.VideoCapture(f'scenes/{nm}.mp4'); fr=[]
    while True:
        ok,f=c.read()
        if not ok: break
        fr.append(cv2.resize(f,(216,384),interpolation=cv2.INTER_AREA))
    g=[fr[round(i*(len(fr)-1)/(n-1))].copy() for i in range(n)]; cv2.putText(g[0],nm,(6,24),0,.8,(255,0,255),2); rows.append(np.hstack(g))
cv2.imwrite(out,np.vstack(rows),[1,85])
