"""cover: python3 cover_ms.py out.png"""
import sys; OUT=sys.argv[1]; sys.argv=['x','y']
from film_ms import *
story.captions=lambda fr,T_: None
def cov(T_,u,d):
    b=B(); w=0.; HM=beast(b,(0,0,-1.0),0.,1.22,pitch=.06,jaw=.72,ears=((.1,.34),(-.1,.34)),paws=True,paw_x=3.0); o=jake(b,(0.05,0,3.5),.0,expr='smile',arms={'r':(-2.05,-.42),'l':(0,.06)},head=(0,0,0))
    [char(b,(x,0,z),-x*.12,lk,expr='shock',arms={'l':(-2.05,-.26),'r':(-2.05,-.26)}) for x,z,lk in ((-1.65,2.5,'c1'),(1.75,2.4,'c4'))]
    return dict(dyn=b,cam=dict(eye=(.1,1.75,9.6),tgt=(0,2.75,0.),fov=50),env=at_env(DAY,(0,0,1.6)),tone='pop')
FN['cov']=cov; e=story.engine(); fr=story.frame(e,dict(name='cov',t0=0.,t1=1.),.2,0); e.close()
def big_(fr,txt,sz,col,cy,rot=0):
    f=ImageFont.truetype(FB,sz); sw=sz//8; w=int(f.getlength(txt))+2*sw+80; im=Image.new('RGBA',(w,int(sz*1.7)),(0,0,0,0)); d=ImageDraw.Draw(im); c=(w/2,sz*.85)
    d.text((c[0]+8,c[1]+14),txt,font=f,fill=(0,0,0,170),anchor='mm',stroke_width=sw,stroke_fill=(0,0,0,170)); d.text(c,txt,font=f,fill=col+(255,),anchor='mm',stroke_width=sw,stroke_fill=(18,16,30,255))
    if rot: im=im.rotate(rot,expand=True,resample=Image.BICUBIC)
    blit(fr,pil2np(im),540,cy)
big_(fr,"DON'T MAKE",142,(255,255,255),1425,3); big_(fr,'A SOUND',186,(255,214,64),1600,3)
cv2.imwrite(OUT,cv2.cvtColor(fr,cv2.COLOR_RGB2BGR)); cv2.imwrite('cover_s.jpg',cv2.resize(cv2.cvtColor(fr,cv2.COLOR_RGB2BGR),(432,768)))
