import math,numpy as np
from eng2 import *
S=.36  # metres per stud
LOOKS={
 'me':dict(skin='#F2C9A0',hair='#2B1D16',hs='messy',top='#E7E2DA',top2='#3B3F4A',tpat='knitstripes',pants='#2E3A5C',ppat='knit',sleeves='long'),
 'sis':dict(skin='#F2C9A0',hair='#C9461E',hs='pony',top='#2E57B8',top2='#0F1E44',tpat='plaid',pants='#1D1D22',ppat=None,sleeves='long'),
 'mom':dict(skin='#E9B48C',hair='#5A3A26',hs='long',top='#C94F6D',top2='#000000',tpat=None,pants='#3A3F55',ppat='knit',sleeves='long'),
 'kid':dict(skin='#B97A4E',hair='#151012',hs='short',top='#39C6A8',top2='#000000',tpat=None,pants='#1E1E24',ppat=None,sleeves='short'),
 'old':dict(skin='#F0CDA8',hair='#D8D8DC',hs='bald',top='#3A2E2A',top2='#000000',tpat=None,pants='#2A2522',ppat=None,sleeves='long'),
 'pink':dict(skin='#F7D6B8',hair='#F08CC0',hs='bun',top='#1E1E22',top2='#F2F2F2',tpat='knitstripes',pants='#1A2C3A',ppat=None,sleeves='long'),
}
EXPR=dict(smile=1,neutral=2,sad=3,angry=4,shock=5,happy=6,worried=7)
def _tube(b,M,pts,col):
    """smooth tapered hair lock: the points are smoothed (Chaikin), then spheres joined by cylinders"""
    P=np.array(pts,np.float32)
    for _ in range(3):
        Q=[P[0]]
        for a_,b_ in zip(P[:-1],P[1:]):Q+=[.75*a_+.25*b_,.25*a_+.75*b_]
        Q.append(P[-1]);P=np.array(Q)
    pts=[tuple(map(float,q)) for q in P]
    for i,(x,y,z,r) in enumerate(pts):
        b.addM(M@T((x,y,z))@Sc((2*r,2*r,2*r)),col,mesh=SPH)
        if i:
            x0,y0,z0,r0=pts[i-1];d=np.array([x-x0,y-y0,z-z0]);ln=float(np.linalg.norm(d));u=d/ln
            ax=np.cross([0,1,0],u);sn=float(np.linalg.norm(ax));cs=float(u[1])
            if sn<1e-6:R=np.eye(3,dtype=np.float32)
            else:
                k=ax/sn;K=np.array([[0,-k[2],k[1]],[k[2],0,-k[0]],[-k[1],k[0],0]]);ang=math.atan2(sn,cs)
                R=(np.eye(3)+math.sin(ang)*K+(1-math.cos(ang))*K@K).astype(np.float32)
            b.addM(M@T(((x+x0)/2,(y+y0)/2,(z+z0)/2))@Rm(R)@Sc((2*min(r,r0),ln,2*min(r,r0))),col,mesh=CYL)
