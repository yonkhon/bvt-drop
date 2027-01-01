# Kit: The Rank Zero (kits/rank-zero/), approved by the owner on 10 Dec 2026 as "v5": the style to copy
Story: Lumen City; at 19 everyone touches the Crown Tower and gets a glowing rank over their head (gold high, red low). Jake gets 0 and is sent to the Dim Quarter under the city. Rival Kade (rank 99, white swept hair, long gold coat). The tower trial: Kade's gold fire and lightning go INTO Jake, his hand and eyes glow, the ground cracks, the tower explodes, every rank goes dark. Twist: the tower took power instead of giving it; Jake was a zero because it couldn't take anything from him. Cliffhanger: the tower was feeding something under the city for 500 years, a dragon, and it opens its eyes. Cut to black.

## What the owner approved (keep for every new video)
- The Six / Ring of Light engine look (engine/story.py + props_ring.py sets), bright pop style, adult cast from kits/shared/adult.py.
- FINAL VOICE: the finished film (everything before the subscribe outro) is sped up 1.55x with the pitch raised (factor 1.6), the outro stays normal:
  ffmpeg -i main.mp4 -filter_complex "[0:v]setpts=PTS/1.55,fps=30[v];[0:a]asetrate=44100*1.6,aresample=44100,atempo=0.96875[a]" -map "[v]" -map "[a]" ... fast.mp4, then concat fast.mp4 + outro.
  So build the film around 2:10-2:30 at normal speed; it ends up around 1:25-1:40 plus the outro.
- Things the owner flagged: the final creature's eyes must be clearly visible opening (eyes on the FRONT of the face, camera far enough back that both eyes are in frame, open over ~0.5 s with a hold of at least 0.8 s before the cut).

## Files
- props_rz.py: looks jake2 (black messy hair, thin glasses via glasses(), black jacket) / kade (white hair + long gold coat), jake()/emma()/kade(); rank tags = camera-facing number decals over heads (tag(), tags_for(), rank_of(); colours GOLD/RED/ZERO/WHITE); crown_tower(lit, dark, crack, shards) crystal spire on the dais (TW), thread() light threads, sky_towers() static skyline, dim_quarter() dark under-city street (DQ) with dq_lamps(k) (flicker), statue(turn, eyes), lantern(k); abyss_dragon(k_open, jaw, lit, breath) in CAVE; glow_eyes(), hand_glow(), aura(), broom(); sets_rz() = town + square + vip_box + sky_towers + dim_quarter + cave.
- Needs from other kits: kits/ring-of-light/props_ring.py (square, stands, crowd, wings, glow_aura, sparks, cave...), kits/shared/adult.py, kits/shared/pophelp.py.
- film_rz.py: 45 shots on the word clock (at()/wt() phrase lookups); patches story.HEAD_Y to adult height, SHOT_EYES (medium .45) so tags fit, dof 0 everywhere, flashback 'blue' darkened. Fight helpers fire_at() and zig-zag lightning with P.beam.
- words_rz.py + words_rz.json: word clock already in video time (side lines spliced in, SIDE slots).
- mux_rz.py: mixes voice + score with post_v1.py's score()/voice_track() (numpy synth score), joins scenes, appends the subscribe outro. post_v1.py expects /home/claude/v1 audio (nar.mp3, kade.mp3, emma.mp3, timeline.json); for a new story use the engine's score_6.py instead.
- script.txt: the narration and side lines.
- Render: 2 processes, ~1 s per frame each on the cloud box (3786 frames ~ 48 min).
