# Blender fight test (kits/blender-fight/), made in the owner's chat, 25 Dec 2026
10 s, 24 fps: Jake against the Lamp Warden (3.6 m of dark iron, a street lantern for a head). A look test only, NOT posted. The owner decides whether future videos use this look.
What is new against the browser engine: real lights and reflections (Cycles), a wet cobbled night street, bodies that bend at elbows, knees and waist, swappable drawn faces, Jake's own hair mesh,
fight timing (wind-up, slam, hit-stop, two drawn impact frames, camera shake), dust, cracks, sparks, a sword trail. Posing is code: keys(u, [(time, pose, ease), ...]) per shot in fight.py.
Run: python3 faces.py; hair.npz = hairmesh.build(hairmesh.classic, .0115) saved as v (first 3 columns), f; python3 fight.py still 3.5,6.9 270 6 (previews in st/); python3 fight.py render 432 12 0 240 0 0 2
(width, samples, first, last, 0, 0, threads); python3 snd_fight.py; python3 post.py -> fight_v.mp4; then add fight.wav with a limiter.
Needs `pip install bpy` (5.3). On this 2-core machine without a graphics card: 5 to 16 s a frame at 432x768 with 12 samples; the frames are scaled up to 1080x1920. On the owner's RTX 3080 Ti set cycles.device to GPU (OptiX): not timed yet.
Gotcha: read matrix_basis, not matrix_local, right after building objects (matrix_local is stale until the view layer updates).
