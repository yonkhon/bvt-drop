# Kit: Candle Boy (kits/candle-boy/), 22 Dec 2026
Story (zero to hero, P1 the only one without it, S4 the old forgotten way): Voltara, a neon city behind a giant wall. Everyone puts a hand on the Storm Tower and
gets lightning (VOLT pills); Jake gets a candle: VOLT 0, 'Candle Boy'. Outside the wall lives the Night Eater; no lightning = you sleep out there. Rival Kane
Rook (99, acid green) blasts the gate open and shoves him out as the bait. Hidden sign: the Night Eater is scared of his candle. Old Wick the candle maker:
"Lightning flashes once, Jake. A flame can grow." Night 10 / 50 / 100 breath training. Crisis: it steps over the wall and EATS lightning, the city goes dark, it
leans over Emma. One deep breath: a 100 m fire down its throat, it lights up like a lantern and bursts into a million sparks, every light comes home; VOLT 0 -> MAX.
Sting: far out in the dark a mountain-sized hooded thing lights a candle back.
Files: film_volt.py (PLAN + state()), props_volt.py, words_volt.py + words.json (GAPS, SIDE kane/wick/emma), hookfast.py (speeds up the first 24 s of the voice),
score_volt.py, mux_volt.sh (1.15x natural pitch), cover_volt.py, script.txt, side.txt.
Needs zth.py + these props modules: props_ice, props_drake, props_lava, props_wing, props_bot, props_bub (their kits), props_gh, props_nv, adult, pophelp
(kits/shared), props_rz (rank-zero), props_ring (ring-of-light). Run with PYTHONHASHSEED=0 (two render processes must agree on crowd phases).
Numbers: film 139.4 s -> Short 2:01.6; 73 shots, 2+ people 61%, close-ups 8%; voice 9.7 dB over the bed, -14.4 LUFS; render ~42 min on 2 processes (~1.15 s/frame).
Lessons: hold a prop BESIDE the face (arm az >= .10) or it hides it; emissive orange above ~.45 turns yellow; stacked brown rounded tiers look wrong, use one
smooth cloak; a sitting character near a rival blocks an orbiting alt_cam.
Voices: Liam (narrator), Aaron (Kane), Brian (Wick), Isabel (Emma).
