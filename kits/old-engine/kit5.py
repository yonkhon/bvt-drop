"""holiday props: front door (living room north wall), advent calendar (bedroom), coin, blocky cat, town notice board"""
from kit4 import *
FD_X,FD_Z=LX+1.3,LZ-2.5          # front door centre on the living-room north wall
CAL=(HOUSE_X-1.5,1.6,2.86)        # advent calendar on the bedroom south wall
BOARD=(-6.8,0.,-12.)              # notice board on the left footpath
def front_door(st):
    st.add((FD_X,1.08,FD_Z+.02),(1.18,2.22,.1),'#EDE3D3')
    st.add((FD_X,1.03,FD_Z+.06),(.98,2.06,.06),'#6E1F1F')
    for dx,dy in ((-.22,.55),(.22,.55),(-.22,-.15),(.22,-.15)):st.add((FD_X+dx,1.03+dy,FD_Z+.095),(.36,.5,.02),'#5A1818')
    st.add((FD_X+.36,1.0,FD_Z+.11),(.07,.07,.07),'#E0B84C',mesh=SPH);st.add((FD_X+.36,1.0,FD_Z+.09),(.04,.04,.06),'#C99A2E')
    for k in range(16):
        a=k/16*2*math.pi;st.add((FD_X+math.sin(a)*.22,1.72+math.cos(a)*.22,FD_Z+.12),(.09,.09,.06),'#2E7D32',mesh=SPH)
    st.add((FD_X,1.5,FD_Z+.12),(.12,.1,.05),'#C62828')
    st.add((FD_X,.012,FD_Z+.45),(1.0,.02,.5),'#8C6B4A')
def frosted(b,lit=1.,shadow=0.):
    """frosted glass panel in the front door; shadow=0..1 fades in a head-and-shoulders silhouette"""
    b.add((FD_X,1.72,FD_Z+.1),(.34,.3,.02),'#BFD4E6',emis=.9*lit)
    if shadow>0:
        c='#%02x%02x%02x'%tuple(int(v*(1-.75*shadow)+20*shadow) for v in (191,212,230))
        b.add((FD_X+.02,1.75,FD_Z+.112),(.15,.17,.004),c,mesh=SPH);b.add((FD_X+.02,1.6,FD_Z+.112),(.32,.14,.004),c,mesh=SPH)
def calendar(st):
    x,y,z=CAL;st.add((x,y,z),(1.0,.78,.04),'#B3262E');st.add((x,y+.33,z-.025),(1.0,.12,.01),'#1E6B3A')
    for r in range(4):
        for c in range(6):
            st.add((x-.4+c*.16,y+.17-r*.15,z-.03),(.12,.11,.01),'#F2E6C9' if (r+c)%2 else '#F7D774')
def coin(b,p,t):
    b.addM(T(p)@Rm(rotY(t*4.))@Rm(rotX(math.pi/2))@Sc((.09,.02,.09)),'#F2C94C',mesh=CYL,emis=.6)
def cat(b,p,yaw,t,col='#E8913A'):
    M=T(p)@Rm(rotY(yaw));tail=.3*math.sin(t*4)
    b.addM(M@T((0,.22,0))@Sc((.24,.2,.46)),col);b.addM(M@T((0,.38,.26))@Sc((.24,.22,.22)),col)
    for sx in (-.08,.08):
        b.addM(M@T((sx,.52,.3))@Sc((.06,.08,.04)),col);b.addM(M@T((sx,.39,.375))@Sc((.04,.04,.01)),'#1C1C22')
        for sz in (-.16,.16):b.addM(M@T((sx,.06,sz))@Sc((.07,.12,.07)),col)
    b.addM(M@T((0,.36,-.3))@Rm(rotX(-.9+tail*.3))@Rm(rotZ(tail))@T((0,.12,0))@Sc((.05,.26,.05)),col)
def notice_board(st):
    x,y,z=BOARD;st.add((x,1.1,z-.9),(.12,2.2,.12),'#6E4426');st.add((x,1.1,z+.9),(.12,2.2,.12),'#6E4426')
    st.add((x,1.55,z),(.1,1.3,2.1),'#7A5233');st.add((x+.06,1.55,z),(.02,1.18,1.98),'#C9A46A')
    st.add((x+.08,1.55,z),(.02,1.0,1.4),'#FFFDF4');st.add((x+.09,2.18,z),(.02,.12,1.6),'#B3262E')
    for k in range(9):st.add((x+.09,1.92-k*.09,z-.15+.1*(k%2)),(.012,.025,1.0),'#3A3A44')
def sets_holiday():
    st,CH=sets_xmas();front_door(st);calendar(st);notice_board(st);return st,CH
LIVING_NIGHT=lambda f=1.:dict(SUNNY_IN,L=(.3,.9,.2),sun=(.1*f,.1*f,.15*f),amb=.46*f+.03,sky=(.3,.33,.5),gnd=(.18,.16,.18),spec=.3,
    lights=[((LX+.35,1.5,LZ-1.7),3.6,(.75*f,.55*f,.3*f)),((FD_X,1.9,FD_Z+.9),3.4,(.4*f,.45*f,.6*f))])
