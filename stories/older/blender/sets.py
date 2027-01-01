"""Blockville Tales set kit for Blender (love-story format). Uses the primitives/materials in cast.py.

    import sets as S; S.street(mood='golden' | 'night' | 'rain'); S.cafe(); S.rooftop(mood='sunset' | 'night')
Each set builds its geometry, lights and world, and returns a dict of handy marks (positions in metres):
  marks['a'], marks['b'] = where two characters can stand; marks['cam_wide'] = (eye, target) etc.
Front of the set faces -Y (toward the default camera side).
"""
import bpy, math, random
from mathutils import Vector
import cast as C
rbox, cyl, sphere, mat, light = C.rbox, C.cyl, C.sphere, C.mat, C.light

def world(top, horizon, strength=1.):
    """simple sky gradient world"""
    w = bpy.context.scene.world; nt = w.node_tree; nt.nodes.clear()
    out = nt.nodes.new('ShaderNodeOutputWorld'); bg = nt.nodes.new('ShaderNodeBackground')
    tc = nt.nodes.new('ShaderNodeTexCoord'); sep = nt.nodes.new('ShaderNodeSeparateXYZ')
    ramp = nt.nodes.new('ShaderNodeValToRGB')
    lin = lambda h: tuple((int(h[i:i+2], 16) / 255) ** 2.2 for i in (1, 3, 5)) + (1,)
    ramp.color_ramp.elements[0].color = lin(horizon); ramp.color_ramp.elements[1].color = lin(top)
    ramp.color_ramp.elements[0].position = .45; ramp.color_ramp.elements[1].position = .8
    m = nt.nodes.new('ShaderNodeMapRange'); m.inputs['From Min'].default_value = -.2; m.inputs['From Max'].default_value = 1.
    nt.links.new(tc.outputs['Generated'], sep.inputs['Vector']); nt.links.new(sep.outputs['Z'], m.inputs['Value'])
    nt.links.new(m.outputs['Result'], ramp.inputs['Fac']); nt.links.new(ramp.outputs['Color'], bg.inputs['Color'])
    bg.inputs['Strength'].default_value = strength; nt.links.new(bg.outputs['Background'], out.inputs['Surface'])

def sun(rot_deg, energy, col):
    ld = bpy.data.lights.new('sun', 'SUN'); ld.energy = energy; ld.color = col; ld.angle = math.radians(3)
    o = bpy.data.objects.new('sun', ld); bpy.context.scene.collection.objects.link(o)
    o.rotation_euler = tuple(math.radians(a) for a in rot_deg); return o

def point(loc, energy, col, r=.15):
    ld = bpy.data.lights.new('pt', 'POINT'); ld.energy = energy; ld.color = col; ld.shadow_soft_size = r
    o = bpy.data.objects.new('pt', ld); bpy.context.scene.collection.objects.link(o); o.location = loc; return o

# ---------------------------------------------------------------- props
def lamp_post(x, y, night):
    pm = mat('lamp_metal', '#24262C', .4, metal=.7)
    cyl('lamp_pole', .06, .05, 3.4, (x, y, 1.7), pm)
    cyl('lamp_base', .14, .1, .3, (x, y, .15), pm)
    rbox('lamp_arm', (.06, .5, .06), (x, y - .22, 3.35), pm, bevel=.02)
    bulb = mat('lamp_glow', '#FFD9A0', .3, emis=6. if night else .4)
    sphere('lamp_bulb', .14, (x, y - .45, 3.2), bulb, scale=(1, 1, 1.2))
    if night: point((x, y - .45, 3.0), 450, (1., .78, .5), r=.3)

def tree(x, y, s=1.):
    pot = mat('planter', '#5E6A52', .7); leaf = mat('leaf', '#4F8A45', .75, noise=.25, noise_scale=8)
    rbox('planter', (.8 * s, .8 * s, .5), (x, y, .25), pot, bevel=.06)
    cyl('trunk', .07 * s, .05 * s, 1.6 * s, (x, y, .5 + .8 * s), mat('bark', '#5A3E2B', .8))
    for dx, dy, dz, r in ((0, 0, 2.2, .7), (.3, .1, 1.9, .5), (-.3, -.1, 2.0, .5), (0, .2, 2.6, .45)):
        sphere('leaves', r * s, (x + dx * s, y + dy * s, (.5 + dz) * s), leaf)

