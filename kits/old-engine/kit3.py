"""horror sets: mirror bathroom (mirrored room behind an opening), living room, dining room, stairs"""
import sys,os,math,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from eng2 import *
from kit2 import *
BX=-400.;LX,LZ=-400.,30.;DX,DZ=-400.,60.;SX_,SZ_=-400.,90.
MIR=dict(x0=BX-.75,x1=BX+.75,y0=1.05,y1=2.3)
def bathroom(st):
    def A(p,s,c,**k):
        st.add(p,s,c,**k);st.add((p[0],p[1],-p[2]),s,c,**k)
    wall='#A9CFC4';tile='#F4F6F5'
    for i in range(8):
        for j in range(7):
            A((BX-1.7+.2125+i*.425,-.02,.2143+j*.4286),(.425,.04,.4286),'#EDEDED' if (i+j)%2 else '#3E4A5C')
    A((BX,2.85,1.5),(3.5,.1,3.0),'#EEF2F2')
    A((BX-1.75,1.4,1.5),(.1,2.8,3.0),wall);A((BX+1.75,1.4,1.5),(.1,2.8,3.0),wall)
    A((BX-1.69,.55,1.5),(.03,1.1,3.0),tile);A((BX+1.69,.55,1.5),(.03,1.1,3.0),tile)
    A((BX-.68,1.4,3.0),(2.1,2.8,.1),wall);A((BX+1.5,1.4,3.0),(.5,2.8,.1),wall);A((BX+.8,2.45,3.0),(.9,.7,.1),wall)
    A((BX+.8,1.05,2.97),(.9,2.1,.06),'#F7F4EE');A((BX+.42,1.0,2.92),(.06,.06,.06),'#C8CDD2',mesh=SPH)
    # north wall (the mirror plane z=0) with the mirror opening
    for p,s in (((BX-1.25,1.4,0),(1.0,2.8,.1)),((BX+1.25,1.4,0),(1.0,2.8,.1)),((BX,.525,0),(1.5,1.05,.1)),((BX,2.55,0),(1.5,.5,.1))):st.add(p,s,wall)
    st.add((BX,.55,.06),(3.4,1.1,.02),tile)
    for z in (.065,-.065):
        st.add((BX,MIR['y1']+.04,z),(1.62,.08,.03),'#D9DDE0');st.add((BX,MIR['y0']-.04,z),(1.62,.08,.03),'#D9DDE0')
        st.add((BX-.79,1.675,z),(.08,1.33,.03),'#D9DDE0');st.add((BX+.79,1.675,z),(.08,1.33,.03),'#D9DDE0')
    A((BX,.42,.3),(1.5,.84,.5),'#C9B28F');A((BX,.88,.3),(1.6,.06,.58),'#F6F6F6');A((BX,.905,.32),(.55,.02,.36),'#DDE6EA',mesh=CYL)
    A((BX,1.0,.1),(.05,.18,.05),'#C8CDD2',mesh=CYL);A((BX,1.08,.17),(.045,.045,.16),'#C8CDD2')
    for k,dx in enumerate((-.25,.25)):A((BX+dx,.42,.56),(.6,.7,.02),'#BFA683');A((BX+dx*.2,.6,.58),(.12,.03,.02),'#8A7458')
    A((BX+.6,.97,.14),(.11,.16,.11),'#7FC8F8',mesh=CYL);A((BX+.58,1.1,.14),(.02,.16,.02),'#F2C94C');A((BX+.62,1.1,.15),(.02,.16,.02),'#E05A5A')
    A((BX-.62,.95,.16),(.08,.1,.08),'#F7A8C4',mesh=CYL)
    A((BX-1.25,.28,2.0),(.85,.56,1.7),'#FFFFFF');A((BX-1.25,.55,2.0),(.7,.04,1.55),'#E7F0F4')
    A((BX-.83,1.6,2.0),(.02,1.9,1.7),'#9FD3E6');A((BX-1.25,2.55,2.0),(.85,.03,.03),'#C8CDD2')
    A((BX+1.66,1.45,1.6),(.05,.04,.7),'#C8CDD2');A((BX+1.63,1.2,1.6),(.04,.5,.6),'#F28CA8')
    A((BX,.012,1.05),(.9,.02,.55),'#9DB8E6')
    A((BX,2.79,1.3),(.5,.05,.5),'#FFF6E0',mesh=CYL,emis=1.2)