def char(b,pos,yaw=0.,look='me',walk=0.,swing=1.,arms=None,head=(0.,0.,0.),lean=0.,expr='neutral',mouth=0.,eyes=0.,blink=0.,hold=None,jump=0.,sit=0.):
    L=LOOKS[look] if isinstance(look,str) else look;A=arms or {}
    root=T((pos[0],pos[1]+jump,pos[2]))@Rm(rotY(yaw))@Rm(rotX(lean))
    lp=math.sin(walk)*.7*swing;ap=-math.sin(walk)*.6*swing
    pk=dict(pat=L['ppat'],col2='#000000') if L.get('ppat') else {}
    for side,a in ((-1,lp),(1,-lp)):
        hip=root@T((side*.18,.72,0))@Rm(rotX(a*(1-sit)-sit*1.5708))
        b.addM(hip@T((0,-.36,0))@Sc((.355,.72,.355)),L['pants'],mesh=RBOX,**pk)
    torso=root@T((0,.72,0))
    tk=dict(pat=L['tpat'],col2=L['top2']) if L.get('tpat') else {}
    b.addM(torso@T((0,.36,0))@Sc((.72,.72,.36)),L['top'],mesh=RBOX,**tk)
    out={}
    for side,a0 in ((-1,ap),(1,-ap)):
        k='l' if side<0 else 'r';ax,az=A.get(k,(a0,0.))
        sh=torso@T((side*.54,.6,0))@Rm(rotX(ax))@Rm(rotZ(side*az))
        if L.get('sleeves')=='short':
            b.addM(sh@T((0,-.04,0))@Sc((.355,.36,.355)),L['top'],mesh=RBOX,**tk);b.addM(sh@T((0,-.40,0))@Sc((.35,.36,.35)),L['skin'],mesh=RBOX)
        else:
            b.addM(sh@T((0,-.22,0))@Sc((.355,.72,.355)),L['top'],mesh=RBOX,**tk)
        out[k]=sh@T((0,-.6,.0))
    hy,hp,hr=head
    hd=torso@T((0,.74,0))@Rm(rotY(hy))@Rm(rotX(hp))@Rm(rotZ(hr))
    b.addM(hd@T((0,.22,0))@Sc((.47,.44,.47)),L['skin'],mesh=CYL,face=(EXPR.get(expr,2),mouth,eyes,blink))
    hc=L['hair'];hs=L['hs']
    if hs=='messy':
        b.addM(hd@T((0,.4,-.03))@Sc((.56,.32,.56)),hc,mesh=SPH);b.addM(hd@T((0,.28,-.16))@Sc((.54,.36,.3)),hc,mesh=SPH)
        b.addM(hd@T((-.06,.41,.17))@Rm(rotZ(.25))@Rm(rotX(.5))@Sc((.34,.09,.22)),hc,mesh=SPH);b.addM(hd@T((.13,.4,.16))@Rm(rotZ(-.4))@Rm(rotX(.45))@Sc((.22,.08,.2)),hc,mesh=SPH)
        b.addM(hd@T((-.24,.3,.02))@Sc((.1,.22,.3)),hc,mesh=SPH);b.addM(hd@T((.24,.3,.02))@Sc((.1,.22,.3)),hc,mesh=SPH)
    elif hs=='short':b.addM(hd@T((0,.42,-.01))@Sc((.5,.18,.5)),hc,mesh=SPH);b.addM(hd@T((0,.32,-.12))@Sc((.5,.3,.3)),hc,mesh=SPH)
    elif hs=='bun':
        b.addM(hd@T((0,.42,-.02))@Sc((.52,.22,.52)),hc,mesh=SPH);b.addM(hd@T((0,.6,-.08))@Sc((.24,.22,.24)),hc,mesh=SPH);b.addM(hd@T((0,.3,-.14))@Sc((.52,.34,.3)),hc,mesh=SPH)
        b.addM(hd@T((-.2,.32,.12))@Sc((.16,.26,.16)),hc,mesh=SPH);b.addM(hd@T((.2,.32,.12))@Sc((.16,.26,.16)),hc,mesh=SPH)
    elif hs=='long':
        b.addM(hd@T((0,.42,-.02))@Sc((.54,.24,.54)),hc,mesh=SPH);b.addM(hd@T((0,.06,-.2))@Sc((.56,.66,.22)),hc);b.addM(hd@T((-.24,.12,.0))@Sc((.1,.5,.36)),hc);b.addM(hd@T((.24,.12,.0))@Sc((.1,.5,.36)),hc)
    elif hs in('pony','long2','pig'):
        # crown + a hair "shell" over the back half of the head (cylinder pushed back so the face stays clear)
        tie=L.get('tie','#F2C94C')
        b.addM(hd@T((0,.425,-.02))@Sc((.53,.24,.53)),hc,mesh=SPH)
        b.addM(hd@T((0,.27,-.055))@Sc((.505,.38,.505)),hc,mesh=CYL)
        b.addM(hd@T((0,.09,-.09))@Sc((.48,.1,.36)),hc,mesh=SPH)
        # side-swept fringe, kept above the eyes
        b.addM(hd@T((-.06,.41,.19))@Rm(rotZ(.3))@Rm(rotX(-.35))@Sc((.34,.1,.12)),hc,mesh=SPH)
        b.addM(hd@T((.11,.405,.19))@Rm(rotZ(-.22))@Rm(rotX(-.35))@Sc((.22,.085,.1)),hc,mesh=SPH)
        # thin strands framing the face
        for s_ in (-1,1):b.addM(hd@T((s_*.232,.27,.075))@Rm(rotZ(s_*.08))@Sc((.055,.3,.1)),hc,mesh=SPH)
        if hs=='pony':
            b.addM(hd@T((0,.455,-.24))@Rm(rotX(1.0))@Sc((.15,.07,.15)),tie,mesh=CYL)
            _tube(b,hd,[(0,.49,-.28,.09),(.03,.47,-.38,.105),(.09,.34,-.42,.095),(.15,.19,-.4,.08),(.19,.06,-.35,.06),(.2,-.04,-.3,.035)],hc)
        elif hs=='pig':
            for s_ in (-1,1):
                b.addM(hd@T((s_*.25,.32,-.1))@Rm(rotZ(s_*1.2))@Sc((.13,.06,.13)),tie,mesh=CYL)
                _tube(b,hd,[(s_*.29,.32,-.1,.075),(s_*.33,.22,-.1,.08),(s_*.34,.1,-.09,.07),(s_*.33,-.02,-.08,.05),(s_*.31,-.1,-.07,.03)],hc)
        else:
            b.addM(hd@T((0,.1,-.15))@Sc((.5,.62,.22)),hc,mesh=CYL)
            for s_ in (-1,1):b.addM(hd@T((s_*.215,.1,-.02))@Sc((.1,.56,.26)),hc,mesh=CYL)
            b.addM(hd@T((.235,.34,.1))@Rm(rotZ(-.5))@Sc((.07,.05,.07)),tie,mesh=SPH)
    elif hs=='bald':b.addM(hd@T((0,.2,-.18))@Sc((.5,.2,.2)),hc,mesh=SPH)
    out['head']=hd;out['root']=root;return out
