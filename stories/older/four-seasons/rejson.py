import sys; N_=sys.argv[1:]; sys.argv=['film.py']
exec(open('film.py').read().split("if __name__ == '__main__':")[0])
class R_: pass
bpy_render=bpy.ops.render.render
for f,n in frames():
    if n in N_ and os.path.exists(f'{HERE}/fr/{f:04d}.json'):
        s,p=state(f/FPS); bpy.context.view_layer.update(); tn=2*math.tan(CAM.data.angle/2); p['labels']=[]; p['icons']=[]
        SC.render.resolution_x,SC.render.resolution_y=540,960
        for l in IC: x,y,z=scr(l['p']); z>.1 and p['icons'].append(dict(x=x,y=y,h=round(l['h']/(z*tn),4),lit=l['lit'],k=l['k'],a=l['a']))
        json.dump(p,open(f'{HERE}/fr/{f:04d}.json','w'))
