# Kit: zero-to-hero film TEMPLATE (kits/zth-template/), 13 Dec 2026
Purpose: cut tokens. The daily film is no longer hand-written shot code: it is a config + a PLAN list of beats.
The look is the owner-approved "The Rank Zero" v5 (kits/rank-zero/), so this needs kits/rank-zero/props_rz.py,
kits/ring-of-light/props_ring.py, kits/shared/adult.py and kits/shared/pophelp.py next to it (same folder as the film).

Files
- zth.py: setup(words_mod, hl) + configure(**CFG) + 40 beats + build(PLAN) + measure(PLAN). Read its docstring (beats list,
  time refs, CFG keys). New world = configure(symbol=..., creature=..., power=..., rival=..., rival_name=..., hero_tag=...,
  rival_tag=..., crowd_tags=..., day/morn/eve=..., workers=..., worker_prop=...) plus new prop functions (symbol, creature,
  rival look) in a small props file. Missing beat -> add it to zth.py (and save the kit), never one-off code in the film.
- film_rz2.py: The Rank Zero rebuilt with the template (43 shots in 45 PLAN lines). Copy it for every new film.
- Words module contract: at(), ate(), wt(), we(), SIDE (list of {'at': t}), TOTAL, CUT (video clock, side lines spliced in);
  see kits/rank-zero/words_rz.py.

Checks (token-light): `python3 film_x.py measure` (2+ people share, close-ups, places) -> `lint` -> ONE `sheet` -> at most 4
`still` frames for the shots lint or the sheet flagged, plus still 0.0 of s01 (hook face) and the last creature shot.
Measured on film_rz2: 43 shots, 2+ people 63%, close-ups 14%, 4 places; sheet in 43 s.

## 13 Dec 2026 update (The Oiler, kits/the-oiler/): non-trial story engines
- ~40 new beats under "ENGINES" in zth.py (see the docstring): aerial_swoop hook, rule_example, keys_click, tunnel_work, point_laugh,
  mentor_intro/mentor_bubble/mentor_cave, leader_arrive/leader_smile/leader_bubble/lever_falls, insert_object, screen_speaks (in-world screen),
  crowd_cheer, key_toss, world_breaking (street / plaza sinking), listen_close, push_alone, town_joins (one by one, then wide), symbol_turns
  (big moment), town_rises, key_gift, like_shot (LIKE sticker), name_wall (in-world name list, push + highlight), whip_eyes, flash_mentor,
  fourth_wall (final stare into the lens, rhymes the hook), comment_card (comment bait on black, word by word), outro.
- configure(set=..., crowd_fn=..., hero_fn=...) now rebinds the static set (story.STATIC), the crowd and the Jake builder. Call it right
  after setup(); before this fix the set from props_rz was always used.
- SUB_TEXT() replaces the outro words with 'SUB FOR MORE' and clears the outro voice. frame2 draws 2D extras (like, comment).
- Lessons: decals are pasted over everything (no depth): keep in-world text quads out of the way of faces; portrait FOV is narrow
  (horizontal ~half the vertical), so aim cameras straight at the subject; static props are built T@R@S (a CYL of size (r, len, r)
  with R=rotX(pi/2) is a pipe along z); extract side clips with input seeking (-ss before -i) or fades kill the audio.

## 14 Dec 2026 update (Nobody Watching, kits/nobody-watching/): WATCHERS beats
- 27 new beats (see the docstring): counter_hook (hook without the swoop: Jake in the crowd, contrast from frame 0), crowd_wide, counter_close,
  rule_tag (barber/bus/pogo + counter), trip_fall, rival_selfie, rival_mock, two_counters, mentor_sign, room_night, pov (window / binocular
  overlays), bino_up, crow_stare, street_stare, rival_rage, splash_gag, screen_flip, emma_point, town_turns (big moment), hero_smile, rival_drop,
  like_hero, room_worry, plaza_return, motes_search, whip_in, fourth_wall2.
- zth.py now also imports props_nv.py (kits/nobody-watching/) next to props_gh.py; htag() uses CFG['tag_fn'] when set; frame3 adds shot key pov.

## 15 Dec 2026 update (Bubble Boy, kits/bubble-boy/): HERO beats + COLD OPEN
- cold_open in build(): ('s00', 0., 'cold_open', dict(src='s38', at=<abs time>, dur=1.25)) replays a later PLAN line at t=0 (flash-forward,
  effects re-timed, blue rewind flicker at the end). The words module adds the lead (COLD) to its LEAD.
