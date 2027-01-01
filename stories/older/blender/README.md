# Blockville Blender pipeline (b3d) — started 9 Dec 2026

The owner approved moving from the WebGL engine to Blender: our own 3D models, rendered on their RTX 3080
(Eevee is about 1 s per 1080x1920 frame, Cycles 64 spp about 8 s). In the cloud, Eevee runs in software and is
very slow, so cloud tests use Cycles at 8-12 samples and 540x960.

- cast.py: Jake (19), Emma (21) and Mira as rigged models (bones: hips, spine, head, arm/fore L/R, thigh/shin L/R).
  - Jake: black messy hair, thin rectangular glasses, black turtleneck, open leather jacket, black jeans, boots.
  - Emma: red hair with a ponytail, open black hoodie with white strings, white tee, dark jeans, tan boots.
  - Mira: long black hair with a fringe, round glasses, long white dress, puff sleeves, pink flats.
  - Functions: build(who, loc, yaw), pose(rig, {bone: degrees}), set_face(rig, expr), plus stage/light/camera.
  - faces/*.png: neutral, smile, happy, shock, angry, sad, worried, talk, blink (each also has a _blush version).
- sets.py: street(mood='golden'|'night'|'rain'), cafe(night), rooftop('sunset'|'night'). Each returns marks a/b plus cam_wide/cam_two.
- anim.py:
  - walk(), key_pose(), key_place()
  - face_at() / talk() / blinks(), driven by a frame handler (call install_face_handler())
  - pop() for scale pop-ins, heart(), cam_key() + hard_cuts()
- clip1.py: a 6 s test clip of Jake walking down the street and meeting Mira.
  - Run: `python3 clip1.py -- 540x960 12` with OUT/F0/F1 env vars.
  - On the PC, run it inside Blender's Scripting tab.
- Known flaws: hair caps are simple, the arms read chunky from the front, rain is static streaks (animate_rain is a WIP), there is no lip-sync yet, and the old engine's captions and bubbles still need porting.