# ---------------------------------------------------------------- town kit
PASTEL=['#F4B6C2','#B8E0D2','#C7B8EA','#FFD3A5','#A8D8F0','#FFF1A8','#D9F0B0','#F7C59F']
ROOFS=['#C0504D','#5A6A84','#3E7C59','#8A5A44','#4A4F8C']
def house(b,x,z,face=1,w=8.,d=7.,h=5.,col='#F4B6C2',roof='#C0504D',door='#E23B3B',seed=0):
    """face=+1: front faces +x"""
    r=np.random.default_rng(seed);R=rotY(0 if face>0 else math.pi);base=T((x,0,z))@Rm(R)
    def A(p,s,c,**k):b.addM(base@T(p)@Sc(s),c,**k)
    A((0,h/2,0),(d,h,w),col)
    for zz in (-w/2,w/2):A((d/2,h/2,zz),(.22,h,.22),'#FFFFFF')
    b.addM(base@T((0,h+1.2,0))@Rm(rotY(math.pi/2))@Sc((d+.8,2.4,w+.9)),roof,mesh=WEDGE)
    A((d/2+.06,h-.02,0),(.16,.24,w+.6),'#FFFFFF')
    A((-d/4,h+1.4,w/4),(.8,2.2,.8),'#B0695A')
    fx=d/2+.02
    A((fx+.02,1.25,-w*.12),(.08,2.5,1.3),door);b.addM(base@T((fx+.1,1.2,-w*.12+.42))@Sc((.14,.14,.14)),'#F2C94C',mesh=SPH)
    A((fx+.5,.12,-w*.12),(1.,.24,1.9),'#D9D4CC')
    for zz,yy in ((w*.25,1.5),(-w*.32,3.7),(w*.25,3.7)):
        A((fx,yy,zz),(.12,1.5,1.6),'#FFFFFF');A((fx+.04,yy,zz),(.06,1.25,1.35),'#BFE3F7',emis=.25);A((fx+.08,yy,zz),(.04,1.25,.1),'#FFFFFF');A((fx+.08,yy,zz),(.04,.1,1.35),'#FFFFFF')
    # fence + lawn
    for zz in np.arange(-w/2+.3,w/2,.55):
        if abs(zz-(-w*.12))<1.1:continue
        A((d/2+3.2,.45,zz),(.12,.9,.2),'#FFFFFF')
    for y_ in (.35,.7):A((d/2+3.2,y_,-w*.12-1.2-(w/2-w*.12-1.2)/2+.0),(.08,.1,w/2-w*.12-1.0),'#FFFFFF')
    for k in range(3):b.addM(base@T((d/2+1.0,.35,w*.38-k*.7))@Sc((.7,.6,.7)),'#4CAF50',mesh=SPH)
