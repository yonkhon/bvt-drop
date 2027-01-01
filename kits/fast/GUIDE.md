# How to make one Blockville story (fast style)

> **In this repo the kit is already unpacked.** Skip the unpacking in section 1: `cd kits/fast && python3 setup.py && python3 faces.py && python3 film.py dry`. `LESSONS.md` is `docs/LESSONS.md`. In section 8 save into `stories/<slug>/` and commit instead of publishing.

Simple look, a lot of animation, a camera that never sits still, one whole town. The owner chose this on 30 Dec 2026 ("yes bro this the one i want, now use this for the daily"). Read this file and `LESSONS.md`, then `kit.py` lines 1-6, `moves.py`, `cams.py`, `reel.py`, `places.jpg` (every place as a picture) and `example_film.py` (a finished film, for HOW shots are built, never for its story).

## 1. Set up (2 minutes)
Read `fast/kit.json` of this artifact with `paths: ["fast/kit.json"]` (it is saved to disk, not shown). Then:
```
python3 - <<'X'
import glob, json, os, base64, zlib
f = max((p for p in glob.glob('/tmp/claude-tool-results/**/*', recursive=True) if os.path.isfile(p) and b'blockville-kit' in open(p, 'rb').read(60)), key=os.path.getmtime)
D = '/home/claude/fk/'; os.makedirs(D + 'starters', exist_ok=True)
for k, v in json.load(open(f))['files'].items(): open(D + k, 'wb').write(zlib.decompress(base64.b64decode(v[1])) if v[0] == 'z' else v[1].encode())
X
cd /home/claude/fk && chmod +x *.sh && python3 setup.py && python3 faces.py && python3 film.py dry && python3 film.py still a1:.4,a2:.5,a3:.8 t.jpg
```
(If the tool saved it somewhere else, use the path it printed.) Look at t.jpg: three clean pictures = everything works. No Blender, nothing on the owner's computer.

## 2. The story
The owner: "for the story just copy the high views ones". We copy what makes them work, never the story itself: plot, people, powers, names, jokes and lines are ours. If you can name the video, show, game or book it comes from, throw it away.

What the biggest ones share (N0vix 5 to 15 million, and others), as beats for 100 to 120 s:
| when | what |
|---|---|
| 0-3 s | the rule of the town in one line and one picture: everybody has it on them, you can SEE it (a sign over the head, a shadow, a colour). Jake has the worst one. Already moving in frame 0 |
| 3-10 s | he is laughed at by everybody, ending in one funny extra (a teacher, a dog). The rival and the one kind person are shown and named |
| 10-18 s | a secret that only we see: his is not what they think. Said in one short sentence, shown half |
| 18-55 s | he hides it. Three tries or tests, each bigger, faster and funnier than the last. Everyone laughs louder, we know more than they do |
| 55-75 s | the real danger comes. The strongest one falls in one hit. The kind person is in trouble. Nobody else is left |
| 75-85 s | he has to show it, and it costs him something. One second of silence |
| 85-105 s | the payoff, far bigger than anyone expected, in the biggest pictures of the film; the danger is suddenly small; the faces of everyone who laughed |
| last 5-8 s | a last twist: a joke or a cold one, in one line. Better if it runs into the first line again |

- 270 to 330 words with all voices, short spoken sentences, a 10 year old understands every one. Jake tells it, first person. Lines that could be a comment ("He fell over like a sock"). One joke every 8 to 10 s.
- Cause, then effect. Everything the payoff needs is shown and SAID before 20 s. Read only the spoken words as a stranger: rule, what he hides, why he shows it, what happens, last twist. One of them unclear: rewrite before paying for voices.
- Title: "In this town ..." + the worst one he got ("Mine is a chicken"), under 60 letters, one emoji.
- Kids watch: no blood, no weapons used on people, nobody dies, nothing sexual, no real people, brands, known characters, known songs. No spoken like / subscribe, no question at the end, no "part 2".

