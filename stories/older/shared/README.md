# kits/shared: reusable for every story (updated 10 Dec 2026)

## adult.py: the young-adult cast (owner approved the first look on 8 Dec)
- `person(b, pos, yaw, who, **char_kwargs)` with who = 'jake' (19), 'emma' (21), 'ivy' (The Yellow Umbrella), 'man' (black long coat + scarf), 'mira' (sample) or any LOOKS key (add plain looks to A.LOOKS). Returns the char() dict ('head', 'root', 'l', 'r'); also logs to story.CHAR_LOG so lint checks adult framing.
- Adult body: longer legs (LEG .98), taller torso (TH .86), head scale .9; head centre about 2.04 m (set story.HEAD_Y = A.LEG + A.TH + .02 + .2 * A.HS so cam_on frames adults).
- Outfits: Jake striped tee + open olive jacket; Emma black top + long camel coat; Ivy yellow raincoat (yellow sleeves) over a white tee, chin-length bob with a straight fringe and a yellow clip (hs='bob' -> bob_hair()); man long black coat; Mira cream knit, red scarf, charcoal coat.
- Helpers: bob_hair(b, head, colour, clip), raincoat(b, root, colour, hood), _coat(b, root, colour, long, collar).
- Love interests used so far: Ivy (9 Dec). Make a new one each story.

## pophelp.py: the 6 Dec pop style
pop(), popout(), squash(), xadd(), beam(), burst(), orb(), heart(), hearts() (heart burst), tears(), one_tear().

## lovesets.py: love-story world (one static batch, story.STATIC = love_world)
- street(): rainy night shopping street, the key shop (window with keys, glass door, sign board above a striped awning), café with pink neon, flower shop, shutter, opposite row, lamps (LAMPS), puddles(). black_car(b, p, yaw, lights).
- shop(): key shop interior at KI=(60,0,0) (counter, key pegboard wall, old green safe SAFE with safe_door(b, open, scratch), umbrella stand STAND, stairs, shelves, clock, plant, pendant lamp, front window with rain).
- arcade() at AR=(120,0,0) with claw machine CLAW (+ claw(), claw_glass(), frog()); market() at MK=(180,0,0) (two stall rows, lantern strings, table + stools MTABLE, steam(), noodles()); rooftop() at RF=(240,0,0) (sunset skyline, bench at z=-1.2, string lights, water tank).
- Props: umbrella()/hand_umbrella() (stepped yellow dome), rain() and splashes() (dynamic), key_necklace()/neck_key(), phone(), bag(), photo_prop(), headphones() (shared wire between two heads).

## cast_test.py: the 8 Dec cast test scene (café street at golden hour).
## Known flaws: hanging arms read chunky from the front (bend them or use 3/4 angles); a raised forward arm makes a big block near the face; keep cameras 3+ m from people.

## Ground Boy kit (10 Dec 2026): reusable pieces in kits/ground-boy/props_s.py
- BB + put(): cache a static builder once and re-add it each frame with a cheap x/y offset (whole islands/houses that drop, rise or sink).
- glasses(b, head) + jake(): the owner's Jake look (messy black hair, thin black glasses, black jacket over a dark top); vance() rival look; extra(i) 10 adult crowd looks (A.LOOKS c1..c10).
- tag(cam, txt, p) in film_s.py: billboard pill decals over 3D points ('0 m', 'RANK 1'), pop-scaled; caption override (bold yellow, thick black outline, key words white).
- Floating sky city set (islands, plaza with Sky Board, market, crystals), hatch()/crater() (giant round door with fake-depth lights).

## 11 Dec 2026 (kits/born-without-fire/)
- Snow/ice world pieces in kits/born-without-fire/props_fh.py: flame() (layered tongue flame that reads as fire), frost_cloud(), snow() falling snow with a clear bubble, pine(), snow_house(), ice_walls(), icicles(), ice_block(), ice_spike(), storm_stream(), giant_face() (big face in an ice wall with red eyes on the front), flame_board() (ranking board that cracks in half), kneel() and acrowd() (ADULT crowd with scarves/beanies, head flames, kneeling).
- Adult close-ups: story.SHOT_D['close']=2.7, SHOT_EYES['close']=.54.
- film_fh.py has a `measure` mode for the measured viral rules (2+ people share, close-up share, places).

## 12 Dec 2026 (kits/the-egg-that-never-hatched/)
- Desert kingdom pieces in props_egg.py: palm(), adobe() houses, dunes(), palace_skyline(), oasis(), market street, tomb_place() + sphinx_eyes(), beast_board(blast) exploding ranking board.
- Spirit beasts made of light: beast(kind fox/jackal/cat/camel, bow, walk) and hawk(perch); sun_lion() (gold lion that runs, roars, lies down); to_light() creatures dissolving into streams of light; acrowd(pets, fly_to) crowd whose beasts fly away.
- egg() stone egg (glow, crack) + held()/HOLD/HOLDUP poses; sky_sun() camera-facing sun that goes dark and opens an eye (cliffhanger).
