"""Christmas sets + props: festive dining room (6 seats), tree, fireplace, crackers, paper crowns"""
from kit3 import *
CX,CZ=-400.,120.
SEATS={'uncle':(CX-1.1,CZ-.85,0.),'aunty':(CX,CZ-.85,0.),'old':(CX+1.1,CZ-.85,0.),'mom':(CX-1.1,CZ+.85,math.pi),'sis':(CX,CZ+.85,math.pi),'me':(CX+1.1,CZ+.85,math.pi)}
def xmas_room(st):
    room(st,CX,CZ,7.,6.,2.8,'#7E2A2A','#6B4428')
    for p,s in (((CX,.5,CZ-2.93),(7.,1.,.04)),((CX,.5,CZ+2.93),(7.,1.,.04)),((CX-3.43,.5,CZ),(.04,1.,6.)),((CX+3.43,.5,CZ),(.04,1.,6.))):st.add(p,s,'#EFE6D8')
    for p,s in (((CX,1.02,CZ-2.92),(7.,.06,.06)),((CX,1.02,CZ+2.92),(7.,.06,.06))):st.add(p,s,'#C9A96E')
    # table
    st.add((CX,.95,CZ),(3.3,.06,1.25),'#8B5A2B');st.add((CX,.985,CZ),(3.42,.02,1.37),'#F4F1EA');st.add((CX,.997,CZ),(3.0,.012,.34),'#B3262E')
    for sx in (-1.5,1.5):
        for sz in (-.5,.5):st.add((CX+sx,.47,CZ+sz),(.08,.92,.08),'#6E4426')
    for nm,(x,z,yw) in SEATS.items():
        bz=-.25 if yw==0 else .25
        st.add((x,.5,z),(.5,.06,.5),'#5B3A22');st.add((x,.86,z+bz),(.5,.68,.06),'#5B3A22')
        for dx in (-.21,.21):
            for dz in (-.21,.21):st.add((x+dx,.25,z+dz),(.05,.5,.05),'#4A2E1A')
        pz=CZ+(z-CZ)*.55;st.add((x,1.0,pz),(.36,.02,.36),'#FFFFFF',mesh=CYL);st.add((x,1.008,pz),(.26,.01,.26),'#E8E2D6',mesh=CYL)
        st.add((x+.27,1.07,pz),(.07,.14,.07),'#DDEFF7',mesh=CYL)
    st.add((CX,1.0,CZ),(.62,.03,.46),'#FFFFFF',mesh=CYL);st.add((CX,1.12,CZ),(.44,.26,.34),'#B5652B',mesh=SPH)
    for s in (-1,1):st.add((CX+s*.2,1.1,CZ+.12),(.12,.1,.18),'#A0561F',mesh=SPH)
    for x in (-.75,.75):
        st.add((CX+x,1.13,CZ),(.06,.26,.06),'#F7F0DC',mesh=CYL);st.add((CX+x,1.29,CZ),(.04,.07,.04),'#FFB84C',mesh=SPH,emis=3.)
    for x,c in ((-.42,'#7BB661'),(.42,'#F2C14E')):st.add((CX+x,1.02,CZ+.05),(.22,.06,.22),'#FFFFFF',mesh=CYL);st.add((CX+x,1.06,CZ+.05),(.18,.06,.18),c,mesh=SPH)
    # tree
    tx,tz=CX+2.65,CZ-2.05;st.add((tx,.2,tz),(.18,.4,.18),'#5A3A22',mesh=CYL);st.add((tx,.12,tz),(.6,.24,.6),'#B3262E')
    for k,(r,y) in enumerate(((1.35,.65),(1.1,1.05),(.85,1.42),(.58,1.76),(.32,2.05))):st.add((tx,y,tz),(r,.5,r),'#1E6B3A',mesh=CYL)
    st.add((tx,2.32,tz),(.18,.18,.06),'#FFD54A',mesh=SPH,emis=2.5)
    rr=np.random.default_rng(4)
    for k in range(22):
        y=rr.uniform(.5,2.1);rad=(2.2-y)*.42+.05;a=rr.uniform(0,2*math.pi)
        st.add((tx+math.sin(a)*rad,y,tz+math.cos(a)*rad),(.09,.09,.09),['#E53935','#FFD54A','#42A5F5','#F5F5F5'][k%4],mesh=SPH,emis=.9)
    for k in range(3):st.add((tx-.4+k*.35,.15,tz+.6),(.3,.3,.3),['#2E7D32','#1565C0','#C62828'][k]);st.add((tx-.4+k*.35,.31,tz+.6),(.32,.04,.06),'#FFD54A')
    # fireplace + stockings (west wall)
    fx=CX-3.3
    st.add((fx,.6,CZ+.2),(.4,1.2,1.7),'#9A4B3A');st.add((fx+.18,.4,CZ+.2),(.08,.7,1.0),'#1A1210');st.add((fx+.05,1.25,CZ+.2),(.6,.08,2.0),'#6E4426')
    st.add((fx+.2,.25,CZ+.2),(.1,.3,.6),'#FF8A1F',emis=2.2);st.add((fx+.22,.38,CZ+.2),(.06,.2,.35),'#FFD54A',emis=2.5)
    for k in range(3):
        z=CZ-.35+k*.55;st.add((fx+.32,1.0,z),(.06,.35,.18),'#C62828');st.add((fx+.32,.85,z+.08),(.06,.12,.3),'#C62828');st.add((fx+.32,1.17,z),(.07,.1,.2),'#FFFFFF')
    # snowy window (north wall) + wreath (east wall)
    wx=CX-1.0;st.add((wx,1.75,CZ-2.92),(1.5,1.3,.06),'#FFFFFF');st.add((wx,1.75,CZ-2.9),(1.3,1.1,.04),'#18264A',emis=.35)
    for k in range(40):st.add((wx+rr.uniform(-.62,.62),1.75+rr.uniform(-.52,.52),CZ-2.875),(.025,.025,.01),'#FFFFFF',emis=.6)
    st.add((wx,1.22,CZ-2.86),(1.4,.06,.12),'#FFFFFF')
    for k in range(18):
        a=k/18*2*math.pi;st.add((CX+3.4,1.85+math.sin(a)*.33,CZ+.9+math.cos(a)*.33),(.08,.14,.14),'#2E7D32',mesh=SPH)
    st.add((CX+3.38,1.55,CZ+.9),(.06,.14,.22),'#C62828')
    for k in range(34):
        x=CX-3.3+k*.2;st.add((x,2.62-.06*abs(math.sin(k*.5)),CZ-2.88),(.1,.1,.1),'#2E7D32',mesh=SPH)
        if k%2==0:st.add((x,2.55,CZ-2.85),(.05,.05,.05),['#E53935','#FFD54A','#42A5F5'][k%3],mesh=SPH,emis=1.6)
    st.add((CX,2.55,CZ),(.04,.5,.04),'#2E2A28');st.add((CX,2.25,CZ),(.7,.22,.7),'#F7E7C6',mesh=CYL,emis=.6)
