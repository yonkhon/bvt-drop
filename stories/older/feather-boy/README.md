# Kit: Feather Boy (kits/feather-boy/), POSTED 23 Dec 2026 02:47 UTC - https://www.youtube.com/watch?v=ABdGtrUOE5I
"Everyone got a storm hammer. I got a feather. 🪶 #shorts" - Short 1:36.6 (film 108.8 s at normal speed, 1.15x natural pitch, 2 s music-only outro), 59 shots.
The daily run built it on 22 Dec, ElevenLabs was down, the owner's chat voiced, fixed, rendered and posted it on 23 Dec.
Story (zero to hero, P3 the useless power / S5 too big to measure): Skyhold, a city on floating islands. Everyone touches the Sky Stone at nineteen and gets a
storm hammer (GRAV pills); Jake gets a feather: GRAV 0, 'Feather Boy'. Stakes: below the clouds lives the Cloud Titan; no hammer = you live on the Edge outside
the wall, where it climbs up first. Rival Dax Thorne (GRAV 99, crimson hammer) smashes the gate open and throws him out. Hidden sign: he lets go of the feather,
it floats, every pebble floats with it. Old Tobin the kite maker: "Heavy things fall, Jake. Light things lift." Night 10/50/100. Crisis: the Titan steps over
the wall, every hammer shatters, its fist over Emma. A 60 m glowing purple feather grows from his hand; one sweep, the Titan blows apart into clouds; GRAV 0 -> MAX;
Dax stares at his broken handle; E7 loop ending (hook_rhyme = frame 0's framing, now glowing) on "...nobody laughs at a feather anymore."
Build: voiceprep.py (speed 1.0) -> tighten.py (captions fixed, early pauses cut, hook 1.2x) -> film_sky.py measure | lint -> dry.py -> render (two halves, 54 -> 40 min,
PYTHONHASHSEED=0) -> score_sky.py (every line at least 8 dB over the bed) -> mux_sky.sh (1.15x + outro in one encode) -> cover_sky.py + engine/cover.py.
Files: film_sky.py (PLAN + state()), props_sky.py (re-skins props_volt + props_ice: hammers, feather with barbs, Sky Stone, sky city, the Edge, Cloud Titan, giant
feather; BROKE[0] = 1 leaves only the hafts), words_sky.py + words.json, score_sky.py + cues_sky.py, script.txt, side.txt. zth.py is the one in kits/zth-template/.
Needs every module candle-boy needs + props_volt.py. Side voices dax.wav (Aaron), tobin.wav (Brian), emma.wav (Isabel) are not stored here.
Timing in the final cut: hook line over at 2.07 s, monster named ~4 s, thrown out ~19.5 s, hidden sign ~28 s, crisis ~54 s (56%), hero moment 75-79 s (80%).
Fixed before the render: the first look was blown out (white floor, white faces, a white "purple" feather); see the exposure note in kits/zth-template/README.md.
vidIQ review: first second 9, underdog 9, rival 8, hero moment 9, ending 9, comments and rewatch 8; POST AS IS; likely swipe ~0:19 (the rival's taunt).
