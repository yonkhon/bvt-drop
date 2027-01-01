"""python3 render.py still 3.2 12.5 ..   |  blender -b -P render.py -- film 0 3000 out_folder"""
import sys, os, time; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
A = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
import film as FM, light as LI, bpy
W = int(os.environ.get('W', 270)); SP = int(os.environ.get('SP', 8)); GPU = os.environ.get('GPU', '0') == '1'; OUT = os.environ.get('OUT', '/tmp/z'); os.makedirs(OUT, exist_ok=True)
t = time.time(); FM.ready(float(os.environ.get('DET', 1 if GPU else .45))); sc = bpy.context.scene; c = sc.cycles; LI.quality(W, SP, GPU); print('Blender', bpy.app.version_string, 'device', c.device, 'frames', round(FM.TOTAL * 30)); print('ready', round(time.time() - t, 1), flush=True)
def shoot(T_, name, warm=6):
    for k in range(warm, 0, -1): T_ - k / 30 >= 0 and FM.frame(T_ - k / 30)
    FM.frame(T_); sc.render.filepath = f'{OUT}/tmp_{name}'; bpy.ops.render.render(write_still=True); os.replace(f'{OUT}/tmp_{name}', f'{OUT}/{name}')
if A[0] == 'still':
    sc.render.image_settings.file_format = 'JPEG'; sc.render.image_settings.quality = 92
    for q in A[1:]: t = time.time(); shoot(float(q), f's{float(q):06.2f}.jpg', 3); print(q, round(time.time() - t, 1), flush=True)
elif A[0] == 'film':
    a, b = int(A[1]), int(A[2]); sc.render.image_settings.file_format = 'JPEG'; sc.render.image_settings.quality = 96; first = True
    for i in range(a, b):
        p = f'{OUT}/{i:05d}.jpg'
        if os.path.exists(p) and os.path.getsize(p) > 5000: first = True; continue
        t = time.time(); shoot(i / 30, f'{i:05d}.jpg', 7 if first else 0); first = False; print(i, round(time.time() - t, 2), flush=True)