def tree(b,x,z,h=4.5,seed=0):
    r=np.random.default_rng(seed);b.add((x,h*.35,z),(.45,h*.7,.45),'#8A5A3B',mesh=CYL)
    for i in range(4):
        s=r.uniform(2.,2.8);b.add((x+r.uniform(-.7,.7),h*.75+r.uniform(-.2,.9),z+r.uniform(-.7,.7)),(s,s*.9,s),['#5DBB46','#4EA83C','#6BC653'][i%3],mesh=SPH)
def cloud(b,x,y,z,s=1.,seed=0):
    r=np.random.default_rng(seed)
    for i in range(6):k=r.uniform(.6,1.);b.add((x+r.uniform(-3,3)*s,y+r.uniform(-.6,.8)*s,z+r.uniform(-1,1)*s),(4.2*k*s,3*k*s,4.2*k*s),'#FFFFFF',mesh=SPH,emis=.55,fog=.2)
def town(seed=4,z0=-90,z1=50):
    st=B();r=np.random.default_rng(seed)
    st.add((0,-.5,-20),(500,1,500),'#6CC24A')
    st.add((0,.01,(z0+z1)/2),(9,.04,z1-z0),'#55585F')
    for z in np.arange(z0,z1,4.):st.add((0,.04,z),(.18,.02,2.),'#F4D35E')
    for s in (-1,1):st.add((s*6.,.08,(z0+z1)/2),(3.,.16,z1-z0),'#D6D3CC');st.add((s*4.6,.1,(z0+z1)/2),(.2,.2,z1-z0),'#BDB8AE')
    for s in (-1,1):
        z=z0;k=0
        while z<z1:
            w=float(r.uniform(8,10));house(st,s*(7.5+3.4+3.5),z+w/2,face=-s,w=w-1.2,d=7.,h=float(r.uniform(4.6,5.6)),col=PASTEL[int(r.integers(len(PASTEL)))],roof=ROOFS[int(r.integers(len(ROOFS)))],door=['#E23B3B','#2F6FDF','#F2C94C','#2FAF6F'][int(r.integers(4))],seed=int(r.integers(1e6)))
            if r.random()<.6:tree(st,s*(7.5+1.2),z+w/2+w*.35,h=float(r.uniform(4,5.5)),seed=int(r.integers(1e6)))
            z+=w;k+=1
    for i in range(10):cloud(st,r.uniform(-90,90),r.uniform(35,60),r.uniform(-200,-120),s=r.uniform(1.2,2.),seed=i)
    for i in range(14):x=r.uniform(-160,160);st.add((x,-4,r.uniform(-260,-200)),(r.uniform(60,110),r.uniform(30,50),40),['#7FC66B','#6DB85C','#8BCF77'][i%3],mesh=SPH,fog=1.)
    return st
