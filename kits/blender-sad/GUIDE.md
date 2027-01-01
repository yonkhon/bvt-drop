# How to make one high quality Blockville story (Blender look)

> **In this repo the kit is already unpacked.** Skip the unpacking in section 1: `cd kits/blender-sad && mkdir -p dl && python3 setup.py`. `LESSONS.md` is `docs/LESSONS.md`. Save into `stories/<slug>/` and commit instead of publishing.

**Saved style. Since 30 Dec 2026 the daily uses `fast/GUIDE.md`. Use this one only when the owner asks for a Blender film.**

Read this file, `LESSONS.md`, `cfg.py`, `film.py`, `score.py` (small starters), then `example_film.py` only in parts, when you need to see how something is written. `stage.py` is long: search it (`grep -n "^def \|^@group"`), do not read it whole.

## 1. Set up
Read `kit.json` of this artifact with `paths: ["kit.json"]` (it is saved to disk, not shown). Then:
```
python3 - <<'X'
import glob, json, os, base64, zlib
f = max((p for p in glob.glob('/tmp/claude-tool-results/**/*', recursive=True) if os.path.isfile(p) and b'blockville-kit' in open(p, 'rb').read(60)), key=os.path.getmtime)
os.makedirs('/home/claude/hq', exist_ok=True); open('/home/claude/kit_old.json', 'wb').write(open(f, 'rb').read())
for k, v in json.load(open(f))['files'].items(): open('/home/claude/hq/' + k, 'wb').write(zlib.decompress(base64.b64decode(v[1])) if v[0] == 'z' else v[1].encode())
X
cd /home/claude/hq && chmod +x *.sh && mkdir -p dl && python3 setup.py
```
(If the tool saved it somewhere else, use the path it printed.) setup.py installs Blender as a Python module (430 MB, about a minute) and unpacks the hair. Work in /home/claude/hq.

## 2. Voice and song (ElevenLabs connector; every call is charged, never generate the same thing twice)
1. `creative_create_flow`, then with its flow_id:
   - `creative_generate_speech` model eleven_v4, generations_count 1: the whole narration in one go. Jake = Liam `VCgLBmBjldJmfphyB8sZ`. Tags steer him: `[quiet, sad]`, `[warm]`, `[pause]`, `[voice breaking]`.
   - one more for each other voice, all its lines in one go with `[pause]` between them. Voices that worked: Rae `WQfV3AbwBvtoJeK7QJz3` (young woman, soft), Isabel `RwZADRjd8b3vxKTsTtLP` (young woman), Genevieve `QQdwP5hk1JyyWIo7BGvS` (mum), Nora `6ooyygnh6gmgrYeRdEjq` (old woman), Brian `UGTtbzgh3HObxRjWaSpr` (deep man), Aaron `B6uUx2p7cRgxseOUyP6P` (man).
   - `creative_generate_in_flow` node_type music, model eleven_music_v2_5: an ORIGINAL instrumental in the mood of the story. Say genre, tempo (a whole number like 72 or 74 bpm, straight 4/4), length (film length + 8 s) and the parts with their seconds: one quiet instrument, the band joins, one bar of silence, the biggest part, the quiet instrument again. "No vocals." Never name an artist or a real song. Check with songmap.py that the big part really is loud; if it is missing, make only that part as a second short piece (see stories/nine-feathers/score.py).
2. `creative_get_flow_run_status` once each, `curl -o dl/narr.mp3 / dl/side.mp3 / dl/song.mp3 "<content_url>"`.
3. `script.txt` = the narration's words without tags. `python3 psalign.py dl/narr.mp3 script.txt dl/ps.json`. Add names to its LTS table. Other voices: `python3 split.py dl/side.mp3 "h1=.." "h2=.."` cuts them and prints SIDET / SIDEW for cfg.py.
4. Fill `cfg.py` (P = the script in pieces with speed, loudness and the pause before each; leave 2 to 3.5 s of pause where the picture must speak alone). `python3 prep.py dl/narr.mp3 dl/ps.json` -> voice.wav, voice.json. `python3 words.py` prints the length.
5. `python3 songmap.py dl/song.mp3 72`: real tempo and which bar is loud. Move pauses so that the band comes in on the turn of the story and the big part right after the worst line; a song for a looping film starts and ends on the same place in a bar (film length = whole bars, or start the song later by the difference).

