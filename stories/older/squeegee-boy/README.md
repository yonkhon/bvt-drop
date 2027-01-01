# Kit: Squeegee Boy (kits/squeegee-boy/), POSTED 29 Dec 2026 ~04:51 AEDT - https://www.youtube.com/watch?v=VT1gzJvH-NQ
"In this town, everyone gets a laser sword at 19. I got a squeegee 🧽 #shorts" (E9 world-rule title, vidIQ 97; "a sword" version also 97, kept the concrete one) - Short 1:26.6
(film 97.25 s at normal speed, 1.15x natural pitch, 2 s music-only outro), 57 shots, 251 narration words. thumbnailOffset 86607, custom thumbnail set via vidIQ.
Story (zero to hero, P5 the lowest job / S3 the lowest job taught him the one skill): Glassport, a city of violet and sky-blue glass towers behind the Glass Wall.
The Glass Tower (a violet crystal prism) gives all 200 nineteen-year-olds a laser sword (hot-pink beam, pink light rings). Jake: LIGHT 0, one yellow squeegee
(lime rubber blade) and the job of washing the OUTSIDE of the wall in the brown smog, where the Smog Titan lives. Rival Zane Voltz (LIGHT 99, white hair, printed
red jacket over black, red laser sword) slices the gate open and throws him out with a bucket. Hidden sign: he wipes the smog off the glass and a whole smog cloud
vanishes. Old Pearl, the last window washer: "Swords cut smog, Jake. Squeegees clean it." Ten thousand windows -> one stroke can clean anything; smog cloud, storm,
mountain; the Titan steps over the wall, Zane's sword goes straight through, every sword flickers out, fist over Emma, Zane runs; one green wipe as wide as the sky
wipes the Titan into a million sparkles; LIGHT 0 -> LIGHT MAX (Zane -> LIGHT 2); E7 loop ending on "Squeegees clean it." over frame 0's framing.
E8b: frame 0 = waist-up Jake with the yellow squeegee ~1/3 of the frame width, LIGHT 0 pill, crowd raising pink laser swords behind.
Build = Fork Boy's pipeline: props_wipe.py is props_fork.py copied with an override block at the end (laser sword _horn, squeegee _kazoo/icicle, Glass Tower
symbol, glass towers for boat(), smog clouds for boulder() (r*1.5 so they read), Smog Titan = PB.mech in smog colours with smoke boiling off, glass wall, washer's hut).
film_wipe.py does sys.modules['props_kazoo'] = props_wipe. Needs props_sling + props_sky + props_volt + props_ice + props_ring + props_rz + props_bot + props_gh
+ props_nv + props_bub + props_wing + props_lava + props_drake + adult + pophelp next to it (plus zth.py). No new zth beats were needed (E11 length = more PLAN lines).
voiceprep.py (speed 1.0) -> narr0/words0 -> tighten.py (hook 1.3x from 'out', cue 'the gate slammed') -> words_wipe.py -> film_wipe.py measure | dry.py | lint | sheet
-> render 2 halves (2978 frames, ~24 min on 2 cores, ~1.0 s/frame/process) -> score_wipe.py (voice over bed 12.4 dB; kz() = squeegee squeak, hornfx() = laser ignition)
-> mux_wipe.sh -> cover_wipe.py + engine/cover.py (text bottom) -> addcover.sh. Side voices zane.wav (Aaron), pearl.wav (Genevieve), emma.wav (Isabel) not stored.
Measure: 2+ people 40%, close-ups 7%, 3 places; lint clean. vidIQ: first second 9, underdog 8, rival 7, hero 9, sting 8, comments/rewatch 7; POST AS IS;
likely swipe 0:50-0:53 (titan advance). Minor: rival sword clips the gate at 0:16.