def bench(x, y, yaw=0.):
    wood = mat('bench_wood', '#8A5A36', .6, noise=.2, noise_scale=30); m = mat('bench_metal', '#2A2C30', .4, metal=.6)
    rbox('bench_seat', (1.6, .45, .08), (x, y, .48), wood, bevel=.02, rot=(0, 0, yaw))
    rbox('bench_back', (1.6, .08, .45), (x, y + .2, .78), wood, bevel=.02, rot=(0, 0, yaw))
    for sx in (-.7, .7): rbox('bench_leg', (.06, .45, .45), (x + sx, y, .22), m, bevel=.01, rot=(0, 0, yaw))

def cafe_table(x, y):
    m = mat('table_metal', '#2A2C30', .35, metal=.7); top = mat('table_top', '#EDE6DA', .4)
    cyl('ct_top', .38, .38, .05, (x, y, .75), top, bevel=.01)
    cyl('ct_leg', .04, .04, .72, (x, y, .38), m); cyl('ct_foot', .25, .25, .03, (x, y, .02), m)
    for a in (0, math.pi):
        cx, cy = x + math.cos(a) * .6, y + math.sin(a) * .6
        cyl('chair_seat', .2, .2, .05, (cx, cy, .46), m)
        cyl('chair_leg', .03, .03, .44, (cx, cy, .23), m)

def facade(x0, x1, y, h, col, night, seed=0, shop=None):
    """a building front: textured wall, rows of windows (lit at night), optional shop front with awning + neon sign"""
    rnd = random.Random(seed); w = x1 - x0; cx = (x0 + x1) / 2
    wall = mat(f'wall{seed}', col, .85, noise=.18, noise_scale=6)
    rbox(f'bld{seed}', (w, 3., h), (cx, y + 1.5, h / 2), wall, bevel=.02)
    trim = mat('trim', '#EFE9DF', .6)
    rbox(f'cornice{seed}', (w + .1, .25, .25), (cx, y - .05, h - .1), trim, bevel=.03)
    glass_day = mat('glass_day', '#8FB2CC', .08, metal=.2)
    for row in range(1 if shop else 0, int((h - .8) / 2.4)):
        z = 1.6 + row * 2.4 if not shop else 1.6 + row * 2.4 + .6
        n = max(1, int(w / 1.8))
        for i in range(n):
            wx = x0 + (i + .5) * w / n
            lit = night and rnd.random() < .6
            gm = mat(f'win_lit{rnd.randint(0,2)}', rnd.choice(['#FFD7A0', '#FFE6BE', '#FFC98A']), .3, emis=3.) if lit else glass_day
            rbox('win_frame', (.95, .12, 1.25), (wx, y - .04, z), trim, bevel=.02)
            rbox('win', (.8, .1, 1.1), (wx, y - .07, z), gm, bevel=.01)
    if shop:
        name, aw_col, neon = shop
        rbox('shop_glass', (w - 1.2, .1, 1.9), (cx, y - .06, 1.15), mat('shop_glow', '#FFD8A8', .2, emis=2.5 if night else .25), bevel=.01)
        rbox('shop_frame', (w - 1., .14, .12), (cx, y - .07, 2.15), mat('shopframe', '#2B2522', .5), bevel=.01)
        aw = mat('awning', aw_col, .7, noise=.1)
        rbox('awning', (w - .8, 1.1, .08), (cx, y - .55, 2.55), aw, bevel=.03, rot=(math.radians(-18), 0, 0))
        rbox('sign_board', (2.2, .08, .45), (cx, y - .08, 3.0), mat('signboard', '#1E1B1A', .5), bevel=.02)
        rbox('sign_neon', (1.8, .05, .18), (cx, y - .13, 3.0), mat('neon_' + neon, neon, .3, emis=8. if night else 2.), bevel=.02)
        if night: point((cx, y - 1.2, 1.4), 180, (1., .8, .55), r=.5)

