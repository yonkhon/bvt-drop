"""cover.png/jpg: frame 26 (the word has landed), no captions"""
import json,cv2,numpy as np,post
from post import *
im=cv2.imread('fr/0026.png'); p=json.load(open('fr/0026.json')); p.update(title=0,f=26,hit=0,flash=0); post.CW.clear(); a=finish(im,p,26,2.2).astype(np.float32)
for t,y,c,s in (("TO HER I'M",190,(255,255,255),128),('JUST A...',325,(255,214,64),128)): blit(a,text(t,s,c,16),540,y)
o=np.clip(a,0,255).astype(np.uint8); cv2.imwrite('cover.png',o); cv2.imwrite('cover.jpg',o,[1,92]); cv2.imwrite('c.jpg',cv2.resize(o,(432,768)))
