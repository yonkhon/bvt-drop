"""cover / thumbnail for IG Reels + YouTube Shorts (1080x1920; text kept inside the 3:4 grid crop)
usage: python3 cover.py bg.jpg "LINE ONE" "LINE TWO" out.png [accent_word] [top|mid|bottom]
bg must be a frame WITHOUT burned-in captions (grab it from the reaction shot or a gap, or render a still with captions off)"""
import sys,cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
GF='/usr/share/fonts/truetype/google-fonts/'
def font(sz):
    for p in ('/usr/share/fonts/opentype/inter/InterDisplay-Black.otf',GF+'Poppins-Black.ttf',GF+'Poppins-ExtraBold.ttf',GF+'Poppins-Bold.ttf'):
        try:return ImageFont.truetype(p,sz)
        except OSError:pass
def fit(d,txt,maxw,sz):
    while sz>60 and d.textlength(txt,font=font(sz))>maxw:sz-=4
    return font(sz)
def make(bg,l1,l2,out,accent='',pos='top'):
    YC={'top':.33,'mid':.5,'bottom':.7}[pos]
    im=cv2.cvtColor(cv2.imread(bg),cv2.COLOR_BGR2RGB);im=cv2.resize(im,(1080,1920))
    z=1.08;im=cv2.resize(im,None,fx=z,fy=z);oy=(im.shape[0]-1920)//2;ox=(im.shape[1]-1080)//2;im=im[oy:oy+1920,ox:ox+1080]
    f=im.astype(np.float32)/255;g=f.mean(-1,keepdims=True);f=np.clip(g+(f-g)*1.25,0,1)
    yy=np.linspace(0,1,1920)[:,None,None];f*=np.clip(1-.55*np.exp(-((yy-YC)/.09)**2),0,1)  # darker band behind the text
    P=Image.fromarray((f*255).astype(np.uint8)).convert('RGBA');ov=Image.new('RGBA',P.size,(0,0,0,0));d=ImageDraw.Draw(ov)
    yc=int(YC*1920);ys=(yc-105,yc+110)
    for txt,y,col in ((l1,ys[0],(255,255,255)),(l2,ys[1],(255,214,64))):
        ft=fit(d,txt,980,190)
        words=txt.split();x=540-d.textlength(txt,font=ft)/2
        for w in words:
            c=(255,80,80) if accent and w.strip('?!.,').upper()==accent.upper() else col
            d.text((x+6,y+10),w,font=ft,fill=(0,0,0,150),anchor='lm');d.text((x,y),w,font=ft,fill=c+(255,),anchor='lm',stroke_width=16,stroke_fill=(22,24,58,255))
            x+=d.textlength(w+' ',font=ft)
    tag='BLOCKVILLE TALES';ft2=font(44);w=d.textlength(tag,font=ft2)+60
    ty=300
    d.rounded_rectangle([540-w/2,ty,540+w/2,ty+70],35,fill=(28,30,70,230));d.text((540,ty+36),tag,font=ft2,fill=(255,255,255,255),anchor='mm')
    P.alpha_composite(ov);P.convert('RGB').save(out)
if __name__=='__main__':make(*sys.argv[1:7])