# ---------------------------------------------------------------- sets
def street(mood='golden'):
    """a cosy shop street: sidewalk in front of shop fronts, a road behind the camera side, lamps, trees, café tables"""
    night = mood in ('night', 'rain')
    side = mat('sidewalk', '#B9B2A6', .7 if mood != 'rain' else .12, noise=.15, noise_scale=3)
    road = mat('asphalt', '#3A3C40', .8 if mood != 'rain' else .08, noise=.2, noise_scale=12)
    rbox('sidewalk', (30, 6, .2), (0, 0, -.1), side, bevel=.03)
    rbox('kerb', (30, .25, .25), (0, -3.05, -.05), mat('kerb', '#9C968C', .6), bevel=.03)
    rbox('road', (30, 10, .1), (0, -8, -.2), road, bevel=0)
    for i in range(-6, 7):   # paving joints
        rbox('joint', (.03, 6, .01), (i * 1.5, 0, .005), mat('joint', '#8F887E', .8), bevel=0, smooth=False)
    for i in range(-5, 6): rbox('lane', (1.6, .15, .01), (i * 3, -8, -.14), mat('lane', '#E8E2D0', .6), bevel=0, smooth=False)
    facade(-14, -6, 3, 9, '#B65C46', night, 1)
    facade(-6, 1.5, 3, 7.5, '#E3D3B8', night, 2, shop=('CAFE', '#2F6B57', '#FF6F9E'))
    facade(1.5, 8, 3, 10, '#7D8FA6', night, 3, shop=('BOOKS', '#8A3B3B', '#7FE0FF'))
    facade(8, 15, 3, 8, '#C9A46E', night, 4)
    for x in (-7, 2.2, 7): lamp_post(x, -2.6, night)
    tree(-3.5, -2.3); tree(4.5, -2.3, .9)
    bench(9.5, 1.8); cafe_table(-4.2, 1.4); cafe_table(-1.6, 1.6)
    for x in (-10, 11): rbox('car', (3.8, 1.7, 1.1), (x, -6.5, .65), mat('car' + str(x), '#C24A3C' if x < 0 else '#3D6FB0', .25, coat=.8), bevel=.35)
    if mood == 'golden':
        world('#7FA6D9', '#F7C99A', 1.1); sun((62, 0, -40), 3.2, (1., .82, .62))
        light('bounce', 'AREA', (0, -6, 3), 400, (1, .9, .8), size=8)
    elif mood == 'night':
        world('#0A0F24', '#1E2646', .18); sun((50, 0, 30), .06, (.6, .7, 1.))
        light('moonfill', 'AREA', (0, -8, 5), 90, (.55, .65, 1.), size=10)
    else:  # rain: wet reflective ground, cold fill, falling streaks
        world('#1A2030', '#3A4458', .5); sun((55, 0, 20), .3, (.6, .7, 1.))
        light('coldfill', 'AREA', (0, -8, 5), 300, (.55, .65, 1.), size=10)
        rain(80)
    return dict(a=(-.9, -1.2, 0), b=(.9, -1.2, 0), cam_wide=((3.2, -8.2, 1.9), (0, -.6, 1.5)), cam_two=((1.0, -4.6, 1.65), (0, -1.2, 1.55)))

def rain(n, area=(-8, 8, -6, 1)):
    m = mat('raindrop', '#BFD4FF', .1, emis=.6)
    rnd = random.Random(7); drops = []
    for i in range(n):
        x = rnd.uniform(area[0], area[1]); y = rnd.uniform(area[2], area[3]); z = rnd.uniform(0, 5)
        d = cyl('rain', .006, .006, .5, (x, y, z), m, seg=6); drops.append(d)
    return drops

def animate_rain(drops, f0, f1, speed=.35):
    for d in drops:
        z0 = d.location.z
        for f in range(f0, f1 + 1, 2):
            d.location.z = (z0 - (f - f0) * speed) % 5.
            d.keyframe_insert('location', index=2, frame=f)
        for fc in d.animation_data.action.fcurves if d.animation_data and d.animation_data.action and hasattr(d.animation_data.action, 'fcurves') else []:
            for k in fc.keyframe_points: k.interpolation = 'CONSTANT'

