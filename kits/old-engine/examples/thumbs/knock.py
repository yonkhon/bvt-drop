import sys,math,json;sys.path.insert(0,'../engine')
from thumb16 import *
def to_yaw(p,q):return math.atan2(q[0]-p[0],q[2]-p[2])
cfg=json.loads(sys.argv[1]) if len(sys.argv)>1 else {}
e=WideEngine(static_sets())
dy=B()
# the door at midnight: glowing frosted glass with the tall shadow, warm light under the door
door_scene(dy)
# christmas tree in the north-west corner + presents with red string
tx,tz=cfg.get("tree",[LX+2.0,LZ-1.85])
dy.add((tx,.15,tz),(.14,.3,.14),'#5A3A22',mesh=CYL)
for r,y in ((1.0,.55),(.82,.9),(.62,1.22),(.42,1.5),(.24,1.74)):dy.add((tx,y,tz),(r,.42,r),'#1E6B3A',mesh=CYL)
dy.add((tx,1.95,tz),(.16,.16,.06),'#FFD54A',mesh=SPH,emis=2.5)
rr=np.random.default_rng(3)
for k in range(26):
    y=rr.uniform(.4,1.75);rad=(1.95-y)*.33+.04;a=rr.uniform(0,2*math.pi)
    dy.add((tx+math.sin(a)*rad,y,tz+math.cos(a)*rad),(.075,.075,.075),['#E53935','#FFD54A','#42A5F5','#F5F5F5','#66FF8A'][k%5],mesh=SPH,emis=1.6)
for k,(dx,dz,s_,c) in enumerate(((.55,.5,.32,'#2E7D32'),(.15,.75,.26,'#1565C0'),(-.3,.62,.3,'#F2F2F2'),(.95,.15,.24,'#C62828'))):
    p=(tx+dx,s_/2,tz+dz);dy.add(p,(s_,s_,s_),c);dy.add((p[0],s_+.005,p[2]),(s_+.01,.01,.04),'#D32F2F');dy.add((p[0],s_+.005,p[2]),(.04,.01,s_+.01),'#D32F2F')
    dy.add((p[0],s_*.5,p[2]+s_/2+.003),(.04,s_,.01),'#D32F2F')
# fairy lights along the top of the north wall
for k in range(30):
    x=LX-2.4+k*.165;dy.add((x,2.55-.07*abs(math.sin(k*.6)),LZ-2.36),(.07,.07,.07),['#FF4D4D','#FFD54A','#4DD0FF','#66FF8A'][k%4],mesh=SPH,emis=1.1)
# Jake and Emma in the foreground, shocked, looking at the door
door=(FD_X,1.6,FD_Z)
E=cfg.get('E',[-400.95,0.,30.75]);J=cfg.get('J',[-400.25,0.,31.15])
cam=cfg.get('cam',[-401.55,1.32,32.35]);tgt=cfg.get('tgt',[-399.7,1.32,28.6]);fov=cfg.get('fov',46)
yE=to_yaw(E,cam)+cfg.get('yE',.55);yJ=to_yaw(J,cam)+cfg.get('yJ',.5)
char(dy,tuple(E),yE,'sis',expr=cfg.get('eE','shock'),mouth=.7,eyes=1.,head=(cfg.get('hE',.0),-.04,.06),arms=cfg.get('aE',{'l':(-.25,.15),'r':(-2.0,-.35)}))
char(dy,tuple(J),yJ,'me',expr=cfg.get('eJ','shock'),mouth=.8,eyes=1.,head=(cfg.get('hJ',.0),-.04,-.06),arms=cfg.get('aJ',{'r':(-.25,.15),'l':(-2.0,-.35)}))
env=LIVING_NIGHT(1.)
env['lights']=env['lights']+[((cam[0],1.9,cam[2]-.4),4.6,(.95,.8,.66)),((FD_X,1.6,FD_Z+.5),3.,(.9,.7,.4)),((tx+.3,1.2,tz+.5),2.6,(.6,.5,.3)),((-397.7,2.3,31.2),4.,(.25,.35,.75)),((-399.9,2.3,31.2),3.,(.2,.25,.55))]
env['amb']=env.get('amb',.5)+.08
img=e.render(dy.arr(),dict(eye=tuple(cam),tgt=tuple(tgt),fov=fov),env);e.close()
cv2.imwrite(cfg.get('out','raw.png'),cv2.cvtColor(img,cv2.COLOR_RGB2BGR))
print('ok')
