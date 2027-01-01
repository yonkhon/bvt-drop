"""renders gp_photo.png: young Grandpa (unmasked, smiling) in the white robe on the seventh throne, daylight (used as the old photo decal)"""
import film_2 as F, story, cv2, math
from props_two import *
story.captions = lambda fr, T_: None
def ph(T_, u, d):
    b = B(); F.day_top(b, T_, .6); F.young_gp(b, T_, mask=0., expr='smile')
    cam = dict(eye=(KP[0] + .5, KP[1] + 1.7, KP[2] + 3.6), tgt=(KP[0], KP[1] + 1.25, KP[2]), fov=46)
    return dict(dyn=b, cam=cam, env=F.ED(), dof=0, bloom=.15, tone='pop', nocap=True)
story.FN['ph'] = ph
e = story.engine(); fr = story.frame(e, dict(name='ph', t0=0., t1=1.), .5, 0)
fr = fr[300:1740]; cv2.imwrite('gp_photo.png', cv2.cvtColor(cv2.resize(fr, (540, 720)), cv2.COLOR_RGB2BGR)); e.close()
