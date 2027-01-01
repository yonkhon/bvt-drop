"""cover: Jake smiling behind Rico, his shadow is not smiling back. python3 cover_rl.py out.png"""
import sys; OUT=sys.argv[1]; sys.argv=['x','y']
from film_rl import *
story.captions=lambda fr,T_: None
e=story.engine(); s=[x for x in story.SH if x['name']=='s30'][0]; fr=story.frame(e,s,s['t0']+1.22,0); e.close()
def big(fr,txt,sz,col,cy,rot=0):
    f=ImageFont.truetype(FB,sz); sw=sz//8; w=int(f.getlength(txt))+2*sw+80; im=Image.new('RGBA',(w,int(sz*1.7)),(0,0,0,0)); d=ImageDraw.Draw(im); c=(w/2,sz*.85)
    d.text((c[0]+8,c[1]+14),txt,font=f,fill=(0,0,0,170),anchor='mm',stroke_width=sw,stroke_fill=(0,0,0,170)); d.text(c,txt,font=f,fill=col+(255,),anchor='mm',stroke_width=sw,stroke_fill=(18,16,30,255))
    if rot: im=im.rotate(rot,expand=True,resample=Image.BICUBIC)
    blit(fr,pil2np(im),540,cy)
big(fr,'NEVER READ',138,(255,255,255),1400,3); big(fr,'RULE 5',200,(255,214,64),1580,3)
cv2.imwrite(OUT,cv2.cvtColor(fr,cv2.COLOR_RGB2BGR))
