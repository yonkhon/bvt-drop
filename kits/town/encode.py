"""blender -b -P encode.py -- <frames folder> <first> <count> <out.mp4>: the finished pictures become one video (Blender's own ffmpeg)"""
import bpy, sys, os
d, a, n, out = sys.argv[sys.argv.index('--') + 1:][:4]; a, n = int(a), int(n); bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; se = sc.sequence_editor_create(); S = se.strips if hasattr(se, 'strips') else se.sequences
s = S.new_image('v', os.path.join(d, f'{a:05d}.jpg'), 1, 1); [s.elements.append(f'{i:05d}.jpg') for i in range(a + 1, a + n)]
try: s.frame_final_duration = n
except Exception: s.duration = n
im = bpy.data.images.load(os.path.join(d, f'{a:05d}.jpg')); sc.render.resolution_x, sc.render.resolution_y = im.size; sc.render.resolution_percentage = 100; sc.render.fps = 30; sc.frame_start = 1; sc.frame_end = n; sc.view_settings.view_transform = 'Standard'; sc.render.use_sequencer = True; i = sc.render.image_settings
try: i.media_type = 'VIDEO'
except Exception: pass
i.file_format = 'FFMPEG'; f = sc.render.ffmpeg; f.format = 'MPEG4'; f.codec = 'H264'; f.constant_rate_factor = 'HIGH'; f.ffmpeg_preset = 'GOOD'; f.gopsize = 30; f.audio_codec = 'NONE'; sc.render.filepath = out; sc.render.use_file_extension = False; bpy.ops.render.render(animation=True); print('ENCODED', out, os.path.getsize(out))
