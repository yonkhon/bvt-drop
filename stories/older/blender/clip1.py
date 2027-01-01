"""Test clip: Jake walks down a golden-hour shop street and meets Mira (6 s, 9:16)."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy, math, cast as C, sets as S, anim as A
RES = (540, 960); SAMPLES = 12
if '--' in sys.argv:
    a = sys.argv[sys.argv.index('--') + 1:]
    if a: RES = tuple(map(int, a[0].split('x')))
    if len(a) > 1: SAMPLES = int(a[1])
C.reset(); C._MATS.clear()
sc = C.stage(res=RES, samples=SAMPLES)
sc.render.fps = 24; sc.frame_start = 0; sc.frame_end = 143
sc.render.use_persistent_data = True
mk = S.street('golden')
j = C.build('jake'); m = C.build('mira')
A.key_place(m, 0, mk['b'], yaw=-15); C.pose(m, C.RELAXED); A.key_pose(m, 0, dict(C.RELAXED, head=(8, 0, 0)))
A.face_at(m, 0, 'neutral')
# Jake walks in from the left
A.key_place(j, 0, yaw=90); A.walk(j, 0, 46, (-5.2, -1.3, 0), (-.9, -1.2, 0))
A.key_place(j, 46, yaw=90); A.key_place(j, 54, yaw=55)
A.face_at(j, 0, 'neutral')
# Mira looks up and turns to him
A.key_pose(m, 30, dict(C.RELAXED, head=(8, 0, 0))); A.key_pose(m, 40, dict(C.RELAXED, head=(0, 0, -20)))
A.key_place(m, 34, yaw=-15); A.key_place(m, 44, yaw=-55)
A.face_at(m, 40, 'smile')
# shot 2: two-shot, she says hi, he is stunned then smiles, heart pops
A.talk(m, 64, 84, rest='smile'); A.face_at(j, 62, 'shock'); A.face_at(j, 88, 'happy')
A.key_pose(j, 60, C.RELAXED); A.key_pose(j, 64, dict(C.RELAXED, **{'arm.R': (0, 0, 14), 'arm.L': (0, 0, -14)}))
A.key_pose(j, 90, dict(C.RELAXED, **{'arm.R': (-60, 0, 10), 'fore.R': (70, 0, 0), 'head': (0, 0, 8)}))  # scratches head shyly
A.key_pose(m, 84, dict(C.RELAXED, **{'arm.L': (-70, 0, -10), 'fore.L': (40, 0, 0)}))   # little wave
A.key_pose(m, 100, C.RELAXED)
h = A.heart('heart', (0, -1.3, 2.35)); A.pop(h, 90, size=1.6)
h.keyframe_insert('location', frame=96); h.location = (0, -1.3, 2.6); h.keyframe_insert('location', frame=143)
# shot 3: closer on Jake, blush
A.face_at(j, 104, 'happy'); A.blinks(m, 0, 143, every=55, offset=20); A.blinks(j, 0, 60, every=50, offset=10)
cam = C.camera(*mk['cam_wide'], lens=30)
A.cam_key(cam, 0, (3.6, -8.6, 1.9), (-1.5, -.6, 1.5), 30)
A.cam_key(cam, 59, (2.6, -7.8, 1.85), (-.4, -.9, 1.5), 30)
A.cam_key(cam, 60, (.2, -4.4, 1.7), (0, -1.2, 1.6), 34)
A.cam_key(cam, 99, (.2, -4.0, 1.7), (0, -1.2, 1.62), 34)
A.cam_key(cam, 100, (.9, -3.3, 2.0), (-.9, -1.2, 2.0), 40)
A.cam_key(cam, 143, (.75, -2.9, 2.0), (-.9, -1.2, 2.02), 40)
A.hard_cuts(cam, [60, 100])
A.install_face_handler()
out = os.environ.get('OUT', '/home/claude/blend/frames/clip1_')
sc.render.filepath = out; sc.render.image_settings.file_format = 'JPEG'; sc.render.image_settings.quality = 92
if os.environ.get('STILLS'):
    for f in map(int, os.environ['STILLS'].split(',')):
        sc.frame_set(f); sc.render.filepath = f'{out}still_{f:03d}.jpg'; bpy.ops.render.render(write_still=True)
else:
    sc.frame_start = int(os.environ.get('F0', 0)); sc.frame_end = int(os.environ.get('F1', 143))
    bpy.ops.render.render(animation=True)
bpy.ops.wm.save_as_mainfile(filepath='/home/claude/blend/clip1.blend')
print('CLIPDONE')
