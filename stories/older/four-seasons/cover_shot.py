"""the cover picture: python cover_shot.py W SPP"""
import sys; A_=sys.argv[1:]; sys.argv=['film.py']
exec(open('film.py').read().split("if __name__ == '__main__':")[0])
def cov():
    clear_fx(); NL[0]=0; IC.clear(); LB.clear()
    for l in POOL: l.hide_render=True; l.data.energy=0
    for c in CAST: c.show(False)
    for o in ALLG: o.hide_render=True
    park('winter'); st(J,-.42,-2.3,.30,la=(.72,.02,1.02,0),ra=(.60,.08,1.05,0),hy=-.10,hp=.0,face='tear'); cup('cupa',J,'l'); cup('cupb',J,'r')
    st(HA,1.02,-.70,2.75,**walk(1.1,.42)); pcam((-.05,-6.2,1.62),(.02,0,2.02),44,key=.55,rim=.8)
cov(); w=int(A_[0]); setup(w,w*16//9,int(A_[1])); bpy.context.view_layer.update(); SC.render.filepath=HERE+'/cover_raw.png'; bpy.ops.render.render(write_still=True)
