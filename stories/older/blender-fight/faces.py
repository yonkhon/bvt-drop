"""Jake's faces for the Blender test: big ringed eyes, brows, small mouth, on a transparent square"""
from PIL import Image, ImageDraw
N=1024
def face(nm,brow=0.,eye=1.,mouth='flat',look=(0,0)):
    im=Image.new('RGBA',(N,N),(0,0,0,0)); d=ImageDraw.Draw(im); K=(26,20,30,255)
    for s in (-1,1):
        cx,cy=N/2+s*165,430; h=92*eye
        d.ellipse([cx-62,cy-h,cx+62,cy+h],fill=K); 
        if eye>.35:
            x,y=cx+look[0]*22,cy+look[1]*22; d.ellipse([x-40,cy-h*.72+y-cy,x+40,cy+h*.72+y-cy],fill=(70,120,190,255)); d.ellipse([x-24,y-h*.42,x+24,y+h*.42],fill=K); d.ellipse([x-34,y-h*.62,x-4,y-h*.62+34],fill=(255,255,255,255))
        # brows: brow>0 angry
        x0,x1=cx-92,cx+92; yi,yo=cy-150+70*brow,cy-165-20*brow; a,b=((x0,yo),(x1,yi)) if s<0 else ((x0,yi),(x1,yo)); d.line([a,b],fill=(70,42,26,255),width=40); [d.ellipse([p[0]-20,p[1]-20,p[0]+20,p[1]+20],fill=(70,42,26,255)) for p in (a,b)]
        if brow>.5: d.polygon([(cx-75,cy-h-20),(cx+75,cy-h-20),(cx+(75 if s<0 else -75),cy-h*.34),(cx+(-75 if s<0 else 75),cy-h*.86)],fill=(246,210,174,255))
    m=N/2; y=690
    if mouth=='flat': d.line([m-70,y,m+70,y],fill=K,width=22)
    if mouth=='smirk': d.line([(m-70,y+8),(m-10,y+16),(m+50,y),(m+95,y-34)],fill=K,width=24,joint='curve')
    if mouth=='shout': d.rounded_rectangle([m-85,y-50,m+85,y+75],40,fill=K); d.rounded_rectangle([m-62,y-38,m+62,y-8],10,fill=(255,255,255,255)); d.ellipse([m-50,y+20,m+50,y+70],fill=(214,84,92,255))
    if mouth=='grit': d.rounded_rectangle([m-90,y-34,m+90,y+38],22,fill=K); d.rounded_rectangle([m-74,y-20,m+74,y+24],10,fill=(255,255,255,255)); [d.line([m+x,y-20,m+x,y+24],fill=K,width=8) for x in (-37,0,37)]; d.line([m-74,y+2,m+74,y+2],fill=K,width=7)
    im.resize((512,512),Image.LANCZOS).save(f'f_{nm}.png')
face('calm'); face('angry',1.,.82,'flat'); face('shout',1.,.85,'shout'); face('grit',1.,.8,'grit'); face('smirk',.55,.72,'smirk'); face('wide',-.5,1.12,'flat')
