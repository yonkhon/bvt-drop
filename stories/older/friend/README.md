# FRIEND (28 Dec 2026): sad one-off, Blender look

https://www.youtube.com/watch?v=KWzFs8b1NNM  67.4 s, 32 shots, loops into its first picture. Asked for by the owner: "in this town" + a rule tied to a person + a sad song in the mood of Creep (NOT the real song, its chords or lyrics).

**Rule:** a glowing word floats over your head and shows what you are to the person looking at you.
**Story:** mum MY BABY, dog FOOD GUY, Mira FRIEND. Jake walks her home every night, gives her his coat, sits nine days at her bed: it changes to GOOD FRIEND. A new guy says "Hi." and gets LOVE at once. Mirror: NOT ENOUGH. The girl in the yellow raincoat (Nora) stood behind him in nearly every scene: her word for him is EVERYTHING. He never turns round, because Mira forgot her umbrella again (= frame 0).

**Built on `kits/matchstick/`** (same helpers; also needs its `snd.py` from `kits/million/`, `psalign.py` from `kits/shared/`, `master.py` from `kits/five-rules/`, and hair_*.npz made from the bve engine's hair_cache: classic long2 bob bun messy short pony beanie).
- `film.py`: cast (Jake, Jake with coat, Mira, Mira with coat, Nora + hood(), guy, mum, extras); props with `@group` / `put()` (umbrellas, dog, bowl, flowers, bench, bedroom at x=60, bathroom with a real mirror at x=100, front door at x=140); `mood('night|rain|snow|day|sunset|grey', other, k)`; `word(text, avatar, kind, pop, alpha)` collects the floating words; `slam()` / `pop()`; `reuse()` = the "I did everything" flashes cut from pictures already drawn.
- `post.py`: words drawn sharp over the render (glow colours in LC), rain and snow drawn on all 24 pictures a second and closed at the loop, captions, title.
- `score.py`: song cut on its own bars (74 bpm; one guitar 0-12.96, drums from 12.96, explosion 38.90, one guitar again 71.33-77.5); the explosion lands on LOVE at 36.83 s. Writes `mix.wav` and `mix_nomusic.wav`.
- `shortcut.py`: 59.2 s copy without music for TikTok / Reels (LOVE at 30.0 s).
- ElevenLabs flow vieHLQF7GWyCO0RbIzN2: Jake VCgLBmBjldJmfphyB8sZ, Mira VrUPKj92idNr4XrmO032, Nora NCXuWNJQQvNzPsNoESwl, guy XabZoOfugnllUp0WqTBw, music eleven_music_v2_5 (600 credits).
- 929 pictures at 540x960, 8 samples, about 15 s each on one core (2 h with two processes).
