import numpy as np,math,sys,json
def proj(cam,tgt,fov,p,W=1920,H=1080):
    cam,tgt,p=map(np.array,(cam,tgt,p));f=tgt-cam;f/=np.linalg.norm(f);r=np.cross(f,[0,1,0]);r/=np.linalg.norm(r);u=np.cross(r,f)
    v=p-cam;z=v@f;t=math.tan(math.radians(fov)/2)
    return (W/2+(v@r)/z/t/(W/H)*W/2, H/2-(v@u)/z/t*H/2, z)
c=json.loads(sys.argv[1])
LX,LZ=-400.,30.;FD_X,FD_Z=LX+1.3,LZ-2.5
for nm,p in (('door win',(FD_X,1.72,FD_Z)),('door bottom',(FD_X,0.05,FD_Z)),('E head',(c['E'][0],1.75,c['E'][2])),('E feet',(c['E'][0],0,c['E'][2])),('J head',(c['J'][0],1.75,c['J'][2])),('tree top',(c['tree'][0],1.95,c['tree'][1])),('tree base',(c['tree'][0],0,c['tree'][1]))):
    x,y,z=proj(c['cam'],c['tgt'],c['fov'],p);print(f'{nm:12s} x {x:7.0f} y {y:6.0f} dist {z:4.1f}')
