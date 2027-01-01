import cv2,sys,glob,numpy as np
o=sys.argv[1]; n=int(sys.argv[2]); f=sorted(glob.glob(sys.argv[3])); im=[cv2.imread(q) for q in f]
for q,i in zip(f,im): cv2.putText(i,q[-10:-4],(4,18),0,.55,(0,255,255),2)
while len(im)%n: im.append(np.zeros_like(im[0]))
cv2.imwrite(o,np.vstack([np.hstack(im[k:k+n]) for k in range(0,len(im),n)]),[1,88])