def window_dyn(bb,p,w,h,axis,col,emis=.9,mirror=False):
    def A(pp,s,c,**k):
        bb.add(pp,s,c,**k)
        if mirror:bb.add((pp[0],pp[1],-pp[2]),s,c,**k)
    x,y,z=p
    if axis=='x':
        A((x,y,z),(.06,h+.16,w+.16),'#FFFFFF');A((x-.02,y,z),(.04,h,w),col,emis=emis);A((x-.05,y,z),(.03,h,.06),'#FFFFFF');A((x-.05,y,z),(.03,.06,w),'#FFFFFF')
    else:
        A((x,y,z),(w+.16,h+.16,.06),'#FFFFFF');A((x,y,z-.02*np.sign(z or 1)),(w,h,.04),col,emis=emis);A((x,y,z-.05*np.sign(z or 1)),(.06,h,.03),'#FFFFFF');A((x,y,z-.05*np.sign(z or 1)),(w,.06,.03),'#FFFFFF')
def bath_window(bb,col,emis):window_dyn(bb,(BX+1.69,1.95,2.1),.8,.7,'x',col,emis,mirror=True)
def mirror_char(bb,pos,yaw,look,arms=None,head=(0.,0.,0.),walk=0.,**kw):
    A=arms or {};a2={}
    if 'l' in A:a2['r']=A['l']
    if 'r' in A:a2['l']=A['r']
    return char(bb,(pos[0],pos[1],-pos[2]),math.pi-yaw,look,arms=a2 or None,head=(-head[0],head[1],-head[2]),walk=walk+math.pi,**kw)
def living(st):
    room(st,LX,LZ,5.,5.,2.8,'#7D5E4E','#8A5A3B')
    st.add((LX,.012,LZ-.2),(2.6,.02,2.0),'#6E3B5E');st.add((LX,.02,LZ-.2),(2.2,.02,1.6),'#94557F')
    ax,az=LX-.8,LZ-1.4
    st.add((ax,.225,az),(1.05,.45,.95),'#7A2E2E');st.add((ax,.85,az-.42),(1.05,1.1,.2),'#7A2E2E')
    for s in (-1,1):st.add((ax+s*.47,.62,az),(.16,.35,.95),'#6A2626')
    st.add((LX+.35,.75,LZ-1.95),(.05,1.5,.05),'#2E2A28');st.add((LX+.35,.02,LZ-1.95),(.4,.04,.4),'#2E2A28',mesh=CYL)
    st.add((LX+.35,1.62,LZ-1.95),(.5,.38,.5),'#FFD9A0',mesh=CYL,emis=.9)
    st.add((LX-2.3,1.1,LZ+.6),(.35,2.2,1.6),'#5A3A26')
    r=np.random.default_rng(2)
    for sh in range(4):
        y=.35+sh*.5;st.add((LX-2.25,y-.2,LZ+.6),(.33,.04,1.5),'#4A2E1E');z=LZ-.1
        while z<LZ+1.3:
            w=r.uniform(.06,.12);st.add((LX-2.2,y,z+w/2),(.22,r.uniform(.28,.38),w),['#B23A48','#2E6E8E','#D9A441','#3D7A4E','#E8E2D6'][int(r.integers(5))]);z+=w+.01
    st.add((LX+2.38,1.5,LZ-.4),(.05,.7,.55),'#3A2A20');st.add((LX+2.35,1.5,LZ-.4),(.03,.6,.45),'#C9B48A')
    st.add((LX+1.6,.3,LZ+1.2),(1.1,.6,.6),'#4E3A30')
def dining(st):
    room(st,DX,DZ,5.,5.,2.8,'#C9B79C','#7A5233')
    st.add((DX,.95,DZ),(2.1,.06,1.2),'#9B6A3E')
    for sx in (-.95,.95):
        for sz in (-.5,.5):st.add((DX+sx,.47,DZ+sz),(.07,.92,.07),'#7A5233')
    st.add((DX,.985,DZ),(1.6,.01,.5),'#E8DCC8')
    CH=[(-.55,-.85,0.),(.55,-.85,0.),(-.55,.85,math.pi),(.55,.85,math.pi)]
    for x,z,yw in CH:
        bz=-.25 if yw==0 else .25
        st.add((DX+x,.5,DZ+z),(.5,.06,.5),'#6E4A2C');st.add((DX+x,.82,DZ+z+bz),(.5,.6,.06),'#6E4A2C')
        for dx in (-.21,.21):
            for dz in (-.21,.21):st.add((DX+x+dx,.25,DZ+z+dz),(.05,.5,.05),'#5A3A22')
        st.add((DX+x,1.0,DZ+z*.55),(.36,.02,.36),'#FFFFFF',mesh=CYL);st.add((DX+x+.25,1.06,DZ+z*.5),(.07,.12,.07),'#E8F4FA',mesh=CYL)
    st.add((DX,1.04,DZ),(.3,.1,.3),'#E6D2B0',mesh=CYL);st.add((DX,1.12,DZ),(.22,.08,.22),'#F2C94C',mesh=SPH)
    st.add((DX,2.6,DZ),(.04,.4,.04),'#2E2A28');st.add((DX,2.32,DZ),(.6,.26,.6),'#F7E7C6',mesh=CYL,emis=.6)
    st.add((DX-2.38,1.6,DZ+1.3),(.05,.8,.6),'#5A4636');st.add((DX-2.35,1.6,DZ+1.3),(.03,.7,.5),'#9DB0A0')
    st.add((DX+1.8,.5,DZ-2.2),(1.2,1.0,.5),'#8A6A4E');st.add((DX+1.8,1.02,DZ-2.2),(1.25,.04,.55),'#6E5038')
    return CH