## 3. Cast
`cfg.WHO` gives each name its face (brow and iris colour, lash, round, old, freck); then `python3 faces.py`. In film.py: `person('name', top, pants, hair, hair colour, skin=, shoe=, dress=(colour, length, width), short_sleeves=)`. Jake is `J`: striped sweater, blue jeans, old brown hair, always.
Looks (face=): calm soft smile grin smirk proud shy(blush) heart(eyes) talk plead wide(shock) grit angry shout scream sad sadsmile tear cry down side sideL sidesad sideLs up upsad upsmile blink sleep(eyes closed, flat mouth) blank(polite, puzzled) lost(no idea who you are).

## 4. Places
| where | how |
|---|---|
| lamp street, x=0 | `mood('night' 'rain' 'snow' 'day' 'sunset' 'grey' 'dark')`, `stt(av, x, y, yaw, ..)`, `cam(eye, target, fov)`; `cart(x, y)` coffee cart; `town(0)` lights off |
| hill park, x=300 | `park('spring' 'summer' 'autumn' 'winter' 'thaw', sky='dawn' 'snight' .., city=0-1.6, lamp=, lights=, bloom=0-1, snow=0-1, hearts=n)`, `st(av, x, y, yaw)`, `sit(av, x)` on the bench, `pcam` (x relative to the park), `bench_cam()` |
| bedroom BX, bathroom mirror MX, a front door HX | `room(day, lamp=)`, `bed(av)`, `chair(av)`, `crosses(n)`; `bath(T)`, `refl(T, face)`; `put('home', TR(HX,0,0))`; use `cam` with BX / MX / HX added |
| inside a freezer looking out | `freezer(open 0-1.9, on=, day=)`, `fcam()`, `peek(av=)` |
| rooftop (places.py) | `roof(sky, city, lights)`, `stt(av, RX_ + x, y)` |
| devil's flat roof (places.py) | `droof('day' 'sunset' 'snight' 'dawn', matts=, fairy=0-1, washing=, T=T)`, `stt(av, DX + x, y, yaw)`, y -2.5 to 1.6; on the mattresses z=.60 |
| attic (places.py) | `attic(sky, hole=0 none 1 open 2 tablecloth, lamp=0-1, rubble=)`, `stt(av, AX + x, y)`, y -2.4 to 1.2; `feathers([(x, y, z, turn), ..])` lays feathers down (window sill: y 1.90, z .985, x AX -.8 to +.8); hole seen best from low left, eye (AX-1.7, -3.6, .75) |
| two towns behind any place (places.py) | `town2(x0, windows 0-1)`: coloured houses on a hill below, white houses on poles over clouds above |
| front porch in the upper town (places.py) | `porch('day' 'sunset' 'snight' 'dawn', T)`, `stt(av, QX + x, y)`, y -2.6 to .6; film it along the wall (eye far left or right), from the front the roof fills half the picture |
Small props from NINE FEATHERS: `put('mallow'|'horn1'|'horn2'|'matt'|'coat'|'mural'|'lantern', matrix)`, `coatwear(av)` once then `coaton(av, True/False)` in every shot, `fall(p, t, drop)` one falling feather, `feath3([(p, rx, ry, rz, size)])`; a feather with a number over a head: `fsign()` in stories/nine-feathers/film.py. To move a person after pose() use `root.matrix_basis`, never `matrix_local` (it is read late and the person vanishes).
**Every story gets at least one NEW place or a big new prop of its own**, written in places.py in the pattern shown there. Put real effort in it: 15 to 40 pieces, bevels, bump, two or three materials, its own light. Never film the same two places as the last story.
Horns and wings (places.py): once after person(): `horns(J)`, `wings(av)`; in EVERY shot after the pose: `hornset(J, True/False)`, `wingset(av, share of feathers 0-1, flap, spread .35-.75)`; `put('feather', matrix)` is one loose feather.
Props: `cup(name, av, 'l')` (cupa..cupd), `fries`, `ball(p, size)`, `put('flow'|'soup'|'bowl'|'coatfly', matrix)`, `umb('umy'|'umr'|'umb', p)` with pose UMB, `dog(p, yaw, T)`. Words over a head: `word('FRIEND', av, kind, slam(u, .3))` (kinds friend love every baby food plain none q). Four season lights: `icons(headp(A, B), [1,1,0,0], ..)`; draw another set of symbols in post.py `_icon()` when a story has its own rule sign.