SUNNY=dict(L=(.5,.85,.3),sun=(1.12,1.04,.93),sky=(.6,.72,.95),gnd=(.45,.48,.36),fog=(.78,.88,1.),fogd=260.,amb=.66,top=(.3,.56,.95),mid=(.55,.77,1.),hor=(.86,.93,1.),hy=-.2,sp=(.7,.9),sc=(.4,.38,.3),sr=.05,spec=.32,shs=.85,shr=26.)
LOOKS.update({
 'mail':dict(skin='#D9A27E',hair='#3A2A1E',hs='cap',cap='#2A4C8C',top='#3D6FC0',top2='#000000',tpat=None,pants='#24365E',ppat=None,sleeves='short'),
 'teacher':dict(skin='#E8B48A',hair='#6B4A2E',hs='long',top='#6E8F5A',top2='#000000',tpat='knit',pants='#3A3A44',ppat=None,sleeves='long'),
 'k1':dict(skin='#F2C9A0',hair='#E8C15A',hs='short',top='#E0574F',top2='#000000',tpat=None,pants='#2E3A5C',ppat='knit',sleeves='short'),
 'k2':dict(skin='#8C5A3C',hair='#120E0C',hs='bun',top='#F2A93B',top2='#FFFFFF',tpat='stripes',pants='#2A2A30',ppat=None,sleeves='long'),
 'k3':dict(skin='#F7D6B8',hair='#3A2418',hs='messy',top='#5B4BC4',top2='#000000',tpat=None,pants='#1D1D22',ppat=None,sleeves='long'),
 'n1':dict(skin='#F0CDA8',hair='#9A6A3A',hs='short',top='#45A06A',top2='#2B6A44',tpat='plaid',pants='#3A3F55',ppat=None,sleeves='long'),
 'n2':dict(skin='#C98E62',hair='#151012',hs='long',top='#E86A9A',top2='#000000',tpat=None,pants='#2A2A30',ppat='knit',sleeves='short'),
})
_char=char
def char(b,pos,yaw=0.,look='me',**kw):
    L=LOOKS[look] if isinstance(look,str) else look
    if L.get('hs')=='cap':
        L2=dict(L);L2['hs']='short';o=_char(b,pos,yaw,L2,**kw);hd=o['head']
        b.addM(hd@T((0,.47,0))@Sc((.52,.14,.52)),L['cap'],mesh=CYL);b.addM(hd@T((0,.42,.27))@Sc((.4,.05,.2)),L['cap']);return o
    return _char(b,pos,yaw,look,**kw)
# ---------------------------------------------------------------- interiors (built far from the street)
HOUSE_X=200.;SCHOOL_X=-200.
def room(st,cx,cz,w,d,h,wall,floor,ceil='#F4F1EA',open_sides=()):
    st.add((cx,-.05,cz),(w,.1,d),floor,tex=.06,texres=3.)
    st.add((cx,h+.05,cz),(w,.1,d),ceil)
    if 'n' not in open_sides:st.add((cx,h/2,cz-d/2),(w,h,.2),wall)
    if 's' not in open_sides:st.add((cx,h/2,cz+d/2),(w,h,.2),wall)
    if 'w' not in open_sides:st.add((cx-w/2,h/2,cz),(.2,h,d),wall)
    if 'e' not in open_sides:st.add((cx+w/2,h/2,cz),(.2,h,d),wall)
    st.add((cx,.08,cz-d/2+.12),(w,.16,.05),'#FFFFFF');st.add((cx-w/2+.12,.08,cz),(.05,.16,d),'#FFFFFF')
def window_in(st,x,y,z,w,h,axis='z',sky='#BFE6FF'):
    if axis=='z':st.add((x,y,z),(w+.2,h+.2,.08),'#FFFFFF');st.add((x,y,z+.03),(w,h,.04),sky,emis=.9);st.add((x,y,z+.06),(.08,h,.03),'#FFFFFF');st.add((x,y,z+.06),(w,.08,.03),'#FFFFFF')
    else:st.add((x,y,z),(.08,h+.2,w+.2),'#FFFFFF');st.add((x+.03,y,z),(.04,h,w),sky,emis=.9);st.add((x+.06,y,z),(.03,h,.08),'#FFFFFF');st.add((x+.06,y,z),(.03,.08,w),'#FFFFFF')