def stairs(st):
    w='#B9A58C';room(st,SX_,SZ_,2.,8.,5.4,w,'#7A5233',open_sides=())
    for k in range(13):
        z=SZ_-1.6+k*.28;y=(k+1)*.2;st.add((SX_,y/2,z),(1.6,y,.28),'#8A5A3B' if k%2 else '#7F5336');st.add((SX_,y-.01,z-.1),(1.6,.02,.08),'#5E3C24')
    st.add((SX_,2.55,SZ_+2.85),(1.6,.1,2.3),'#8A5A3B');st.add((SX_,1.3,SZ_+1.85),(1.8,2.6,.06),'#A8957C')
    for k in range(0,13,2):
        z=SZ_-1.6+k*.28;y=(k+1)*.2;st.add((SX_+.75,y+.45,z),(.04,.9,.04),'#F2EDE4')
    L=math.hypot(13*.28,13*.2);ang=math.atan2(13*.2,13*.28)
    st.addM(T((SX_+.75,1.3+.9,SZ_+.22))@Rm(rotX(-ang))@Sc((.07,.07,L)),'#5E3C24')
    st.add((SX_-.98,3.6,SZ_+1.),(.04,.9,.7),'#FFFFFF');st.add((SX_-.96,3.6,SZ_+1.),(.03,.8,.6),'#1C2A44',emis=.3)
def stair_y(z):return float(np.clip((z-(SZ_-1.74))/.28+.5,0,13))*.2
def sets():
    st=town();ins,_=interiors();st.extend(ins);bathroom(st);living(st);CH=dining(st);stairs(st);return st,CH
NIGHT_BATH=lambda f=1.:dict(SUNNY_IN,L=(.35,.94,0.),sun=(.18,.2,.28),amb=.42,sky=(.36,.42,.62),gnd=(.22,.2,.22),fog=(.1,.1,.14),fogd=400.,spec=.35,
    lights=[((BX,2.55,1.3),4.8,(.85*f,.72*f,.5*f)),((BX,2.55,-1.3),4.8,(.85*f,.72*f,.5*f)),((BX,1.6,.9),2.2,(.2*f,.18*f,.14*f)),((BX,1.6,-.9),2.2,(.2*f,.18*f,.14*f))])
DAY_BATH=dict(SUNNY_IN,L=(.35,.94,0.),sun=(.5,.48,.44),amb=1.,sky=(.92,.94,1.),gnd=(.6,.58,.55),spec=.3,
    lights=[((BX,2.55,1.3),5.,(.4,.38,.32)),((BX,2.55,-1.3),5.,(.4,.38,.32))])
LIVING=dict(SUNNY_IN,L=(.3,.9,.2),sun=(.16,.15,.2),amb=.5,sky=(.4,.4,.55),gnd=(.25,.2,.18),spec=.3,lights=[((LX+.35,1.5,LZ-1.7),5.,(1.1,.75,.4)),((LX,2.5,LZ+1.),5.,(.12,.12,.2))])
def DINING(morning=False,f=1.):
    if morning:return dict(SUNNY_IN,L=(-.5,.7,.3),sun=(.75,.65,.5),amb=.95,sky=(1.,.95,.86),gnd=(.62,.52,.42),spec=.3,lights=[((DX,2.2,DZ),5.,(.5*f,.45*f,.35*f))])
    return dict(SUNNY_IN,L=(-.5,.7,.3),sun=(.12,.12,.18),amb=.42,sky=(.38,.4,.55),gnd=(.25,.2,.2),spec=.3,lights=[((DX,2.2,DZ),4.5,(1.0*f,.8*f,.55*f))])
STAIRS=dict(SUNNY_IN,L=(.3,.9,.2),sun=(.1,.1,.15),amb=.36,sky=(.35,.38,.55),gnd=(.22,.2,.2),spec=.25,lights=[((SX_,4.6,SZ_+2.5),5.,(.6,.55,.5)),((SX_,2.2,SZ_-2.6),4.5,(.7,.6,.45))])
DUSK=dict(SUNNY,L=(-.6,.3,-.5),sun=(.9,.5,.45),amb=.42,sky=(.42,.36,.6),gnd=(.25,.22,.25),fog=(.38,.3,.48),fogd=150.,top=(.08,.08,.25),mid=(.35,.2,.45),hor=(.95,.5,.35),sp=(.3,.55),sc=(1.,.45,.2),sr=.06,spec=.2,shs=.6)
