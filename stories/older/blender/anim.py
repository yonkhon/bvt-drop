"""Animation helpers for the Blender Blockville pipeline (keyframes on the cast rigs and cameras).

Faces: each rig keeps a face track (frame -> expression) and a frame handler swaps the face image,
so call install_face_handler() once before rendering.
"""
import bpy, json, math
from mathutils import Vector
import cast as C

FPS = 24

def fcurves(owner):
    ad = owner.animation_data
    if not ad or not ad.action: return []
    act = ad.action
    if hasattr(act, 'fcurves') and len(act.fcurves): return list(act.fcurves)
    out = []
    for L in getattr(act, 'layers', []):
        for st in L.strips:
            for cb in getattr(st, 'channelbags', []): out += list(cb.fcurves)
    return out

def _ease(obj, kind='BEZIER'):
    for fc in fcurves(obj):
        for k in fc.keyframe_points: k.interpolation = kind

def key_pose(rig, f, rots):
    """rots: bone -> (x, y, z) degrees"""
    for bn, r in rots.items():
        pb = rig.pose.bones[bn]; pb.rotation_mode = 'XYZ'
        pb.rotation_euler = tuple(math.radians(a) for a in r); pb.keyframe_insert('rotation_euler', frame=f)

def key_place(obj, f, loc=None, yaw=None):
    if loc is not None: obj.location = loc; obj.keyframe_insert('location', frame=f)
    if yaw is not None: obj.rotation_euler = (0, 0, math.radians(yaw)); obj.keyframe_insert('rotation_euler', frame=f)

def walk(rig, f0, f1, p0, p1, stride=6, swing=28):
    """walk from p0 to p1 between frames f0..f1 with leg/arm swing and a little bounce"""
    p0, p1 = Vector(p0), Vector(p1)
    n = f1 - f0
    for i, f in enumerate(range(f0, f1 + 1, 2)):
        u = (f - f0) / n
        pos = p0.lerp(p1, u); ph = (f - f0) / stride * math.pi
        bob = abs(math.sin(ph)) * .04
        rig.location = (pos.x, pos.y, pos.z + bob); rig.keyframe_insert('location', frame=f)
        s = math.sin(ph) * swing
        key_pose(rig, f, {'thigh.L': (s, 0, 0), 'thigh.R': (-s, 0, 0),
                          'shin.L': (-max(0, -s) * .8, 0, 0), 'shin.R': (-max(0, s) * .8, 0, 0),
                          'arm.L': (-s * .8, 0, -5), 'arm.R': (s * .8, 0, 5), 'fore.L': (15, 0, 0), 'fore.R': (15, 0, 0)})
    key_pose(rig, f1 + 4, dict(C.RELAXED, **{'thigh.L': (0, 0, 0), 'thigh.R': (0, 0, 0), 'shin.L': (0, 0, 0), 'shin.R': (0, 0, 0)}))

# ---------------------------------------------------------------- faces
def face_at(rig, f, expr):
    tr = json.loads(rig.get('faces', '[]')); tr.append([f, expr]); tr.sort(key=lambda x: x[0])
    rig['faces'] = json.dumps(tr)

def talk(rig, f0, f1, rest='smile', rate=4):
    for f in range(f0, f1, rate * 2):
        face_at(rig, f, 'talk'); face_at(rig, f + rate, rest)
    face_at(rig, f1, rest)

def blinks(rig, f0, f1, every=60, offset=0):
    tr = json.loads(rig.get('faces', '[]'))
    for f in range(f0 + offset, f1, every):
        cur = 'neutral'
        for ff, e in tr:
            if ff <= f: cur = e
        if cur in ('talk', 'happy', 'blink'): continue
        tr += [[f, 'blink'], [f + 3, cur]]
    tr.sort(key=lambda x: x[0]); rig['faces'] = json.dumps(tr)

def _apply_faces(scene, *a):
    f = scene.frame_current
    for o in scene.objects:
        if o.type == 'ARMATURE' and 'faces' in o:
            cur = None
            for ff, e in json.loads(o['faces']):
                if ff <= f: cur = e
            if cur: C.set_face(o, cur)

def install_face_handler():
    hs = bpy.app.handlers.frame_change_pre
    for h in list(hs):
        if getattr(h, '__name__', '') == '_apply_faces': hs.remove(h)
    hs.append(_apply_faces)

# ---------------------------------------------------------------- pops, props, camera
def pop(obj, f, size=1., dur=6, out=None):
    """scale pop-in: 0 -> 1.18 -> 1 (ease-out-back feel); optional pop-out at frame `out`"""
    for ff, s in ((f - 1, 0.), (f, .02), (f + dur * .6, 1.18), (f + dur, 1.)):
        obj.scale = (s * size,) * 3; obj.keyframe_insert('scale', frame=int(ff))
    if out:
        for ff, s in ((out, 1.), (out + 4, 0.)):
            obj.scale = (s * size,) * 3; obj.keyframe_insert('scale', frame=ff)

def heart(name, loc, col='#FF4D7A'):
    m = C.mat('heart_' + col, col, .3, emis=2.5)
    a = C.sphere(name + 'a', .1, (0, 0, 0), m); b = C.sphere(name + 'b', .1, (0, 0, 0), m)
    tip = C.cyl(name + 'c', .14, .0, .22, (0, 0, 0), m, rot=(math.pi, 0, 0), seg=24)
    root = bpy.data.objects.new(name, None); bpy.context.scene.collection.objects.link(root)
    for o, p in ((a, (-.07, 0, .05)), (b, (.07, 0, .05)), (tip, (0, 0, -.07))):
        o.location = p; o.parent = root
    tip.scale = (1, .55, 1); a.scale = b.scale = (1, .7, 1)
    root.location = loc
    return root

def cam_key(cam, f, eye, target, lens=None, cut=False):
    cam.location = eye
    d = Vector(target) - Vector(eye); cam.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
    cam.keyframe_insert('location', frame=f); cam.keyframe_insert('rotation_euler', frame=f)
    if lens: cam.data.lens = lens; cam.data.keyframe_insert('lens', frame=f)
    if cut:   # hold the previous shot right up to the cut
        for fc in getattr(cam.animation_data.action, 'fcurves', []):
            for k in fc.keyframe_points:
                if abs(k.co.x - f) < .5: pass
    return cam

def hard_cuts(cam, cut_frames):
    """make camera jumps instant at the given frames (constant interpolation into each cut)"""
    for owner in (cam, cam.data):
        for fc in fcurves(owner):
            for k in fc.keyframe_points:
                if any(abs(k.co.x - (c - 1)) < .5 for c in cut_frames): k.interpolation = 'CONSTANT'
