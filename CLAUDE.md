# Blockville Tales: read this first

Roblox-style story Shorts and Reels ("In this town ..."). YouTube `@BlockvilleTales.stories`, Instagram `@blockvilletales.stories`. This branch holds everything made so far in claude.ai, saved on 2 Jan 2027: the animation kits, the guides, the lessons, every story, and the film that is not finished yet.

## How the owner works
- Casual and short. Show him a picture or a clip instead of explaining. No proposals, no reports: decide and do it, tell him only if something is really serious.
- He judges with his eyes. Send a still or a 5 second clip of a new look BEFORE building a whole film in it.
- "stop" means stop at once.

## Where things stand (2 Jan 2027)
**The open job is the look.** What he said, newest first:
1. 2 Jan, about the ZERO REELS draft (`films/zero-reels/draft.mp4`): "no bro too detailed i mean the animations needs to be good but like low poly type"
2. 31 Dec, about the fast style: "the animation need more work it just looks like painted blocks not actual objects ... i need an an actual town not some 2d wall, and a camera moving around not fram snapping"
3. 30 Dec, about the test clip that became the daily: "yes bro this the one i want"; the wish behind it: "low quality ... but like good aniumation and camera angle and shi, with like a whole world built"

Put together: **real 3D objects with simple low-poly shapes and clean flat colours, one whole town you can move through, a gliding camera, and the work goes into the ANIMATION.** Not: realistic knit, denim, cobbles and grass (`kits/town` as it is now). Not: flat painted boxes with a cut every second.

**Next step, when he says go:** ZERO REELS again in that look. Keep the story, voices, sound, timing, town layout and the 8 long camera takes of `kits/town`. Change:
- `mats.py`: plain colours, soft light, no fabric, stone or noise textures
- `cast.py` / `cloth.py`: smooth simple bodies, no simulated cloth; the striped sweater stays as clean stripes
- `bville.py`: fewer, bigger, cleaner shapes; low-poly trees, hills, clouds
- `film.py` + `fk/moves.py`: better acting. Anticipation, overshoot, settle, weight on the feet, hands that really touch things, faces that change, people in the back who do something
Show him two or three stills and one short moving clip first. Simple materials also draw much faster.

**The claude.ai daily is switched off since 2 Jan 2027, 03:14** (he asked for it). Nothing is made or posted by itself any more; new films are made here when he asks.

Other open points, only if he brings them up: his Roblox game gets its own YouTube, TikTok and Instagram accounts later (never post Blockville films there).

## Map
| Folder | What it is |
|---|---|
| `kits/fast/` | The daily style since 30 Dec. Python + WebGL in a browser, no Blender. `GUIDE.md` = a film step by step |
| `kits/town/` | Newest engine: Blender, one whole town, long gliding takes. Holds all of ZERO REELS. `GUIDE.md` |
| `kits/blender-sad/` | The sad Blender films (FRIEND, FOUR SEASONS, NINE FEATHERS). Only when he asks for one |
| `kits/old-engine/` | The first blocky engine (late November, early December) with examples. History. (A test version from 24 Nov, one film about a missed tram, is only in the claude.ai project "games".) |
| `films/zero-reels/` | The draft he rejected for its look, and a before/after picture |
| `stories/` | Script, code and cover of each newer film. `stories/older/` = everything before, one README each. THE SIX is the channel's best (9.4K views) |
| `docs/LESSONS.md` | His rules (CORE), what worked, numbers of every film, used ideas. **Read before writing a story** |
| `docs/series-log.json` | Every film: rule, twist, characters, links, notes. Newest first |
| `docs/PIPELINE.md` | Story to posted film, and what still runs in claude.ai |
| `docs/VIRAL-IDEAS.md` | Researched ideas nobody has made yet (24 Dec) |

## Rules for every film
- Our own story, people, names, jokes and lines. Copy only what makes high-view stories WORK (beats, pace, length), never somebody's video, film, show, game or book, also not with small changes.
- Original music only. No real song, melody or lyric, also not a hummed one. He can add a trending sound himself inside the apps, so always make a second version without music.
- Nothing from the Roblox catalog, no known characters, no brands, no real people.
- Jake is the hero: about 18 to 20, old brown hair, navy and cream striped sweater, jeans. Clothes sit straight on the body, hair is one piece.
- The twist is understood on the first watch: shown AND said early, then one plain sentence.
- No blur, no clue cards, no spoken like / comment / subscribe, no question at the end, no sequels unless he asks. SUB FOR MORE only as small text. Never "made for kids".
- Kids watch: no self-harm, gore, sexual content, no weapons used on people.
- 9:16, 1080x1920, 30 fps, about -14 LUFS.

## Running the kits
- Needed: Python 3.10+, `pip install numpy scipy opencv-python-headless pillow playwright pocketsphinx`, `python -m playwright install chromium`, ffmpeg. For `kits/town` and `kits/blender-sad` also Blender 5.x, or `pip install bpy`.
- Everything was tested on Linux only. On his Windows PC the `.sh` files need Git Bash, and `kits/fast/run.sh` uses Linux commands: run `python film.py render 0 2` and `python film.py render 1 2` in two terminals instead.
- His PC has a strong NVIDIA card: draw Blender films there. `kits\town\go.cmd "C:\path\to\blender.exe" 64` draws the whole film and can be started again at any time. It has never run on his PC yet, so try one still first. On a 2-core cloud machine one full-quality picture took 9 minutes.
- `kits/fast/fast.py` forces software drawing (`--use-angle=swiftshader`) because the cloud has no graphics card. On the PC take that flag out, it should be much faster.
- Quick test: `cd kits/town && python render.py still 0.6` (pictures land in `OUT`, default `/tmp/z`), `cd kits/fast && python setup.py && python faces.py && python film.py dry`.
- Voices and music come from ElevenLabs, numbers and posting from vidIQ. Both must be connected in Claude Code too. Every ElevenLabs generation is charged: check the balance first, never make the same thing twice.
- Where a guide says "artifact", "kit.json" or "publish", that is the claude.ai way. Here the files are already unpacked: change them in place and commit.

## Git rules
- **This repo is public** unless he has changed it. No passwords, keys, tokens or account IDs, nothing personal.
- Work on `blockville`. `main` holds his own Roblox effects skill: do not touch it. `drop` is emptied after every upload: never store anything there. Never force-push.
- Files stay under 95 MB. Finished films do not belong in the repo.
- Save after every film: story folder, one entry in `docs/series-log.json`, USED + SCOREBOARD in `docs/LESSONS.md`.
