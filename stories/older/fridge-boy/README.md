# Kit: Fridge Boy (kits/fridge-boy/), POSTED 27 Dec 2026 04:50 AEDT - https://www.youtube.com/watch?v=zrs9W_ONHtU
"In this town, everyone gets a magnet at 19. I got a fridge magnet 🧲 #shorts" (E9 world-rule title, vidIQ 97; "super magnet" version 98 but 73 chars) - Short 1:12.0
(film 82.5 s at normal speed, 1.15x natural pitch, 2 s music-only outro), 50 shots, 192 narration words. thumbnailOffset 72007, custom thumbnail set via vidIQ.
Story (zero to hero, P3 the useless power / S5 too big to measure): Ironhaven, a steel scrapyard town behind a riveted iron wall. Everyone touches the Iron Star and gets
a giant blue horseshoe magnet (violet rings, PULL pills); Jake gets a tiny red magnet: PULL 0, 'Fridge Boy'. Rival Rex Calder (PULL 99, printed yellow jacket,
chrome-cyan magnet) rips the gate open and throws him out. Hidden sign: it can't lift a paperclip, but a scrap car folds in half. Old Gus, the scrapyard keeper:
"Paperclips can't feel it, Jake. Giants can." Cars, trucks, a whole ship; the Iron Titan steps over the wall, every magnet snaps, its fist over Emma; Rex runs;
a red wave as big as a tower tears the Titan into a million bolts; PULL 0 -> MAX; E7 loop ending on "Giants can."
E8 colours: saturated red zero (#FF1E1E) against a steel-blue/grey world with violet magnet rings; crowd in yellow/blue/teal/green/violet, no red.
Build = Kazoo Boy's pipeline with a re-skin COPY: props_mag.py is props_kazoo.py edited (magnet _horn/_kazoo, Iron Star symbol, cranes for boats, scrap heaps
for rocks, scrap cars/ship for boulders, iron titan colours); film_mag.py does sys.modules['props_kazoo'] = props_mag so zth's lazy PK uses it.
Needs props_sling + props_sky + props_volt + props_ice + props_ring + props_rz + props_bot + props_gh + adult + pophelp next to it (plus zth.py).
voiceprep.py (speed 1.0) -> narr0/words0 -> tighten.py (hook 1.2x, cue 'the gate clanged') -> words_mag.py -> film_mag.py measure | dry.py | lint | sheet ->
render 2 halves (2474 frames, ~33 min on 2 cores) -> score_mag.py (voice over bed 10.7 dB) -> mux_mag.sh -> cover_mag.py + engine/cover.py -> addcover.sh.
Side voices rex.wav (Aaron), gus.wav (Brian), emma.wav (Isabel) not stored. Measure: 2+ people 46%, close-ups 6%, 3 places; lint clean.
vidIQ: first second 9, underdog 9, rival 8, hero 9, sting 8, comments 8, rewatch 7; POST AS IS; no flaws; likely swipe ~0:26 (training montage).