## 3. Voice and song (ElevenLabs connector; every call is charged, never make the same thing twice)
A month has 124,445 credits and 31 films: stay under 4,000 a film.
1. `creative_create_flow`, then with its flow_id: `creative_generate_speech` model eleven_v4, generations_count 1, the whole narration in one go. Jake = Liam `VCgLBmBjldJmfphyB8sZ`. Tags steer him, change them every few lines: `[excited]` `[whispering]` `[deadpan]` `[shouting]` `[laughs]` `[out of breath]` `[pause]`. One more call for each other voice with all its lines and `[pause]` between them: Brian `UGTtbzgh3HObxRjWaSpr` (deep, monsters, teachers), Isabel `RwZADRjd8b3vxKTsTtLP` or Rae `WQfV3AbwBvtoJeK7QJz3` (girl), Aaron `B6uUx2p7cRgxseOUyP6P` (rival), Nora `6ooyygnh6gmgrYeRdEjq` (old woman), Genevieve `QQdwP5hk1JyyWIo7BGvS` (mum). Two other voices at most.
2. `creative_generate_in_flow`, node_type music, model eleven_music_v2_5: an ORIGINAL instrumental, 60 to 70 s: "playful, bouncy, fast (a whole number like 150 bpm, 4/4), starts at once, no intro; at 25 s it gets sneaky; at 40 s big heroic part; ends with a hard stop. No vocals." Never name an artist or a real song. `mixlib.lay()` puts pieces of it wherever the film needs them; it stops dead for every punchline.
3. `creative_get_flow_run_status` once each, `curl -o dl/narr.mp3 / dl/h.mp3 / dl/song.mp3 "<content_url>"`.
4. `dl/script.txt` = the narration's words without tags; `python3 psalign.py dl/narr.mp3 dl/script.txt dl/ps.json` (made-up names go into its LTS table). Other voices: `python3 split.py dl/h.mp3 "h1=Do an egg!" "h2=.."` cuts them and prints SIDET / SIDEW for cfg.py.
5. `cfg.py`: P = the script in pieces with speed (1.10 to 1.18), loudness and the pause before each (.05 to .25 mostly; .5 to 1.2 s where the picture must land a joke or a hit). `python3 prep.py dl/narr.mp3 dl/ps.json` -> voice.wav, voice.json; `python3 words.py` prints the length. 100 to 120 s. `python3 songmap.py dl/song.mp3 150` = tempo and where it is loud.

## 4. People
`J` is Jake (striped sweater, blue jeans, old brown hair, always). `person('dex', top, pants, hair='messy', hcol=, skin=, shoe=, dress=(colour, length, width), short_sleeves=, size=1.)`; hair: short classic messy bob bun pony long long2 pig beanie cap_hat. `crowd(8, seed)` = ready townspeople (faces crowd1-4). `wear(DEX, 'tor'|'head'|.., Buf, 'name')` adds a cape, a hat; `props.geos()['crown']` fits a head. Give every name its face colours in `cfg.WHO`, run `python3 faces.py`.
Faces: calm soft smile grin smirk proud shy heart talk plead sad sadsmile tear cry down side sideL up upsad upsmile sidesad blink sleep blank lost angry grit yell pop(shock) dizzy evil wow haha sob sly tired.
Pose: `J.pose(frame, x=, y=, yaw=, **{**run(T_ * 13), 'face': 'yell'})`. Characters look along -y; yaw + turns them to the picture's right when they face the camera; on a character that faces the camera 'r' is on the picture's LEFT. Moves in moves.py: walk run sprint sneak idle talk panic cheer clapping laugh cry shiver dance wave look_around pant jump falling trip getup punch push_ throw kick shrug facepalm think point hug hold2 reach SIT FLOOR KNEEL CURL LIE ride; own ones with `keys(u, (0, A), (.25, B, 'back'), ..)`.
`J.grab('r', point)` after pose puts the hand exactly there. A thing in the hand: `('cup', in_hand(J, 'r'))`, a hanging one `('lantern', T(*J.hand('r')) @ T(0, 0, -.28))`. Speed on the ground: walk(T_ * 9) = 1.9 m/s, run(T_ * 13) = 5.5 m/s; move the frame by the same speed or the feet slide.

## 5. The world
One town on a hill down to the sea, always drawn with `hill()` first. `street(s, x, flat)`: s 0-257 m downhill along -y, x -2.9 to 2.9 is road, up to 4.6 pavement; market 121-139, plank ramp at 241, harbour at the end. `town.PLAZA` (fountain, r < 8 m), `town.LOOK` (bench over the sea), `town.PIER` (y 0 to -30), `town.roof_frame()` (flat roof), `town.QUAY` (school front, he stands at y > 15). Rooms (places.py): BEDROOM / BED, KITCHEN, CLASS, HALL, FOREST, CAVE with room_bed() room_kitchen() room_class() in_hall() in_forest() in_cave().
Light: `sky('day' golden sunset dusk night dawn grey storm snow)`, `inside('day' evening night dark)`, one of them in EVERY shot; `lamp(point, energy 8-16, colour)`; windows light up by themselves at night.
**Every film adds one new place or one big new thing of its own** (`b = Buf(); b.rbox(..); b.cyl(..); geometry('name', b)`), 15 to 40 pieces, and uses at least four different places: the film travels.
Effects (fx.py): dust debris ring cracks sparks streaks burst splash smoke flame beam glow, weather('rain' snow petal leaf confetti firefly). Things: `python3 -c "import props, fx; print(*props.geos(), *fx.geos())"`; `pet('dog', frame, T_, run)`. `word('RANK F', person or point, pop(u, .2), col=)` writes over somebody: the sign of the rule. `dyn('name', Buf)` = something that changes its shape every picture (cloth, slime, a growing shadow). `extra1.py`: sunny house walls, stage wall, big lamp, henhouse, real chickens (`hen()`), pram, fire engine, corn. `shadows.py`: living animal shadows, the giant, The Dim. `balloons.py` (its first lines say how): balloons on strings, a flying bus, the stone jetty, the clock tower, the moon on a string, a sea that is alive with a face, a big seagull; `./sheet.sh out.jpg 8 a1 a2:.4 ..` = stills by shot name.
- 9:16 cuts off the sides: put the main person within .6 m of the middle line and check the FIRST and LAST second of a shot; flat things lying in the same plane flicker, keep them .05 m apart.