def sets_xmas():
    st,CH=sets();xmas_room(st);return st,CH
def XMAS(f=1.,fire=1.):
    return dict(SUNNY_IN,L=(-.4,.8,.3),sun=(.22*f,.18*f,.16*f),amb=.55*f+.02,sky=(.55,.45,.45),gnd=(.3,.22,.18),spec=.3,
        lights=[((CX,2.1,CZ),6.,(1.05*f,.85*f,.6*f)),((CX-2.9,.7,CZ+.2),3.6,(1.*fire*f,.5*fire*f,.2*fire*f)),((CX+2.5,1.4,CZ-1.8),2.8,(.6*f,.5*f,.35*f))])
def HALL_NIGHT(f=1.):
    X=HOUSE_X
    return dict(SUNNY_IN,L=(.3,.9,.2),sun=(.1*f,.1*f,.14*f),amb=.42*f+.02,sky=(.35,.38,.55),gnd=(.2,.18,.2),spec=.25,
        lights=[((X+5,2.9,2.5),5.,(.55*f,.48*f,.38*f)),((X+5,2.9,5.5),4.,(.3*f,.28*f,.25*f))])
CROWN=['#FFD54A','#E53935','#42A5F5','#66BB6A','#F06292','#FFB74D']
def crown(b,o,c):
    hd=o['head'];b.addM(hd@T((0,.5,0))@Sc((.5,.11,.5)),c,mesh=CYL)
    for k in range(6):
        a=k/6*2*math.pi;b.addM(hd@T((math.sin(a)*.22,.59,math.cos(a)*.22))@Sc((.07,.09,.07)),c,mesh=SPH)
def seat(b,name,look=None,**kw):
    x,z,yw=SEATS[name];return char(b,(x,-.01,z),yw,look or name,sit=1.,**kw)
def cracker(b,p0,p1,c='#C62828',split=0.):
    p0=np.array(p0,np.float32);p1=np.array(p1,np.float32)
    def seg(a,bb_,col):
        d=bb_-a;L=float(np.linalg.norm(d))
        if L<1e-3:return
        yaw=math.atan2(d[0],d[2]);pit=-math.asin(float(d[1])/L)
        R=Rm(rotY(yaw))@Rm(rotX(pit))@Rm(rotX(math.pi/2))
        m=(a+bb_)/2;b.addM(T(tuple(m.tolist()))@R@Sc((.1,L,.1)),col,mesh=CYL)
        for e in (a,bb_):b.addM(T(tuple(e.tolist()))@R@Sc((.12,.05,.12)),'#FFD54A',mesh=CYL)
    if split<=0:seg(p0,p1,c)
    else:
        mid=(p0+p1)/2;d=(p1-p0)/max(1e-3,float(np.linalg.norm(p1-p0)))
        seg(p0,mid-d*.03,c);seg(mid+d*.03,p1,c)
LOOKS['uncle']=LOOKS['n1'];LOOKS['aunty']=LOOKS['n2']
