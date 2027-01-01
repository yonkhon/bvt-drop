"""python strip.py out.jpg cols width f,f,f...  finished pictures by film frame"""
import sys,glob,os,cv2,numpy as np
from post import frame
F=sorted(int(os.path.basename(f)[:4]) for f in glob.glob('fr/[0-9]*.png')); n=int(sys.argv[2]); w=int(sys.argv[3]); T=[]
for q in sys.argv[4].split(','): im=cv2.resize(frame(int(q),F),(w,w*16//9),interpolation=cv2.INTER_AREA); cv2.putText(im,q,(5,w*16//9-6),0,.45,(255,255,255),1); T.append(im)
while len(T)%n: T.append(np.zeros_like(T[0]))
cv2.imwrite(sys.argv[1],np.vstack([np.hstack(T[i:i+n]) for i in range(0,len(T),n)]),[1,88])