- 22 new beats (docstring HERO): lv_hook, rival_wave, tiny_bubble, practice[mode], bus_bubble, crisis (dome_crack, flood_jet, rival_front,
  rival_blast, rival_flies, crowd_flee), hero (hero_step, breath_close, hero_blow, bubble_grow, bubble_seal, rank_flip = signature shot),
  rival_stare, trench_wide, lev_eyes, lev_blow, whip_hero.
- New CFG hooks so other worlds can reuse the WATCHERS beats without eye counters: crowd_tags_fn, level_of, tag_fn, example_fx, mentor_fn,
  mentor_tag, rival_aura_col, verdict_h, rival_low_h.
- story.draw_decal is replaced in zth.py by a bounding-box warp (faster crowd shots).
- Lessons: a tall static prop crossing plaza level (light shafts) can fill a camera with flat fog colour; wide level pills need smaller
  heights and up>=1.2 at low angles.

## 16 Dec 2026 update (Scrap Boy, kits/scrap-boy/): BOTS beats, no cold open
- ACTIVE LESSON 1 applied: no flash-forward; frame 0 = Jake's zero (one bolt in his hand, MK 0 pill, giant robots behind the crowd).
- 34 new beats under BOTS in zth.py (see the docstring): giant companions (rust_fix modes), a rival's giant going rogue, arrival on the
  giant's shoulder, catch + one punch, bot_flip signature tag flip, a field of robots waking in Jake's colour for the sting.
- zth.py now also imports props_bot.py (kits/scrap-boy/). New helpers side_cam() and yenv(). measure() knows the new beats.

## 17 Dec 2026 update (Chicken Boy, kits/chicken-boy/): WINGS beats, no cold open
- ACTIVE LESSONS 1-2 applied: voice 1.15x natural pitch (mux_wing.sh: atempo=1.15, no asetrate); frame 0 = Jake's zero (tiny chick wings).
- 36 new beats under WINGS in zth.py (see the docstring): wings for everyone (props_wing wraps A.person), a storm crisis, the unfold of
  huge hidden wings, mid-air catch, wing_flip signature, sting sky_watch (eyes open in the clouds behind Jake).
- zth.py now also imports props_wing.py (kits/chicken-boy/). Climb cameras follow the radial angle so the trunk never blocks Jake.

## 18 Dec 2026 update (Broom Boy, kits/broom-boy/): LAVA beats, frame 0 = the zero happening
- ACTIVE LESSONS 1-10 applied: voice 1.15x natural pitch (mux_lava.sh), frame 0 mid-action (everyone slams lava hammers, Jake's broom
  swing puffs ash in his face), hook line over by ~2.5 s (first 3.5 s of the voice compressed 1.22x), mockery by ~18%, crisis at ~52%.
- ~45 new beats under LAVA in zth.py (see the docstring): eruption crisis with a lava river rolling down the street (PL.lava_flow) and
  back (lava_back), the strong ones failing (magnus_smash, hammers_fail), the tool planted + wind wall (broom_plant, wind_blast),
  heat_flip signature, magma beast sting that bows (beast_bow), in-world sign helpers sign_img()/wall_sign().
- zth.py now also imports props_lava.py at the end (kits/broom-boy/), which wraps the original A.person (hammers only when PL.ON[0] is True, as film_lava sets).

