# Kit: Mouse / the loud footsteps town (kits/mouse/), made in the owner's chat, 25 Dec 2026
Owner order ("just test it i give you all permisson"): one crazy rule, 55 s, no "would you" question, ends straight into its own first line. One-off, not in the zero-to-hero averages.

Story: in this town the stronger you are, the louder you walk, and when the bell rings nobody moves, because the thing under the street hunts by sound. Rico cracks the road, Grandma breaks
windows, Jake makes no sound at all ("Mouse"). One night the bell rings, everybody freezes, and his sister's phone rings (SPAM CALL). The street opens. Rico runs to save Emma, BOOM BOOM BOOM, and is
flicked into the sky. Jake walks past its claws and teeth to its ear, dances on its head, takes the town bell and ties it to its tail: now it scares itself. Rico takes walking lessons from Jake.
"And that's why..." -> loops into "In this town, when the bell rings, nobody moves."  The bell on the tail is already visible in frame 0 (left edge).
The beast is ours: made of the street (yellow line on its head, manhole covers for eyes, kerb-stone teeth, a lamp post and a hydrant on top, two tall ears, a traffic cone on the tail tip).

Run it (folder next to engine/, needs kits/five-rules/props_rl.py + common_ml.py (= kits/million/props_ml.py), snd.py, pophelp.py, psalign.py, master.py, halves.py, tile.py, dry.py):
prep_ms.py dl/narr.mp3 dl/ps.json -> voice.wav + voice.json; words_ms.py; dry.py; tile.py out.jpg cols s01:0,...; halves.py; run2.sh; score_ms.py; master.py; mux_ms.sh Out.mp4 (NO outro); cover_ms.py cover.png.
- tableau(b, tq, k, up) in film_ms.py is the shared first/last picture: s01 uses tq = T, s39 uses tq = T - CUT, so the last frame is frame 0. "SUB FOR MORE" is a small text over the last line, not an outro.
- pophelp.py here has one fix: _xadd pads b.rows (needed for big(), the scaled-up Rico).
- props_ms.py: beast(), ear_(), paw(), tail(), bell3(), hump(), crack(), rubble(), shards(), rings(), word(), cat(), bird(), big()/rico().
