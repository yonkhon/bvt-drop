"""cover: the man on the tracks, the train behind him, the price, and the question. python3 cover_ml.py out.png"""
import sys; OUT=sys.argv[1]; sys.argv=['x','y']
from film_ml import *
story.captions=lambda fr,T_: None
def cov(T_,u,d):
    b=B(); xf=-15.5; train(b,xf,2); o=leo_sit(b,T_,look=-.05,arms={'l':(-1.0,.5),'r':(-2.6,.3)}); vic(b,VIC_P,PI-.15,arms={'l':(-1.5,.05),'r':(-1.5,.05)},expr='shock',head=(0,.25,0))
    crowd(b,T_,[p for p in MAIN if p[0]<2.2],(0,0,-1.2),'shock',arms='mouth'); hp=over(o,1.5)
    return dict(dyn=b,cam=dict(eye=(4.5,1.5,-1.15),tgt=(-5.2,1.25,.12),fov=57),env=st_env(.92,[headlight(xf,.8),((1.6,2.2,-2.2),6.,(.4,.38,.34))]),tone='pop',bloom=.45,nocap=True,decals=lamps(xf,1.2)+[quest((hp[0],max(hp[1],2.15),hp[2]),k=1.12,hi=360)])
FN['cov']=cov; s=dict(name='cov',t0=0.,t1=1.); e=story.engine(); fr=story.frame(e,s,.0,0); e.close()
def big(fr,txt,sz,col,cy,rot=0):
    f=ImageFont.truetype(FB,sz); sw=sz//8; w=int(f.getlength(txt))+2*sw+80; im=Image.new('RGBA',(w,int(sz*1.7)),(0,0,0,0)); d=ImageDraw.Draw(im); c=(w/2,sz*.85)
    d.text((c[0]+8,c[1]+14),txt,font=f,fill=(0,0,0,170),anchor='mm',stroke_width=sw,stroke_fill=(0,0,0,170)); d.text(c,txt,font=f,fill=col+(255,),anchor='mm',stroke_width=sw,stroke_fill=(18,16,30,255))
    if rot: im=im.rotate(rot,expand=True,resample=Image.BICUBIC)
    blit(fr,pil2np(im),540,cy)
big(fr,'WOULD YOU?',148,(255,214,64),1560,3)
cv2.imwrite(OUT,cv2.cvtColor(fr,cv2.COLOR_RGB2BGR))