## 5. Shots
A shot is `@shot('name', start)` above `def f(T, u, d)`: T film time, u seconds into the shot, d its length. `at('words', n)` = when words start, `ate()` = when they end, `MK['h1']` = (start, end) of another voice's line. It sets the place, poses people, places props, sets the camera and returns the weather and light for post.py: `day=1 warm= cold= glow= rain= snow= petal= leaf= fly= (0-1) hit= flash= title=1 count='DAY 3'`.
Pose keys: yaw (0 looks at the camera, + turns to its left hand side = picture right), hy hp hr head turn, nod, tilt; ra / la = (forward, out, elbow, wrist) in radians; rl / ll = (forward, out, knee); ln lean, tw twist, cr curl, sd sway, z up, face. `walk(phase, size)`, `br(T)` breathing, `mix(a, b, k)`, `ease(ramp(u, t0, t1))`, `EZ['back'|'out'|'inn'|'io']`, `pop`, `slam`, `shake`, `tk(T, a, b, base)` = mouth moves between a and b. `hold(av, 'r')` = where a hand is.
Rules that were learned the hard way:
- Characters look toward -y; the camera stands at -y. On a character facing the camera the 'r' hand is on the picture's LEFT. The hand that holds or waves goes on the camera side, inside the frame.
- Two people side by side need 1.45 m; 46 to 48 degrees and 6 to 7 m of distance fit two; 38 to 42 degrees and 4 m fit one from the waist up. Faces sit in the upper half: captions are at 73% of the height, lights and words above the heads.
- Something must move from the first picture on (a turn, petals, a push of the camera). Never a still opening.
- One idea per shot, 1.2 to 3.3 s. Cause first, then effect. Cut on words. A look, then what is looked at.
- A drop or anything falling in front of a front-facing body looks wrong: film it from the side.
- When a light or sign goes out, it stays lit until the cause has landed and stays dark at least .4 s after.
- Nobody grins in a sad moment: 'blink' smiles, use 'sleep' for closed eyes.
- Loop: the last shot and the first are one function of time (see `tableau` in example_film.py) and the last words run into the first line.
Slow shots are drawn every second picture (the default); walking, running and dancing with `two=False`. Aim for 850 to 1,050 pictures. `REUSED['name'] = [('shot', second), ..]` makes a flashback out of finished pictures for free.

## 6. Check, draw, finish
1. `python3 film.py shots` (writes shots.txt and reuse.json; again after every change of times), `python3 film.py dry` must say bad 0.
2. `./look.sh a.jpg s01:0,s01:.8,..` (8 at a time, about 25 s): at least one picture of EVERY shot, two of the moving ones. Look at every sheet. Hands empty that should hold something? Cut-off heads? A pole in a face? Two people the same colour as the wall? Fix, look again.
3. Start each half in a short call of its own, `for p in 0 1; do THR=1 setsid nohup python3 film.py render 540 8 $p 2 > r$p.log 2>&1 < /dev/null & done`, and wait in OTHER calls (a call that times out kills what it started; two renders of the same half at once mix up pictures: check `ps` first). Roof 13 s a picture, attic 33 s: 2 h 30 to 3 h 30 for 1,200. `./run.sh` is the same for a few redrawn shots. It stops at 2 h: start it again, it goes on where it was. Wait with `sleep 590` calls in the foreground, one after the other; never end the turn while it draws. While waiting: `python3 strip.py c.jpg 8 200 0,12,24,..` shows finished pictures by film frame; to redraw a shot delete its fr/NNNN.png + .json and run run.sh again at the end.
4. `python3 score.py` (from the starter; example_score.py shows a full one; `gone`, `lit`, `drip`, `dies`, `birds`, `air`, `heartbeat`, `step` ..: a sound for everything you see, silence for the worst moment), voice 8 dB or more over the bed in every shot, then `python3 master.py`.
5. `PARTS=2 python3 post.py`, `python3 finish.py` -> <NAME>.mp4 (24 fps, 1080x1920, about 70 MB).
6. `python3 cover.py "LINE ONE" "LINE TWO"` (needs `def cover()` in film.py; at most 15 letters a line).
7. ffmpeg checks: blackdetect d=0.15, freezedetect n=-60dB:d=0.6, ebur128 -14 LUFS, peak under -1; then a strip of 24 pictures over the whole film and frame 0 at full size.

## 7. Save what you built
New places and props go into places.py (short, with one line on how to use them), new helpers into stage.py, new sounds into mixlib.py. Then `python3 pack.py /home/claude/kit_new.json keep-starters /home/claude/kit_old.json` and publish it to this artifact as `kit.json`, together with `stories/<slug>/film.py`, `cfg.py`, `score.py`, `script.txt` and `cover.jpg`.
