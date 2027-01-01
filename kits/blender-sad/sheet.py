import sys,cv2,numpy as np
L=sys.argv[2].split(','); n=int(sys.argv[3]) if len(sys.argv)>3 else 5; w=int(sys.argv[4]) if len(sys.argv)>4 else 360; T=[]
for q in L: im=cv2.resize(cv2.imread(f"pf/{q.replace(':','_')}.jpg"),(w,w*16//9),interpolation=cv2.INTER_AREA); cv2.putText(im,q,(6,w*16//9-8),0,.5,(255,255,255),1); T.append(im)
while len(T)%n: T.append(np.zeros_like(T[0]))
cv2.imwrite(sys.argv[1],np.vstack([np.hstack(T[i:i+n]) for i in range(0,len(T),n)]),[1,88])