## 6. Shots
90 to 110 shots for 110 s: **.9 to 1.5 s each**, never over 2.5 s except one held joke. `@shot('b3', at('words', n))`; `ate()`, `MK['h1']` for other voices. Cut on words. In a loop, `u / d` runs 0 to 1.
- **Something happens in every shot**: a pose hits with 'back' or 'snap', then the camera answers. Anticipation, fast move, overshoot, settle. Squash on landings (sq .8), stretch in flight. Hair flies back.
- **The camera moves in every shot** and never the same way twice in a row: lead, chase, orbit, push, whip, snap zoom on a face, shk on hits, roll up to .15, low angles for strong people, high angles for weak ones, pov, over the shoulder. Go wide for the place, then close for the face, then the thing.
- Reaction beats story: after every hit or joke, half a second of a face (close(), fov 34-40).
- 9:16 is narrow: two people side by side 1.3 m apart need 4.5 m at fov 50. Faces in the upper half, captions sit at 73% of the height, `word()` above heads.
- Background people do something (cheer, laugh, run away, sell things); 3 to 8 of them in the big shots. A bird, a dog, a bus of ducks somewhere: things to find.
- The biggest pictures are for the payoff: far back, very low, the hero tiny, then the thing that fills the sky.
- The first picture decides (stayed-to-watch): Jake's face or his sign big, bright colours, mid-action, no empty sky in the middle. Title lines (cfg.TITLE) only if they fit above it.

## 7. Check, draw
1. `python3 film.py dry` must say bad 0. `python3 film.py still a1:.2,a1:.9,a2:.5 s.jpg 8`: at least one picture of EVERY shot, two of the moving ones, 16 to 24 at a time (about 30 s). Look at every sheet at full size. A back in the way, feet sliding, someone inside a wall, a cut-off head, empty hands, a dark face, the sign hidden? Fix, look again. This is where quality is made: expect three rounds.
2. `./run.sh` draws in the background, about 45 pictures a minute (a 110 s film: 75 minutes). Wait with `sleep 580` calls in the foreground, one after the other, never end the turn. `python3 strip.py c.jpg 9 200 every 45` = finished pictures. To redraw shots: `./redo.sh a1 b3 ..`. `post.py` and `finish.py` take 5 to 8 minutes: run them in separate calls, or the 10 minute limit kills them.
3. `score.py` (example_score.py shows a full one): a sound for everything you see, on the picture where it happens (whoosh, pop, boing, impact, crash, steps, crackfx, splashfx, slide, gasp, laugh, cheer, applause, sad_tromb, glass, riser, rumble, roar, heartbeat ..); the song in pieces, stops dead for jokes and for the silence; voice 8 dB or more over the rest. `python3 score.py && python3 master.py`.
4. `PARTS=2 python3 post.py && python3 finish.py` -> <NAME>.mp4 (1080x1920, 30 fps, kept under 92 MB because GitHub takes 100 at most).
5. `python3 cover.py "MINE IS" "A CHICKEN"` (needs `def cover()` in film.py; at most 14 letters a line; the worst sign and his face, big).
6. `./check.sh "<NAME>.mp4"`: length, size, loudness (-14 LUFS, peak under -1), black or frozen pictures (none; a freeze only where a joke is held). Never print ffmpeg's own long log. A strip of 48 pictures over the whole film; frame 0 at full size.

## 8. Save
New places go into places.py, new props into props.py geos(), new moves into moves.py, each with one line on how to use it (only what another film can use). `python3 pack.py /home/claude/kit_new.json film`, publish it to this artifact as `fast/kit.json`, together with `stories/<slug>/film.py`, `cfg.py`, `score.py`, `script.txt`, `cover.jpg`. The cover for vidIQ (since 1 Jan 2027): its image upload link (mcp.vidiq.com) is blocked from the shell; vidiq_upload_image takes a public link instead, so put only <slug>.jpg on `drop`, pass the raw link, empty `drop`. The video itself goes up fine with localFile. Add at most two lines to this guide, only for something that went wrong and how to avoid it.
