import os, sys; A = sys.argv; os.environ.setdefault('OUT', '/tmp/pv')
import film as FM, light as LI, bpy, time
FM.ready(.25); sc = bpy.context.scene; LI.quality(int(A[4]), int(A[5])); sc.render.image_settings.file_format = 'JPEG'; os.makedirs('/tmp/pv', exist_ok=True); st = int(A[3]); t = time.time()
for i in [i for r in A[1].split(',') for i in range(*map(int, r.split('-')))]:
    if i % st: continue
    FM.frame(i / 30); sc.render.filepath = f'/tmp/pv/{i:05d}.jpg'; bpy.ops.render.render(write_still=True)
    i % 150 == 0 and print(i, round(time.time() - t), flush=True)
print('done')