def cafe(night=False):
    floor = mat('cafe_floor', '#8A5A3A', .55, noise=.25, noise_scale=10)
    rbox('floor', (12, 10, .1), (0, 0, -.05), floor, bevel=0)
    wall = mat('cafe_wall', '#E6D9C6', .85, noise=.08, noise_scale=5)
    rbox('backwall', (12, .2, 4), (0, 3, 2), wall, bevel=0); rbox('sidewall', (.2, 10, 4), (-5, 0, 2), wall, bevel=0)
    rbox('wainscot', (12, .22, 1.), (0, 2.95, .5), mat('wains', '#3E5E4E', .6), bevel=.02)
    counter = mat('counter', '#5B3A26', .5, noise=.2, noise_scale=20)
    rbox('counter', (4, .8, 1.05), (2.2, 2.2, .52), counter, bevel=.04)
    rbox('counter_top', (4.1, .9, .06), (2.2, 2.2, 1.06), mat('marble', '#F1EEE8', .2, coat=.5), bevel=.02)
    rbox('espresso', (.6, .45, .5), (3.2, 2.3, 1.34), mat('chrome', '#C8CCD2', .15, metal=1.), bevel=.06)
    for i in range(4): rbox('shelf', (2.5, .25, .04), (-2.2, 2.85, 1.6 + i * .45), counter, bevel=.01)
    rnd = random.Random(3)
    for i in range(14):
        rbox('jar', (.14, .14, .22), (-3.3 + (i % 7) * .32, 2.8, 1.74 + (i // 7) * .45), mat('jar' + str(i % 3), ['#C8553D', '#F2C14E', '#5B8E7D'][i % 3], .3), bevel=.03)
    for x, y in ((-3.0, -.4), (2.8, -.6), (-3.4, 1.4)): cafe_table(x, y)
    rbox('ceiling', (12, 10, .1), (0, 0, 4.05), mat('ceil', '#F0E8DC', .9), bevel=0)
    rbox('window', (.1, 3, 2), (-4.9, -1, 1.8), mat('cafe_win', '#BFD9F2' if not night else '#20305A', .1, emis=1.5 if not night else .3), bevel=0)
    for x in (-2.5, .5, 2.5):
        cyl('pendant_cord', .01, .01, 1.2, (x, 0, 3.4), mat('cord', '#111111', .5))
        sphere('pendant', .18, (x, 0, 2.75), mat('pendant_glow', '#FFD39A', .3, emis=5.), scale=(1, 1, .8))
        point((x, 0, 2.55), 120, (1., .8, .55), r=.25)
    world('#2A2520', '#3A332C', .3)
    light('window_light', 'AREA', (-4.6, -1, 2.2), 600 if not night else 80, (.85, .92, 1.) if not night else (.5, .6, 1.), size=2.5, target=(0, 0, 1))
    return dict(a=(-.6, -.6, 0), b=(.6, -.6, 0), cam_wide=((3.5, -6.5, 2.3), (0, .5, 1.3)), cam_two=((.9, -4.5, 1.6), (0, -.6, 1.5)))

def rooftop(mood='sunset'):
    rbox('roof', (10, 8, .3), (0, 0, -.15), mat('roof_tar', '#6B6660', .8, noise=.2, noise_scale=8), bevel=0)
    ledge = mat('ledge', '#A89F92', .7, noise=.1)
    rbox('ledge_back', (10, .3, .9), (0, 4, .45), ledge, bevel=.04); rbox('ledge_l', (.3, 8, .9), (-5, 0, .45), ledge, bevel=.04)
    rbox('watertank', (1.6, 1.6, 2.2), (-3.6, 2.8, 1.1), mat('tank', '#7A5A44', .7, noise=.2), bevel=.1)
    lights_m = mat('fairy', '#FFE2A8', .3, emis=7.)
    for i in range(14): sphere('fairy', .05, (-4.5 + i * .7, 3.6, 2.1 + .25 * math.sin(i * .9)), lights_m)
    rnd = random.Random(11)
    for i in range(26):   # distant skyline blocks
        x = -30 + i * 2.4 + rnd.uniform(-.4, .4); h = rnd.uniform(6, 22)
        rbox('skyline', (2.1, 2.1, h), (x, rnd.uniform(18, 30), h / 2 - 8), mat('sky_bld', '#3B4252' if mood == 'night' else '#6E6A7E', .8), bevel=0)
    if mood == 'sunset':
        world('#6C7FC4', '#FF9F6B', 1.2); sun((80, 0, 170), 2.5, (1., .6, .4))
    else:
        world('#0B1026', '#26305A', .45); sun((50, 0, 30), .2, (.6, .7, 1.))
        point((0, 3.2, 2.2), 200, (1., .8, .55), r=1.)
    light('fill', 'AREA', (2, -6, 3), 300, (1, .9, .85), size=6)
    return dict(a=(-.6, 1.6, 0), b=(.6, 1.6, 0), cam_wide=((3.5, -4, 2.), (0, 2, 1.3)), cam_two=((.8, -1.8, 1.6), (0, 1.6, 1.5)))