## 19 Dec 2026 update (Gecko Boy, kits/gecko-boy/): DRAKE beats
- ACTIVE LESSONS 1-10 applied: 1.15x natural pitch (mux_drake.sh), frame 0 mid-action (dragons breathe fire, Pip puffs smoke in Jake's face),
  hook over by ~2.4 s, mockery at ~18%, hidden-power glimpse right after the mockery (Pip's giant shadow), crisis ~50%, rival fails ~58%.
- ~45 new beats under DRAKE in zth.py (see the docstring); zth.py now imports props_drake.py (kits/gecko-boy/) at the end.
- PD.dragon() is a generic blocky dragon (any size/colour, wings, jaw, fire, eyes on the FRONT) worth reusing for any creature companion.
- measure() reads module-level XMULTI / XCLOSE / XPLACE so new sections register their beats without editing measure().

## 20 Dec 2026 update (Icicle Boy, kits/icicle-boy/): ICE beats + alt_cam
- ACTIVE LESSONS applied: 1.15x natural pitch (mux_ice.sh), frame 0 mid-action (everyone slashes ice swords, Jake's icicle snaps), hook line over
  by ~2.3 s (first 3.5 s of the voice compressed 1.22x), mockery ~16%, hidden sign right after the mockery (the glacier hums green), crisis ~51%,
  rival fails ~58%, notify subscribers ON.
- ~40 new beats under ICE in zth.py (see the docstring); zth.py now imports props_ice.py (kits/icicle-boy/) at the end.
- alt_cam[beat, push, orbit, lift]: a generic beat that re-runs any beat with a new camera, used to split every shot longer than ~2.6 s.
- PI.titan() (ice golem from PB.mech, crumble), PI.big_blade(), PI.glacier_eyes(), frozen lake place LAKE=(-600,0,0) with falls + campfire.

## 21 Dec 2026 update (Pot Lid Boy, kits/pot-lid-boy/): RESKIN instead of new beats
- props_sun.py re-skins props_ice (desert kingdom, sun shields, pot lid, light beam, Sand Titan, mesa cliffs, night oasis): the ICE beats run
  unchanged in a new world. Recipe in the zth.py docstring (SUN). New kwargs: ice_hook[side], frida_bread[label, tag].
- props_gh.py and props_nv.py moved to kits/shared/ (their story kits, the-oiler and nobody-watching, were cleaned up after 7 days); zth.py
  still imports them by module name, so copy them from kits/shared/ next to the film.

## 22 Dec 2026 update (Candle Boy, kits/candle-boy/): VOLT beats + E6 opening (stakes first, no examples)
- ~30 new beats under VOLT in zth.py (docstring), props_volt.py re-skins props_ice and adds the place outside the city wall (gate, wall top, dead lamps), a
  round-bodied monster with a real mouth (swallow, lean, light up from inside, burst), a smooth flame mesh (TEAR) and a fire column (fire_col).
- E6 structure: hook 0-2 s, monster named by ~4 s, failure ~12 s, rival throws him out through the gate at ~17-19 s, crisis ~50%.
- Reused beats are steered per frame by module state (BOW, MOUTH, GROW, BELLY, LIGHTS) set in film_volt.state(), so no beat needs editing for a new monster.
- Run `python3 dry.py`-style checks (call every shot function on every 2nd frame without the engine) before a long render: a KeyError mid-render costs 8 minutes.
- Look at the FIRST frame of every shot after rendering (alt_cam orbits can start inside a character); lint only samples 25% and 75%.

## 23 Dec 2026 update (Feather Boy, kits/feather-boy/): SKY re-skin + exposure
- New beats: feather_float (hidden sign: he lets go, it floats, pebbles rise) and hook_rhyme (the E7 loop ending: frame 0's framing again, now glowing). New
  CFG keys: monster_label, wall_sign, gate_fill and gate_light (the two lights of kane_blast; use the rival's colour).
- **Pale worlds blow out.** White stone + sun 1.05 + amb .9 turned floors, faces and the glowing feather pure white. What worked with pale sets: day sun about .70,
  amb .60; storm sun .56, amb .56; Z.acol about (.42, .15, .70) * k; Z.icol about .5 * k; emis of glowing props .2-.35 (never .5+ on a light colour), and a power
  colour that is saturated to start with (#B25CFF, not #F3E2FF). Look at stills of the plaza, the hero moment and the flip before rendering: floor tiles and the
  face must still show detail.
- Split shots over ~3.3 s with alt_cam and look at each one: for people keep push near 1 (0.95-1.2) and |orbit| under .4, or heads and pills leave the frame.
- words: tighten.py spreads words that share one start time (captions no longer skip) and shortens early pauses; mux_sky.sh speeds up and joins in ONE encode.


## 25 Dec 2026 update (Slingshot Boy, kits/slingshot-boy/): SLING beat + a re-skin of a re-skin
- New beat sling_sign[view, cue, hit] (hidden SKILL sign outside the wall: the pebble glows on cue, an orange streak flies to a crow on a branch against the moon,
  the acorn pops out on hit). SLING_TREE sets the tree. Registered in XMULTI/XPLACE.
- props_sling.py imports props_sky and re-skins it again with one _set() that writes PI, PV and PS (and the module) so PS.jake/emma pick up the new icicle/sword.
  Recipe for any new world with the Feather/Candle structure: new pills (_b_img), sword (everyone's tool), icicle (the zero), flame, big_blade, glacier_heart,
  ice_town / sets_ice / outside / glacier / gate / olamps, titan, viktor + sven looks; PS.BR.MAP recolours the plaza (map the pale props_ring stones too:
  #E8E2D4 #D8D0C0 #D0C7B6 #CFC6B4 #C9C0AE #B9AE98) and PS.WALLS/ROOFS/sky_dress are read at call time.
- Return plain tuples (not numpy arrays) from icicle()/sword(): icicle_gift does `o.get('icicle') or ...`.
- props_bub.py, props_bot.py and props_wing.py moved to kits/shared/ (their kits were cleaned up after 7 days); zth.py imports them by module name.

## 26 Dec 2026 update (Kazoo Boy, kits/kazoo-boy/): KAZOO beats + E10 short cut
- props_kazoo.py re-skins props_sling once more (harbour town Shellport on a jade reef, sea wall, black rocks + lighthouse outside, war horns that fire sky-blue
  sound rings when raised, a hot-pink kazoo as the zero, a pink sound-wave cone as the hero power, the Sea Titan = PB.mech in slate with coral and barnacles,
  boulder() rocks/cliffs that split). lring()/_frame_to() draw rings along any axis.
- New beats buzz_sign (hidden sign + one-line training on 3 targets) and keeper_visit (mentor at her lighthouse). Registered in XMULTI/XPLACE.
- E10: 177 narration words -> 63 s voice after tighten.py, film 75.9 s, final 68.0 s (2 s outro), 50 shots. Lint: alt_cam orbits near the plaza symbol go inside it;
  keep the symbol radius under ~1.6 m. Night stakes shots read too dark on a phone (vidIQ): film_kazoo._wrap boosts amb/sky for named shots.
- props_lava.py moved to kits/shared/ (broom-boy kit cleaned up after 7 days); zth.py still imports it by module name.

## 27 Dec 2026 update (Fridge Boy, kits/fridge-boy/): re-skin COPY instead of a re-skin chain
- props_mag.py is an edited copy of props_kazoo.py (not another layer on top). The film installs it with sys.modules['props_kazoo'] = props_mag right after importing,
  so the lazy PK in zth.py (buzz_sign, keeper_visit) and every KAZOO/SLING/SKY/VOLT/ICE beat draw the new world. No new beats were needed: the Kazoo PLAN mapped 1:1.
- Recipe: copy film + props + words + score of the newest kit, swap phrases and colours, keep the PLAN shape. Whole build (script to posted) fits one run.
- props_drake.py moved to kits/shared/ (gecko-boy kit cleaned up after 7 days); zth.py still imports it by module name.

## 28 Dec 2026 update (Fork Boy, kits/fork-boy/): another re-skin COPY (props_fork.py = props_mag.py edited) + E8b frame 0
- volt_hook and hook_rhyme take side/dist/up: dist=3.4, up=.4, side=-14 gives the E8b waist-up frame 0 (the zero ~1/4 of the frame width); keep the zero's
  size PV.CS at ~1.15 for these shots (1.45+ pushed the fork's tines out of frame and behind the pill). Use the same values in both so the loop joins.
- keeper_visit[front=True]: the mentor's bubble shot from in front of his face (the old camera saw the back of his head in this layout).
- film_fork._bubbles(): small bubbles drifting up in every shot (underwater feel) added in _wrap, no beat changes. Rival tag can change mid-film:
  state() sets Z.CFG['rival_tag'] (Dax drops to RANK 2 after the flip).
- P2 pills: props_fork._b_img maps the hero '0' to 'RANK 300' and 'MAX' to 'RANK 1'; PI.blade_of is replaced to give crowd ranks 2-290.
- Underwater light that kept faces natural: sun (.82,.86,.84), amb .70, fog (.14,.44,.56) fogd 150; storm/night darker teal-violet.
- props_ice.py moved to kits/shared/ (icicle-boy kit cleaned up after 7 days); zth.py still imports it by module name.

## 29 Dec 2026 update (Squeegee Boy, kits/squeegee-boy/): override-block re-skin + E11 length, no new beats
- props_wipe.py = props_fork.py copied unchanged up top (only colours/looks edited) plus ONE override block at the end that redefines _horn, _kazoo, icicle,
  glacier_heart, boat, rock, sea_dress, ice_town, glacier, lighthouse, outside, gate, soup, sign_img, titan, boulder, viktor (and _set()s them). Later _set()s win and
  sets_ice() looks its helpers up at call time, so the old function bodies never need editing. Faster than rewriting the file.
- E11 (85-100 s final): 251 narration words -> 84 s voice after tighten.py, film 97.3 s, final 86.6 s. The extra time = 6 more PLAN lines (a second training beat
  with buzz_sign/alt_cam + icicle_close, a 3-shot spark ladder, split long shots), no new beats. Hero: hero_front3 -> grip_icicle -> blade_rise x2 -> one_swing -> titan_crumble.
- boulder() targets read too small at size 1 in buzz_sign view 1: scale r inside the prop (r*1.5) instead of touching the beat.
- Render speed today: ~1.0 s per frame per process (2978 frames in ~24 min on 2 cores).
- pot-lid-boy kit deleted (older than 7 days; zth.py does not import props_sun).