def interiors():
    st=B();X=HOUSE_X
    # bedroom: x in [X-3,X+3], z in [-3,3]; door on east wall at z=1.2 opening into hallway (x X+3..X+6)
    st.add((X,-.045,0),(6,.1,6),'#C8935A',tex=.05,texres=2.);st.add((X,3.25,0),(6,.1,6),'#F4F1EA')
    st.add((X,1.6,-3),(6,3.2,.2),'#8FB4E8');st.add((X,1.6,3),(6,3.2,.2),'#8FB4E8');st.add((X-3,1.6,0),(.2,3.2,6),'#8FB4E8')
    st.add((X+3,1.6,-1.25),(.2,3.2,3.5),'#8FB4E8');st.add((X+3,1.6,2.65),(.2,3.2,.7),'#8FB4E8');st.add((X+3,2.75,1.6),(.2,.9,1.4),'#8FB4E8')
    for zz in (.9,2.3):st.add((X+3,1.15,zz),(.26,2.3,.1),'#FFFFFF')
    st.add((X+3,2.33,1.6),(.26,.1,1.5),'#FFFFFF')
    window_in(st,X-1.,1.8,-2.88,1.8,1.4,'z')
    st.add((X-1.8,.3,-1.6),(2.0,.6,2.6),'#A0703F');st.add((X-1.8,.68,-1.6),(1.9,.2,2.5),'#FFFFFF');st.add((X-1.8,.82,-1.25),(1.92,.1,1.8),'#E05A5A');st.add((X-1.8,.86,-2.55),(1.2,.18,.5),'#FFFFFF');st.add((X-1.8,.85,-2.88),(2.0,1.2,.1),'#A0703F')
    st.add((X+1.6,.75,-2.55),(1.6,.08,.8),'#D9B07A');st.add((X+.9,.37,-2.55),(.08,.74,.7),'#D9B07A');st.add((X+2.3,.37,-2.55),(.08,.74,.7),'#D9B07A');st.add((X+1.6,1.2,-2.85),(.6,.45,.05),'#2E2E36');st.add((X+1.6,1.2,-2.82),(.54,.38,.02),'#7FD6FF',emis=.5)
    for i,(c,zz) in enumerate((('#F2C94C',-.8),('#E05A5A',.4))):st.add((X-2.88,1.9,zz),(.04,.9,.7),c)
    st.add((X+.2,.02,.4),(2.2,.02,1.6),'#E6A6C9')
    # hallway: x X+3..X+7, z -1..4
    st.add((X+5,-.045,3),(4,.1,8),'#C8935A',tex=.05,texres=2.);st.add((X+5,3.25,3),(4,.1,8),'#F4F1EA')
    st.add((X+7,1.6,3),(.2,3.2,8),'#F2E6C9');st.add((X+5,1.6,-1),(4,3.2,.2),'#F2E6C9');st.add((X+5,1.6,7),(4,3.2,.2),'#F2E6C9')
    st.add((X+3,1.6,5),(.2,3.2,4),'#F2E6C9');st.add((X+5,.012,3.2),(1.3,.02,6.4),'#7A9BD1');st.add((X+5,.02,3.2),(1.1,.02,6.2),'#9DB8E6')
    window_in(st,X+5,1.8,6.88,1.4,1.2,'z',sky='#FFD9A8')
    for zz,c in ((4.2,'#F7C59F'),(5.6,'#B8E0D2')):st.add((X+6.9,1.75,zz),(.05,.7,.55),'#FFFFFF');st.add((X+6.87,1.75,zz),(.03,.6,.45),c)
    st.add((X+3.11,1.6,-1.25),(.02,3.2,3.5),'#F2E6C9');st.add((X+3.11,1.6,2.65),(.02,3.2,.7),'#F2E6C9');st.add((X+3.11,2.75,1.6),(.02,.9,1.4),'#F2E6C9')
    st.add((X+6.9,1.7,1.5),(.05,.9,1.2),'#C7B8EA');st.add((X+6.88,1.7,1.5),(.03,.8,1.1),'#FFF4D6',emis=.2)
    # kitchen: x X-3..X+3, z 8..14
    K=11.
    st.add((X,-.045,K),(6,.1,6),'#E8E2D6',tex=.05,texres=2.);st.add((X,3.25,K),(6,.1,6),'#F4F1EA')
    for (p,s,c) in (((X,1.6,K-3),(6,3.2,.2),'#FFE9B8'),((X,1.6,K+3),(6,3.2,.2),'#FFE9B8'),((X-3,1.6,K),(.2,3.2,6),'#FFE9B8'),((X+3,1.6,K),(.2,3.2,6),'#FFE9B8')):st.add(p,s,c)
    st.add((X-2.55,.45,K),(.9,.9,5.6),'#FFFFFF');st.add((X-2.55,.93,K),(1.,.08,5.7),'#7A8794');st.add((X-2.85,2.2,K),(.6,.8,5.6),'#FFFFFF')
    st.add((X+2.5,1.0,K-2.4),(.9,2.0,.9),'#DDE3E8');st.add((X+2.04,1.3,K-2.1),(.04,.5,.05),'#9AA3AD')
    st.add((X+.6,.75,K+.8),(1.6,.08,1.1),'#B5864F');[st.add((X+.6+dx,.37,K+.8+dz),(.08,.74,.08),'#8A6238') for dx in (-.7,.7) for dz in (-.45,.45)]
    window_in(st,X,1.9,K+2.88,1.8,1.2,'z',sky='#CDEBFF')
    # classroom
    S_=SCHOOL_X
    st.add((S_,-.045,0),(10,.1,10),'#D8D2C2',tex=.04,texres=1.);st.add((S_,3.45,0),(10,.1,10),'#F4F1EA')
    for (p,s,c) in (((S_,1.7,-5),(10,3.4,.2),'#F3E3B5'),((S_,1.7,5),(10,3.4,.2),'#F3E3B5'),((S_-5,1.7,0),(.2,3.4,10),'#F3E3B5'),((S_+5,1.7,0),(.2,3.4,10),'#F3E3B5')):st.add(p,s,c)
    st.add((S_,1.75,-4.86),(5.,1.7,.08),'#2F6B4F');st.add((S_,.85,-4.82),(5.1,.1,.15),'#B5864F')
    for (a,b_) in (((-1.8,1.9),(-1.0,1.9)),((-1.4,2.3),(-1.4,1.5)),((.4,2.1),(1.6,2.1)),((.4,1.7),(1.6,1.7))):
        x0,y0=a;x1,y1=b_;st.add((S_+(x0+x1)/2,(y0+y1)/2,-4.8),(abs(x1-x0)+.06,abs(y1-y0)+.06,.02),'#F2F2F2')
    for zz in (-2.,1.,3.5):window_in(st,S_+4.88,1.9,zz,1.6,1.3,'x')
    st.add((S_-2.6,.45,-3.2),(1.8,.9,.8),'#9A6B3F')
    DESKS=[]
    for r_ in range(3):
        for c_ in range(3):
            x=S_-2.4+c_*2.4;z=-1.2+r_*2.0;DESKS.append((x,z))
            st.add((x,.95,z),(1.1,.06,.7),'#C99A5E');st.add((x,.47,z),(.06,.95,.06),'#555A63')
            st.add((x,.5,z+.75),(.55,.06,.5),'#4C8BD6');st.add((x,.25,z+.75),(.05,.5,.05),'#555A63');st.add((x,.85,z+1.0),(.55,.6,.06),'#4C8BD6')
    return st,DESKS
SUNNY_IN=dict(SUNNY,shs=0.,amb=1.05,sky=(.9,.92,1.),gnd=(.62,.56,.5),fog=(.9,.9,.9),fogd=400.,spec=.25)
