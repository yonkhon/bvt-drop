"""ZERO-TO-HERO FILM TEMPLATE (kits/zth-template/, 13 Dec 2026). Approved v5 look ("The Rank Zero") as reusable beats.

A daily film is now: a words module + configure(...) + a PLAN list (one line per shot) + build(PLAN). No hand-written shot code
unless a beat is missing (then add a new beat here, not in the film file).

    import zth as Z
    import words_x as WT
    Z.setup(WT, hl={...})                       # engine init, adult cast height, dof 0, darker flashbacks
    Z.configure(symbol=my_tree, creature=my_beast, power='#9CFF7A', rival=my_rival, rival_name='VEX',
                hero_tag=('0', Z.ZERO), rival_tag=('99', Z.GOLD), title='THE LAST\nSEED', ...)
    PLAN = [
      ('s01', 0.,              'hook',          {}),
      ('s02', 'every morning', 'world_aerial',  {}),
      ('s14', ('side', 0),     'rival_taunt',   dict(text='A ZERO? GO BACK\nTO THE DARK, RAT.')),
      ...]
    Z.build(PLAN); Z.finish(WT.TOTAL)

Time refs (start of a shot, or a beat's cue word): a float (seconds), a phrase string ('the whole city' -> its first word's
start), (phrase, n) for the n-th occurrence, ('side', i) for side line i (SIDE[i]['at']), or ('end', phrase[, n]) for the
end of a phrase. Every cue defaults to the shot start when omitted.

The words module must give at(), ate(), wt(), we(), SIDE (list of {'at': t, ...}) and TOTAL (video clock; side lines spliced in).

Places (all from props_ring / props_rz sets, so no new set code is needed): the PLAZA (ring square + stands + dais with the
world's SYMBOL in the middle), the TOWN STREET, the OUTCAST QUARTER (DQ, dark street with lamps, a statue, a lantern) and
the CAVE (the final creature). Recolour a world with configure(day=..., eve=..., symbol=..., creature=..., power=...,
crowd_tag=...) and new props, never a new layout unless the story needs it.

Beats (kwargs in brackets):
  WORLD   hook[title] - world_aerial - crowd_tags[cue] - rich_poor[cue] - skyline - street_life - outcast_place[cue]
  FAIL    walk_up - touch[cue] - symbol_dark[cue] - verdict[cue] - rival_intro - rival_taunt[text] - rival_low[cue]
          crowd_laugh[cue]
  NIGHT   night_talk[talk_from, talk_to] - angry_close[cue] - flicker_wide[cue] - statue[turn, look, cut] - lantern[cue]
          emma_shock
  TRIAL   trial_wide[label] - stands_gold[cue] - faceoff[cue] - rival_charge[text] - attack[cue] - barrage
          lightning[cue, scream] - absorb[cue] - glow[hand, glow, eyes, eyes_cut] - emma_bubble[text] - ground_crack[cue]
          symbol_explode[crack, boom] - tags_vanish[cue] - rival_tag_gone[cue]
  TRUTH   realize - flashback_wide - flashback_close - hero_rise[cue]
  END     look_down - creature_reveal[label, label_cue] - creature_close[cue] - creature_eyes[cue] - black
  ENGINES (13 Dec 2026, The Oiler; non-trial story engines; props from props_gh.py, swap them via CFG/props for a new world)
          aerial_swoop[land, title, tag] (hook: high over town -> Jake's face by `land` s) - rule_example[kind barber|bus|rosa, cue]
          keys_click[cue, hum] - no_key - tunnel_work[cue, tag, crawl, flick] - point_laugh[cue, dark, rival] - mentor_intro[label]
          mentor_bubble[text, dur, scared] - leader_arrive[label, cue] - insert_object[what glove|gauge|bin|lever_end, cue, val]
          leader_smile - leader_bubble[text, dur, pull] - screen_speaks[lines, col, cue, sink] - crowd_cheer - key_toss
          world_breaking[stage 1 street|2 plaza, cue] - run_to_square - sister_bubble[text, dur] - listen_close - look_up_symbol
          push_alone[cue] - town_joins[cues, wide] - hands_close - symbol_turns[cue] (big moment) - town_rises[cue] - lever_falls[cue]
          key_gift - like_shot[cue] (LIKE sticker) - mentor_cave - name_wall[hi, push] - whip_eyes - flash_mentor (blue)
          fourth_wall[cue] (final stare into the lens) - comment_card[words, tail] (comment bait on black) - outro
  configure(set=..., crowd_fn=adult crowd, hero_fn=Jake with a job prop) rebinds the set/crowd/hero; SUB_TEXT() = 'SUB FOR MORE' outro, no voice.
  frame2 draws the 2D extras (shot keys like=t, comment=(words, tail)); shot dicts drop None values.
  WATCHERS (14 Dec 2026, 'Nobody Watching', E4 investigation / P6 broken counter; props from props_nv.py, needs props_gh.py too)
          counter_hook[title] (hook: Jake on the carpet in the crowd, everyone's eye counter on, his a closed red 0 from frame 0)
          crowd_wide[cue] - counter_close[place plaza|room, txt, col] - rule_tag[kind barber|bus|pogo, txt, cue, label]
          trip_fall[cue] - rival_selfie[cue] - rival_mock[text, dur] - two_counters[cue] - mentor_sign[text, dur, label, blue]
          room_night[cue, a, b_, mood, k_light, sit] (bedroom, counter flips a->b_) - pov[kind window|bino, who boone|lady] (POV overlays)
          bino_up - crow_stare[cue, a, b_] - street_stare[cue, a, b_] (rolling counter) - rival_rage[text, dur, at] - splash_gag[cue, up]
          screen_flip[lines, lines2, flip] (in-world screen glitches and flips) - emma_point[text, dur] - town_turns[cue, txt] (big moment)
          hero_smile - rival_drop[cue] (counter rolls to a red 0) - like_hero[cue] - room_worry - plaza_return - motes_search[look_l, look_r]
          whip_in - fourth_wall2[cue] (final stare into the lens, rhymes the hook framing)
  htag() draws CFG['tag_fn'] when set (e.g. NV.etag eye counters); shot key pov='bino'|'window' adds a 2D POV overlay (captions redrawn on top).
  HERO (15 Dec 2026, 'Bubble Boy', P3 useless power / S1; props from props_bub.py, needs props_nv.py + props_gh.py)
          cold_open: PLAN line ('s00', 0., 'cold_open', dict(src='s38', at=<abs time in src>, dur=1.25)) replays a later shot at t=0
          (flash-forward; its flash/shake/punch re-timed, labels dropped, blue rewind flicker on the last .1 s); shift the word clock by dur.
          lv_hook[title, pop_at] - rival_wave[cue] - tiny_bubble[cue] - practice[mode float|needle|sit|crate|close, cue, side]
          bus_bubble - dome_crack[cue, k0, jet, big] - flood_jet - rival_front - rival_blast[cue] - rival_flies[cue] - crowd_flee
          hero_step - breath_close - hero_blow[cue] - bubble_grow[cue1, cue2] - bubble_seal[cue, stop] - rank_flip[cue] (signature
          shot: Jake mid-power facing the lens, pill smashes 0 -> top, crowd + rival shocked behind; use it as the cold-open source)
          rival_stare - trench_wide - lev_eyes[cue] - lev_blow[cue] - whip_hero
  New CFG keys: crowd_tags_fn(cam, spots, k, seed, h) and level_of(i, seed) (crowd pills), tag_fn, example_fx(b, kind, o, T, cue)
  (rule_tag), mentor_fn / mentor_tag (mentor_sign), rival_aura_col, verdict_h, rival_low_h; two_counters[emma_txt].
  story.draw_decal is replaced here by a bounding-box version (same look, ~2x faster on decal-heavy crowd shots).
  BOTS (16 Dec 2026, 'Scrap Boy', P1 the only one without it / S6 the creature everyone fears trusts only him; props from props_bot.py)
          bot_hook[title] (hook: Jake in the crowd holding one bolt, MK pills, two giant robots towering behind) - bot_close (punch-in)
          bot_example[kind barber|gran, txt, cue] (archetype + their giant robot) - rival_robot[cue] (rival at his giant's feet, low)
          goliath_tower (giant vs clock tower) - forge_roar[cue, spit] (symbol roars, spits a bolt) - scrap_day[cue] - street_mock[cue]
          rust_reveal[view] - rust_scary[cue] - rust_fix[mode talk|weld|eye|finger|lift|smile, cue] (the companion wakes up night by night)
          parade_wide - knox_ride[cue] - goliath_rogue[cue] (eyes go red) - goliath_smash[cue] - robots_fall[ground] - knox_falls[cue]
          bot_flee - hero_alone - rust_arrive (giant walks in, Jake on its shoulder) - rider_close - rust_catch[cue] - rust_punch[cue, dark]
          bot_flip[cue] (signature: MK 0 -> MAX in front of the giant) - crowd_turns[cue] - emma_cheer[text, dur] - knox_stare
          yard_night - yard_wake[cue] (a field of robots' eyes snap on one by one) - yard_whip - yard_ring[cue] (sting, rhymes frame 0)
  Helpers: side_cam(a, c, dist, h, fov, south) frames two points from the open side; yenv() = scrapyard night light (no lamp posts
  in front of the lens); PB.mech() is a generic giant robot (any colour/scale/pose, eyes on the FRONT, returns fist/shoulder/eye points).
  Lessons: portrait FOV is narrow, so giants must sit almost straight behind the subject to be in frame; never put a camera within
  3 m of the fat symbol on the dais (it fills the frame); low cameras near the rope posts get a gold ball over the face.
  WINGS (17 Dec 2026, 'Chicken Boy', P2 ranked at the very bottom / S5 his power was too big to measure; props from props_wing.py)
          wing_hook[title] (frame 0: Jake's tiny yellow chick wings in a crowd of big wings, wingspan pills) - wing_close (3/4 back punch-in)
          pip_fly[cue, txt] (mailman flying the street) - rival_wings[cue] (low, wings spreading) - tree_glow[cue, pop_] (symbol glows,
          tiny power pops out) - chick_close - stairs_mock[cue] - commute_sky - emma_side[cue, emma_txt] - wren_sweep[text, dur, label,
          blue, view] (mentor under the symbol) - night_climb - night_jump[cue] - practice_fall[mode rock|slow|glow, cue] - back_ghost[cue]
          storm_roll - tree_struck[cue] - rival_storm[cue] (rival flies at the storm, thrown into an awning) - flyers_blown - branch_crack[cue]
          (Emma's branch) - crowd_freeze - hero_stand - hero_climb - hero_leap[cue] - wings_burst[cue, grow] (the unfold) - wings_full
          storm_split[cue, split] - air_catch[text, dur] - wing_flip[cue] (signature: 0 M -> MAX) - wing_cheer[cue] - rival_stare2 - wren_smile
          sky_watch[k_open, cue] (sting: from behind Jake on the branch, a sky bird's eyes open in the clouds) - whip_jake
  The film wraps story.FN to set PW.TIME per frame (idle wing flap). props_wing wraps A.person so every adult extra gets seeded wings.
  Lessons: kit2.town() sky clouds glow like two eyes behind a sunset sting (props_wing.town_nc drops them); cam_on aims at the kid
  HEAD_Y, so adult close-ups (Talon, Wren) need their own cameras (head ~1.95 m); bunting at y 7.8 over the square catches high cameras.
  LAVA (18 Dec 2026, 'Broom Boy', P5 the lowest job / S3 the lowest job taught him the skill; props from props_lava.py)
          lava_hook[title, swing] (frame 0: the plaza slamming glowing lava hammers, Jake's broom swing puffs ash in his face)
          broom_close - ottie_nut[cue] (granny cracks a walnut with her hammer) - magnus_low[cue] - boulder_split[cue] - broom_gift[cue]
          (a broom pops into his hands under the stone's beam) - heat_zero[cue] (verdict pill on the dais) - job_sign (in-world ASH
          SWEEPER sign on an ash cart, wall_sign()/sign_img() helpers) - magnus_taunt[text, dur] (adult-height bubble camera) - dust_mock[cue]
          forge_row - sweep_alone - emma_bench[cue, emma_txt] - hollis_sweep[text, dur, label, view] - sweep_day[mode street|roof|path]
          practice2[mode roof|rock|glow, cue, label] - wind_test - volcano_wake[cue] - lava_top - lava_down[z0, z1] - magnus_charge[z0]
          magnus_smash[cue, splash, z0] - hammers_fail[z0] - lava_flee[z0] - emma_trapped[cue, z0, z1] - hero_stand2[z0] - hero_front
          broom_plant[cue] - hero_sweep[cue] - wind_blast[cue] (wind wall slams the lava) - lava_back[cue, z0, z1] (the river rolls back up
          the street) - lava_home - emma_jake[text, dur] - heat_flip[cue] (signature: HEAT 0 -> MAX) - street_cheer[cue, view] - magnus_drop[cue]
          hollis_nod - hero_close - beast_rise - whip_eyes2 - beast_bow[cue, bow] (sting: the magma beast opens its eyes and bows)
  New CFG key: erupt (eruption light). Street places: LV_J sweeping spot, LV_E Emma, LV_H hero spot, LV_STOP lava stop line, LV_M flip spot.
  props_lava wraps the ORIGINAL A.person (props_wing._person0); with PL.ON[0]=True (set by film_lava) the crowd holds hammers; PL.SLAM[0]=1 makes them slam.
  DRAKE (19 Dec 2026, 'Gecko Boy', P1 the only one without it / S2 an ancient creature chooses the zero; props from props_drake.py)
          drake_hook[title, puff] (frame 0: the plaza's dragons blast fire into the sky, Jake's gecko Pip puffs a sad smoke ring in his face)
          gecko_close - pell_toast[cue, view] (granny + her dragon toasting bread) - draven_low[cue, cue2, view] (rival + giant dragon roaring)
          bell_ring[cue] (symbol: the Roost Bell swings and bongs) - gecko_gift[cue] (companion drops into his hands) - lizard_mock[cue]
          (riders swoop and laugh; Pip's eyes flash gold for a few frames = hidden sign) - pip_name[label] - emma_pip[cue, emma_txt]
          bram_stable[text, dur, label, view] (mentor in the dragon stable) - shadow_wall[cue, view 0|1|2] (hidden-power glimpse: the
          companion's shadow on the wall is a giant dragon; PD-free helper shadow_img()) - train_day[mode spark|quiet|gold, cue, label]
          grimmaw_come[view] - dragons_froze[cue] (riders drop into haystacks) - draven_charge - tail_swat[cue] (rival flicked into a
          haystack, safe) - ash_runs - grimmaw_land[cue] - emma_front[cue] - crowd_run - hero_walk - hero_shield - pip_raise[cue]
          pip_blaze - pip_grow[c1, c2, c3, view] (the companion grows in three pops into a giant around the hero) - gold_roar[cue]
          grimmaw_flat[cue] - grimmaw_leave - emma_gasp[text, dur] - drake_flip[cue] (signature: RANK 0 -> MAX, giant behind)
          town_cheer[cue, view] - draven_hay[cue] - bram_smile - pip_curl[cue] - whip_jake - peak_eyes[cue] (sting: colossal eyes open
          inside a far mountain, behind Jake)
  PD.dragon() is a generic blocky dragon (any colour/scale; wings, neck, jaw, fire_breath, eyes on the FRONT); PD.gecko() a tiny lizard.
  New CFG key: grim (crisis light). Places: GM monster landing, EM Emma, JS hero spot, GD giant root, HAYP plaza haystack; GS/GKS scales.
  ICE (20 Dec 2026, 'Icicle Boy', P3 the useless power / S5 his blade was too big to measure; props from props_ice.py)
          ice_hook[title, swing] (frame 0: the plaza slashing ice swords, Jake's tiny icicle SNAPS and the tip drops) - icicle_close
          frida_bread[cue] (granny slices a loaf with her sword) - viktor_low[cue] - iceberg_split[cue] - icicle_gift[cue] (he pulls at the
          symbol, a tiny icicle pops out, he stumbles) - blade_zero[cue, drip] - drip_mock[cue] - glacier_hum[cue, view 0|1] (HIDDEN SIGN:
          the far glacier's veins pulse in the hero's colour, nobody looks; view 1 = the icicle humming in his fist) - emma_bench2[cue]
          sven_carve[text, dur, label, view] (mentor carving an ice swan) - lake_train (frozen lake at night under aurora, place LAKE)
          practice3[mode falls|fire|glow, cue, label] - tip_reveal[cue] (crane up: a giant blade glows under the lake ice, the icicle is its tip)
          titan_wake[cue] (the Frost Titan heaves out of the glacier face, camera behind the plaza hall) - titan_march[z0, z1, view]
          viktor_charge - sword_shatter[cue, shat] - swords_fail - titan_flee - titan_fist[cue] - hero_walk2 - hero_front3 - grip_icicle[cue]
          pull_blade[cue] - blade_rise[c1, view 0|1|2] (a 60 m aurora blade rises from his fist) - one_swing[cue] - titan_crumble[cue]
          emma_gasp2[text, dur] - blade_flip[cue] (signature: BLADE 0 -> MAX) - town_cheer2[cue, view] - viktor_drop[cue] - sven_nod
          hero_close3 - whip_jake2 - glacier_sting[cue] (sting: across the glacier face a hundred pairs of eyes open, behind Jake)
          alt_cam[beat, push, orbit, lift, **kw] (GENERIC: reuse any beat with a pushed-in / orbited camera to split a long shot, no new code)
  SUN (21 Dec 2026, 'Pot Lid Boy', P5 the lowest job / S3 the lowest job taught him the skill): NO new beats - the whole ICE section re-skinned
  by props_sun.py (kits/pot-lid-boy/), which overwrites props_ice names at import (PI.sword -> sun shield with sunbeams while SWING, PI.icicle ->
  pot lid (snap = knob pops, drip = soap bubble, glow = moon-silver mirror), PI.big_blade -> reflected light beam, PI.titan -> Sand Titan,
  glacier -> red mesa cliffs, ice_town -> sandstone street, frozen_lake -> night oasis, waterfall -> rock pillar, aurora -> moon + stars).
  RESKIN RECIPE for any section: a props_<world>.py that imports the section's props module and reassigns its functions/colours, then the film
  sets Z.acol / Z.icol (power + crisis light) and passes the old beats new labels. New kwargs: ice_hook[side] (camera side angle, -30 keeps the
  raised arm off the face), frida_bread[label, tag].
  PI.titan() = PB.mech in ice colours + crystal spikes (crumble 0..1 falls apart into chunks); PI.big_blade() a giant glowing blade from a hand;
  PI.glacier_eyes() staggered eyes on a stepped backdrop; PI.snow_burst / shards / frost particles. New CFG key: frost (crisis light).
  Lessons: white snow + bloom blows out to flat white: keep ground ~#AFC4D6, amb ~.72, emissive crystals <= .2; the plaza hall spans local
  z -24..-15 (cameras looking north from the plaza must sit at z <= -25.5); a big snow_burst near the lens fills the frame white (keep k <= 2.5);
  side cameras in the street must stay over the roofs (houses at |x| 11-18).
  measure() now also reads module-level XMULTI / XCLOSE / XPLACE sets, so new sections can register their beats.
  VOLT (22 Dec 2026, 'Candle Boy', P1 the only one without it / S4 the old forgotten way is the real power; props_volt.py re-skins props_ice: bolts,
  candle, fire column, Night Eater, neon city, a place OUTSIDE the city wall at PI.LAKE; import props_volt in the film, BOTH kits sit next to it)
          volt_hook[out, side, dist, up] (dist ~3.4, up .4 = the E8b waist-up frame 0) - eater_tease[view 0|1] (STAKES: the monster outside; the hero sleeping out there) - crowd_wait - kane_blast[cue, tag99]
          kane_shove[cue] - kane_say[text, dur] - gate_slam[cue, label] - wall_watch[react, laugh] (the PRICE scene: thrown out through the gate)
          night_eyes[view 0-4] (hidden sign: the monster is scared of the hero's small thing) - gate_visit[who emma|wick, text, label]
          breath_train[mode wide|tall|shield|lamps] - eater_hungry - over_wall[cue] - kane_throw[cue] - swallow[cue] - kane_shock - eater_grin - bolts_feed
          lights_out[home] (city lights die / come back) - lean_emma[cue] - candle_insert[calm] - mouth_over[cue] - breath_in - fire_aim[cue] - fire_struggle[view]
          lantern_fill - eater_burst[cue] - kane_fizzle[cue] - candle_sting[view 0|1|2] (a mountain-sized hooded thing lights a candle back)
  icicle_close has new kwargs snap, cx (cx < 0 = camera on the other side, the held prop fully in frame). CFG gift_col / gift_size.
  Per-frame state (film_volt.state): PV.LIGHTS / GROW / MOUTH / BOW / LIT / BELLY / CS drive every reused titan beat without new code.
  Lessons: a glowing giant at emis .6 turns into a flat yellow blob (use ~.2); a camera near a giant must sit outside its wing span;
  the bell arch and the hall block the mountains from the plaza centre, so a sky sting needs a camera offset to the side (x ~ 8).
  SKY (23 Dec, Feather Boy): feather_float[view, cue] (hidden sign) - hook_rhyme[side, dist, up] (E7 loop ending, frame 0's framing glowing; pass the same side/dist/up as volt_hook). SLING (25 Dec, Slingshot Boy):
          sling_sign[view, cue, hit].
  KAZOO (26 Dec 2026, 'Kazoo Boy', P1 / S1; props_kazoo.py re-skins props_sling: harbour town, war horns firing sound rings, a hot-pink kazoo, the Sea Titan)
          buzz_sign[view 0|1, cue, hit, size 1 rock|2 boulder|3 cliff, label] (hidden sign + one-line training: a pink buzz flies and the target splits)
          keeper_visit[text, dur, label, front] (front=True: camera in front of the mentor's face; the mentor with a lantern by her lighthouse outside the wall; text = her bubble). PK = lazy props_kazoo.
          E10 short cut (68 s): 50 shots, one every ~1.35 s after the 1.15x speed-up.
"""
import sys, os, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'engine'))
from story import *
import story
from props_rz import *
import pophelp as P
# ---- CAST MODEL (owner's decision 16 Dec 2026): the ORIGINAL Jake/Emma models from The Six era (kit char looks 'me' / 'sis',
#      the same blocky body as the crowd; Jake: messy brown hair, striped knit top, no glasses). CFG cast='adult' brings back the
#      glasses/black-jacket adult models (do NOT use unless the owner asks).
_jake_adult, _emma_adult = jake, emma
def jake(b, p, yaw, **kw):
    return _jake_adult(b, p, yaw, **kw) if CFG.get('cast') == 'adult' else char(b, p, yaw, 'me', **kw)
def emma(b, p, yaw, **kw):
    return _emma_adult(b, p, yaw, **kw) if CFG.get('cast') == 'adult' else char(b, p, yaw, 'sis', **kw)
# ---- ROBLOX AVATARS (owner's decision 21 Dec 2026): EVERY character (cast, crowd, rivals, adult extras) is a classic Roblox
#      avatar: clothes printed on the body parts, hair as ONE sculpted mesh, no blocks added onto bodies. See engine/ROBLOX_AVATARS.md.
import robloxfit as _RF
_RF.route_adult()
from pophelp import pop, popout

WT = None
def setup(words_mod, hl=()):
    global WT
    WT = words_mod; init(words_mod, hl=set(hl))
    story.STATIC = CFG['set']
    if CFG.get('cast') == 'adult':
        story.HEAD_Y = HEADY
        story.SHOT_EYES.update(wide=.34, full=.40, medium=.45, close=.47)
    c0 = story.cine
    story.cine = lambda img, dep, cam, o: c0(img, dep, cam, (o.setdefault('dof', 0.), o)[1])
    f0 = story.apply_fx
    story.apply_fx = lambda fr, kind: f0((fr.astype(np.float32) * .62).astype(np.uint8) if kind == 'blue' else fr, kind)

# ---------------------------------------------------------------- lighting
DAY = dict(SUNNY, shc=Q, amb=.8)
MORN = dict(SUNNY, L=(.55, .45, .55), sun=(1.2, 1.0, .8), shc=Q, amb=.8)
SUNSET = dict(DUSK, L=(-.55, .32, -.75), sun=(1.35, .8, .46), amb=.66, sky=(.66, .52, .5), gnd=(.32, .25, .22), fog=(.72, .46, .36), fogd=190.,
              top=(.2, .17, .4), mid=(.85, .5, .42), hor=(1.0, .68, .33), sp=(.3, .5), sc=(1., .62, .3), shc=Q, spec=.3, shs=.8)
STREET = dict(SUNNY, L=(.55, .6, .55), sun=(1.15, 1.0, .82), shc=(0, 0, -10), amb=.8)
def dq_env(b, k=1., extra=()): return dict(NIGHT_INT, amb=.62, sun=(.2, .22, .32), shc=DQ, lights=dq_lamps(b, k) + list(extra))
def cave_env(extra=(), k=1.):
    x, y, z = CAVE
    return dict(NIGHT_INT, amb=.52, sun=(.12, .1, .16), lights=[((x, 6, z + 4), 12., (.9 * k, .25 * k, .2 * k)), ((x - 6, 3, z + 2), 9., (.25, .3, .7)), ((x + 6, 3, z + 2), 9., (.4, .25, .6))] + list(extra))

# ---------------------------------------------------------------- config (one place to restyle a world)
CFG = dict(
    set=sets_rz,                    # static set builder
    symbol=crown_tower,             # fn(b, T, lit=1., dark=0., crack=0., shards=0.) at the plaza centre
    symbol_top=lambda: qp(0, 20, -1.5),
    creature=abyss_dragon,          # fn(b, T, k_open, jaw, lit, breath) -> eye point, in CAVE
    power='#BFF2FF',                # Jake's power colour
    rival=kade, rival_name='KADE', rival_aura=1., rival_spark='#FFD54A',
    hero_tag=('0', ZERO), rival_tag=('99', GOLD), new_tag=('MAX', (150, 240, 255)), crowd_tags=True,
    rich_tag=('92', GOLD), poor_tag=('4', RED), stand_tag=('87', GOLD),
    title='THE RANK\nZERO', day=DAY, morn=MORN, eve=SUNSET, street=STREET, dusk=dict(DUSK, shc=Q),
    workers=['k3', 'n2', 'mail', 'k2'], locals=['old', 'k1', 'gran', 'n1'], worker_prop=broom,
)
def configure(**kw):
    CFG.update(kw)
    g = globals()
    if 'set' in kw: story.STATIC = kw['set']
    if 'crowd_fn' in kw: g['crowd'] = kw['crowd_fn']          # e.g. an adult crowd
    if 'hero_fn' in kw: g['jake'] = kw['hero_fn']             # e.g. a Jake with a job prop

# ---------------------------------------------------------------- places and helpers
JT = qp(0, DAIS_H, 2.4); JD = qp(-2.0, DAIS_H, 2.7); KD = qp(2.1, DAIS_H, 2.7); YJ, YK = math.pi / 2, -math.pi / 2
KL = qp(3.4, 0, 7.6)
STAND_W = stand_spots(-1, n=7, seed=1); STAND_E = stand_spots(1, n=7, seed=2)
ROPE_W = floor_spots(9, -7.2, -2.4, 6.5, 17., seed=3, avoid=((VIP[0], VIP[2], 2.2), (NOTICE[0], NOTICE[2], 1.2)))
ROPE_E = floor_spots(10, 2.4, 7.2, 6.5, 17., seed=4)
SOUTH = floor_spots(14, -6, 6, 17.5, 23., seed=5)
FLOOR = ROPE_W + ROPE_E + SOUTH
DJ = (DQ[0] - .6, 0, DQ[2] + 1.0); DE = (DQ[0] + .9, 0, DQ[2] + 1.6)

def R(x, d=None, end=False):
    """resolve a time ref (see the module docstring)"""
    if x is None: return d
    if isinstance(x, (int, float)): return float(x)
    if isinstance(x, str): return WT.ate(x) if end else WT.at(x)
    if x[0] == 'side': return WT.SIDE[x[1]]['at']
    if x[0] == 'end': return WT.ate(x[1], *(x[2:] or []))
    return WT.ate(*x) if end else WT.at(*x)
def sym(b, T_, **k): CFG['symbol'](b, T_, **k)
def rival(b, p, yaw, **k):
    o = CFG['rival'](b, p, yaw, **k); glow_aura(b, o, T_now[0], CFG['rival_aura'], CFG.get('rival_aura_col', '#FFD54A')); return o
T_now = [0.]
def crowd_all(b, T_, cam, react='happy', laugh=0., jump=0., look=None, stands=True, scared=0., cull=3.):
    lk = look or qp(0, 1.5, 1)
    for sp, sd in ((ROPE_W, 3), (ROPE_E, 4), (SOUTH, 5)): crowd(b, sp, T_, lk, react, laugh, jump, seed=sd, cam=cam, scared=scared, cull=cull)
    if stands:
        for sp, sd in ((STAND_W, 1), (STAND_E, 2)): crowd(b, sp, T_, lk, react, laugh, jump, seed=sd, cam=cam, sit=1., scared=scared)
def ctags(cam, k=1., stands=False):
    if CFG.get('crowd_tags_fn'):
        fn = CFG['crowd_tags_fn']; return fn(cam, FLOOR, k, 1) + (fn(cam, STAND_W + STAND_E, k, 2) if stands else [])
    if not CFG['crowd_tags']: return []
    L = tags_for(cam, FLOOR, k, seed=1)
    if stands: L += tags_for(cam, STAND_W + STAND_E, k, seed=2)
    return L
def htag(cam, o, t, h=.5, k=1., up=.8):
    return tag(cam, head_top(o, up), t[0], t[1], h, k) if t else None
def kz(L): return [d for d in L if d]
def mv(cam, a, b_, u, d, f=ease): return dict(cam, eye=lerp(a, b_, f(u / d)))
def P_(): return CFG['power']
def prgb(k=1.):
    c = CFG['power'].lstrip('#'); r, g, bb = (int(c[i:i + 2], 16) / 255 for i in (0, 2, 4)); return (r * 1.6 * k, g * 1.6 * k, bb * 1.6 * k)

BEATS = {}
def beat(f): BEATS[f.__name__] = f; return f

# =============================================================== WORLD
@beat
def hook(t0, title=None):
    """HOOK FACE: Jake medium, centred, hero tag on him from frame 0; quick pull back"""
    def f(T_, u, d):
        b = B(); sym(b, T_); o = jake(b, JT, 0., expr='sad', head=(0, .08, 0), blink=blink(T_))
        cam = cam_on(JT, 0., 'medium', side=12); cam = mv(cam, cam['eye'], lerp(cam['tgt'], cam['eye'], 1.35), u, min(d, 1.4))
        crowd(b, SOUTH[:6], T_, JT, 'happy', laugh=.4, seed=5, cam=cam)
        return dict(dyn=b, cam=cam, env=CFG['day'], tone='pop', decals=kz([htag(cam, o, CFG['hero_tag'], .6, 1.)]),
                    title=(title or CFG['title'], .1, 2.6, 330))
    return f
@beat
def world_aerial(t0):
    def f(T_, u, d):
        b = B(); sym(b, T_); a = .5 + .25 * u / d
        cam = dict(eye=qp(math.sin(a) * 50, 21 + 4 * u / d, math.cos(a) * 50), tgt=qp(0, 14, -2), fov=60)
        crowd_all(b, T_, cam, 'happy', look=qp(0, 6, -1))
        return dict(dyn=b, cam=cam, env=CFG['morn'], tone='morning', bloom=.3, decals=ctags(cam, stands=True))
    return f
@beat
def crowd_tags(t0, cue=None):
    def f(T_, u, d):
        b = B(); cam = dict(eye=lerp(qp(-3, 2.6, 23), qp(-2.4, 2.5, 21), ease(u / d)), tgt=qp(1, 2.0, 11), fov=52)
        crowd(b, FLOOR, T_, qp(0, 4, 0), 'happy', seed=6, cam=cam, cull=5.)
        L = []; c0 = R(cue, t0) - .2
        if CFG['crowd_tags']:
            for i, p in enumerate(FLOOR):
                dd = math.dist(p, cam['eye'])
                if dd < 4.5 or dd > 22: continue
                n, c = rank_of(i, 1); L.append(tag(cam, (p[0], p[1] + 2.4, p[2]), n, c, .5, pop(T_, c0 + (i % 9) * .09)))
        return dict(dyn=b, cam=cam, env=CFG['day'], tone='pop', decals=kz(L))
    return f
@beat
def rich_poor(t0, cue=None):
    def f(T_, u, d):
        b = B(); p1 = qp(-1.2, 0, 12.); p2 = qp(1.3, 0, 12.6)
        o1 = char(b, p1, .25, 'prest', expr='happy', head=bob(T_), blink=blink(T_)); glow_aura(b, o1, T_, .8)
        o2 = char(b, p2, -.2, 'n1', expr='sad', head=(0, .15, 0), blink=blink(T_, 2))
        cam = cam_two(p1, p2, 'full', side=0.); cam = mv(cam, cam['eye'], lerp(cam['eye'], cam['tgt'], .12), u, d)
        k1 = pop(T_, R(cue, t0) + .05)
        return dict(dyn=b, cam=cam, env=CFG['day'], tone='pop', decals=kz([htag(cam, o1, CFG['rich_tag'], .45, k1), htag(cam, o2, CFG['poor_tag'], .45, k1)]))
    return f
@beat
def skyline(t0):
    def f(T_, u, d):
        b = B(); sym(b, T_)
        cam = dict(eye=qp(-4, 2.0, 22), tgt=lerp(qp(-14, 16, -40), qp(-18, 34, -46), ease(u / d)), fov=64)
        crowd(b, [qp(-6 + i * 1.3, 0, 15 + (i % 2) * .8) for i in range(6)], T_, qp(-14, 30, -40), 'happy', seed=8, cam=cam)
        return dict(dyn=b, cam=cam, env=CFG['day'], tone='pop', bloom=.2)
    return f
@beat
def street_life(t0):
    def f(T_, u, d):
        b = B(); L = []; cam = dict(eye=lerp((2.2, 2.3, 8.), (1.6, 2.1, 6.), ease(u / d)), tgt=(-4, 1.2, -6), fov=52)
        for i, (x, z) in enumerate(((-5.4, 1.), (-5.0, -3.5), (-5.6, -8.), (4.8, -5.))):
            o = char(b, (x, .16, z), (.4 if x < 0 else -.6) + .3 * math.sin(T_ * 3 + i), CFG['workers'][i % len(CFG['workers'])], expr='sad', head=(0, .2, 0),
                     arms={'r': (-.7 + .25 * math.sin(T_ * 6 + i), .1), 'l': (-.6 + .25 * math.sin(T_ * 6 + i), -.1)}, blink=blink(T_, i))
            if CFG['worker_prop']: CFG['worker_prop'](b, o, 'r', T_ + i)
            if CFG['poor_tag']: L.append(htag(cam, o, (str(3 + i * 4), RED), .4, pop(T_, t0 + .1 + i * .1), .8))
        return dict(dyn=b, cam=cam, env=CFG['street'], tone='day', decals=kz(L))
    return f
@beat
def outcast_place(t0, cue=None):
    def f(T_, u, d):
        b = B(); env = dq_env(b); x, y, z = DQ
        cam = dict(eye=lerp((x + .8, 2.6, z + 12), (x + .5, 2.2, z + 7), ease(u / d)), tgt=(x - .3, 1.8, z - 8), fov=54)
        L = []
        for i, (px, pz, yw) in enumerate(((-1.6, 1.5, .5), (1.8, -2., -.8), (-2.0, -6., 1.), (1.2, -9., -.3))):
            o = char(b, (x + px, 0, z + pz), yw, CFG['locals'][i % len(CFG['locals'])], expr='sad', head=(0, .2, 0), blink=blink(T_, i))
            L.append(htag(cam, o, CFG['hero_tag'], .38, pop(T_, R(cue, t0) + i * .1), .8))
        return dict(dyn=b, cam=cam, env=env, tone='night', bloom=.35, decals=kz(L))
    return f

# =============================================================== FAIL
@beat
def walk_up(t0):
    def f(T_, u, d):
        b = B(); sym(b, T_); k = ease(u / 2.6); p = lerp(qp(0, 0, 9.5), qp(0, DAIS_H, 4.0), k)
        jake(b, p, math.pi, walk=wp(u) if k < 1 else 0., expr='worried', blink=blink(T_))
        cam = dict(eye=lerp(qp(3.4, 2.4, 14.5), qp(2.6, 2.2, 10.5), ease(u / d)), tgt=(p[0], 2.6, p[2] - 2), fov=56)
        crowd_all(b, T_, cam, 'neutral', look=p)
        return dict(dyn=b, cam=cam, env=CFG['day'], tone='day', label=('JAKE', t0 + .1))
    return f
@beat
def touch(t0, cue=None):
    def f(T_, u, d):
        b = B(); sym(b, T_, lit=1. + .4 * ease((T_ - R(cue, t0 + 1.)) / .5))
        o = jake(b, JT, math.pi, arms={'r': (-1.45, -.05)}, expr='worried', blink=blink(T_))
        cam = dict(eye=lerp(qp(-5.5, 3.2, 17), qp(-4.6, 3.0, 14.5), ease(u / d)), tgt=qp(0, 3.4, 0), fov=58)
        crowd_all(b, T_, cam, 'shock', look=JT); P.burst(b, pt(o['r']), T_, t0 + .3, P_(), n=10, r=1.0)
        return dict(dyn=b, cam=cam, env=CFG['day'], tone='day', bloom=.25)
    return f
@beat
def symbol_dark(t0, cue=None):
    def f(T_, u, d):
        c = R(cue, t0 + .3); dk = ease((T_ - c) / .25); b = B(); sym(b, T_, dark=dk)
        jake(b, JT, math.pi, arms={'r': (-1.45, -.05)}, expr='shock', blink=0.)
        env = dict(CFG['day'], amb=.8 - .3 * dk, sun=tuple(v * (1 - .45 * dk) for v in CFG['day']['sun']))
        return dict(dyn=b, cam=dict(eye=qp(2.8, 1.2, 7.6), tgt=qp(0, 9, -1), fov=66), env=env, tone='day', flash=c, shake=(c, .4, 7))
    return f
@beat
def verdict(t0, cue=None):
    def f(T_, u, d):
        c = R(cue, t0); b = B(); sym(b, T_, dark=1.); o = jake(b, JT, 0., expr='shock', blink=0., head=(0, -.05, 0))
        cam = cam_on(JT, 0., 'medium', side=-10)
        return dict(dyn=b, cam=cam, env=dict(CFG['day'], amb=.55), tone='day', decals=kz([htag(cam, o, CFG['hero_tag'], CFG.get('verdict_h', .9), pop(T_, c - .02, .3), 1.15)]),
                    punch=(c, 1.1, (540, 640)), shake=(c, .35, 10), nocap=True)
    return f
@beat
def rival_intro(t0):
    def f(T_, u, d):
        T_now[0] = T_; b = B(); sym(b, T_, dark=1.)
        o = rival(b, KL, to_yaw(KL, JT), expr='happy', mouth=.5 + .35 * math.sin(T_ * 13), head=(0, -.12 * abs(math.sin(T_ * 9)), 0), arms={'r': (-1.5, .1)}, blink=blink(T_))
        cam = cam_on(KL, to_yaw(KL, JT), 'medium', side=-28)
        return dict(dyn=b, cam=cam, env=CFG['day'], tone='pop', label=(CFG['rival_name'], t0 + .1, 250), decals=kz([htag(cam, o, CFG['rival_tag'], .5, 1.)]))
    return f
@beat
def rival_taunt(t0, text='', dur=3.2):
    def f(T_, u, d):
        T_now[0] = T_; b = B(); sym(b, T_, dark=1.)
        o = rival(b, KL, to_yaw(KL, JT), expr='happy', arms={'r': (-1.55, .1)}, mouth=talk(T_, t0 + .1, t0 + dur), blink=blink(T_))
        jake(b, JT, to_yaw(JT, KL), expr='sad', head=(0, .12, 0), blink=blink(T_, 1))
        cam = cam_on(KL, to_yaw(KL, JT), 'medium', side=-40)
        return dict(dyn=b, cam=cam, env=CFG['day'], tone='pop', nocap=True, bubbles=[(text, t0 + .12, t0 + dur + .1, head_top(o, .6), 'r')],
                    decals=kz([htag(cam, o, CFG['rival_tag'], .45, 1.)]))
    return f
@beat
def rival_low(t0, cue=None):
    def f(T_, u, d):
        T_now[0] = T_; b = B(); sym(b, T_, dark=1.); y = to_yaw(KL, JT) + .4
        o = rival(b, KL, y, expr='happy', arms={'l': (-.4, .5), 'r': (-.4, -.5)}, head=(0, -.15, 0), blink=blink(T_))
        sparks(b, KL, T_, CFG['rival_spark'], 16, 1.4, 3.)
        cam = cam_on(KL, y, 'low', side=10)
        return dict(dyn=b, cam=cam, env=CFG['day'], tone='pop', bloom=.25, decals=kz([htag(cam, o, CFG['rival_tag'], CFG.get('rival_low_h', .8), pop(T_, R(cue, t0) - .05, .3), 1.0)]))
    return f
@beat
def crowd_laugh(t0, cue=None, dark=1.):
    def f(T_, u, d):
        b = B(); sym(b, T_, dark=dark); o = jake(b, JT, 0., expr='sad', head=(0, .2, 0), blink=blink(T_))
        cam = dict(eye=lerp(qp(5.5, 3.4, 21), qp(4.6, 3.0, 18.5), ease(u / d)), tgt=qp(0, 1.4, 3.5), fov=58)
        crowd_all(b, T_, cam, 'happy', laugh=1., look=JT)
        return dict(dyn=b, cam=cam, env=CFG['day'], tone='day', shake=(R(cue, t0 + .5), .5, 5), decals=kz([htag(cam, o, CFG['hero_tag'], .55, 1.)]))
    return f

# =============================================================== NIGHT
@beat
def night_talk(t0, talk_from=None, talk_to=None, label='EMMA'):
    def f(T_, u, d):
        b = B(); env = dq_env(b); a = R(talk_from, t0); z = R(talk_to, t0 + 2., end=True)
        jo = jake(b, DJ, to_yaw(DJ, DE) - .3, expr='sad', head=(0, .18, 0), blink=blink(T_))
        eo_ = emma(b, DE, to_yaw(DE, DJ), expr='worried', mouth=talk(T_, a, z), blink=blink(T_, 3))
        cam = cam_two(DJ, DE, 'medium', side=-10.)
        return dict(dyn=b, cam=cam, env=env, tone='night', label=(label, a - .1) if label else None, decals=kz([htag(cam, jo, CFG['hero_tag'], .35, 1.)]))
    return f
@beat
def angry_close(t0, cue=None):
    def f(T_, u, d):
        c = R(cue, t0 + 1.); b = B(); k = 1. if T_ < c else .65 + .35 * math.sin(T_ * 40) ** 2; env = dq_env(b, k)
        jake(b, DJ, .2, expr='angry', arms={'l': (-.25, .15), 'r': (-.25, -.15)}, head=(0, .05, 0), blink=0.)
        cam = cam_on(DJ, .2, 'medium', side=12); cam = mv(cam, cam['eye'], lerp(cam['eye'], cam['tgt'], .1), u, d)
        return dict(dyn=b, cam=cam, env=env, tone='night', shake=(c, .3, 3))
    return f
@beat
def flicker_wide(t0, cue=None):
    def f(T_, u, d):
        b = B(); x, y, z = DQ; c = R(cue, t0 + .6)
        on = T_ < c - .2 or (math.sin(T_ * 37) > .1 and math.sin(T_ * 11) > -.3); env = dq_env(b, 1. if on else .08)
        jake(b, DJ, math.pi, expr='angry', blink=0.)
        return dict(dyn=b, cam=dict(eye=(x - .2, 3.4, z + 9.5), tgt=(x - .5, 1.6, z - 8), fov=58), env=dict(env, amb=.5 if on else .3), tone='night', bloom=.4)
    return f
@beat
def statue(t0, turn=None, look=None, cut=None):
    def f(T_, u, d):
        b = B(); env = dq_env(b); sx, _, sz = STAT; jp = (sx + 2.2, 0, sz + 4.2)
        jake(b, jp, to_yaw(jp, STAT), expr='worried', blink=blink(T_))
        tu = ease((T_ - R(turn, t0 + 1.)) / 1.0); lk = R(look, t0 + 2.)
        ey = statue_fn(b, T_, .5 - .95 * tu, eyes=ease((T_ - lk) / .3))
        if T_ < R(cut, t0 + 1.): cam = dict(eye=(jp[0] + 1.4, 2.4, jp[2] + 3.4), tgt=(sx, 2.6, sz), fov=52)
        else: cam = dict(eye=lerp((sx + 1.4, 3.2, sz + 5.0), (sx + 1.0, 3.4, sz + 3.6), ease((T_ - R(cut, t0 + 1.)) / 2.5)), tgt=(sx, 3.4, sz), fov=50)
        env['lights'] = env['lights'] + [(ey, 4., prgb(tu))]
        return dict(dyn=b, cam=cam, env=env, tone='night', bloom=.4, punch=(lk + .05, 1.06, (540, 800)))
    return f
import props_rz as _PR
statue_fn = _PR.statue
@beat
def lantern(t0, cue=None):
    def f(T_, u, d):
        b = B(); env = dq_env(b); lx, _, lz = LANT; jp = (lx - .9, 0, lz + .9); c0 = R(cue, t0 + 1.); on = ease((T_ - c0) / .25)
        jake(b, jp, to_yaw(jp, LANT), arms={'l': (-2.1 * ease(u / .8), .05)}, expr='shock' if on > .5 else 'worried', blink=blink(T_))
        c = _PR.lantern(b, on)
        if on > 0: env['lights'] = env['lights'] + [(c, 7., prgb(on))]; P.burst(b, c, T_, c0, P_(), n=10, r=1.2)
        return dict(dyn=b, cam=cam_two(jp, (LANT[0], 0, LANT[2]), 'medium', side=180.), env=env, tone='night', bloom=.4)
    return f
@beat
def emma_shock(t0):
    def f(T_, u, d):
        b = B(); env = dq_env(b); lx, _, lz = LANT; c = _PR.lantern(b, 1.); env['lights'] = env['lights'] + [(c, 7., prgb())]
        jp = (lx - .9, 0, lz + .9); ep = (lx + .3, 0, lz + 2.4)
        emma(b, ep, to_yaw(ep, jp), expr='shock', blink=0.); jake(b, jp, to_yaw(jp, ep), expr='worried')
        return dict(dyn=b, cam=cam_on(ep, to_yaw(ep, jp), 'medium', side=-35), env=env, tone='night', bloom=.4)
    return f

# =============================================================== TRIAL
@beat
def trial_wide(t0, label=None, cue=None):
    def f(T_, u, d):
        b = B(); sym(b, T_); cam = dict(eye=lerp(qp(9, 10, 30), qp(6, 7, 24), ease(u / d)), tgt=qp(0, 4, 0), fov=60)
        crowd_all(b, T_, cam, 'happy', jump=.6, look=qp(0, 1.5, 2))
        return dict(dyn=b, cam=cam, env=CFG['eve'], tone='eve', bloom=.25, label=(label, R(cue, t0 + .3) - .2) if label else None)
    return f
@beat
def stands_gold(t0, cue=None):
    def f(T_, u, d):
        b = B(); sym(b, T_); cam = dict(eye=lerp(qp(-6.5, 2.3, 9.5), qp(-6., 2.6, 7.5), ease(u / d)), tgt=qp(12, 2.2, 2.5), fov=58)
        crowd(b, STAND_E, T_, qp(0, 1.5, 2), 'happy', 0., .8, seed=2, cam=cam, sit=1.)
        o = char(b, qp(3.6, DAIS_H, 2.5), -math.pi / 2, 'prest', expr='happy', head=bob(T_), blink=blink(T_)); glow_aura(b, o, T_, .8)
        return dict(dyn=b, cam=cam, env=CFG['eve'], tone='eve', decals=(tags_for(cam, STAND_E, seed=2) if CFG['crowd_tags'] else []) + kz([htag(cam, o, CFG['stand_tag'], .45, pop(T_, R(cue, t0 + .5) - .1))]))
    return f
@beat
def faceoff(t0, cue=None):
    def f(T_, u, d):
        T_now[0] = T_; b = B(); sym(b, T_); k = ease(u / 1.2); jp = lerp(qp(-2.0, 0, 7.), JD, k)
        jo = jake(b, jp, YJ if k > .9 else to_yaw(jp, JD), walk=wp(u) if k < 1 else 0., expr='angry', blink=blink(T_))
        c = R(cue, t0 + 1.); ko = rival(b, KD, YK, expr='happy' if T_ < c else 'smile', blink=blink(T_, 2))
        cam = cam_two(JD, KD, 'full', side=0.); cam = dict(cam, eye=(cam['eye'][0], cam['eye'][1] + .2, cam['eye'][2]))
        crowd(b, SOUTH, T_, qp(0, 1.5, 2), 'shock', seed=5, cam=cam)
        return dict(dyn=b, cam=cam, env=CFG['eve'], tone='eve', decals=kz([htag(cam, jo, CFG['hero_tag'], .4, 1.), htag(cam, ko, CFG['rival_tag'], .4, 1.)]), punch=(c, 1.06, (540, 760)))
    return f
@beat
def rival_charge(t0, text='', dur=2.5):
    def f(T_, u, d):
        T_now[0] = T_; b = B(); sym(b, T_)
        ko = rival(b, KD, YK, expr='smile', arms={'r': (-1.2 - .5 * ease(u / 1.5), -.1)}, mouth=talk(T_, t0 + .1, t0 + dur), blink=blink(T_))
        P.orb(b, pt(ko['r']), .18 + .12 * ease(u / 2), '#FFF4C4', '#FFC23A'); jake(b, JD, YJ, expr='angry')
        cam = cam_on(KD, YK, 'medium', side=-30)
        return dict(dyn=b, cam=cam, env=CFG['eve'], tone='eve', nocap=True, bloom=.3, bubbles=[(text, t0 + .12, t0 + dur + .1, head_top(ko, .6), 'l')],
                    decals=kz([htag(cam, ko, CFG['rival_tag'], .4, 1.)]))
    return f
def fire_at(b, a, c, T_, t0, dur=.45, col='#FFB43A'):
    u = (T_ - t0) / dur
    if u < 0: return 0.
    if u <= 1:
        p = lerp(a, c, u); s = .45
        b.add(p, (s, s, s), '#FF8A1E', mesh=SPH, emis=.9, fog=.2); b.add(p, (s * .6,) * 3, '#FFE08A', mesh=SPH, emis=1., fog=.1)
        for k in range(5): b.add(lerp(a, c, max(0., u - .05 * (k + 1))), (s * (.8 - k * .13),) * 3, col, mesh=SPH, emis=.8, fog=.2)
        return 0.
    return 1.
def duel(b, T_, rk=None, jk=None):
    T_now[0] = T_
    ko = rival(b, KD, YK, **(rk or dict(expr='angry', arms={'r': (-1.6, -.1), 'l': (-1.6, .1)}, blink=0.)))
    jo = jake(b, JD, YJ, **(jk or dict(expr='angry', arms={'l': (-.4, .3), 'r': (-.4, -.3)})))
    return ko, jo
@beat
def attack(t0, cue=None):
    def f(T_, u, d):
        b = B(); sym(b, T_); ko, jo = duel(b, T_)
        fire_at(b, pt(ko['r']), pt(jo['root'], (0, 1.5, 0)), T_, R(cue, t0) + .05)
        cam = dict(eye=qp(5.0, 2.5, 5.6), tgt=qp(-1.2, 1.9, 2.4), fov=54); crowd(b, ROPE_W, T_, qp(0, 1.5, 2), 'shock', seed=3, cam=cam, scared=1.)
        return dict(dyn=b, cam=cam, env=CFG['eve'], tone='eve', bloom=.3, decals=kz([htag(cam, ko, CFG['rival_tag'], .4, 1.)]))
    return f
@beat
def barrage(t0):
    def f(T_, u, d):
        b = B(); sym(b, T_); ko, jo = duel(b, T_, jk=dict(expr='angry', arms={'l': (-.5, .3), 'r': (-.5, -.3)}, lean=.06))
        tgt = pt(jo['root'], (0, 1.5, 0))
        for i in range(3):
            if fire_at(b, pt(ko['r' if i % 2 else 'l']), tgt, T_, t0 + .05 + i * .3, .3): P.burst(b, tgt, T_, t0 + .35 + i * .3, '#FFB43A', n=12, r=1.6)
        cam = cam_on(JD, YJ, 'full', side=-40); cam['tgt'] = lerp(cam['tgt'], qp(0, 1.8, 2.7), .35)
        return dict(dyn=b, cam=cam, env=dict(CFG['eve'], lights=[(tgt, 6., (2., 1.1, .3))]), tone='eve', bloom=.35, shake=(t0 + .35, .9, 9), lines=(t0, t0 + 1.))
    return f
@beat
def lightning(t0, cue=None, scream=None):
    def f(T_, u, d):
        b = B(); sym(b, T_); ko, jo = duel(b, T_, rk=dict(expr='angry', arms={'r': (-2.4, -.1), 'l': (-1.6, .1)}, blink=0.))
        tgt = pt(jo['root'], (0, 1.5, 0)); a = pt(ko['l']); fl = int(T_ * 15) % 2; c = R(cue, t0)
        if T_ > c + .05:
            rg = np.random.default_rng(int(T_ * 15)); pts = [a] + [tuple(np.array(lerp(a, tgt, k / 6)) + rg.uniform(-.35, .35, 3)) for k in range(1, 6)] + [tgt]
            for p_, q_ in zip(pts, pts[1:]): P.beam(b, p_, q_, .07, '#DDF4FF')
        cam = dict(eye=qp(-.2, 3.0, 11.5), tgt=qp(0, 1.9, 2.4), fov=56)
        crowd(b, SOUTH + ROPE_E, T_, qp(0, 1.5, 2), 'shock', seed=5, cam=cam, scared=1., jump=.3)
        return dict(dyn=b, cam=cam, env=dict(CFG['eve'], lights=[(tgt, 8., (1. + fl, 1.2 + fl, 1.6 + fl))]), tone='eve', bloom=.4, flash=c + .05, shake=(R(scream, c + 1.), .6, 6))
    return f
@beat
def absorb(t0, cue=None):
    def f(T_, u, d):
        b = B(); sym(b, T_); c0 = R(cue, t0 + 1.); k = ease((T_ - c0) / .8)
        jo = jake(b, JD, YJ, expr='worried' if T_ < c0 else 'shock', arms={'l': (-.3 - .4 * k, .5), 'r': (-.3 - .4 * k, -.5)}, blink=blink(T_))
        c = pt(jo['root'], (0, 1.35, 0))
        for i in range(10):
            a = T_ * 3 + i * .628; r = 1.6 - 1.2 * ((T_ * .9 + i * .1) % 1.)
            b.add((c[0] + math.sin(a) * r, c[1] + math.cos(a * 1.3) * .6, c[2] + math.cos(a) * r), (.16,) * 3, '#FFD54A' if i % 2 else P_(), mesh=SPH, emis=1., fog=.2)
        aura(b, jo, T_, .5 + .5 * k, P_())
        cam = cam_on(JD, YJ, 'medium', side=25); cam = mv(cam, cam['eye'], lerp(cam['eye'], cam['tgt'], .2), u, d)
        return dict(dyn=b, cam=cam, env=dict(CFG['eve'], lights=[(c, 5., prgb(.6 + k))]), tone='eve', bloom=.35)
    return f
@beat
def glow(t0, hand=None, glow=None, eyes=None, eyes_cut=None):
    def f(T_, u, d):
        b = B(); sym(b, T_); jo = jake(b, JD, YJ, expr='neutral', arms={'r': (-1.5, .25)}, head=(.25, .1, 0), blink=0.)
        hand_glow(b, jo, 'r', T_, ease((T_ - R(glow, t0 + 1.)) / .4) + .3 * ease((T_ - R(hand, t0)) / .5), P_()); aura(b, jo, T_, .8, P_())
        ec = R(eyes, t0 + 2.); glow_eyes(b, jo, ease((T_ - ec) / .25), P_())
        if T_ < R(eyes_cut, ec - .6): cam = cam_on(JD, YJ, 'close', side=-30); cam['tgt'] = lerp(cam['tgt'], pt(jo['r']), .45)
        else: cam = cam_on(JD, YJ, 'close', side=0.)
        return dict(dyn=b, cam=cam, env=dict(CFG['eve'], lights=[(pt(jo['r']), 4., prgb())]), tone='eve', bloom=.45, punch=(ec + .05, 1.08, (540, 760)))
    return f
@beat
def emma_bubble(t0, text='', dur=2.4):
    def f(T_, u, d):
        b = B(); sym(b, T_); ep = qp(-4.6, 0, 8.0)
        eo_ = emma(b, ep, to_yaw(ep, JD), expr='shock', arms={'l': (-1.4, .3)}, mouth=talk(T_, t0 + .2, t0 + dur), blink=0.)
        jo = jake(b, JD, YJ, expr='neutral'); glow_eyes(b, jo, 1., P_()); aura(b, jo, T_, .8, P_())
        cam = cam_on(ep, to_yaw(ep, JD), 'medium', side=-30); crowd(b, ROPE_W, T_, JD, 'shock', seed=3, cam=cam, cull=3.5)
        return dict(dyn=b, cam=cam, env=CFG['eve'], tone='eve', nocap=True, bubbles=[(text, t0 + .15, t0 + dur + .15, head_top(eo_, .6), 'r')])
    return f
@beat
def ground_crack(t0, cue=None):
    def f(T_, u, d):
        b = B(); sym(b, T_); jo = jake(b, JD, YJ, expr='angry', arms={'l': (-.2, .6), 'r': (-.2, -.6)}, blink=0.); glow_eyes(b, jo, 1., P_()); aura(b, jo, T_, 1.2, P_(), 1.)
        c = R(cue, t0); k = ease((T_ - c) / .5); rg = np.random.default_rng(2)
        for i in range(int(18 * k)):
            a = rg.uniform(0, 2 * math.pi); L_ = rg.uniform(1.5, 4.5)
            b.addM(T((JD[0] + math.sin(a) * L_ / 2, JD[1], JD[2] + math.cos(a) * L_ / 2)) @ Rm(rotY(a)) @ Sc((.08, .03, L_)), P_(), emis=1., fog=.2)
        cam = cam_on(JD, YJ, 'low', side=20)
        return dict(dyn=b, cam=cam, env=dict(CFG['eve'], lights=[((JD[0], JD[1] + .3, JD[2]), 6., prgb(k))]), tone='eve', bloom=.45, shake=(c, 1.2, 8))
    return f
@beat
def symbol_explode(t0, crack=None, boom=None):
    def f(T_, u, d):
        b = B(); tx = R(boom, t0 + 1.7); sh = clamp((T_ - tx) / 2.2)
        sym(b, T_, crack=ease((T_ - R(crack, t0)) / .6), shards=sh if T_ > tx else 0.)
        cam = dict(eye=lerp(qp(6, 2.0, 22), qp(8, 2.2, 26), ease((T_ - tx) / 2.)), tgt=qp(0, 13, -1), fov=66)
        jake(b, JD, YJ + .4, expr='neutral'); crowd_all(b, T_, cam, 'shock', look=qp(0, 8, 0), stands=False, scared=1.)
        return dict(dyn=b, cam=cam, env=dict(CFG['eve'], lights=[(qp(0, 10, -1), 25., (2. * sh, 2.2 * sh, 2.5 * sh))]), tone='eve', bloom=.5, flash=tx + .05, shake=(tx, 1.4, 12), lines=(tx, tx + 1.2))
    return f
@beat
def tags_vanish(t0, cue=None):
    def f(T_, u, d):
        b = B(); sym(b, T_, shards=1.); rg = np.random.default_rng(int(T_ * 6))
        for i in range(30):
            b.add(qp(rg.uniform(-10, 10), 12 - (T_ * 6 + i * 1.7) % 12, rg.uniform(-2, 20)), (.12, .5, .12), P_() if i % 2 else '#FFE08A', emis=1., fog=.2)
        cam = dict(eye=lerp(qp(-3, 3.0, 24), qp(-2.4, 2.7, 21.5), ease(u / d)), tgt=qp(1, 1.9, 11), fov=54)
        crowd(b, FLOOR, T_, qp(0, 4, 0), 'shock', seed=6, cam=cam, scared=1., cull=5.)
        L = []; c = R(cue, t0 + 1.)
        if CFG['crowd_tags']:
            for i, p in enumerate(FLOOR):
                dd = math.dist(p, cam['eye'])
                if dd < 4.5 or dd > 22: continue
                n, cc = rank_of(i, 1); L.append(tag(cam, (p[0], p[1] + 2.4, p[2]), n, cc, .5, 1. - clamp((T_ - c + .5 - (i % 9) * .06) / .12)))
        return dict(dyn=b, cam=cam, env=CFG['eve'], tone='eve', decals=kz(L))
    return f
@beat
def rival_tag_gone(t0, cue=None):
    def f(T_, u, d):
        T_now[0] = T_; b = B(); sym(b, T_, shards=1.); g = R(cue, t0 + 1.)
        ko = CFG['rival'](b, KD, YK + .3, expr='shock', arms={'l': (-.4, .4), 'r': (-.4, -.4)}, head=(0, .1, 0), blink=0.)
        glow_aura(b, ko, T_, 1. - clamp((T_ - g) / .3))
        cam = cam_on(KD, YK + .3, 'medium', side=15)
        k = 1. if T_ < g else (0. if T_ > g + .3 else float(int(T_ * 30) % 2))
        return dict(dyn=b, cam=cam, env=CFG['eve'], tone='eve', decals=kz([htag(cam, ko, CFG['rival_tag'], .55, k)]), glitch=(g, .3), punch=(g, 1.06, (540, 700)))
    return f

# =============================================================== TRUTH
@beat
def realize(t0):
    def f(T_, u, d):
        b = B(); jo = jake(b, JD, YJ + .6, expr='neutral', arms={'r': (-1.3, .25)}, head=(.3, .25, 0), blink=blink(T_)); glow_eyes(b, jo, .6, P_()); aura(b, jo, T_, .8, P_())
        hand_glow(b, jo, 'r', T_, .7, P_())
        cam = cam_on(JD, YJ + .6, 'medium', side=-25); cam = mv(cam, cam['eye'], lerp(cam['eye'], cam['tgt'], .15), u, d)
        return dict(dyn=b, cam=cam, env=dict(CFG['eve'], lights=[(pt(jo['r']), 4., prgb())]), tone='eve', bloom=.35)
    return f
def _drink(b, T_, cam):
    sym(b, T_); crowd(b, FLOOR, T_, qp(0, 6, 0), 'sad', seed=6, cam=cam); tp = CFG['symbol_top']()
    for i, p in enumerate(FLOOR):
        if math.dist(p, cam['eye']) >= 3: thread(b, (p[0], p[1] + 1.4, p[2]), tp, T_, '#FFE08A', .04, ph=i * .13)
@beat
def flashback_wide(t0):
    def f(T_, u, d):
        b = B(); cam = dict(eye=lerp(qp(10, 5, 26), qp(8, 6.5, 22), ease(u / d)), tgt=qp(0, 8, 0), fov=62); _drink(b, T_, cam)
        return dict(dyn=b, cam=cam, env=dict(CFG['morn'], amb=.5, sun=(.75, .7, .62)), tone='eve', fx='blue', bloom=.3)
    return f
@beat
def flashback_close(t0):
    def f(T_, u, d):
        b = B(); cam = dict(eye=lerp(qp(-3, 2.2, 15), qp(-2.4, 2.4, 13.5), ease(u / d)), tgt=qp(2, 3.6, 6), fov=56); _drink(b, T_, cam)
        return dict(dyn=b, cam=cam, env=dict(CFG['morn'], amb=.5, sun=(.75, .7, .62)), tone='eve', fx='blue', bloom=.3)
    return f
@beat
def hero_rise(t0, cue=None):
    def f(T_, u, d):
        b = B(); H_ = R(cue, t0 + 2.) - .1; k = ease((T_ - H_) / .6)
        jo = jake(b, JD, .35, expr='smile' if T_ > H_ else 'neutral', arms={'l': (-.3 - .4 * k, .5), 'r': (-.3 - .4 * k, -.5)}, blink=blink(T_))
        glow_eyes(b, jo, .7 + .3 * k, P_()); aura(b, jo, T_, .9 + .5 * k, P_(), 1.1); wings(b, jo, T_, k, T_ * 2); sparks(b, JD, T_, P_(), 20, 2., 5.)
        if T_ < H_: cam = cam_on(JD, .35, 'medium', side=10)
        else: cam = cam_on(JD, .35, 'low', side=-5, dist=5.); cam['fov'] = 58; cam['tgt'] = (cam['tgt'][0], cam['tgt'][1] + .5, cam['tgt'][2])
        crowd(b, SOUTH, T_, JD, 'shock', seed=5, cam=cam, cull=4.)
        return dict(dyn=b, cam=cam, env=dict(CFG['eve'], lights=[(pt(jo['root'], (0, 1.4, .6)), 6., prgb(.6 + k))]), tone='eve', bloom=.4,
                    decals=kz([htag(cam, jo, CFG['hero_tag'], .5, 1. - k), htag(cam, jo, CFG['new_tag'], .5, pop(T_, H_ + .2))]), flash=H_)
    return f

# =============================================================== END
@beat
def look_down(t0):
    def f(T_, u, d):
        b = B(); jo = jake(b, JD, 0., expr='worried', head=(0, .45, 0), blink=blink(T_)); aura(b, jo, T_, .4, P_()); rg = np.random.default_rng(7)
        for i in range(12):
            a = rg.uniform(0, 2 * math.pi); L_ = rg.uniform(1, 3.5)
            b.addM(T((JD[0] + 1.2 + math.sin(a) * L_ / 2, JD[1] + .01, JD[2] - 1 + math.cos(a) * L_ / 2)) @ Rm(rotY(a)) @ Sc((.1, .03, L_)), '#FF3A1A', emis=.8 * ease(u / d), fog=.2)
        cam = dict(eye=lerp((JD[0] + 1.5, JD[1] + 6.5, JD[2] + 3.5), (JD[0] + 1.2, JD[1] + 7.5, JD[2] + 2.5), ease(u / d)), tgt=(JD[0] + .6, JD[1], JD[2] - .5), fov=56)
        return dict(dyn=b, cam=cam, env=dict(CFG['dusk'], amb=.55 - .2 * ease(u / d)), tone='dusk', bloom=.35)
    return f
@beat
def creature_reveal(t0, label=None, label_cue=None):
    def f(T_, u, d):
        b = B(); x, y, z = CAVE; CFG['creature'](b, T_, 0., 0., .2, 1.)
        for i in range(14): a = i * .45; thread(b, (x + math.sin(a) * 6, 14, z - 2 + math.cos(a) * 3), (x, 3.6, z - 1.5), T_, '#FFE08A', .05, i * .17)
        cam = dict(eye=lerp((x + 2, 12, z + 16), (x + 1, 6.5, z + 11), ease(u / d)), tgt=(x, 3.2, z - 3), fov=56)
        return dict(dyn=b, cam=cam, env=cave_env(k=.6), tone='ember', bloom=.4, label=(label, R(label_cue, t0 + 1.) - .1) if label else None)
    return f
@beat
def creature_close(t0, cue=None):
    def f(T_, u, d):
        b = B(); x, y, z = CAVE; m = CFG['creature'](b, T_, 0., .25 + .25 * math.sin(T_ * 1.5), .8, 1.)
        cam = dict(eye=lerp((x + 3.5, 4.5, z + 9.5), (x + 2.2, 4.0, z + 7.5), ease(u / d)), tgt=(x, 3.8, z - 2), fov=54)
        return dict(dyn=b, cam=cam, env=cave_env([(m, 4., (1.2, .3, .1))]), tone='ember', bloom=.4, shake=(R(cue, t0 + 1.), .8, 5))
    return f
@beat
def creature_eyes(t0, cue=None):
    """the final reveal: eyes on the front of the face, camera back far enough, open over .5 s, hold >= .8 s"""
    def f(T_, u, d):
        b = B(); x, y, z = CAVE; c = R(cue, t0 + .2); ko = ease((T_ - c) / .5); CFG['creature'](b, T_, ko, .1, 1., .3)
        cam = dict(eye=lerp((x, 4.6, z + 9.5), (x, 4.5, z + 8.0), ease(u / d)), tgt=(x, 3.9, z - 2), fov=50)
        return dict(dyn=b, cam=cam, env=cave_env([((x, 4, z + 1), 6., (1.5 * ko, .3 * ko, .2 * ko))]), tone='ember', bloom=.5, shake=(c + .3, .6, 9), punch=(c + .4, 1.12, (540, 900)))
    return f
@beat
def black(t0):
    def f(T_, u, d): return dict(flat=lambda T_, u, d: np.zeros((H, W, 3), np.uint8), tone='night', nocap=True)
    return f

# =============================================================== ENGINES (13 Dec 2026): beats for the non-trial story engines
# (E1-E6: hidden mechanic, easy fix, prize, investigation, countdown...). World-specific props come from CFG / a props file;
# the ones below were first built for Gearhold (props_gh.py): Great Gear symbol, keys, mayor, mentor, street examples.
import props_gh as G
EX = dict(last=None)                      # last shot dict (for the 2D extras drawn by frame2: like sticker, comment card, whip)
def P2(x, z, y=0.): return qp(x, y, z)
def tun_env(b, k=1., amb=.95):
    e = dq_env(b, k); x, y, z = DQ
    return dict(e, amb=amb * max(k, .45), lights=e['lights'][:6] + [((x, 5.5, z + 2), 14., (1.3 * k, 1.0 * k, .72 * k)), ((x, 3.2, z + 7), 9., (.8, .7, .6))])
HOOKC = [qp(x, DAIS_H if abs(x) < 4 and -3 < z < 4.3 else 0., z) for x, z in ((-1.9, 3.3), (1.9, 3.4), (-3.0, 1.6), (3.1, 1.5), (-1.2, 5.6), (1.4, 5.8), (-3.4, 6.4), (3.5, 6.6), (-.2, 7.2), (-5.2, 4.8), (5.3, 4.6))]
@beat
def aerial_swoop(t0, land=1.3, title=None, tag=None):
    """HOOK: fast swoop from high over the town down onto Jake's face (lands by `land` s); crowd raises keys around him"""
    def f(T_, u, d):
        b = B(); sym(b, T_); o = jake(b, JT, 0., expr='sad', head=(0, .1, 0), arms={'l': (-.5, .35)}, blink=blink(T_))
        G.acrowd(b, [qp(-1.15, DAIS_H, 1.75), qp(1.2, DAIS_H, 1.7)], T_, qp(0, 2, 8), 'happy', seed=1, keys=1., key_up=1., turn=.6 * math.sin(T_ * 3 + 1))
        c1 = cam_on(JT, 0., 'medium', side=8, dist=3.9); c0 = dict(eye=qp(14, 46, 52), tgt=qp(0, 2, 0), fov=60); k = eo(u / land)
        cam = dict(eye=lerp(c0['eye'], c1['eye'], k), tgt=lerp(c0['tgt'], c1['tgt'], k), fov=c0['fov'] + (c1['fov'] - c0['fov']) * k)
        if u > land: cam = mv(c1, c1['eye'], lerp(c1['tgt'], c1['eye'], 1.25), u - land, max(.1, d - land))
        G.acrowd(b, HOOKC + FLOOR, T_, JT, 'happy', seed=5, cam=cam, keys=1., key_up=1., turn=.6 * math.sin(T_ * 3), cull=2.2)
        return dict(dyn=b, cam=cam, env=CFG['day'], tone='pop', bloom=.2, lines=(0., land * .8),
                    decals=kz([htag(cam, o, tag, .5, pop(T_, land - .1)) if tag else None]), title=(title or CFG['title'], .1, 2.9, 300))
    return f
@beat
def rule_example(t0, kind='barber', cue=None):
    """the rule shown on one everyday archetype (Gearhold: barber, bus, rosa); key raised + turned on the cue"""
    def f(T_, u, d):
        b = B(); c = R(cue, t0 + .4); k = ease((T_ - c) / .35); trn = 1.6 * ease((T_ - c - .3) / .4); L = []
        if kind == 'barber':
            bp = (-5.4, .16, -20.); G.barber(b, (-5.3, .16, -18.4), math.pi / 2, T_)
            o = G.boone(b, bp, math.pi / 2 - .4, expr='happy', arms={'r': (-1.3 - 1.3 * k, .15), 'l': (-1.1, -.2)}, blink=blink(T_))
            G.hand_key(b, o, 'r', trn, glow=k); hp = pt(o['l']); b.addM(T(hp) @ Rm(rotZ(.4 + .3 * math.sin(T_ * 20) * (1 - k))) @ Sc((.04, .3, .02)), '#C9CCD4'); b.addM(T(hp) @ Rm(rotZ(-.4)) @ Sc((.04, .3, .02)), '#C9CCD4')
            cu = A.person(b, (-5.3, .16 + .6 - .8, -18.4), math.pi / 2, 'c2', sit=1., expr='happy', arms={'r': (-1.3 - 1.3 * k, .1)}, blink=blink(T_, 2)); G.hand_key(b, cu, 'r', trn, glow=k)
            b.addM(cu['root'] @ T((0, A.LEG + .45, .05)) @ Sc((.95, .9, .7)), '#F4F1EA', mesh=RBOX)
            G.acrowd(b, [(-6.2, .16, -14.5), (-6.4, .16, -23.5), (5.8, .16, -17.)], T_, (0, 1, -19), 'happy', seed=2, keys=1., key_up=k, turn=trn)
            cam = cam_on(bp, math.pi / 2, 'full', side=-30); cam = mv(cam, cam['eye'], lerp(cam['eye'], cam['tgt'], .1), u, d)
            lab = ('MR. BOONE', t0 + .1)
        elif kind == 'bus':
            G.bus(b, (1.4, 0., -36.), 0., 0., T_); dp = (1.0, 0., -30.6)
            o = G.dana(b, dp, .15, expr='happy', arms={'r': (-1.3 - 1.3 * k, .15)}, blink=blink(T_)); G.hand_key(b, o, 'r', trn, glow=k)
            G.acrowd(b, [(-.8, 0., -31.8), (3.2, 0., -31.6), (-6., .16, -29.), (6.1, .16, -27.5), (-5.8, .16, -33.5)], T_, (1, 1, -24), 'happy', seed=3, keys=1., key_up=k, turn=trn)
            cam = cam_on(dp, .15, 'full', side=10, dist=6.); cam = mv(cam, cam['eye'], lerp(cam['eye'], cam['tgt'], .1), u, d)
            lab = ('DANA', t0 + .1)
        else:
            rp = (-7.0, .16 + .6 - .8, -8.); G.rocking_chair(b, (-7.0, .16, -8.), math.pi / 2, .08 * math.sin(T_ * 2.4))
            o = A.person(b, rp, math.pi / 2, 'gran', sit=1., expr='neutral', head=(0, .25, .15), arms={'r': (-1.0 - 1.4 * k, .15)}, blink=1.)
            G.hand_key(b, o, 'r', trn, glow=k); zzz(b, head_top(o, .5), T_)
            cam = cam_on((-7.0, .16, -8.), math.pi / 2, 'medium', side=-28, height=-.55, dist=3.6)
            lab = ('GRANDMA ROSA', t0 + .1)
        return dict(dyn=b, cam=cam, env=CFG['street'], tone='pop', label=lab)
    return f
@beat
def keys_click(t0, cue=None, hum=None):
    """everyone's key clicks at once: the plaza wide, keys turn, the symbol hums and glows"""
    def f(T_, u, d):
        c = R(cue, t0 + .8); h = R(hum, c + 1.); g_ = ease((T_ - h) / .4)
        b = B(); sym(b, T_, glow=g_ * (1 - .5 * ease((T_ - h - .8) / .6)))
        cam = dict(eye=lerp(qp(-9, 6.5, 24), qp(-7, 5.0, 19), ease(u / d)), tgt=qp(0, 4.5, 0), fov=60)
        G.acrowd(b, FLOOR + HOOKC[2:], T_, qp(0, 4, -1), 'happy', seed=6, cam=cam, keys=1. + g_, key_up=1., turn=1.6 * ease((T_ - c) / .25), cull=4.)
        jake(b, JT, 0., expr='sad', head=(0, .12, 0), blink=blink(T_))
        return dict(dyn=b, cam=cam, env=dict(CFG['day'], lights=[(CFG['symbol_top'](), 18., prgb(1.4 * g_))]), tone='pop', bloom=.25 + .3 * g_, flash=c, shake=(h, .6, 5))
    return f
@beat
def no_key(t0):
    """Jake alone in the plaza while everyone walks off with their keys"""
    def f(T_, u, d):
        b = B(); sym(b, T_); o = jake(b, JT, .2, expr='sad', head=(0, .22, 0), blink=blink(T_))
        sp = [qp(-2.5 - u * .9, DAIS_H if u < .5 else 0, 4.5), qp(2.8 + u * .8, 0, 5.5), qp(-4.5, 0, 7.5 + u * .5), qp(4.4, 0, 8.)]
        for i, p in enumerate(sp):
            oo = G.extra(b, p, (-1.3 if p[0] < 0 else 1.3) + .3, i + 2, walk=wp(u + i * .3), expr='happy', blink=blink(T_, i)); G.hand_key(b, oo, 'r', 0., up=False)
        cam = cam_on(JT, .2, 'medium', side=-18); cam = mv(cam, cam['eye'], lerp(cam['eye'], cam['tgt'], .12), u, d)
        return dict(dyn=b, cam=cam, env=CFG['day'], tone='day')
    return f
@beat
def tunnel_work(t0, cue=None, tag=None, crawl=False, flick=None):
    """Jake at his lowest job under the streets: oiling the wall gears (crawl=True: walking the tunnel with the oil can); tag pops on the cue;
    flick = cue where the tunnel lamps start flickering"""
    def f(T_, u, d):
        b = B(); x, y, z = DQ; fc = R(flick, t0 + .5) if flick else 1e9
        on = T_ < fc - .1 or (math.sin(T_ * 37) > .1 and math.sin(T_ * 11) > -.3); env = tun_env(b, 1. if on else .2)
        G.tunnel_gears(b, T_, 1. if not flick else (1. if on else .3))
        if crawl:
            p = (x - .3, 0., z - 3.5 + u * .8); o = jake(b, p, 0., walk=wp(u), expr='sad', lean=.15, arms={'r': (-.9, .1)}, head=(0, .15, 0), blink=blink(T_))
            G.oil_can(b, T(pt(o['r'])))
            cam = dict(eye=(x + .7, 2.4, p[2] + 4.6), tgt=(x - .3, 1.6, p[2]), fov=56)
        else:
            p = (x - 2.0, 0., z + 1.2); yw = -1.07
            o = jake(b, p, yw, expr='worried' if flick else 'sad', arms={'r': (-.85, .3)}, head=(.4 if flick else 0, .1 if not flick else -.15, 0), blink=blink(T_))
            G.oil_can(b, T(pt(o['r'])) @ Rm(rotZ(-.6))); G.drip(b, (x - 3.0, 1.4, z + 1.2), T_)
            cam = dict(eye=lerp((x + 1.0, 2.2, z + 5.0), (x + .7, 2.1, z + 4.3), ease(u / d)), tgt=(x - 2.1, 1.75, z + 1.0), fov=54)
        for k in range(4): G.drip(b, (x + (-2.9 if k % 2 else 2.9), 2.2, z + 4 - k * 4), T_, k * .3)
        return dict(dyn=b, cam=cam, env=env, tone='night', bloom=.35, decals=kz([htag(cam, o, tag, .3, pop(T_, R(cue, t0 + .3)), .7) if tag else None]))
    return f
@beat
def point_laugh(t0, cue=None, dark=0., rival=False):
    """Jake in the middle, people around him point and laugh; the nickname tag pops over him on the cue"""
    def f(T_, u, d):
        b = B(); sym(b, T_, dark=dark); o = jake(b, JT, 0., expr='sad', head=(0, .22, 0), blink=blink(T_))
        cam = cam_on(JT, 0., 'full', side=-8, dist=6.2); cam = mv(cam, cam['eye'], lerp(cam['eye'], cam['tgt'], .1), u, d)
        for i, (x, z) in enumerate(((-2.2, 3.4), (2.3, 3.1), (-3.4, 1.4), (3.5, 1.6), (-1.4, .8))):
            p = qp(x, DAIS_H, z); oo = G.extra(b, p, to_yaw(p, JT) + .25 * (1 if x > 0 else -1), i + 3, expr='happy', mouth=.5 + .3 * math.sin(T_ * 12 + i),
                                               arms={'r' if x > 0 else 'l': (-1.5, .05)}, head=(0, -.08 * abs(math.sin(T_ * 9 + i)), 0), blink=blink(T_, i))
        if rival: G.rex(b, qp(-3.2, DAIS_H, -.4), .7, expr='happy', mouth=.5 + .3 * math.sin(T_ * 11), head=(0, -.1 * abs(math.sin(T_ * 9)), 0))
        return dict(dyn=b, cam=cam, env=CFG['day'], tone='day', shake=(R(cue, t0 + .5), .5, 5), decals=kz([htag(cam, o, CFG['hero_tag'], .42, pop(T_, R(cue, t0 + .2)), .7)]))
    return f
@beat
def mentor_intro(t0, label='OLD NELL'):
    def f(T_, u, d):
        b = B(); env = tun_env(b); x, y, z = DQ; G.tunnel_gears(b, T_); jp = (x - .9, 0, z + 1.0); np_ = (x + .9, 0, z + .4)
        jake(b, jp, to_yaw(jp, np_), expr='neutral', blink=blink(T_)); o = G.nell(b, np_, to_yaw(np_, jp), expr='smile', arms={'r': (-.9, -.1)}, blink=blink(T_, 2))
        G.oil_can(b, T(pt(o['r'])))
        cam = dict(eye=lerp((x - .1, 2.4, z + 5.4), (x - .1, 2.3, z + 4.6), ease(u / d)), tgt=(x, 1.75, z + .7), fov=50)
        return dict(dyn=b, cam=cam, env=env, tone='night', bloom=.3, label=(label, t0 + .15))
    return f
@beat
def mentor_bubble(t0, text='', dur=4.5, scared=False):
    def f(T_, u, d):
        b = B(); x, y, z = DQ; env = tun_env(b, .7 if scared else 1.); G.tunnel_gears(b, T_, .15 if scared else 1.)
        jp = (x - .9, 0, z + 1.0); np_ = (x + .9, 0, z + .4)
        jake(b, jp, to_yaw(jp, np_), expr='shock' if scared else 'neutral', blink=blink(T_))
        o = G.nell(b, np_, to_yaw(np_, jp) + .35, expr='worried' if scared else 'smile', mouth=talk(T_, t0 + .1, t0 + dur), blink=blink(T_, 2), arms={'r': (-1.2, -.1)} if not scared else {'l': (-1.0, .2)})
        cam = cam_on(np_, to_yaw(np_, jp) + .35, 'medium', side=38)
        return dict(dyn=b, cam=cam, env=env, tone='night', bloom=.3, nocap=True, bubbles=[(text, t0 + .12, t0 + dur + .05, head_top(o, .6), 'l')])
    return f
LP = qp(1.4, DAIS_H, 2.6)                 # leader spot on the dais (next to the lever)
@beat
def leader_arrive(t0, label=None, cue=None):
    """the new leader steps up on the dais: confetti, low angle, name label"""
    def f(T_, u, d):
        b = B(); sym(b, T_); G.lever(b, G.LEVER); k = ease(u / 1.2); p = lerp(qp(4.5, 0, 7.), LP, k)
        o = G.rex(b, p, to_yaw(p, LP) if k < .95 else 0., walk=wp(u) if k < 1 else 0., expr='smile', arms={'r': (-2.4, .3)} if k >= 1 else None, blink=blink(T_))
        P.burst(b, (p[0], p[1] + 3.2, p[2]), T_, t0 + 1.25, '#F2C94C', n=16, r=2.4); sparks(b, p, T_, '#FFE08A', 14, 1.5, 3.5)
        cam = cam_on(LP, 0., 'low', side=-15, dist=4.6); cam['fov'] = 56
        G.acrowd(b, SOUTH + ROPE_E, T_, LP, 'happy', jump=.5, seed=4, cam=cam, cull=3.5)
        return dict(dyn=b, cam=cam, env=CFG['day'], tone='pop', bloom=.25, label=(label, R(cue, t0 + .6)) if label else None, puffs=[((p[0], p[1] + .1, p[2]), t0 + 1.2, 1.)])
    return f
@beat
def insert_object(t0, what='glove', cue=None, val=(1., .1)):
    """close-up insert on the key object (sparkles); what: glove | gauge | bin | lever_end"""
    def f(T_, u, d):
        b = B(); c = R(cue, t0 + .2)
        if what == 'glove':
            sym(b, T_); G.lever(b, G.LEVER); o = G.rex(b, LP, 0., expr='smile', arms={'r': (-2.25, -.45)}, blink=blink(T_)); hp = pt(o['r'])
            sparks(b, (hp[0], hp[1] - .9, hp[2]), T_, '#FFF3B0', 12, .45, 1.5); P.burst(b, hp, T_, c + .9, '#FFF3B0', n=10, r=.7, size=.08)
            cam = cam_on(LP, 0., 'close', side=-14, dist=2.4); cam = mv(cam, cam['eye'], lerp(cam['eye'], cam['tgt'], .12), u, d)
            cam['tgt'] = lerp(cam['tgt'], hp, .35)
            return dict(dyn=b, cam=cam, env=CFG['day'], tone='pop', bloom=.3)
        if what == 'gauge':
            env = tun_env(b, .8); v = val[0] + (val[1] - val[0]) * ease((T_ - c) / (d * .8)); G.gauge(b, v); x, y, z = G.GAUGE
            cam = dict(eye=lerp((x + .5, y + .1, z + 3.6), (x + .2, y + .0, z + 3.0), ease(u / d)), tgt=(x, y - .15, z), fov=46)
            env['lights'] = env['lights'] + [((x + .3, y + .4, z + 1.3), 5., (2.2, 1.9, 1.6))]
            return dict(dyn=b, cam=cam, env=env, tone='night', bloom=.3, decals=[G.gauge_label()], redpulse=(c + .6, t0 + d))
        if what == 'bin':
            sym(b, T_, dark=1.); bp = qp(-5.5, 0, 6.5); G.key_bin(b, bp)
            cam = dict(eye=lerp((bp[0] + 2.4, 3.6, bp[2] + 3.4), (bp[0] + 1.8, 3.3, bp[2] + 2.6), ease(u / d)), tgt=(bp[0], 1.9, bp[2]), fov=50)
            return dict(dyn=b, cam=cam, env=dict(CFG['day'], amb=.6), tone='day', bloom=.2)
        sym(b, T_); G.lever(b, G.LEVER, off=1.); x, y, z = G.LEVER
        sparks(b, (x - 2.75, 0, z + .8), T_, '#FFB060', 8, .3, .6)
        cam = dict(eye=lerp((x - 1.6, 1.4, z + 2.6), (x - 1.8, 1.25, z + 2.3), ease(u / d)), tgt=(x - 2.5, .5, z + .8), fov=50)
        return dict(dyn=b, cam=cam, env=CFG['day'], tone='pop', bloom=.2)
    return f
@beat
def leader_smile(t0):
    def f(T_, u, d):
        b = B(); sym(b, T_); G.lever(b, G.LEVER); o = G.rex(b, LP, -.1, expr='smile', head=bob(T_), blink=blink(T_))
        hd = o['head']; s_ = pop(T_, t0 + .5) * (1 - clamp((T_ - t0 - 1.) / .3))
        if s_ > .01: P.burst(b, pt(hd, (.12, .05, .3)), T_, t0 + .5, '#FFFFFF', n=8, r=.4, size=.08)
        cam = cam_on(LP, -.1, 'close', side=12); cam = mv(cam, cam['eye'], lerp(cam['eye'], cam['tgt'], .1), u, d)
        return dict(dyn=b, cam=cam, env=CFG['day'], tone='pop', bloom=.25, punch=(t0 + .5, 1.06, (540, 700)))
    return f
@beat
def leader_bubble(t0, text='', dur=3.5, pull=None):
    def f(T_, u, d):
        b = B(); sym(b, T_); pc = R(pull, t0 + d - .5); pk = ease((T_ - pc) / .3)
        G.lever(b, G.LEVER, pull=pk); lp = qp(G.LEVER[0] - Q[0] - .7, DAIS_H, G.LEVER[2] - Q[2] + .2)
        o = G.rex(b, lp, .4, expr='smile', mouth=talk(T_, t0 + .1, t0 + dur), arms={'l': (-1.6 + .9 * pk, -.2)}, blink=blink(T_))
        cam = cam_on(lp, .4, 'medium', side=-20, dist=3.6)
        G.acrowd(b, SOUTH[:8], T_, lp, 'happy', seed=8, cam=cam)
        return dict(dyn=b, cam=cam, env=CFG['day'], tone='pop', nocap=True, bubbles=[(text, t0 + .12, t0 + dur + .05, head_top(o, .9), 'r')], shake=(pc + .2, .3, 4))
    return f
@beat
def screen_speaks(t0, lines=('NO MORE', 'KEYS!'), col=(255, 214, 64), cue=None, env_key='day', sink=0.):
    """a giant in-world screen in the plaza showing text (with a scanning bar); crowd under it"""
    def f(T_, u, d):
        b = B(); sym(b, T_, dark=1. if sink else 0.); G.screen_frame(b)
        sx, sy, sz = G.SCREEN_C; cam = dict(eye=lerp((sx, 3.4, sz + 18), (sx, 3.8, sz + 15.5), ease(u / d)), tgt=(sx, sy - 1.4, sz), fov=58)
        G.acrowd(b, ROPE_W + FLOOR[:12], T_, (sx, sy, sz), 'shock' if sink else 'happy', jump=0. if sink else .6, seed=9, cam=cam, scared=sink)
        k = pop(T_, R(cue, t0 + .1))
        dec = G.screen_decal(lines, col, scan=(T_ * .6) % 1.)
        if k < 1: im, q = dec; c = np.mean(np.array(q), 0); dec = (im, [tuple(c + (np.array(p) - c) * max(.05, k)) for p in q])
        return dict(dyn=b, cam=cam, env=dict(CFG[env_key], lights=[((sx, sy, sz + 2), 10., (1.2, 1.0, .5))]), tone='pop', bloom=.3, decals=[dec], shake=(t0 + .1, d, 3) if sink else None)
    return f
@beat
def crowd_cheer(t0):
    def f(T_, u, d):
        b = B(); sym(b, T_); G.lever(b, G.LEVER, pull=1.); o = G.rex(b, LP, 0., expr='happy', arms={'l': (-2.6, .4), 'r': (-2.6, -.4)}, blink=blink(T_))
        cam = dict(eye=lerp(qp(8, 4.5, 21), qp(6.5, 3.8, 17.5), ease(u / d)), tgt=qp(0, 2.6, 3), fov=60)
        G.acrowd(b, FLOOR + HOOKC[4:], T_, LP, 'happy', jump=1., seed=7, cam=cam, cull=3.5)
        rg = np.random.default_rng(int(T_ * 10))
        for i in range(30): b.add(qp(rg.uniform(-8, 8), 9 - (T_ * 3 + i * .7) % 9, rg.uniform(-2, 16)), (.15, .15, .03), ['#F2C94C', '#E53935', '#42A5F5', '#FFFFFF'][i % 4], emis=.3)
        return dict(dyn=b, cam=cam, env=CFG['day'], tone='pop', bloom=.2)
    return f
@beat
def key_toss(t0):
    def f(T_, u, d):
        b = B(); sym(b, T_); bp = qp(-5.5, 0, 6.5); G.key_bin(b, bp, .3 + .7 * clamp(u / d))
        sp = [qp(-3.2, 0, 8.6), qp(-7.6, 0, 8.9), qp(-2.6, 0, 4.6), qp(-8.4, 0, 4.2), qp(-5.4, 0, 9.6)]
        for i, p in enumerate(sp):
            ph = (u * 1.3 + i * .37) % 1.2; th = ph / .45
            o = G.extra(b, p, to_yaw(p, bp), i, expr='happy', arms={'r': (-2.4 + 1.6 * clamp(th), .1)}, blink=blink(T_, i))
            if th < 1: G.key(b, T(lerp(pt(o['r']), (bp[0], 2.6, bp[2]), th)) @ T((0, 1.2 * th * (1 - th), 0)) @ Rm(rotZ(T_ * 12 + i)), 1.2)
        cam = dict(eye=lerp((bp[0] + 4.5, 4.8, bp[2] + 9.5), (bp[0] + 3.8, 4.4, bp[2] + 8.), ease(u / d)), tgt=(bp[0] + .2, 1.4, bp[2] + 1.), fov=56)
        return dict(dyn=b, cam=cam, env=CFG['day'], tone='pop', bloom=.2)
    return f
SINK = [(-7.5, 25.5, '#F4B6C2'), (1.5, 26.0, '#B8E0D2'), (10.5, 25.5, '#FFD3A5')]
@beat
def world_breaking(t0, stage=1, cue=None):
    """the town starts breaking: stage 1 (street) gears slow + bus stalls (smoke); stage 2 (plaza) houses sink into the ground, people panic"""
    def f(T_, u, d):
        b = B(); c = R(cue, t0 + .3); k = ease((T_ - c) / 1.6)
        if stage == 1:
            G.bus(b, (1.4, 0., -24.), 0., 1., T_); G.barber(b, (-5.3, .16, -14.5), math.pi / 2, 0.)
            o = G.boone(b, (-5.6, .16, -16.2), math.pi / 2 + .5, expr='worried', arms={'l': (-1.1, -.2)}, blink=blink(T_))
            for i, zz in enumerate((-8., -14., -20.)):
                G.spin_gear(b, (-10.2, 3.0, zz), 1.2, T_ * 2. * (1 - .9 * k) + i, 'x')
            G.acrowd(b, [(-6., .16, -10.), (5.9, .16, -12.), (3.4, 0., -18.5)], T_, (0, 1, -16), 'worried', seed=4)
            cam = dict(eye=lerp((2.6, 2.4, -5.5), (2.3, 2.3, -7.), ease(u / d)), tgt=(-1.6, 1.8, -20.), fov=58)
            return dict(dyn=b, cam=cam, env=dict(CFG['street'], amb=.7), tone='day', puffs=[((1.9, 3.5, -28.4), t0 + .6, 1.4)])
        sym(b, T_, dark=1.)
        for i, (x, zz, col) in enumerate(SINK):
            p = qp(x, 0, zz); G.sink_house(b, p[0], p[2], 1.8 * k * (1 + .25 * i), .07 * k * (1 if i % 2 else -1), col, yaw=math.pi / 2)
        G.cracks(b, qp(1, 0, 21), int(4 + 14 * k), 9., seed=2)
        G.acrowd(b, [qp(x, 0, z) for x, z in ((-4., 18.), (2.6, 17.5), (-1.2, 20.), (5.5, 19.5), (-6.5, 20.5))], T_, qp(1, 1, 27), 'shock', seed=5, scared=1.)
        cam = dict(eye=lerp(qp(-.5, 3.0, 8.5), qp(-.3, 3.2, 10.5), ease(u / d)), tgt=qp(1.5, 2.6, 26.), fov=62)
        return dict(dyn=b, cam=cam, env=dict(CFG['day'], amb=.72), tone='day', shake=(c, d, 4 + 3 * k), puffs=[(qp(-7.5, .3, 22.5), c + .3, 2.), (qp(1.5, .3, 23.), c + .6, 2.), (qp(10.5, .3, 22.5), c + .9, 2.)])
    return f
@beat
def run_to_square(t0):
    def f(T_, u, d):
        b = B(); sym(b, T_, dark=.0); k = clamp(u / d); p = lerp(qp(-1.0, 0, 18.), qp(-.6, 0, 10.), k)
        o = jake(b, p, math.pi, walk=wp(u * 2.), expr='worried', arms={'r': (-2.4, -.2)}, blink=blink(T_))
        cam = dict(eye=lerp(qp(1.8, 2.2, 7.4), qp(1.6, 2.2, 6.0), ease(u / d)), tgt=(p[0], 1.9, p[2]), fov=56)
        G.acrowd(b, [qp(x, 0, z) for x, z in ((-3.4, 6.0), (2.9, 5.2), (-1.8, 3.6), (4.6, 7.4), (-5.2, 8.6), (1.2, 2.6))], T_, p, 'happy', seed=3, cam=cam)
        G.rex(b, LP, math.pi * .9, expr='smile', blink=blink(T_))
        return dict(dyn=b, cam=cam, env=CFG['day'], tone='pop')
    return f
@beat
def sister_bubble(t0, text='', dur=3.8):
    def f(T_, u, d):
        b = B(); sym(b, T_, dark=.3); jp = qp(-.8, 0, 9.4); ep = qp(1.0, 0, 9.8)
        jake(b, jp, to_yaw(jp, ep), expr='sad', blink=blink(T_))
        o = emma(b, ep, to_yaw(ep, jp) + .3, expr='worried', mouth=talk(T_, t0 + .15, t0 + dur), arms={'r': (-1.1, .2)}, blink=blink(T_, 3))
        cam = cam_on(ep, to_yaw(ep, jp) + .3, 'medium', side=28)
        G.acrowd(b, [qp(x, 0, z) for x, z in ((3.6, 6.4), (-2.0, 5.5), (4.8, 8.6), (2.4, 4.8))], T_, jp, 'happy', laugh=.5, seed=6, cam=cam)
        return dict(dyn=b, cam=cam, env=CFG['day'], tone='day', nocap=True, label=('EMMA', t0 + .1), bubbles=[(text, t0 + .15, t0 + dur + .1, head_top(o, .6), 'r')])
    return f
@beat
def listen_close(t0):
    """Jake presses his ear on the symbol and hears it; sound rings pulse out"""
    def f(T_, u, d):
        b = B(); sym(b, T_, dark=1., ang=.05); p = qp(-1.8, DAIS_H, -.75)
        o = jake(b, p, math.pi / 2, expr='worried', head=(0, .05, -.38), arms={'r': (-2.0, -.3)}, blink=0. if u > .5 else blink(T_), wrench=False)
        hp = pt(o['head'], (0, .25, 0))
        for i in range(3):
            r = ((T_ * 1.3 + i / 3) % 1.); b.addM(T((hp[0], hp[1], hp[2] - .45)) @ Rm(rotX(math.pi / 2)) @ Sc((.3 + r * 1.8, .02, .3 + r * 1.8)), '#FFE9A0', mesh=CYL, emis=1. - r, fog=.2)
        cam = dict(eye=lerp(qp(1.1, 2.4, .8), qp(.7, 2.35, .55), ease(u / d)), tgt=qp(-1.8, 2.2, -.8), fov=46)
        return dict(dyn=b, cam=cam, env=dict(CFG['day'], amb=.62), tone='day', bloom=.3)
    return f
@beat
def look_up_symbol(t0):
    def f(T_, u, d):
        b = B(); sym(b, T_, dark=1., ang=.05); p = qp(-.9, DAIS_H, 1.4); jake(b, p, math.pi + .7, expr='angry', head=(0, -.3, 0), blink=blink(T_))
        cam = dict(eye=lerp(qp(.9, 1.0, 4.4), qp(.8, .95, 3.9), ease(u / d)), tgt=qp(-.7, 3.4, -.3), fov=64)
        return dict(dyn=b, cam=cam, env=dict(CFG['day'], amb=.62), tone='day', bloom=.25)
    return f
PUSH = [qp(-1.25, DAIS_H, .55), qp(1.25, DAIS_H, .55), qp(-3.0, DAIS_H, 1.1), qp(3.0, DAIS_H, 1.1), qp(-.2, DAIS_H, 1.5), qp(-4.2, DAIS_H, 2.0), qp(4.2, DAIS_H, 2.0),
        qp(-2.2, DAIS_H, 2.3), qp(2.2, DAIS_H, 2.3), qp(-1.0, DAIS_H, 3.0), qp(1.0, DAIS_H, 3.1), qp(0., DAIS_H, 3.9)]
def pushers(b, T_, n, strain=1., arrive=()):
    """Jake + n helpers pushing the symbol (Emma, Boone, Dana first, then the town); arrive = arrival times for each helper"""
    out = []; who = [(jake, {}), (emma, {}), (G.boone, {}), (G.dana, {})]
    for i in range(min(n, len(PUSH))):
        a = arrive[i] if i < len(arrive) else -9.; k = ease((T_ - a) / .45); p0 = PUSH[i]; ps = (p0[0] + (2.5 if p0[0] >= 0 else -2.5) * (1 - k), p0[1], p0[2] + 3. * (1 - k))
        fn = who[i][0] if i < 4 else (lambda b_, p_, y_, **kw: G.extra(b_, p_, y_, i, **kw))
        arms = {'l': (-1.75, .12), 'r': (-1.75, -.12)} if k > .9 else None
        o = fn(b, ps, math.pi if k > .9 else to_yaw(ps, p0), walk=wp(T_ * 2) if k < .95 else 0., expr='angry' if k > .9 else 'worried', lean=.18 * strain * (k > .9),
               arms=arms, head=(.55 if p0[0] > 0 else -.55, -.1, 0) if k > .9 else (0, 0, 0), blink=blink(T_, i))
        out.append(o)
    return out
@beat
def push_alone(t0, cue=None):
    def f(T_, u, d):
        b = B(); sym(b, T_, dark=1., ang=.05 + .01 * math.sin(T_ * 30)); pushers(b, T_, 1)
        cam = dict(eye=qp(3.6, 1.9, 3.4), tgt=qp(-1.0, 1.7, -.2), fov=52)
        return dict(dyn=b, cam=cam, env=dict(CFG['day'], amb=.62), tone='day', sweat=(qp(-1.0, DAIS_H + 2.3, .6), R(cue, t0 + 1.)), shake=(R(cue, t0 + 1.), .4, 3))
    return f
@beat
def town_joins(t0, cues=(), wide=False):
    """the crowd joins Jake one by one (cues = arrival times); wide=True: the whole town packs around the symbol"""
    def f(T_, u, d):
        b = B(); sym(b, T_, dark=1., ang=.05 + .004 * math.sin(T_ * 30))
        arr = [-9.] + [R(c) for c in cues]
        if wide:
            pushers(b, T_, 12, arrive=[-9.] * 4 + [t0 + .05 * i for i in range(8)])
            cam = dict(eye=lerp(qp(3.6, 4.4, 17), qp(4.6, 5.2, 22), ease(u / d)), tgt=qp(0, 3.2, 0), fov=60)
            G.acrowd(b, FLOOR, T_, qp(0, 1.5, 0), 'angry', seed=3, cam=cam, push=1., cull=4.)
        else:
            pushers(b, T_, len(arr), arrive=arr)
            cam = dict(eye=lerp(qp(4.4, 2.2, 4.6), qp(5.6, 2.8, 6.6), ease(u / d)), tgt=qp(-.6, 1.8, .4), fov=54)
        return dict(dyn=b, cam=cam, env=dict(CFG['day'], amb=.66), tone='day', puffs=[((PUSH[i][0], PUSH[i][1] + .2, PUSH[i][2]), arr[i] + .45, .7) for i in range(1, len(arr))])
    return f
@beat
def hands_close(t0):
    def f(T_, u, d):
        b = B(); sym(b, T_, dark=1., ang=.05 + .006 * math.sin(T_ * 30)); pushers(b, T_, 12)
        cam = dict(eye=lerp(qp(7.4, 1.9, -.95), qp(6.8, 1.85, -.95), ease(u / d)), tgt=qp(-.5, 1.6, .5), fov=40)
        return dict(dyn=b, cam=cam, env=dict(CFG['day'], amb=.66), tone='day', shake=(t0, d, 2))
    return f
@beat
def symbol_turns(t0, cue=None):
    """THE BIG MOMENT: the symbol turns, light bursts, the crowd cheers"""
    def f(T_, u, d):
        c = R(cue, t0 + 1.); k = ease((T_ - c + .6) / 1.2); g_ = ease((T_ - c) / .3) * (1 - .4 * ease((T_ - c - 1.) / 1.))
        b = B(); sym(b, T_, dark=1. - k, ang=.05 + 1.2 * k + max(0., T_ - c) * .6, glow=g_)
        pushers(b, T_, 12, strain=1. - k)
        cam = dict(eye=lerp(qp(0, 2.4, 13), qp(0, 1.6, 10.5), ease(u / d)), tgt=qp(0, 5.0, -1.5), fov=62)
        G.acrowd(b, SOUTH + ROPE_W + ROPE_E, T_, CFG['symbol_top'](), 'happy' if T_ > c else 'angry', jump=1. if T_ > c else 0., seed=5, cam=cam, cull=3.5)
        rg = np.random.default_rng(int(T_ * 8))
        if T_ > c:
            for i in range(26): b.add(qp(rg.uniform(-7, 7), 10 - ((T_ - c) * 4 + i * .6) % 10, rg.uniform(-2, 10)), (.15, .15, .03), ['#F2C94C', '#FFFFFF', '#E53935'][i % 3], emis=.4)
        return dict(dyn=b, cam=cam, env=dict(CFG['day'], lights=[(CFG['symbol_top'](), 20., prgb(2. * g_))]), tone='pop', bloom=.3 + .3 * g_, flash=c, shake=(c, 1.2, 10), lines=(c, c + .8))
    return f
@beat
def town_rises(t0, cue=None):
    """the sunk houses spring back out of the ground, every lamp pops on, the crowd jumps"""
    def f(T_, u, d):
        b = B(); k = 1 - eob(u / 1.0); lc = R(cue, t0 + 1.); sym(b, T_, glow=.4)
        for i, (x, zz, col) in enumerate(SINK):
            p = qp(x, 0, zz); G.sink_house(b, p[0], p[2], max(0., 1.8 * k * (1 + .25 * i)), 0., col, yaw=math.pi / 2)
        L = []
        for i, xx in enumerate((-3., 6., -11.)):
            on = T_ > lc + i * .1; p = qp(xx, 0, 22.5); b.add((p[0], 2.2, p[2]), (.14, 4.4, .14), '#2B2F38', mesh=CYL)
            b.add((p[0], 4.5, p[2]), (.5, .5, .5), '#FFF3B0' if on else '#5A5A60', mesh=SPH, emis=1. if on else 0.)
            if on: L.append(((p[0], 4.4, p[2]), 8., (1.4, 1.2, .7))); P.burst(b, (p[0], 4.5, p[2]), T_, lc + i * .1, '#FFF3B0', n=8, r=1., size=.12)
        G.acrowd(b, [qp(x, 0, z) for x, z in ((-4., 18.), (2.6, 17.5), (-1.2, 20.), (5.5, 19.5), (-6.5, 20.5))], T_, qp(1, 2, 27), 'happy', jump=1., seed=5)
        cam = dict(eye=lerp(qp(-.5, 2.6, 9.5), qp(-.3, 3.3, 10.5), ease(u / d)), tgt=qp(1.5, 3.0, 26.), fov=62)
        return dict(dyn=b, cam=cam, env=dict(CFG['day'], lights=L), tone='pop', bloom=.35, shake=(t0, .6, 7), lines=(t0, t0 + .5))
    return f
@beat
def lever_falls(t0, cue=None):
    def f(T_, u, d):
        b = B(); sym(b, T_, glow=.3); c = R(cue, t0 + 1.); G.lever(b, G.LEVER, pull=1., off=max(0., T_ - c))
        lp = qp(G.LEVER[0] - Q[0] - .7, DAIS_H, G.LEVER[2] - Q[2] + .2)
        o = G.rex(b, lp, .5, expr='shock' if T_ > c else 'worried', arms={'l': (-1.4, -.2)}, blink=0.)
        cam = cam_on(lp, .5, 'full', side=-40, dist=4.2)
        return dict(dyn=b, cam=cam, env=CFG['day'], tone='pop', punch=(c + .1, 1.07, (540, 800)), puffs=[((G.LEVER[0] + .6, .2, G.LEVER[2] + .5), c + .45, .8)])
    return f
@beat
def key_gift(t0):
    def f(T_, u, d):
        b = B(); sym(b, T_, glow=.15); jp = JT; ep = qp(1.3, DAIS_H, 3.0)
        o = jake(b, jp, .35, expr='smile', arms={'r': (-1.3 - 1.2 * ease((u - 1.2) / .4), .15)} if u > 1.2 else None, blink=blink(T_))
        eo_ = emma(b, ep, to_yaw(ep, jp), expr='happy', arms={'r': (-1.4, .2)} if u < 1.2 else None, blink=blink(T_, 3))
        if u < 1.2: G.key(b, T(pt(eo_['r'])) @ T((0, .1, 0)), 1.6, 1.)
        else: G.hand_key(b, o, 'r', .3 * math.sin(T_ * 4), glow=1.)
        cam = cam_two(jp, ep, 'medium', side=38.)
        G.acrowd(b, FLOOR[:14] + HOOKC[4:], T_, jp, 'happy', jump=1., seed=2, cam=cam, cull=3.)
        return dict(dyn=b, cam=cam, env=CFG['day'], tone='pop', bloom=.25)
    return f
@beat
def like_shot(t0, cue=None):
    """the like-bait beat: hero smiling with his reward + popping LIKE sticker beside the caption"""
    def f(T_, u, d):
        b = B(); sym(b, T_, glow=.1); o = jake(b, JT, .1, expr='smile', arms={'r': (-2.5, .15)}, head=bob(T_), blink=blink(T_), wrench=False)
        G.hand_key(b, o, 'r', .3 * math.sin(T_ * 4), glow=1.); sparks(b, pt(o['r'], (0, -1.4, 0)), T_, '#FFE08A', 10, .4, 1.6)
        cam = cam_on(JT, .1, 'medium', side=-10); G.acrowd(b, SOUTH[:6], T_, JT, 'happy', jump=.6, seed=5, cam=cam)
        return dict(dyn=b, cam=cam, env=CFG['day'], tone='pop', bloom=.25, like=R(cue, t0 + .3))
    return f
@beat
def mentor_cave(t0):
    def f(T_, u, d):
        b = B(); x, y, z = CAVE; jp = (x - .8, 0, z + 1.5); np_ = (x + .9, 0, z + 1.1)
        jake(b, jp, to_yaw(jp, np_) - .6, expr='neutral', blink=blink(T_)); o = G.nell(b, np_, to_yaw(np_, jp) - .5, expr='worried', arms={'r': (-1.0, -.1)}, blink=blink(T_, 2))
        b.add(pt(o['r'], (0, -.1, 0)), (.3, .3, .3), '#FFB65A', mesh=SPH, emis=1.)
        cam = dict(eye=lerp((x + .3, 2.3, z + 5.4), (x + .2, 2.25, z + 4.7), ease(u / d)), tgt=(x, 1.95, z + 1.2), fov=52)
        return dict(dyn=b, cam=cam, env=dict(cave_env([(pt(o['r']), 7., (1.6, 1.0, .5))]), amb=.6), tone='lamp', bloom=.4)
    return f
@beat
def name_wall(t0, hi=None, push=False):
    """the in-world wall of names; push=True pushes in and lights one name on the cue"""
    def f(T_, u, d):
        b = B(); x, y, z = CAVE; hc = R(hi, t0 + 9.) if hi is not None else 1e9
        if push:
            tp = G.name_point('REX GLEAM'); cam = dict(eye=lerp((x + .3, 3.2, z - 1.2), (tp[0] + .2, tp[1], z - 3.9), eo(u / d)), tgt=(tp[0], tp[1] - .1, z - 6), fov=50)
        else: cam = dict(eye=lerp((x + 1.2, 2.6, z + 4.4), (x + .9, 2.7, z + 3.2), ease(u / d)), tgt=(x, 2.5, z - 6), fov=56)
        env = dict(cave_env([((x, 4.2, z - 3.5), 9., (1.5, 1.1, .6))]), amb=.62)
        return dict(dyn=b, cam=cam, env=env, tone='lamp', bloom=.4 if T_ < hc else .7, decals=[G.names_decal(1. if T_ >= hc else 0.)], flash=hc if hi is not None else None, shake=(hc, .35, 6) if hi is not None else None)
    return f
@beat
def whip_eyes(t0, place='cave'):
    """fast whip-in to an extreme close-up of Jake's shocked eyes (the reveal)"""
    def f(T_, u, d):
        b = B(); x, y, z = CAVE; jp = (x - .5, 0, z + 1.4); o = jake(b, jp, 0., expr='shock', blink=0., wrench=False)
        hd = o['head']; e = pt(hd, (0, .25, .26)); k = eo(u / .35)
        cam = dict(eye=lerp((e[0] + .4, e[1] + .1, e[2] + 2.6), (e[0], e[1], e[2] + .95), k), tgt=e, fov=46)
        return dict(dyn=b, cam=cam, env=dict(cave_env([((x, 3, z + 3), 6., (1.4, 1.0, .6))]), amb=.6), tone='lamp', bloom=.3, lines=(t0, t0 + .35), shake=(t0 + .3, .3, 8), nocap=False)
    return f
@beat
def flash_mentor(t0):
    """blue flashback: the antagonist when he was young, doing the hero's lowest job, laughed at"""
    def f(T_, u, d):
        b = B(); env = tun_env(b, amb=1.9); env['lights'] = env['lights'] + [((DQ[0] - 1.0, 3.0, DQ[2] + 3.5), 8., (1.6, 1.4, 1.2))]; x, y, z = DQ; G.tunnel_gears(b, T_)
        p = (x - 2.0, 0., z + 1.2); o = A.person(b, p, -math.pi / 2 - .3, 'rexy', expr='sad', arms={'r': (-1.5, .1)}, head=(0, .15, 0), blink=blink(T_))
        G.oil_can(b, T(pt(o['r'])) @ Rm(rotZ(-.6)))
        for (xx, s) in ((.6, 1.4), (1.8, .2)):
            q = (x + xx, 0., z + 2.6 + s); G.extra(b, q, to_yaw(q, p), int(s * 3), expr='happy', mouth=.5 + .3 * math.sin(T_ * 12), arms={'r': (-1.5, .1)}, head=(0, -.08 * abs(math.sin(T_ * 9)), 0))
        cam = cam_on(p, -math.pi / 2 - .3, 'full', side=-45); cam = mv(cam, cam['eye'], lerp(cam['eye'], cam['tgt'], .12), u, d)
        return dict(dyn=b, cam=cam, env=env, tone='night', fx='blue', bloom=.3)
    return f
@beat
def fourth_wall(t0, cue=None):
    """the final reveal, rhyming the hook: same plaza at noon, keys raised; the antagonist pulls off a glove (oily hand) and stares into the lens"""
    def f(T_, u, d):
        b = B(); sym(b, T_); c = R(cue, t0 + .3); k = ease((T_ - c) / .45)
        o = G.rex(b, JT, 0., gloves=True, oil_cuff=False, expr='angry' if T_ > c + .3 else 'neutral', arms={'r': (-2.1, -.35), 'l': (-1.0 - 1.0 * (1 - k), .35 * (1 - k))}, head=(0, .05, 0), blink=0.)
        hp = pt(o['r']); b.add(hp, (.21, .21, .21), G.OIL if T_ > c + .2 else '#F2C94C', mesh=SPH)
        if k > 0 and k < 1: b.add(lerp(hp, pt(o['l']), k), (.24, .17, .17), '#F2C94C', mesh=RBOX, emis=.2)
        if T_ > c + .2: G.drip(b, (hp[0], hp[1] - .12, hp[2]), T_)
        c1 = cam_on(JT, 0., 'full', side=6); cam = mv(c1, c1['eye'], lerp(c1['eye'], c1['tgt'], .3), u, d)
        G.acrowd(b, HOOKC + FLOOR, T_, JT, 'neutral', seed=5, cam=cam, keys=1., key_up=1., turn=.6 * math.sin(T_ * 3), cull=2.2)
        return dict(dyn=b, cam=cam, env=dict(CFG['day'], amb=.7), tone='pop', bloom=.2, punch=(c + .35, 1.08, (540, 640)), shake=(c + .3, .25, 4))
    return f
@beat
def comment_card(t0, words=(), tail='TELL ME IN THE COMMENTS'):
    """the comment-bait question in big bold text on black, popping in word by word on the narration (2D, no captions)"""
    def f(T_, u, d): return dict(flat=lambda T_, u, d: np.zeros((H, W, 3), np.uint8), tone='night', nocap=True, comment=(words, tail))
    return f
@beat
def outro(t0):
    def f(T_, u, d):
        o = story.outro_scene(T_, u, d); return o
    return f
A.LOOKS['rexy'] = dict(skin='#F0C8A0', hair='#2B2420', hs='messy', top='#6E6A60', top2='#000000', tpat=None, pants='#3A3A40', ppat=None, sleeves='long')

# ---------------------------------------------------------------- 2D extras drawn after the engine frame (like sticker, comment card)
@lru_cache(maxsize=4)
def _like_img():
    S4 = 3; w, h = 420, 190; im = Image.new('RGBA', (w * S4, h * S4), (0, 0, 0, 0)); d = ImageDraw.Draw(im); k = S4
    d.rounded_rectangle([8 * k, 12 * k, (w - 4) * k, (h - 4) * k], 80 * k, fill=(0, 0, 0, 110))
    d.rounded_rectangle([0, 0, (w - 12) * k, (h - 16) * k], 80 * k, fill=(255, 255, 255, 255), outline=(22, 24, 58, 255), width=8 * k)
    bl = (32, 120, 255, 255); d.rounded_rectangle([40 * k, 80 * k, 70 * k, 150 * k], 8 * k, fill=bl)        # thumbs-up
    d.rounded_rectangle([76 * k, 74 * k, 150 * k, 152 * k], 20 * k, fill=bl); d.polygon([(84 * k, 78 * k), (104 * k, 24 * k), (124 * k, 30 * k), (118 * k, 80 * k)], fill=bl)
    f = ImageFont.truetype(FD + 'InterDisplay-Black.otf', 92 * k); d.text((280 * k, 88 * k), 'LIKE', font=f, fill=(22, 24, 58, 255), anchor='mm')
    return pil2np(im.resize((w, h), Image.LANCZOS))
@lru_cache(maxsize=64)
def _cword(t, sz, yel):
    f = ImageFont.truetype(FD + 'InterDisplay-Black.otf', sz); sw = max(8, sz // 10); bb = f.getbbox(t, stroke_width=sw)
    im = Image.new('RGBA', (bb[2] - bb[0] + 40, bb[3] - bb[1] + 40), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.text((20 - bb[0], 20 - bb[1]), t, font=f, fill=((255, 214, 64) if yel else (255, 255, 255)) + (255,), stroke_width=sw, stroke_fill=(22, 24, 58, 255)); return pil2np(im)
def draw_comment(fr, T_, words, tail):
    """words: [(text, t, line, yellow)] laid out centred per line; tail line pops at the end"""
    lines = {}
    for wd in words: lines.setdefault(wd[2], []).append(wd)
    ny = len(lines); y0 = 960 - (ny - 1) * 95 - 80
    for li, (ln, ws) in enumerate(sorted(lines.items())):
        ims = [_cword(w[0], 150, w[3]) for w in ws]; tw = sum(i.shape[1] for i in ims) - 30 * (len(ims) - 1); sc = min(1., 1000 / tw); x = 540 - tw * sc / 2
        for w, im in zip(ws, ims):
            if T_ >= w[1] - .05:
                s_ = sc * (.4 + .6 * eob((T_ - w[1] + .05) / .18)); blit(fr, cv2.resize(im, None, fx=s_, fy=s_, interpolation=cv2.INTER_LINEAR), x + im.shape[1] * sc / 2, y0 + li * 190, clamp((T_ - w[1] + .05) / .06))
            x += (im.shape[1] - 30) * sc
    if tail and T_ >= tail[1]:
        im = _cword(tail[0], 74, True); s_ = .5 + .5 * eob((T_ - tail[1]) / .2); blit(fr, cv2.resize(im, None, fx=s_, fy=s_, interpolation=cv2.INTER_LINEAR), 540, y0 + ny * 190 + 60, clamp((T_ - tail[1]) / .06))
_frame0 = story.frame
def frame2(e, s, T_, i):
    fr = _frame0(e, s, T_, i); o = EX['last'] or {}
    if o.get('like') is not None and 0 <= T_ - o['like'] < 1.7:
        u = T_ - o['like']; s_ = (.4 + .6 * eob(u / .2)) * (1 + .06 * math.sin(u * 14) * math.exp(-u * 3)); a_ = clamp(u / .06) * clamp((1.7 - u) / .2)
        blit(fr, cv2.resize(_like_img(), None, fx=s_, fy=s_, interpolation=cv2.INTER_LINEAR), 780, 1500, a_)
    if o.get('comment'): draw_comment(fr, T_, *o['comment'])
    return fr
story.frame = frame2
def SUB_TEXT(a='SUB', b='FOR MORE!'):
    """outro words (owner, 13 Dec: 'SUB FOR MORE', no outro voice)"""
    src = story.outro_overlay
    def ov(fr, u):
        for txt, sz, col, t0_, cy in ((a, 190, (255, 255, 255), .08, 320), (b, 150, (255, 214, 64), .28, 520)):
            if u < t0_: continue
            s_ = .45 + .55 * eob((u - t0_) / .22); s_ *= 1 + .02 * math.sin(u * 6 + cy)
            blit(fr, cv2.resize(story.outro_word(txt, sz, col), None, fx=s_, fy=s_, interpolation=cv2.INTER_LINEAR), 540, cy, clamp((u - t0_) / .06))
        if u > .6: blit(fr, story.outro_word('@BlockvilleTales.stories', 52, (255, 255, 255)), 540, 660, clamp((u - .6) / .15))
        fr2 = fr.copy(); src(fr2, u)            # button, bell, hand, confetti from the stock overlay (its words are drawn over a copy, then masked)
        m = np.zeros(fr.shape[:2], bool); m[1150:, :] = True; fr[m] = fr2[m]
    story.outro_overlay = ov; story.OUTRO_VOICE[:] = []

# ---------------------------------------------------------------- build
def build(plan):
    """plan: [(name, start_ref, beat_name, kwargs)]; registers one engine shot per line (start refs resolved here)"""
    for name, st, bt, kw in plan:
        t0 = R(st)
        if bt not in BEATS: raise KeyError(f'unknown beat {bt}; add it to zth.py')
        fn = BEATS[bt](t0, **kw)
        def wrap(T_, u, d, fn=fn):
            o = {k_: v_ for k_, v_ in fn(T_, u, d).items() if v_ is not None}; EX['last'] = o; return o
        shot(name, t0)(wrap)
def measure(plan):
    """rough composition numbers from the plan (for the MEASURED VIRAL RULES check)"""
    multi = {'hook', 'world_aerial', 'crowd_tags', 'rich_poor', 'street_life', 'outcast_place', 'walk_up', 'touch', 'rival_taunt', 'crowd_laugh', 'night_talk',
             'statue', 'lantern', 'emma_shock', 'trial_wide', 'stands_gold', 'faceoff', 'rival_charge', 'attack', 'barrage', 'lightning', 'emma_bubble',
             'symbol_explode', 'tags_vanish', 'flashback_wide', 'flashback_close', 'hero_rise'}
    close = {'verdict', 'glow', 'angry_close', 'realize', 'rival_tag_gone', 'creature_eyes'}
    place = {'night_talk': 'outcast', 'angry_close': 'outcast', 'flicker_wide': 'outcast', 'statue': 'outcast', 'lantern': 'outcast', 'emma_shock': 'outcast',
             'outcast_place': 'outcast', 'street_life': 'street', 'creature_reveal': 'cave', 'creature_close': 'cave', 'creature_eyes': 'cave'}
    multi |= {'aerial_swoop', 'rule_example', 'keys_click', 'no_key', 'mentor_intro', 'mentor_bubble', 'leader_arrive', 'leader_bubble', 'screen_speaks', 'crowd_cheer',
              'key_toss', 'world_breaking', 'run_to_square', 'sister_bubble', 'town_joins', 'hands_close', 'symbol_turns', 'town_rises', 'key_gift', 'like_shot',
              'mentor_cave', 'flash_mentor', 'fourth_wall', 'lever_falls'}
    close |= {'insert_object', 'leader_smile', 'listen_close', 'whip_eyes', 'look_up_symbol'}
    place.update({b: 'outcast' for b in ('tunnel_work', 'mentor_intro', 'mentor_bubble', 'flash_mentor')})
    place.update({b: 'street' for b in ('rule_example', 'world_breaking', 'town_rises')}); place.update({b: 'cave' for b in ('mentor_cave', 'name_wall', 'whip_eyes')})
    multi |= {'counter_hook', 'crowd_wide', 'rule_tag', 'trip_fall', 'rival_selfie', 'rival_mock', 'two_counters', 'mentor_sign', 'street_stare', 'rival_rage',
              'screen_flip', 'emma_point', 'town_turns', 'hero_smile', 'rival_drop', 'like_hero'}
    close |= {'counter_close', 'whip_in', 'hero_smile', 'crow_stare', 'fourth_wall2'}
    place.update({'mentor_sign': 'outcast', 'room_night': 'room', 'bino_up': 'room', 'crow_stare': 'room', 'room_worry': 'room', 'counter_close': 'plaza',
                  'two_counters': 'street', 'street_stare': 'street', 'rival_rage': 'street', 'splash_gag': 'street', 'pov': 'street'})
    multi |= {'lv_hook', 'rival_wave', 'bus_bubble', 'dome_crack', 'flood_jet', 'rival_front', 'rival_flies', 'crowd_flee', 'hero_step', 'hero_blow',
              'bubble_grow', 'bubble_seal', 'rank_flip', 'point_laugh', 'cold_open'}
    close |= {'tiny_bubble', 'breath_close', 'whip_hero', 'lev_eyes', 'rival_stare', 'practice_close'}
    place.update({'practice': 'outcast', 'bus_bubble': 'street', 'trench_wide': 'cave', 'lev_eyes': 'cave', 'lev_blow': 'cave', 'rule_tag': 'street'})
    plan = [(p[0], p[1], 'practice_close' if p[2] == 'practice' and p[3].get('mode') == 'close' else p[2], p[3]) for p in plan]
    place['practice_close'] = 'outcast'
    multi |= {'street_mock', 'bot_hook', 'bot_example', 'rival_robot', 'goliath_tower', 'forge_roar', 'scrap_day', 'rust_reveal', 'rust_fix', 'parade_wide', 'knox_ride',
              'goliath_smash', 'robots_fall', 'knox_falls', 'bot_flee', 'rust_arrive', 'rust_catch', 'rust_punch', 'bot_flip', 'crowd_turns', 'emma_cheer',
              'yard_night', 'yard_ring', 'rider_close', 'hero_alone'}
    close |= {'rust_scary', 'goliath_rogue', 'knox_stare', 'yard_whip', 'bot_close', 'rider_close'}
    place.update({b: 'outcast' for b in ('rust_reveal', 'rust_scary', 'rust_fix', 'scrap_day', 'yard_night', 'yard_wake', 'yard_whip', 'yard_ring')}); place['bot_example'] = 'street'; place['street_mock'] = 'street'
    multi |= globals().get('XMULTI', set()); close |= globals().get('XCLOSE', set()); place.update(globals().get('XPLACE', {}))
    bs = [p[2] for p in plan if p[2] not in ('black', 'comment_card', 'outro')]; n = len(bs)
    print(f'shots {n}  2+ people {sum(b in multi for b in bs) / n:.0%}  close-ups {sum(b in close for b in bs) / n:.0%}  places {len({place.get(b, "plaza") for b in bs})}')

# =============================================================== WATCHERS (14 Dec 2026, 'Nobody Watching'): E4 investigation / P6 broken counter
# World props from props_nv.py (Neonvale: eye counters over every head, the Eye Tower, Jake's bedroom, Rocco, Miss Ida...).
# Counter decals replace rank tags: htag() now draws CFG['tag_fn'] (NV.etag) when set. 2D POV overlays: shot key pov='bino'|'window'.
import props_nv as NV
def htag(cam, o, t, h=.5, k=1., up=.8):
    if not t: return None
    fn = CFG.get('tag_fn') or tag
    return fn(cam, head_top(o, up), t[0], t[1], h, k)
def crowd_counters(cam, spots, behind=None, seed=0, h=.42, k=1.):
    """counters over crowd heads; behind=(point, margin): only people farther from the camera than point (never over the hero's face)"""
    sp = spots
    if behind is not None:
        dmin = math.dist(behind[0], cam['eye']) + behind[1]; sp = [p for p in spots if math.dist(p, cam['eye']) > dmin]
    return (CFG.get('crowd_tags_fn') or NV.etags_for)(cam, sp, k, seed, h=h)
def nroom(k=1., extra=()): return NV.room_env(dict(CFG['night'], shc=NV.ROOM), k, extra)
RM = NV.ROOM
JH = qp(0, 0, 12.6)                      # hook spot: Jake on the red carpet, the crowd all around him
HOOKR = [qp(x, 0, z) for x, z in ((-1.5, 11.6), (1.6, 11.4), (-2.6, 13.4), (2.7, 13.2), (-.9, 9.8), (1.0, 9.6), (-3.4, 10.4), (3.5, 10.2), (-2.0, 8.2),
         (2.2, 8.0), (-4.4, 12.2), (4.5, 12.0), (0.1, 7.6), (-4.8, 8.6), (4.9, 8.4), (-1.2, 6.2), (1.5, 6.0), (-3.4, 6.6), (3.6, 6.4))]
JB = (RM[0] - .9, 0., RM[2] + .3)          # Jake standing in his room
@beat
def counter_hook(t0, title=None, cue=None):
    """HOOK (P6): Jake in the middle of the crowd, everyone's eye counter glowing, his is a closed red 0 from frame 0; quick pull back"""
    def f(T_, u, d):
        b = B(); sym(b, T_); o = jake(b, JH, 0., expr='sad', head=(0, .1, 0), blink=blink(T_))
        cam = cam_on(JH, 0., 'medium', side=8, dist=3.4); cam = mv(cam, cam['eye'], lerp(cam['tgt'], cam['eye'], 1.5), u, min(d, 1.6))
        G.acrowd(b, HOOKR, T_, CFG['symbol_top'](), 'happy', seed=5, cam=cam, cull=2.0)
        hx, hy_ = story.project(cam, head_top(o, .7)); sp = []
        for p in HOOKR:
            if math.dist(p, cam['eye']) < math.dist(JH, cam['eye']) + .6: continue
            x_, y_ = story.project(cam, (p[0], p[1] + 2.75, p[2]))
            if abs(x_ - hx) > 330 or abs(y_ - hy_) > 170: sp.append(p)
        L = NV.etags_for(cam, sp, 1., 3, h=.36) + [htag(cam, o, CFG['hero_tag'], .42, 1., .7)]
        return dict(dyn=b, cam=cam, env=CFG['day'], tone='pop', bloom=.3, decals=kz(L), title=(title or CFG['title'], .05, 2.7, 300))
    return f
@beat
def rule_tag(t0, kind='barber', txt='14', cue=None, label=None):
    """the rule on one everyday archetype (barber / bus / pogo), the person's counter pops on the cue; the watchers around look at them"""
    def f(T_, u, d):
        b = B(); c = R(cue, t0 + .4); L = []; ex = []
        if kind == 'barber':
            bp = (-5.4, .16, -20.); G.barber(b, (-5.3, .16, -18.4), math.pi / 2, T_)
            o = G.boone(b, bp, math.pi / 2 - .4, expr='happy', arms={'l': (-1.1, -.2)}, blink=blink(T_))
            hp = pt(o['l']); b.addM(T(hp) @ Rm(rotZ(.4 + .4 * math.sin(T_ * 22))) @ Sc((.04, .3, .02)), '#C9CCD4'); b.addM(T(hp) @ Rm(rotZ(-.4)) @ Sc((.04, .3, .02)), '#C9CCD4')
            cu = A.person(b, (-5.3, .16 + .6 - .8, -18.4), math.pi / 2, 'c2', sit=1., expr='happy', head=(.4, .1, 0), blink=blink(T_, 2))
            b.addM(cu['root'] @ T((0, A.LEG + .45, .05)) @ Sc((.95, .9, .7)), '#F4F1EA', mesh=RBOX)
            sp = [(-6.4, .16, -16.2), (-6.6, .16, -22.6), (-4.0, .16, -15.6)]
            G.acrowd(b, sp, T_, pt(o['l']), 'happy', seed=2)
            cam = cam_on(bp, math.pi / 2, 'full', side=-30); cam = mv(cam, cam['eye'], lerp(cam['eye'], cam['tgt'], .1), u, d)
            lab = label or 'MR. BOONE'
        elif kind == 'bus':
            G.bus(b, (1.4, 0., -36.), 0., 0., T_); dp = (1.0, 0., -30.6)
            o = G.dana(b, dp, .15, expr='happy', arms={'r': (-2.4, .15)}, blink=blink(T_))
            sp = [(-.8, 0., -31.8), (3.2, 0., -31.6), (-6., .16, -29.), (6.1, .16, -27.5), (-5.8, .16, -33.5)]
            G.acrowd(b, sp, T_, pt(o['head']), 'happy', seed=3)
            cam = cam_on(dp, .15, 'full', side=10, dist=6.); cam = mv(cam, cam['eye'], lerp(cam['eye'], cam['tgt'], .1), u, d)
            lab = label or 'DANA'
        else:   # pogo: Grandma Rosa bouncing in the plaza, a ring of people filming her
            gp = qp(-1.5, 0, 12.5); h_ = abs(math.sin(T_ * 5.5)) * .9; NV.pogo(b, gp, h_, .1 * math.sin(T_ * 2.75))
            o = A.person(b, (gp[0], gp[1] + h_ + .35, gp[2]), .4, 'gran', expr='happy', arms={'l': (-2.6, .5), 'r': (-1.5, -.1)}, head=bob(T_), blink=blink(T_))
            sp = [qp(x, 0, z) for x, z in ((-4.2, 11.0), (1.2, 10.6), (-4.4, 14.6), (2.0, 14.4), (-5.6, 12.6), (2.8, 12.4), (-1.5, 9.6))]
            G.acrowd(b, sp, T_, (gp[0], 1.6, gp[2]), 'happy', jump=.4, seed=4)
            cam = dict(eye=lerp(qp(-1.0, 2.6, 19.4), qp(-1.2, 2.5, 18.2), ease(u / d)), tgt=(gp[0], 2.0, gp[2]), fov=54)
            lab = label or 'GRANDMA ROSA'
        if CFG.get('example_fx'): CFG['example_fx'](b, kind, o, T_, c)
        L = [htag(cam, o, (txt, NV.GOLD2 if len(txt) > 3 else NV.CY), .5, pop(T_, c - .05, .3), .75)] + crowd_counters(cam, sp, None, seed=7, h=.36)
        return dict(dyn=b, cam=cam, env=CFG['street'] if kind != 'pogo' else CFG['day'], tone='pop', label=(lab, t0 + .1), decals=kz(L))
    return f
@beat
def trip_fall(t0, cue=None):
    """Jake trips and falls flat on his face in the busy plaza; nobody even looks; his 0 pops (sad)"""
    def f(T_, u, d):
        b = B(); sym(b, T_); c = R(cue, t0 + .3); k = eo((T_ - c) / .35); p = qp(.8, 0, 11.)
        if T_ < c: o = jake(b, (p[0], 0., p[2] - .6 + (T_ - t0) * .8), math.pi * .15, walk=wp(u), expr='neutral', blink=blink(T_))
        else:
            M_ = T((p[0], .32 * (1 - k) + .18, p[2])) @ Rm(rotY(math.pi * .15)) @ Rm(rotX(1.45 * k)) @ T((0, -.18, 0))
            b2 = B(); o = jake(b2, (0, 0, 0), 0., expr='shock' if k < 1 else 'sad', arms={'l': (-2.6, .5), 'r': (-2.6, -.5)}, blink=0.)
            b = B(); sym(b, T_); P._xadd(b, b2, M_)
            o = dict(o, head=M_ @ o['head'], root=M_ @ o['root'])
        sp = [qp(x, 0, z + .5 * math.sin(T_ * .7 + x)) for x, z in ((-2.2, 8.8), (3.2, 9.4), (-3.4, 13.2), (3.8, 13.8), (-.8, 15.4))]
        G.acrowd(b, sp, T_, CFG['symbol_top'](), 'happy', seed=6)
        cam = dict(eye=qp(3.4, 3.0, 15.6), tgt=qp(.7, .6, 11.2), fov=54)
        return dict(dyn=b, cam=cam, env=CFG['day'], tone='pop', shake=(c + .3, .3, 7), puffs=[((p[0], .2, p[2] + .6), c + .3, .8)],
                    decals=kz([htag(cam, o, CFG['hero_tag'], .5, pop(T_, R(('zero', 0)), .3), .6) if T_ > c else None] + crowd_counters(cam, sp, None, seed=2, h=.36)))
    return f
@beat
def rival_selfie(t0, cue=None, txt='90,000'):
    """the antagonist filming himself in the plaza, fans around him; his huge counter pops"""
    def f(T_, u, d):
        b = B(); sym(b, T_); p = qp(-2.4, 0, 8.6)
        o = NV.rocco(b, p, .5, expr='happy', arms={'r': (-2.2, -.35)}, head=(.4, -.1, 0), mouth=.4 + .3 * math.sin(T_ * 11), blink=blink(T_))
        sp = [qp(x, 0, z) for x, z in ((-4.6, 10.6), (-.2, 11.2), (-5.0, 7.0), (.4, 7.4), (-3.0, 12.4))]
        G.acrowd(b, sp, T_, pt(o['head']), 'happy', jump=.5, seed=8)
        cam = cam_on(p, .5, 'medium', side=-20, dist=4.0); cam = mv(cam, cam['eye'], lerp(cam['eye'], cam['tgt'], .12), u, d)
        return dict(dyn=b, cam=cam, env=CFG['day'], tone='pop', bloom=.3, label=(CFG['rival_name'], t0 + .1, 250),
                    decals=kz([htag(cam, o, CFG['rival_tag'], .38, pop(T_, R(cue, t0 + .3) - .05, .3), .7)]))
    return f
@beat
def rival_mock(t0, text='', dur=3.2):
    """the antagonist mocks Jake to his face (speech bubble); fans laugh"""
    def f(T_, u, d):
        b = B(); sym(b, T_); rp = qp(-1.4, 0, 9.4); jp = qp(.6, 0, 9.0)
        o = NV.rocco(b, rp, to_yaw(rp, jp) + .25, expr='happy', arms={'r': (-2.0, -.3)}, mouth=talk(T_, t0 + .1, t0 + dur), blink=blink(T_))
        jo = jake(b, jp, to_yaw(jp, rp), expr='sad', head=(0, .15, 0), blink=blink(T_, 1))
        sp = [qp(x, 0, z) for x, z in ((-3.4, 8.2), (-2.6, 6.8), (2.6, 7.0))]; G.acrowd(b, sp, T_, jp, 'happy', laugh=1., seed=9)
        cam = dict(eye=lerp(qp(-.1, 2.1, 13.6), qp(-.3, 2.05, 12.9), ease(u / d)), tgt=qp(-.4, 1.75, 9.2), fov=50)
        return dict(dyn=b, cam=cam, env=CFG['day'], tone='pop', nocap=True, bubbles=[(text, t0 + .12, t0 + dur + .1, head_top(o, .6), 'r')],
                    decals=kz([htag(cam, jo, CFG['hero_tag'], .4, 1.)]))
    return f
@beat
def two_counters(t0, cue=None, emma_txt='300'):
    """Jake and Emma on the neon street: her 300 vs his 0"""
    def f(T_, u, d):
        b = B(); jp = (2.4, 0., -10.2); ep = (3.9, 0., -9.3)
        jo = jake(b, jp, .25, expr='sad', head=(.3, .15, 0), blink=blink(T_))
        eo_ = emma(b, ep, -1.5, expr='smile', arms={'r': (-1.1, .2)}, mouth=.3 * abs(math.sin(T_ * 6)), blink=blink(T_, 3))
        G.acrowd(b, [(-5.6, .16, -14.), (-6.0, .16, -6.), (3.6, .16, -19.)], T_, ep, 'happy', seed=10)
        cam = dict(eye=lerp((-.6, 2.05, -5.4), (-.3, 2.0, -6.0), ease(u / d)), tgt=(3.2, 1.75, -9.6), fov=50)
        return dict(dyn=b, cam=cam, env=CFG['street'], tone='pop', label=('EMMA', t0 + .1),
                    decals=kz([htag(cam, jo, CFG['hero_tag'], .38, 1.), htag(cam, eo_, (emma_txt, NV.CY), .38, pop(T_, R(cue, t0 + .3)))]))
    return f
IDA_P = (DQ[0] + 2.2, 0., DQ[2] - 2.2)
@beat
def mentor_sign(t0, text=None, dur=4.5, label='MISS IDA', blue=False):
    """the mentor fixing a neon sign in the alley (ladder), her counter says 1; text = her speech bubble"""
    def f(T_, u, d):
        b = B(); env = dq_env(b, 1.2); x, y, z = DQ; NV.ladder(b, (IDA_P[0] + .7, 0, IDA_P[2] - .2), 0.)
        jp = (x - .6, 0., z + .6); o = (CFG.get('mentor_fn') or NV.ida)(b, IDA_P, to_yaw(IDA_P, jp) + .2, expr='smile', arms={'l': (-1.0, .2)}, mouth=talk(T_, t0 + .1, t0 + dur) if text else 0., blink=blink(T_, 2))
        hp = pt(o['l']); b.add(hp, (.12, .12, .12), NV.NEON[1], mesh=SPH, emis=1.); P.burst(b, (hp[0] + .3, hp[1] + .3, hp[2]), T_, t0 + .2 + (int(T_ * 1.5) % 3) * .3, '#FFE14A', n=6, r=.5)
        jo = jake(b, jp, to_yaw(jp, IDA_P), expr='neutral', blink=blink(T_))
        env['lights'] = env['lights'] + [((x + 3.2, 3.3, z - 2.6), 6., (1.4, .5, 1.3))]
        if text: cam = cam_on(IDA_P, to_yaw(IDA_P, jp) + .2, 'medium', side=30)
        else: cam = dict(eye=lerp((x - 1.0, 2.3, z + 5.6), (x - .8, 2.2, z + 4.8), ease(u / d)), tgt=(x + .8, 1.9, z - .8), fov=52)
        L = [htag(cam, o, CFG.get('mentor_tag', ('1', NV.CY)), .36, pop(T_, t0 + .4)), None if text else htag(cam, jo, CFG['hero_tag'], .32, 1.)]
        out = dict(dyn=b, cam=cam, env=dict(env, amb=1.7 if blue else env['amb'], lights=env['lights'] + ([((x, 3.5, z + 3.), 10., (1.8, 1.6, 1.6))] if blue else [])), tone='night', bloom=.35, decals=kz(L), fx='blue' if blue else None)
        if text: out.update(nocap=True, bubbles=[(text, t0 + .12, t0 + dur + .05, head_top(o, .6), 'l')])
        elif label and not blue: out['label'] = (label, t0 + .15)
        return out
    return f
@beat
def room_night(t0, cue=None, a='0', b_='1', mood='sad', k_light=.55, sit=True, col=None):
    """Jake in his bedroom at night; his counter flips a -> b_ on the cue (punch + shake)"""
    def f(T_, u, d):
        b = B(); c = R(cue, t0 + 1.); x, y, z = RM
        p = (x - 1.7, .1, z + .3) if sit else JB
        o = jake(b, p, math.pi / 2 - .2 if sit else .3, sit=1. if sit else 0., expr=('shock' if T_ > c else mood), head=(0, -.1 if T_ > c else .15, 0), blink=0. if T_ > c else blink(T_))
        cam = dict(eye=lerp((x + 1.2, 1.75, z + 2.4), (x + .9, 1.7, z + 2.0), ease(u / d)), tgt=(p[0], 1.35 if sit else 1.6, p[2]), fov=56)
        v = b_ if T_ >= c else a; cc = col or (NV.RED2 if v == '0' else NV.CY if len(v) < 6 else NV.GOLD2)
        tg = htag(cam, o, (v, cc), .28, 1. + .4 * math.exp(-max(0., T_ - c) * 6) * (T_ > c), .62)
        return dict(dyn=b, cam=cam, env=nroom(k_light), tone='night', bloom=.35, decals=kz([tg]), punch=(c, 1.12, (540, 700)), shake=(c, .3, 5))
    return f
@beat
def pov(t0, kind='window', who=None, cue=None):
    """POV shots: window = empty neon street from Jake's window at night (window-frame overlay); bino = round binocular vignette on a suspect"""
    def f(T_, u, d):
        b = B(); L = []
        if kind == 'window':
            cam = dict(eye=lerp((-4.0, 6.2, 14.), (-3.6, 6.0, 12.), ease(u / d)), tgt=(2.0, 1.0, -26.), fov=58)
            return dict(dyn=b, cam=cam, env=dict(CFG['night'], amb=.75), tone='night', bloom=.4, pov='window', nocap=True)
        if who == 'boone':
            bp = (-5.6, .16, -20.); o = G.boone(b, bp, 1.9, expr='happy', head=(0, .45, 0), blink=blink(T_))
            NV.bird(b, (-4.3, .16, -20.5), -1.9, peck=abs(math.sin(T_ * 7)))
            cam = cam_on(bp, 1.9, 'full', side=25, dist=5.5); cam['tgt'] = (cam['tgt'][0], cam['tgt'][1] - .25, cam['tgt'][2])
            L = [htag(cam, o, ('14', NV.CY), .4, 1., .7)]
        else:   # the telescope lady on her balcony-height step, scope aimed at the moon
            lp = (6.0, .16, -24.); mp = (13., 7.5, -40.); yw = to_yaw(lp, mp)
            o = NV.lady(b, lp, yw, expr='happy', head=(0, -.45, 0), arms={'r': (-2.0, -.2), 'l': (-1.9, .2)}, blink=blink(T_))
            NV.telescope(b, (lp[0] + .35 * math.sin(yw), .16, lp[2] + .35 * math.cos(yw)), yw, .55); NV.moon(b, mp, 3.6)
            cam = dict(eye=(3.0, 2.0, -18.8), tgt=(7.2, 3.0, -27.5), fov=50)
            L = [htag(cam, o, ('9', NV.CY), .4, 1., .7)]
        return dict(dyn=b, cam=cam, env=CFG['street'], tone='pop', bloom=.3, decals=kz(L), pov='bino', nocap=True)
    return f
@beat
def bino_up(t0):
    """Jake at his window raising the binoculars (seen from the window side)"""
    def f(T_, u, d):
        b = B(); x, y, z = RM; p = (x + .3, 0., z - 1.75); k = ease(u / .6)
        o = jake(b, p, math.pi + .15, expr='suspicious' if False else 'angry', arms={'l': (-1.2 - 1.1 * k, .35), 'r': (-1.2 - 1.1 * k, -.35)}, blink=0.)
        hd = o['head']; NV.binoculars(b, hd @ T((0, .25, .32 - .25 * (1 - k))))
        cam = dict(eye=(x - 1.5, 2.25, z + 1.5), tgt=(x + .4, 1.55, z - 2.6), fov=52)
        return dict(dyn=b, cam=cam, env=dict(nroom(1.), amb=.95), tone='morning', bloom=.25, decals=kz([htag(cam, o, ('40', NV.CY), .3, 1., .65)]))
    return f
@beat
def crow_stare(t0, cue=None, a='41', b_='1,041', view='side'):
    """staring contest with the crow on the windowsill; the counter jumps on the cue; view='crow' = close on the crow"""
    def f(T_, u, d):
        b = B(); x, y, z = RM; cp = (x + .75, 1.03, z - 2.72); p = (x - .25, 0., z - 2.05); c = R(cue, t0 + 2.)
        o = jake(b, p, to_yaw(p, cp), expr='angry', head=(0, .25, 0), blink=0.)
        NV.bird(b, cp, to_yaw(cp, p), '#1C1C24', 1.25, head=.25 * math.sin(T_ * 3) * (T_ < c - 1.))
        cam = dict(eye=lerp((x + 2.5, 1.9, z + .4), (x + 2.3, 1.85, z + .1), ease(u / d)), tgt=(x + .2, 1.4, z - 2.3), fov=52)
        if view == 'crow': cam = dict(eye=lerp((x - .9, 1.9, z - 1.5), (x - .75, 1.85, z - 1.65), ease(u / d)), tgt=(cp[0], cp[1] + .3, cp[2]), fov=46)
        v = b_ if T_ >= c else a
        return dict(dyn=b, cam=cam, env=dict(nroom(1.), amb=.95), tone='morning', bloom=.25, punch=(c, 1.1, (600, 700)), shake=(c, .25, 5),
                    decals=kz([htag(cam, o, (v, NV.GOLD2 if T_ >= c else NV.CY), .28, 1. + .4 * math.exp(-max(0., T_ - c) * 6) * (T_ > c), .62)] if view != 'crow' else []))
    return f
@beat
def street_stare(t0, cue=None, a=1041, b_=50000):
    """Jake walks the neon street; everyone stops and stares up at his counter, which rolls up"""
    def f(T_, u, d):
        b = B(); p = (-.4, 0., -12. - u * .9); c = R(cue, t0 + .2)
        o = jake(b, p, math.pi, walk=wp(u), expr='worried', head=(0, -.1, 0), blink=blink(T_))
        sp = [(-5.4, .16, -15.), (-4.6, .16, -19.), (5.4, .16, -14.), (4.4, .16, -18.5), (-2.6, 0., -21.), (2.8, 0., -22.)]
        G.acrowd(b, sp, T_, (p[0], 3.4, p[2]), 'shock', seed=11)
        cam = dict(eye=lerp((1.4, 2.4, -4.8), (1.2, 2.3, -6.0), ease(u / d)), tgt=(p[0], 1.9, p[2] - 3.), fov=56)
        v = NV.ticker(T_, c, a, b_, 1.4)
        return dict(dyn=b, cam=cam, env=CFG['street'], tone='pop', decals=kz([htag(cam, o, (v, NV.GOLD2), .5, 1., .75)] + crowd_counters(cam, sp, None, seed=4, h=.34)))
    return f
@beat
def rival_rage(t0, text='', dur=3., at=None):
    """night street: the antagonist sees Jake's counter beat his own and yells (bubble from `at`)"""
    def f(T_, u, d):
        ta = R(at, t0); b = B(); rp = (-1.0, 0., -20.); jp = (1.0, 0., -21.2)
        o = NV.rocco(b, rp, to_yaw(rp, jp) + .2, stick=False, expr='angry', arms={'r': (-1.6, -.2), 'l': (-1.3, .3)}, mouth=talk(T_, ta + .1, ta + dur), blink=0.)
        jo = jake(b, jp, to_yaw(jp, rp), expr='worried', blink=blink(T_))
        cam = cam_two(rp, jp, 'medium', side=25.)
        return dict(dyn=b, cam=cam, env=CFG['night'], tone='night', bloom=.4, nocap=T_ >= ta, bubbles=[(text, ta + .12, ta + dur + .1, head_top(o, .6), 'l')],
                    decals=kz([htag(cam, jo, ('92,410', NV.GOLD2), .38, 1.), htag(cam, o, CFG['rival_tag'], .38, 1.)]), shake=(ta + .3, .4, 4))
    return f
@beat
def splash_gag(t0, cue=None, up=None):
    """something bad happens to Jake (a bus soaks him from a puddle) and his counter jumps up"""
    def f(T_, u, d):
        b = B(); c = R(cue, t0 + .6); bz = -60 + (T_ - c + .6) * 28; G.bus(b, (2.0, 0., bz), 0., 0., T_)
        p = (4.5, .16, -26.); o = jake(b, p, -math.pi / 2, expr='shock' if T_ > c else 'neutral', arms={'l': (-1.6, .4), 'r': (-1.6, -.4)} if T_ > c else None, blink=0.)
        b.add((3.8, .2, -26.), (1.6, .02, 1.1), '#5A6A9A', mesh=CYL, emis=.15); NV.splash(b, (4.0, .2, -26.), T_, c)
        if T_ > c + .1: b.addM(o['root'] @ T((0, 1.3, .05)) @ Sc((.8, 1.2, .5)), '#6FB8FF', mesh=RBOX, emis=.12)
        cam = dict(eye=(7.6, 2.3, -21.5), tgt=(3.8, 1.5, -27.), fov=56)
        uc = R(up, c + .5); v = NV.ticker(T_, uc, 92410, 310000, .9)
        return dict(dyn=b, cam=cam, env=CFG['street'], tone='pop', shake=(c, .4, 7), decals=kz([htag(cam, o, (v, NV.GOLD2), .45, 1., .7)]))
    return f
@beat
def screen_flip(t0, lines=('MOST WATCHED', 'ROCCO VANE'), lines2=None, flip=None, col=(255, 214, 64), col2=(90, 235, 255)):
    """the giant in-world screen in the plaza; glitches and flips to lines2 on the flip cue"""
    def f(T_, u, d):
        b = B(); sym(b, T_); G.screen_frame(b); fc = R(flip, 1e9) if lines2 else 1e9
        sx, sy, sz = G.SCREEN_C; cam = dict(eye=lerp((sx + .5, 3.0, sz + 18.5), (sx + .3, 3.4, sz + 15.5), ease(u / d)), tgt=(sx, sy - 1.6, sz), fov=58)
        sp = ROPE_W + FLOOR[:12]; G.acrowd(b, sp, T_, (sx, sy, sz), 'shock' if T_ > fc else 'happy', jump=0. if T_ > fc - .6 else .4, seed=9, cam=cam)
        fl = fc - .7 <= T_ < fc
        dec = G.screen_decal(lines2 if T_ >= fc else lines, col2 if T_ >= fc else col, scan=(T_ * .6) % 1.)
        if fl and int(T_ * 20) % 2: dec = G.screen_decal(('#$%&!', '??????'), (255, 60, 60), 0.)
        return dict(dyn=b, cam=cam, env=dict(CFG['day'], lights=[((sx, sy, sz + 2), 10., (1.2, 1.0, 1.4))]), tone='pop', bloom=.3, decals=[dec],
                    flash=fc if lines2 else None, shake=(fc, .4, 6) if lines2 else None, glitch=(fc - .7, .7) if lines2 else None)
    return f
@beat
def emma_point(t0, text='', dur=2.4):
    """Emma in the plaza crowd, pointing up at the screen, shouting (bubble)"""
    def f(T_, u, d):
        b = B(); sym(b, T_); ep = qp(-3.6, 0, 9.0); sc = G.SCREEN_C
        o = emma(b, ep, to_yaw(ep, (sc[0], 0, sc[2])) + .9, expr='happy', arms={'l': (-2.5, .3)}, mouth=talk(T_, t0 + .1, t0 + dur), jump=hop(T_, t0 + .2), blink=0.)
        cam = cam_on(ep, to_yaw(ep, (sc[0], 0, sc[2])) + .9, 'medium', side=-10)
        G.acrowd(b, [qp(x, 0, z) for x, z in ((-5.6, 6.8), (-1.4, 6.4), (-6.2, 4.2))], T_, (sc[0], 6, sc[2]), 'shock', seed=12, cam=cam)
        return dict(dyn=b, cam=cam, env=CFG['day'], tone='pop', nocap=True, bubbles=[(text, t0 + .12, t0 + dur + .1, head_top(o, .6), 'r')],
    )
    return f
@beat
def town_turns(t0, cue=None, txt='4,800,000'):
    """THE BIG MOMENT: the whole plaza turns from the screen to Jake; his counter explodes huge and gold; confetti, flash"""
    def f(T_, u, d):
        b = B(); sym(b, T_, glow=1.); c = R(cue, t0 + .5); k = ease((T_ - c) / .7); sc = G.SCREEN_C
        o = jake(b, JT, 0., expr='shock' if T_ < c + 1.2 else 'happy', arms={'l': (-.4 - 2.0 * ease((T_ - c - 1.2) / .4), .4), 'r': (-.4 - 2.0 * ease((T_ - c - 1.2) / .4), -.4)}, blink=blink(T_))
        cam = dict(eye=lerp(qp(1.8, 3.4, -1.8), qp(1.5, 3.1, -1.0), ease(u / d)), tgt=qp(.4, 2.0, 9.), fov=62)
        sp = FLOOR + HOOKC[4:]
        for i, p_ in enumerate(sp):
            if math.dist((p_[0], p_[1] + 2., p_[2]), cam['eye']) < 3.: continue
            kk = ease((T_ - c - (i % 9) * .05) / .5); yw = to_yaw(p_, (sc[0], 0, sc[2])) * (1 - kk) + to_yaw(p_, JT) * kk
            A.person(b, (p_[0], p_[1] + hop(((T_ * 1.3 + i * .37) % 1.2), 0., .25, .4) * kk, p_[2]), yw, G.CLOOKS[(i * 7 + 5) % 8], expr='shock' if kk < 1 else 'happy',
                     arms={'l': (-2.6 + .3 * math.sin(T_ * 8 + i), .4), 'r': (-2.6 + .3 * math.cos(T_ * 8 + i), .4)} if (kk >= 1 and i % 2) else None, blink=blink(T_, i))
        if T_ > c:
            rg = np.random.default_rng(int(T_ * 8))
            for i in range(30): b.add(qp(rg.uniform(-8, 8), 10 - ((T_ - c) * 4 + i * .6) % 10, rg.uniform(-2, 14)), (.15, .15, .03), NV.NEON[i % 5], emis=.6)
        P.burst(b, head_top(o, 1.0), T_, c, '#FFE14A', n=16, r=2.0)
        tg = htag(cam, o, (txt, NV.GOLD2), .26 * (1 + .4 * math.exp(-max(0., T_ - c) * 4)), pop(T_, c - .05, .35), .7)
        return dict(dyn=b, cam=cam, env=dict(CFG['day'], lights=[(head_top(o, 1.), 8., (2.0 * k, 1.7 * k, .6 * k))]), tone='pop', bloom=.35, decals=kz([tg]), flash=c, shake=(c, .8, 9), lines=(c, c + .8))
    return f
@beat
def hero_smile(t0):
    """close: Jake smiling for the first time, sparkles, his gold counter"""
    def f(T_, u, d):
        b = B(); sym(b, T_, glow=1.); o = jake(b, JT, .15, expr='happy', head=bob(T_), blink=blink(T_))
        P.burst(b, head_top(o, .2), T_, t0 + .2, '#FFE14A', n=12, r=1.2); P.burst(b, head_top(o, .2), T_, t0 + 1.0, '#3FF2FF', n=12, r=1.2)
        cam = cam_on(JT, .15, 'close', side=-15); cam = mv(cam, cam['eye'], lerp(cam['eye'], cam['tgt'], .1), u, d)
        G.acrowd(b, SOUTH[:6], T_, JT, 'happy', jump=.8, seed=5, cam=cam)
        return dict(dyn=b, cam=cam, env=CFG['day'], tone='pop', bloom=.3, decals=kz([htag(cam, o, ('4,800,000', NV.GOLD2), .12, 1., .42)]))
    return f
@beat
def rival_drop(t0, cue=None):
    """the antagonist alone, everyone's back turned; his counter rolls down to a red 0 (glitch)"""
    def f(T_, u, d):
        b = B(); sym(b, T_); p = qp(-2.4, 0, 8.6); c = R(cue, t0 + 1.)
        o = NV.rocco(b, p, .5, expr='shock' if T_ < c else 'sad', arms={'r': (-1.2, -.3)}, head=(0, .12, 0), blink=0.)
        sp = [qp(x, 0, z) for x, z in ((-4.6, 10.6), (-.2, 11.2), (-5.0, 7.0), (.4, 7.4), (-3.0, 12.4))]
        G.acrowd(b, sp, T_, qp(12, 1.5, 9), 'happy', seed=8)
        cam = cam_on(p, .5, 'medium', side=-20, dist=4.0)
        v = NV.ticker(T_, t0 + .2, 90000, 0, max(.3, c - t0 - .2)); col = NV.RED2 if T_ >= c else NV.GOLD2
        return dict(dyn=b, cam=cam, env=CFG['day'], tone='pop', decals=kz([htag(cam, o, ('0' if T_ >= c else v, col), .36, 1., .72)]), glitch=(c, .3), punch=(c, 1.08, (540, 700)))
    return f
@beat
def like_hero(t0, cue=None):
    """like-bait beat: Jake waving to the cheering plaza, LIKE sticker pops beside the caption"""
    def f(T_, u, d):
        b = B(); sym(b, T_, glow=.5); o = jake(b, JT, .1, expr='happy', arms={'r': (-2.6 + .3 * math.sin(T_ * 9), -.3)}, head=bob(T_), blink=blink(T_))
        cam = cam_on(JT, .1, 'full', side=-12); G.acrowd(b, SOUTH[:8] + HOOKC[2:], T_, JT, 'happy', jump=.8, seed=5, cam=cam)
        return dict(dyn=b, cam=cam, env=CFG['day'], tone='pop', bloom=.3, like=R(cue, t0 + .3), decals=kz([htag(cam, o, ('4,800,000', NV.GOLD2), .4, 1.)]))
    return f
@beat
def room_worry(t0):
    """night, his room: Jake at the desk eating, glancing around; the counter keeps rolling"""
    def f(T_, u, d):
        b = B(); x, y, z = RM; p = (x - 1.7, .1, z + .3)
        o = jake(b, p, math.pi / 2 - .2, sit=1., expr='worried', head=(.5 * math.sin(T_ * 1.6), .05, 0), arms={'r': (-1.5 + .3 * math.sin(T_ * 5), .1)}, blink=blink(T_))
        b.add(pt(o['r'], (0, -.05, .1)), (.3, .06, .3), '#E8E2D6', mesh=CYL)
        cam = dict(eye=lerp((x + 1.0, 1.7, z + 2.2), (x + .7, 1.65, z + 1.8), ease(u / d)), tgt=(p[0], 1.3, p[2]), fov=54)
        return dict(dyn=b, cam=cam, env=nroom(.9), tone='night', bloom=.35, decals=kz([htag(cam, o, (NV.ticker(T_, t0, 4800000, 4812000, d), NV.GOLD2), .28, 1., .62)]))
    return f
@beat
def plaza_return(t0):
    """night: the empty plaza, Jake walks back to his old spot (same place and framing as the hook)"""
    def f(T_, u, d):
        b = B(); sym(b, T_); k = ease(u / max(.5, d - .4)); p = lerp(qp(.4, 0, 9.), JT, k)
        o = jake(b, p, math.pi if k < .98 else 0., walk=wp(u) if k < .98 else 0., expr='worried', blink=blink(T_))
        cam = dict(eye=lerp(qp(3.2, 2.5, 11.5), qp(2.4, 2.2, 8.6), ease(u / d)), tgt=(p[0], 1.7, p[2]), fov=54)
        return dict(dyn=b, cam=cam, env=CFG['night'], tone='night', bloom=.45, decals=kz([htag(cam, o, ('4,812,000', NV.GOLD2), .45, 1.)]))
    return f
@beat
def motes_search(t0, look_l=None, look_r=None):
    """Jake looks left (windows), right (street); eye motes stream into his counter from behind the camera"""
    def f(T_, u, d):
        b = B(); sym(b, T_); hy = 0.
        if look_l is not None and T_ > R(look_l): hy = .7
        if look_r is not None and T_ > R(look_r): hy = -.7
        o = jake(b, JT, 0., expr='suspicious' if False else 'worried', head=(hy, .05, 0), blink=blink(T_))
        cam = cam_on(JT, 0., 'medium', side=6, dist=4.2)
        tp = head_top(o, .8); src = lerp(cam['eye'], tp, .05)
        NV.motes_to(b, (src[0] + .8, src[1] - .9, src[2]), tp, T_, 10); NV.motes_to(b, (src[0] - .8, src[1] - .6, src[2]), tp, T_, 10, '#FF3FD2', ph=.5)
        return dict(dyn=b, cam=cam, env=dict(CFG['night'], lights=[(tp, 4., (.6, 1.2, 1.4))]), tone='night', bloom=.45,
                    decals=kz([htag(cam, o, (NV.ticker(T_, t0, 4812000, 4815000, d), NV.GOLD2), .3, 1., .65)]))
    return f
@beat
def whip_in(t0):
    """fast whip-in to Jake's shocked eyes in the night plaza"""
    def f(T_, u, d):
        b = B(); sym(b, T_); o = jake(b, JT, 0., expr='shock', blink=0.)
        e = pt(o['head'], (0, .25, .26)); k = eo(u / .35)
        cam = dict(eye=lerp((e[0] + .4, e[1] + .1, e[2] + 2.6), (e[0], e[1], e[2] + .95), k), tgt=e, fov=46)
        return dict(dyn=b, cam=cam, env=dict(CFG['night'], lights=[((e[0], e[1] + .5, e[2] + 1.5), 4., (1.0, 1.0, 1.2))]), tone='night', bloom=.35, lines=(t0, t0 + .35), shake=(t0 + .3, .3, 8))
    return f
@beat
def fourth_wall2(t0, cue=None):
    """the final reveal, rhyming the hook: same spot and framing, empty night plaza; Jake looks straight into the lens; his counter ticks up (it's you)"""
    def f(T_, u, d):
        b = B(); sym(b, T_, look=(0., -.3)); c = R(cue, t0 + .3)
        o = jake(b, JT, 0., expr='shock' if T_ < c + .8 else 'neutral', head=(0, -.02, 0), blink=0.)
        c1 = cam_on(JT, 0., 'medium', side=0, dist=3.4); cam = mv(c1, c1['eye'], lerp(c1['eye'], c1['tgt'], .18), u, d)
        tp = head_top(o, .8); NV.motes_to(b, lerp(cam['eye'], tp, .08), tp, T_, 14)
        n = 4815000 + int(max(0., T_ - t0) * 7); tg = htag(cam, o, (NV.fmt(n), NV.GOLD2), .26, 1., .62)
        return dict(dyn=b, cam=cam, env=dict(CFG['night'], lights=[((JT[0], 2.6, JT[2] + 2.), 5., (1.1, 1.1, 1.3))]), tone='night', bloom=.4, decals=kz([tg]), punch=(c, 1.1, (540, 640)), shake=(c, .2, 3))
    return f
# 2D POV overlays (binocular / window frame) on top of frame2
_frame_b = story.frame
def _pov(fr, kind):
    h_, w_ = fr.shape[:2]
    if kind == 'bino':
        m = np.zeros((h_, w_), np.uint8); r = int(w_ * .44)
        cv2.circle(m, (w_ // 2 - int(r * .45), h_ // 2), r, 255, -1); cv2.circle(m, (w_ // 2 + int(r * .45), h_ // 2), r, 255, -1)
        m = cv2.GaussianBlur(m, (0, 0), 9).astype(np.float32)[..., None] / 255.; return (fr.astype(np.float32) * m).astype(np.uint8)
    fr = fr.copy(); c = (26, 20, 44); bw = 46
    fr[:, :bw] = c; fr[:, -bw:] = c; fr[:bw * 3] = c; fr[-bw * 5:] = c; fr[:, w_ // 2 - bw // 2: w_ // 2 + bw // 2] = c; fr[h_ // 2 - bw // 2: h_ // 2 + bw // 2] = c
    return fr
def frame3(e, s, T_, i):
    fr = _frame_b(e, s, T_, i); o = EX['last'] or {}
    if o.get('pov'): fr = _pov(fr, o['pov']); story.captions(fr, T_)
    return fr
story.frame = frame3
@beat
def crowd_wide(t0, cue=None):
    """wide over the busy neon plaza: everyone's counter pops in, one after another"""
    def f(T_, u, d):
        b = B(); sym(b, T_); cam = dict(eye=lerp(qp(-6, 5.2, 24), qp(-4.5, 4.2, 20.5), ease(u / d)), tgt=qp(1, 2.0, 6), fov=58)
        sp = FLOOR + HOOKC; G.acrowd(b, sp, T_, CFG['symbol_top'](), 'happy', jump=.3, seed=6, cam=cam, cull=4.)
        jake(b, JT, 0., expr='sad', blink=blink(T_))
        c0 = R(cue, t0) - .1; L = []
        for i, p in enumerate(sp):
            dd = math.dist(p, cam['eye'])
            if dd < 4.5 or dd > 24: continue
            n, cc = (CFG.get('level_of') or NV.count_of)(i, 1); L.append((CFG.get('tag_fn') or NV.etag)(cam, (p[0], p[1] + 2.75, p[2]), n, cc, .5, pop(T_, c0 + (i % 9) * .08)))
        return dict(dyn=b, cam=cam, env=CFG['day'], tone='pop', bloom=.3, decals=kz(L))
    return f
@beat
def counter_close(t0, place='plaza', txt=None, col=None):
    """punch-in close-up on Jake under his counter (plaza or room)"""
    def f(T_, u, d):
        b = B()
        if place == 'plaza':
            sym(b, T_); o = jake(b, JT, 0., expr='sad', head=(0, .12, 0), blink=blink(T_)); cam = cam_on(JT, 0., 'close', side=-12); env = CFG['day']; tn = 'pop'
            G.acrowd(b, SOUTH[:5], T_, CFG['symbol_top'](), 'happy', seed=5, cam=cam)
        else:
            o = jake(b, JB, .3, expr='shock', blink=0.); cam = cam_on(JB, .3, 'close', side=10); env = nroom(.5); tn = 'night'
        cam = mv(cam, cam['eye'], lerp(cam['eye'], cam['tgt'], .15), u, d)
        t = (txt, col or NV.CY) if txt else CFG['hero_tag']
        return dict(dyn=b, cam=cam, env=env, tone=tn, decals=kz([htag(cam, o, t, .13, 1. + .35 * math.exp(-u * 6), .42)]), punch=(t0, 1.06, (540, 700)))
    return f

# =============================================================== HERO (15 Dec 2026, 'Bubble Boy': P3 useless power / S1 the useless power is the strongest)
# World props from props_bub.py (Coralhaven, an underwater dome city: LV pills, the Tide Pearl, bubble decals, water jets, the dome
# crack, Brax Riptide, old Pearl, the trench leviathan). New generic pieces: cold_open (build() copies a later PLAN line at t=0),
# crisis beats (dome_crack, flood_jet, rival_front, rival_blast, rival_flies, crowd_flee), hero beats (hero_step, breath_close,
# hero_blow, bubble_grow, bubble_seal, rank_flip = the signature shot), rival_stare, practice[mode], bus_bubble, tiny_bubble,
# lv_hook, rival_wave, trench_wide, lev_eyes, lev_blow, whip_hero.
import props_bub as BB
JM = qp(0, 0, 8.6)                                   # 'the middle of the square' (hero spot, on the carpet)
YH = to_yaw(JM, BB.JET_END)                          # hero faces the water jet
BXP = qp(4.6, 0, 1.2); YBX = to_yaw(BXP, BB.JET_END) # Brax's stand against the water
def gold(k=1.): return (2.0 * k, 1.6 * k, .55 * k)
def ctg(cam, spots, seed=0, h=.42, k=1., near=None):
    """crowd level pills; near=(point, px): skip pills within px of that point on screen (keeps faces clear)"""
    sp = spots
    if near is not None:
        hx, hy_ = story.project(cam, near[0]); sp = []
        for p in spots:
            x_, y_ = story.project(cam, (p[0], p[1] + 2.75, p[2]))
            if abs(x_ - hx) > near[1] or abs(y_ - hy_) > near[1] * .55: sp.append(p)
    return BB.ltags_for(cam, sp, k, seed, h=h)
@beat
def lv_hook(t0, title=None, pop_at=None):
    """HOOK (P3): Jake in the middle of the crowd, everyone's level pill glowing (water powers swirling), his LV 0 broken; a tiny bubble pops"""
    def f(T_, u, d):
        b = B(); sym(b, T_); o = jake(b, JH, 0., expr='sad', head=(0, .1, 0), arms={'r': (-1.1, -.1)}, blink=blink(T_))
        cam = cam_on(JH, 0., 'medium', side=8, dist=3.4); cam = mv(cam, cam['eye'], lerp(cam['tgt'], cam['eye'], 1.45), u, min(d, 1.6))
        os_ = G.acrowd(b, HOOKR, T_, CFG['symbol_top'](), 'happy', seed=5, cam=cam, cull=2.0)
        for i, oo in enumerate(os_):
            if i % 3 == 0: BB.water_swirl(b, oo, T_ + i, .8, r=.7, n=10)
        pc = R(pop_at, t0 + 1.9); hp = pt(o['r']); bc = (hp[0], hp[1] + .25 + .5 * clamp((T_ - t0) / max(.3, pc - t0)), hp[2] + .1)
        dec = [BB.bubble(cam, bc, .14, pop(T_, t0 + .1) if T_ < pc else 0.)]; BB.bubble_pop(b, bc, T_, pc, .14)
        L = ctg(cam, [p for p in HOOKR if math.dist(p, cam['eye']) > math.dist(JH, cam['eye']) + .6], 3, .36, near=(head_top(o, .7), 330)) + [htag(cam, o, CFG['hero_tag'], .42, 1., .7)]
        return dict(dyn=b, cam=cam, env=CFG['day'], tone='pop', bloom=.3, decals=kz(L + dec), title=(title or CFG['title'], .05, 2.6, 300))
    return f
@beat
def rival_wave(t0, cue=None):
    """the rival lifts a whole wave over the plaza with one hand (low angle); the crowd cheers"""
    def f(T_, u, d):
        T_now[0] = T_; b = B(); sym(b, T_); y = to_yaw(KL, JT) + .5; k = ease((T_ - R(cue, t0 + .2)) / .9)
        o = rival(b, KL, y, expr='happy', arms={'r': (-2.8, -.15)}, head=(0, -.25, 0), blink=blink(T_))
        hp = pt(o['r'])
        for i in range(40):                                                  # a curling wave held over his hand
            a = i / 39 * math.pi * 1.4; r = 1.6 + 1.3 * k
            b.add((hp[0] + math.cos(a + T_ * .8) * r * .9, hp[1] + .9 + 2.4 * k * math.sin(a * .7) + .3 * math.sin(T_ * 4 + i), hp[2] + math.sin(a + T_ * .8) * r * .5),
                  (.55 * k + .05,) * 3, '#3FA9F5' if i % 3 else '#E0F7FF', mesh=SPH, emis=.35, fog=.2)
        BB.water_swirl(b, o, T_, 1.)
        cam = cam_on(KL, y, 'low', side=15, dist=5.0); cam['tgt'] = (cam['tgt'][0], cam['tgt'][1] + .35, cam['tgt'][2])
        G.acrowd(b, [qp(x, 0, z) for x, z in ((1.2, 10.4), (5.6, 10.2), (2.0, 5.6), (6.2, 6.0))], T_, hp, 'happy', jump=.6, seed=7, cam=cam)
        return dict(dyn=b, cam=cam, env=CFG['day'], tone='pop', bloom=.35, decals=kz([htag(cam, o, CFG['rival_tag'], .5, 1.)]), shake=(R(cue, t0 + .2) + .6, .4, 4))
    return f
@beat
def tiny_bubble(t0, cue=None):
    """Jake's hand on the pearl: one tiny gold bubble floats out... and pops on the cue (sad trombone moment)"""
    def f(T_, u, d):
        b = B(); sym(b, T_, lit=1.); o = jake(b, JT, math.pi, arms={'r': (-1.45, -.05)}, expr='worried' if T_ < R(cue, t0 + 1.5) else 'sad', head=(0, .1, 0), blink=blink(T_))
        pc = R(cue, t0 + 1.5); hp = pt(o['r']); bc = (hp[0] + .35, hp[1] + .1 + .55 * clamp(u / max(.4, pc - t0)), hp[2] + .55)
        cam = cam_on(JT, math.pi, 'medium', side=95, dist=3.2); cam = mv(cam, cam['eye'], lerp(cam['eye'], cam['tgt'], .12), u, d)
        BB.bubble_pop(b, bc, T_, pc, .12, '#FFE08A')
        return dict(dyn=b, cam=cam, env=CFG['day'], tone='pop', decals=kz([BB.bubble(cam, bc, .17, pop(T_, t0 + .2) if T_ < pc else 0., wob=1., t=T_)]), punch=(pc, 1.08, (560, 800)))
    return f
DQJ = (DQ[0] - .4, 0, DQ[2] + 1.0)
@beat
def practice(t0, mode='float', cue=None, side=-15.):
    """night practice in the low quarter: float (bubbles drift around him) | needle (poke, it bends, no pop) | sit (Emma sits on one and
    bounces) | crate (a falling crate is caught in a bubble and floats) | close (close-up, a bubble resting in his palm, gold glow)"""
    def f(T_, u, d):
        b = B(); env = dq_env(b, 1.3); c = R(cue, t0 + .8); dec = []
        env = dict(env, amb=1.0, lights=env['lights'][:9] + [((DQJ[0] + .6, 3.2, DQJ[2] + 2.8), 9., (1.2, 1.1, 1.3))])
        jo = jake(b, DQJ, .25, expr='happy' if mode in ('sit', 'crate') and T_ > c else 'neutral', arms={'r': (-1.3, -.2)} if mode != 'float' else {'r': (-1.5 + .2 * math.sin(T_ * 3), -.2), 'l': (-1.4, .2)}, blink=blink(T_))
        hp = pt(jo['r'])
        if mode == 'float':
            cam = cam_on(DQJ, .25, 'full', side=side, dist=4.6)
            for i in range(7):
                q = (DQJ[0] + .9 * math.sin(i * 2.1 + T_ * .5), 1.0 + ((T_ * .35 + i * .17) % 1) * 2.4, DQJ[2] + .6 + .7 * math.cos(i * 1.7 + T_ * .4))
                dec.append(BB.bubble(cam, q, .14 + .08 * (i % 3), pop(T_, t0 + i * .12), wob=1., t=T_ + i))
        elif mode == 'needle':
            bc = (hp[0] - .15, hp[1] + .05, hp[2] + .45); k = max(0., math.sin((T_ - t0) * 9)) * (T_ > t0 + .4)
            BB.needle(b, T((bc[0] + .45 - .12 * k, bc[1] + .02, bc[2])) @ Rm(rotZ(1.5)))
            cam = dict(eye=(bc[0] + .4, bc[1] + .25, bc[2] + 1.6), tgt=bc, fov=44)
            dec.append(BB.bubble(cam, bc, .3, 1., wob=1. + 2 * k, t=T_))
        elif mode == 'sit':
            ep = (DQJ[0] + 1.4, 0, DQJ[2] + .9); hb = .62 + .2 * abs(math.sin(T_ * 4.5))
            eo_ = emma(b, (ep[0], hb - .25, ep[2]), -.5, sit=1., expr='happy', mouth=.4 * abs(math.sin(T_ * 8)), arms={'l': (-.7, .5), 'r': (-.7, -.5)}, blink=blink(T_, 2))
            cam = cam_two(DQJ, ep, 'full', side=-5.)
            dec.append(BB.bubble(cam, (ep[0], hb * .5, ep[2] + .1), .62, 1., wob=2., t=T_)); dec.append(htag(cam, jo, CFG['hero_tag'], .3, 1., .7))
        elif mode == 'crate':
            cp = (DQJ[0] + 1.3, 0, DQJ[2] - .4); y = 5.5 - 9 * max(0., T_ - t0 - .1) ** 2 if T_ < c else 1.6 + .6 * (T_ - c)
            y = max(y, 1.6); BB.crate(b, (cp[0], y, cp[2]), .3 * math.sin(T_ * 2), .8)
            cam = dict(eye=lerp((DQJ[0] - .6, 2.0, DQJ[2] + 5.4), (DQJ[0] - .4, 2.1, DQJ[2] + 4.8), ease(u / d)), tgt=(DQJ[0] + .7, 2.0, DQJ[2] - .2), fov=54)
            if T_ >= c: dec.append(BB.bubble(cam, (cp[0], y, cp[2]), .85, pop(T_, c), wob=1., t=T_))
        else:   # close
            cam = cam_on(DQJ, .25, 'medium', side=side - 5, dist=2.5); bc = (hp[0], hp[1] + .2, hp[2] + .1)
            hand_glow(b, jo, 'r', T_, .5, BB.GOLDP); dec.append(BB.bubble(cam, bc, .16, 1., wob=1., t=T_))
            env['lights'] = env['lights'] + [(bc, 3., gold(.8))]
        return dict(dyn=b, cam=cam, env=env, tone='night', bloom=.35, decals=kz(dec), shake=(c, .3, 4) if mode == 'crate' else None)
    return f
@beat
def bus_bubble(t0, cue=None):
    """the street at night: a whole bus floating inside one of Jake's bubbles; Jake under it, arms up; Emma and a neighbour stunned"""
    def f(T_, u, d):
        b = B(); bp = (1.4, 1.6 + .25 * math.sin(T_ * 1.6) + .8 * ease(u / 1.5), -34.); G.bus(b, bp, .1 * math.sin(T_), 0., T_)
        jp = (-2.2, 0., -29.); jo = jake(b, jp, to_yaw(jp, bp), expr='happy', arms={'l': (-2.5, .4), 'r': (-2.5, -.4)}, blink=blink(T_))
        ep = (-3.8, .16, -27.4); emma(b, ep, to_yaw(ep, bp), expr='shock', blink=0.)
        G.acrowd(b, [(4.8, .16, -27.), (5.6, .16, -31.)], T_, bp, 'shock', seed=4)
        cam = dict(eye=lerp((-4.6, 2.6, -18.5), (-4.2, 2.8, -20.), ease(u / d)), tgt=(.2, 3.2, -32.), fov=58)
        env = dict(CFG['night'], lights=[((bp[0], bp[1] + 2, bp[2] + 3), 12., gold(.9))])
        return dict(dyn=b, cam=cam, env=env, tone='night', bloom=.4, decals=kz([BB.bubble(cam, (bp[0], bp[1] + 1.2, bp[2]), 4.2, pop(T_, t0 + .05, .3), big=True, wob=.5, t=T_)]))
    return f
CRISIS_SP = FLOOR + HOOKC[4:]
@beat
def dome_crack(t0, cue=None, k0=0., jet=False, big=None):
    """festival wide looking up at the dome over the hall: crowd cheering under bunting; on the cue the dome cracks (flash, shake);
    jet=True: the ocean pours in; big = cue where the crack grows"""
    def f(T_, u, d):
        b = B(); sym(b, T_); c = R(cue, t0 + .6); kb = ease((T_ - R(big, 1e9)) / .6)
        k = max(k0, ease((T_ - c) / .35)) * (1 + .8 * kb); BB.crack_lines(b, k, T_)
        if jet or T_ > c + .7: BB.water_jet(b, BB.CRACK, BB.JET_END, T_, min(1., .3 + .7 * clamp((T_ - c - .4) / .8)) * (1 + .6 * kb) if not jet else 1. + .6 * kb)
        cam = dict(eye=lerp(qp(-3, 2.2, 24), qp(-2.6, 2.0, 22), ease(u / d)), tgt=qp(2.5, 11, -24), fov=64)
        scared = T_ > c + .2 or jet
        G.acrowd(b, CRISIS_SP, T_, BB.CRACK if scared else CFG['symbol_top'](), 'shock' if scared else 'happy', jump=0. if scared else .7, scared=1. if scared else 0., seed=6, cam=cam, cull=4.)
        BB.flood(b, .2 * kb)
        return dict(dyn=b, cam=cam, env=CFG['day'], tone='pop', bloom=.35, flash=c if not jet else None, shake=(c, .9, 10) if not jet else (R(big, 1e9), .7, 8))
    return f
@beat
def flood_jet(t0):
    """the ocean pouring into the square: the jet hits the floor, water spreads, people run"""
    def f(T_, u, d):
        b = B(); sym(b, T_); BB.water_jet(b, BB.CRACK, BB.JET_END, T_, 1.); BB.flood(b, .15 + .15 * u / d); BB.crack_lines(b, 1., T_)
        sp = [qp(x, 0, z + (T_ - t0) * 2.2) for x, z in ((-2, -2), (1.5, -1), (-4.4, 1), (5.2, 0), (-1, 3), (3.4, 4.5), (-6, 4), (6.5, 6))]
        G.acrowd(b, sp, T_, qp(0, 1.5, 40), 'shock', scared=1., seed=12)
        for i, p in enumerate(sp): pass
        cam = dict(eye=lerp(qp(10.5, 2.6, 7.5), qp(9.6, 2.5, 6.6), ease(u / d)), tgt=qp(3.0, 5.0, -9), fov=62)
        return dict(dyn=b, cam=cam, env=CFG['day'], tone='pop', bloom=.3, shake=(t0, d, 2))
    return f
@beat
def rival_front(t0):
    """the rival jumps in front of the crowd, water aura up, arms raised (low angle); the crowd cowers behind him"""
    def f(T_, u, d):
        T_now[0] = T_; b = B(); sym(b, T_); BB.water_jet(b, BB.CRACK, BB.JET_END, T_, 1.); BB.flood(b, .3)
        k = ease(u / .5); p = lerp(qp(6.2, 0, 4.0), BXP, k)
        o = rival(b, p, YBX, expr='angry', arms={'l': (-2.2, .5), 'r': (-2.2, -.5)}, jump=hop(T_, t0, .5, .5), blink=0.); BB.water_swirl(b, o, T_, 1.2, r=1.)
        cam = cam_on(BXP, YBX, 'low', side=-25, dist=4.6)
        G.acrowd(b, [qp(x, 0, z) for x, z in ((7.2, 6.5), (5.0, 7.4), (8.6, 4.2))], T_, BB.CRACK, 'shock', scared=1., seed=13, cam=cam)
        return dict(dyn=b, cam=cam, env=CFG['day'], tone='pop', bloom=.35, label=None, decals=kz([htag(cam, o, CFG['rival_tag'], .5, 1.)]))
    return f
@beat
def rival_blast(t0, cue=None):
    """the rival hits the water with everything: blue beams into the jet... and the jet only grows"""
    def f(T_, u, d):
        T_now[0] = T_; b = B(); sym(b, T_); c = R(cue, t0 + .3); kg = ease((T_ - c - .5) / 1.5)
        BB.water_jet(b, BB.CRACK, BB.JET_END, T_, 1. + .7 * kg); BB.flood(b, .3 + .1 * kg); BB.crack_lines(b, 1. + .5 * kg, T_)
        o = rival(b, BXP, YBX, expr='angry', arms={'l': (-1.6, .15), 'r': (-1.6, -.15)}, lean=.1, blink=0.); BB.water_swirl(b, o, T_, 1.2, r=1.)
        if T_ > c:
            for s in ('l', 'r'):
                a_ = pt(o[s]); tg = (BB.JET_END[0], 3.5 + math.sin(T_ * 7) * .4, BB.JET_END[2])
                P.beam(b, a_, tg, .22, '#3FA9F5'); P.beam(b, a_, tg, .09, '#E0F7FF')
        cam = dict(eye=lerp(qp(11., 2.4, 9.), qp(10.3, 2.3, 8.2), ease(u / d)), tgt=qp(3.4, 3.4, -4.), fov=62)
        return dict(dyn=b, cam=cam, env=dict(CFG['day'], lights=[(pt(o['r']), 6., (.4, .9, 1.8))]), tone='pop', bloom=.4, flash=c, shake=(c, d, 6), lines=(c, c + .6),
                    decals=kz([htag(cam, o, CFG['rival_tag'], .45, 1.)]))
    return f
@beat
def rival_flies(t0, cue=None):
    """the water throws the rival back across the square; he lands sitting in the flood (no injury), his pill flickers"""
    def f(T_, u, d):
        T_now[0] = T_; b = B(); sym(b, T_); c = R(cue, t0 + .2); BB.water_jet(b, BB.CRACK, BB.JET_END, T_, 1.6); BB.flood(b, .45)
        k = clamp((T_ - c) / .7); p = lerp(BXP, qp(-1.6, 0, 11.5), eo(k)); y = 2.2 * 4 * k * (1 - k)
        o = CFG['rival'](b, (p[0], y + (.0 if k < 1 else -.0), p[2]), YBX + 3 * k, expr='shock', arms={'l': (-2.6, .7), 'r': (-2.6, -.7)} if k < 1 else {'l': (-.5, .4), 'r': (-.5, -.4)},
                         sit=1. if k >= 1 else 0., blink=0.)
        P.burst(b, pt(o['root'], (0, 1., 0)), T_, c, '#BFEFFF', n=14, r=1.6)
        cam = dict(eye=qp(-3.6, 2.8, 18.5), tgt=qp(1.4, 2.0, 6.5), fov=60)
        G.acrowd(b, [qp(x, 0, z) for x, z in ((-5, 8.5), (2.6, 13.4), (-3.6, 14.2))], T_, p, 'shock', scared=1., seed=14, cam=cam)
        fl = 1. if T_ < c else float(int(T_ * 20) % 2)
        return dict(dyn=b, cam=cam, env=CFG['day'], tone='pop', bloom=.3, shake=(c, .6, 9), puffs=[((p[0], .3, p[2]), c + .7, 1.)] if True else None,
                    decals=kz([htag(cam, o, CFG['rival_tag'], .45, fl)]))
    return f
@beat
def crowd_flee(t0):
    """everyone runs toward the camera, away from the water; Jake alone stands still in the middle (from behind the crowd's run)"""
    def f(T_, u, d):
        b = B(); sym(b, T_); BB.water_jet(b, BB.CRACK, BB.JET_END, T_, 1.6); BB.flood(b, .45); BB.crack_lines(b, 1.5, T_)
        jo = jake(b, JM, YH, expr='neutral', blink=blink(T_))
        rg = np.random.default_rng(3)
        for i in range(16):
            x = rg.uniform(-6, 6); z0 = rg.uniform(-2, 9); z = z0 + (T_ - t0) * 4.2 + i * .3
            if abs(x - JM[0]) < .9 and abs(z - JM[2]) < 1.2: x += 1.6
            if z > 17: continue
            A.person(b, qp(x, 0, z) if False else (Q[0] + x, 0, Q[2] + z), 0., G.CLOOKS[i % 8], walk=wp((T_ + i * .21) * 1.8), expr='shock', arms={'l': (-1.0, .3), 'r': (-1.0, -.3)}, blink=0.)
        cam = dict(eye=lerp(qp(.8, 2.1, 20), qp(.6, 2.0, 18.5), ease(u / d)), tgt=qp(.2, 1.9, 6.), fov=54)
        return dict(dyn=b, cam=cam, env=CFG['day'], tone='pop', bloom=.3, decals=kz([htag(cam, jo, CFG['hero_tag'], .45, 1.)]), shake=(t0, d, 2))
    return f
@beat
def hero_step(t0):
    """'Except me.' Jake walks into the middle against the running crowd (low front angle, the water behind the camera)"""
    def f(T_, u, d):
        b = B(); sym(b, T_); BB.flood(b, .45); k = ease(u / max(.6, d - .3)); p = lerp(qp(.3, 0, 12.2), JM, k)
        jo = jake(b, p, YH, walk=wp(u) if k < .98 else 0., expr='angry', blink=blink(T_))
        rg = np.random.default_rng(5)
        for i in range(8):
            x = rg.uniform(-4.5, 4.5); z = 8 + rg.uniform(-3, 3) + (T_ - t0) * 4.0
            if abs(x - p[0]) < 1.1: x += 1.8 if x >= p[0] else -1.8
            A.person(b, (Q[0] + x, 0, Q[2] + z), 0., G.CLOOKS[(i + 3) % 8], walk=wp((T_ + i * .3) * 1.8), expr='shock', arms={'l': (-1.0, .3), 'r': (-1.0, -.3)}, blink=0.)
        cam = cam_on(p, YH, 'low', side=12, dist=4.4); cam['tgt'] = (cam['tgt'][0], cam['tgt'][1] + .5, cam['tgt'][2])
        return dict(dyn=b, cam=cam, env=dict(CFG['day'], lights=[((p[0], 3, p[2] - 3), 8., (.8, .9, 1.2))]), tone='pop', bloom=.3, decals=kz([htag(cam, jo, CFG['hero_tag'], .36, 1., 1.25)]))
    return f
@beat
def breath_close(t0):
    """close: Jake takes one deep breath, gold motes gathering into him"""
    def f(T_, u, d):
        b = B(); sym(b, T_); jo = jake(b, JM, YH, expr='neutral', head=(0, -.05, 0), blink=1. if u > .4 else 0., lean=-.04 * ease(u / d))
        c = pt(jo['root'], (0, 1.6, 0))
        for i in range(24):
            a = i * 2.39 + T_; r = 2.2 * (1 - ((T_ * .8 + i * .07) % 1))
            b.add((c[0] + math.sin(a) * r, c[1] + math.cos(a * 1.3) * r * .5, c[2] + math.cos(a) * r), (.07,) * 3, BB.GOLDP, mesh=SPH, emis=1., fog=.1)
        aura(b, jo, T_, .4 + .6 * ease(u / d), BB.GOLDP)
        cam = cam_on(JM, YH, 'close', side=8); cam = mv(cam, cam['eye'], lerp(cam['eye'], cam['tgt'], .15), u, d)
        return dict(dyn=b, cam=cam, env=dict(CFG['day'], lights=[(c, 4., gold(.5 + .5 * u / d))]), tone='pop', bloom=.4)
    return f
@beat
def hero_blow(t0, cue=None):
    """'...and blew.' flash, gold shockwave, the bubble bursts out of him and grows (three-quarter front, low)"""
    def f(T_, u, d):
        b = B(); sym(b, T_, glow=.5); BB.flood(b, .45); c = R(cue, t0 + .2); k = ease((T_ - c) / 1.2)
        jo = jake(b, JM, YH, expr='angry', arms={'l': (-1.3, .8), 'r': (-1.3, -.8)} if T_ > c else None, head=(0, -.1, 0), blink=0.)
        glow_eyes(b, jo, ease((T_ - c) / .2), BB.GOLDP); aura(b, jo, T_, .8 + .8 * k, BB.GOLDP, 1.2); sparks(b, JM, T_, BB.GOLDP, 24, 2.2, 5.)
        if T_ > c: b.add((JM[0], .06, JM[2]), (14 * eo((T_ - c) / .5), .03, 14 * eo((T_ - c) / .5)), BB.GOLDP, mesh=CYL, emis=1. * (1 - clamp((T_ - c) / .6)), fog=.2)
        mo = pt(jo['head'], (0, .1, .3)); bc = lerp(mo, (JM[0], 2.2, JM[2]), k)
        cam = cam_on(JM, YH, 'low', side=-28, dist=4.6); cam['tgt'] = (cam['tgt'][0], cam['tgt'][1] + .7, cam['tgt'][2])
        G.acrowd(b, [p for p in FLOOR if p[2] - Q[2] > 11], T_, JM, 'shock', seed=6, cam=cam)
        return dict(dyn=b, cam=cam, env=dict(CFG['day'], lights=[(pt(jo['root'], (0, 1.4, 0)), 9., gold(1. + k))]), tone='pop', bloom=.5, flash=c, shake=(c, 1.0, 12), lines=(c, c + .7),
                    decals=kz([BB.bubble(cam, bc, .2 + 2.3 * k, 1. if T_ > c else 0., big=True, wob=1., t=T_), htag(cam, jo, CFG['hero_tag'], .38, 1., 1.3)]))
    return f
@beat
def bubble_grow(t0, cue1=None, cue2=None):
    """high wide over the square: the gold bubble swells past the houses, then past the whole square"""
    def f(T_, u, d):
        b = B(); sym(b, T_, glow=.6); BB.flood(b, .45 * (1 - .5 * ease(u / d))); BB.water_jet(b, BB.CRACK, BB.JET_END, T_, 1.6); BB.crack_lines(b, 1.5, T_)
        jake(b, JM, YH, expr='angry', arms={'l': (-1.3, .8), 'r': (-1.3, -.8)}, blink=0.)
        c1, c2 = R(cue1, t0 + .8), R(cue2, t0 + 1.8); r = 3. + 6 * ease((T_ - c1) / .6) + 12 * ease((T_ - c2) / .8)
        cam = dict(eye=lerp(qp(-10, 11, 34), qp(-12, 16, 42), ease(u / d)), tgt=qp(0, 5, 2), fov=62)
        G.acrowd(b, CRISIS_SP, T_, JM, 'shock', seed=6, cam=cam, cull=4.)
        return dict(dyn=b, cam=cam, env=dict(CFG['day'], lights=[((JM[0], 4, JM[2]), 30., gold(1.2))]), tone='pop', bloom=.45, shake=(c1, .5, 6),
                    decals=kz([BB.bubble(cam, (JM[0], r * .55, JM[2] - r * .3), r, 1., big=True, wob=.6, t=T_)]))
    return f
@beat
def bubble_seal(t0, cue=None, stop=None):
    """the bubble's gold rim reaches the crack and seals it: flash, the jet thins away, the crack glows gold and closes"""
    def f(T_, u, d):
        b = B(); sym(b, T_, glow=1.); c = R(cue, t0 + .5); s_ = R(stop, t0 + 2.)
        BB.water_jet(b, BB.CRACK, BB.JET_END, T_, 1.6 * (1 - clamp((T_ - c) / max(.3, s_ - c))))
        BB.crack_lines(b, 1.5 * (1 - .6 * ease((T_ - c) / .8)), T_, BB.GOLDP if T_ > c else '#FFFFFF')
        cam = dict(eye=lerp(qp(-3, 2.4, 17), qp(-2.6, 2.2, 15.5), ease(u / d)), tgt=qp(3, 13, -26), fov=66)
        G.acrowd(b, [p for p in CRISIS_SP if p[2] - Q[2] < 14], T_, BB.CRACK, 'shock', seed=6, cam=cam, cull=4.)
        bc = qp(0, -10, 6); r = 40.
        return dict(dyn=b, cam=cam, env=dict(CFG['day'], lights=[(BB.CRACK, 30., gold(1.5 * ease((T_ - c) / .3)))]), tone='pop', bloom=.5, flash=c, shake=(c, .6, 8),
                    decals=kz([BB.bubble(cam, bc, r, 1., big=True, t=T_)]))
    return f
BRX_SIT = qp(-2.4, 0, 12.6)
@beat
def rank_flip(t0, cue=None):
    """THE SIGNATURE SHOT (also the cold open): Jake mid-power facing the lens, gold aura exploding, inside his glowing bubble; the crowd
    and the rival frozen in shock behind him; his LV 0 shakes, smashes and flips to LV 1000 on the cue"""
    def f(T_, u, d):
        T_now[0] = T_; b = B(); sym(b, T_, glow=1.); c = R(cue, t0 + .8); BB.flood(b, .2)
        jo = jake(b, JM, YH, expr='angry' if T_ < c + .5 else 'happy', arms={'l': (-1.25, .95), 'r': (-1.25, -.95)}, head=(0, -.06, 0), blink=0.)
        glow_eyes(b, jo, 1., BB.GOLDP); aura(b, jo, T_, 1.6, BB.GOLDP, 1.3); sparks(b, JM, T_, BB.GOLDP, 26, 2.4, 5.)
        P.burst(b, head_top(jo, .8), T_, c, '#FF5A4A', n=16, r=1.4); P.burst(b, head_top(jo, .8), T_, c + .05, BB.GOLDP, n=20, r=2.2)
        cam = dict(eye=lerp((JM[0] + .6, 1.3, JM[2] - 2.9), (JM[0] + .5, 1.35, JM[2] - 2.6), ease(u / d)), tgt=(JM[0] + .05, 2.35, JM[2]), fov=58)
        sp = [p for p in FLOOR + HOOKR if p[2] > JM[2] + 2.2]
        G.acrowd(b, sp, T_, JM, 'shock', seed=6, cam=cam, cull=4.)
        rx = CFG['rival'](b, BRX_SIT, to_yaw(BRX_SIT, JM), sit=1., expr='shock', arms={'l': (-.5, .4), 'r': (-.5, -.4)}, blink=0.)
        jit = .03 * math.sin(T_ * 70) * (T_ < c); tp = head_top(jo, 1.05); tp = (tp[0] + jit, tp[1], tp[2])
        tg = BB.ltag(cam, tp, '0', BB.ZEROC, .42 * (1 + .25 * clamp((T_ - c + .6) / .6)), 1.) if T_ < c else BB.ltag(cam, tp, '1000', BB.GOLDL, .5 * (1 + .5 * math.exp(-(T_ - c) * 5)), pop(T_, c, .25))
        L = [tg, htag(cam, rx, CFG['rival_tag'], .42, 1.), BB.bubble(cam, (JM[0], 2.0, JM[2] + .3), 1.75, 1., big=True, wob=1., t=T_),
             BB.bubble(cam, (JM[0] - .3, 7., JM[2] + 8.), 9., 1., big=True, t=T_)]
        return dict(dyn=b, cam=cam, env=dict(CFG['day'], lights=[(pt(jo['root'], (0, 1.4, -.6)), 8., gold(1.6))]), tone='pop', bloom=.5, flash=c, shake=(c, .8, 12),
                    lines=(c, c + .6), punch=(c, 1.1, (540, 820)), decals=kz(L))
    return f
@beat
def rival_stare(t0):
    """the rival sitting soaked in the shallow water, staring up at Jake, mouth open; his LV 99 suddenly looks small"""
    def f(T_, u, d):
        T_now[0] = T_; b = B(); sym(b, T_, glow=1.); BB.flood(b, .2)
        o = CFG['rival'](b, BRX_SIT, to_yaw(BRX_SIT, JM), sit=1., expr='shock', head=(0, -.3, 0), arms={'l': (-.5, .4), 'r': (-.5, -.4)}, blink=blink(T_))
        for i in range(6): b.add(pt(o['head'], (.1 * i - .25, .35 - ((T_ * 1.2 + i * .3) % 1) * .9, .2)), (.05, .08, .05), '#9FDFFF', mesh=SPH, emis=.4)   # drips
        hp_ = pt(o['head']); fa = to_yaw(BRX_SIT, JM) + .6
        cam = dict(eye=lerp((hp_[0] + math.sin(fa) * 2.6, hp_[1] + .35, hp_[2] + math.cos(fa) * 2.6), (hp_[0] + math.sin(fa) * 2.3, hp_[1] + .3, hp_[2] + math.cos(fa) * 2.3), ease(u / d)), tgt=(hp_[0], hp_[1] - .25, hp_[2]), fov=50)
        return dict(dyn=b, cam=cam, env=CFG['day'], tone='pop', decals=kz([htag(cam, o, CFG['rival_tag'], .3, 1., .55)]), sweat=(head_top(o, .1), t0 + .2))
    return f
@beat
def trench_wide(t0):
    """out in the dark past the glass: the trench, something huge asleep (eyes shut), deep-sea lights, fish"""
    def f(T_, u, d):
        b = B(); x, y, z = CAVE; CFG['creature'](b, T_, 0., 0., .3, 1.)
        BB.fish_school(b, T_, (x, 7., z + 2), 12, 7., '#7FF6FF', .4); BB.sea_motes(b, T_, (x, 0, z + 3), 30, 9., 10.)
        cam = dict(eye=lerp((x + 3, 10, z + 18), (x + 1.5, 6.5, z + 12.5), ease(u / d)), tgt=(x, 3.4, z - 3), fov=56)
        return dict(dyn=b, cam=cam, env=dict(cave_env([((x, 6, z + 6), 14., (.3, .9, 1.2))], k=.4), amb=1.05), tone='ember', bloom=.4)
    return f
@beat
def lev_eyes(t0, cue=None):
    """the creature's eyes open: gold, Jake's colour (front of the face, both eyes in frame, open over .5 s)"""
    def f(T_, u, d):
        b = B(); x, y, z = CAVE; c = R(cue, t0 + .2); ko = ease((T_ - c) / .5); CFG['creature'](b, T_, ko, .05, 1., .3)
        BB.sea_motes(b, T_, (x, 0, z + 3), 24, 8., 9.)
        cam = dict(eye=lerp((x, 4.6, z + 9.5), (x, 4.5, z + 8.2), ease(u / d)), tgt=(x, 3.9, z - 2), fov=50)
        return dict(dyn=b, cam=cam, env=dict(cave_env([((x, 4, z + 1), 7., gold(.9 * ko)), ((x, 6, z + 6), 14., (.3, .8, 1.1))]), amb=1.0), tone='ember', bloom=.5, shake=(c + .3, .6, 8), punch=(c + .4, 1.1, (540, 900)))
    return f
@beat
def lev_blow(t0, cue=None):
    """THE STING: the creature's gold eyes wide open; it blows a bubble back, growing toward the lens (held to the cut)"""
    def f(T_, u, d):
        b = B(); x, y, z = CAVE; c = R(cue, t0 + .3); CFG['creature'](b, T_, 1., .35 * ease((T_ - c) / .3), 1., .3)
        BB.sea_motes(b, T_, (x, 0, z + 3), 24, 8., 9.)
        k = ease((T_ - c) / 1.4); m = BB.lev_mouth(); bc = (m[0], m[1] + .3 + .6 * k, m[2] + .6 + 2.8 * k)
        cam = dict(eye=(x, 4.5, z + 9.6), tgt=(x, 3.9, z - 2), fov=52)
        return dict(dyn=b, cam=cam, env=dict(cave_env([((x, 4, z + 1), 7., gold(.9)), ((x, 6, z + 6), 14., (.3, .8, 1.1))]), amb=1.0), tone='ember', bloom=.5,
                    decals=kz([BB.bubble(cam, bc, .25 + 1.3 * k, 1. if T_ > c else 0., big=True, wob=1., t=T_)]))
    return f
@beat
def whip_hero(t0):
    """fast whip-in to Jake's glowing gold eyes in the bright square (the hint: it has his power)"""
    def f(T_, u, d):
        b = B(); sym(b, T_, glow=1.); o = jake(b, JM, YH, expr='shock', blink=0.); glow_eyes(b, o, 1., BB.GOLDP)
        e = pt(o['head'], (0, .25, .26)); k = eo(u / .35); fw = (math.sin(YH), 0, math.cos(YH))
        cam = dict(eye=lerp((e[0] + fw[0] * 2.6 + .4, e[1] + .1, e[2] + fw[2] * 2.6), (e[0] + fw[0] * .95, e[1], e[2] + fw[2] * .95), k), tgt=e, fov=46)
        return dict(dyn=b, cam=cam, env=dict(CFG['day'], lights=[((e[0] + fw[0] * 1.5, e[1] + .5, e[2] + fw[2] * 1.5), 4., gold(.8))]), tone='pop', bloom=.35, lines=(t0, t0 + .35), shake=(t0 + .3, .3, 8))
    return f

# ---------------------------------------------------------------- cold open: a later PLAN line replayed at t=0 (flash-forward), then a rewind flicker
_build0 = build
def build(plan):
    """like the old build, plus ('s00', 0., 'cold_open', dict(src='s39', at=<time ref>, dur=1.25)): plays shot `src` from absolute time `at`"""
    ref = {p[0]: i for i, p in enumerate(plan)}; rest = []
    for name, st, bt, kw in plan:
        if bt != 'cold_open': rest.append((name, st, bt, kw)); continue
        i = ref[kw['src']]; sn, sst, sbt, skw = plan[i]; s0 = R(sst); s1 = R(plan[i + 1][1]); a0 = R(kw['at']); dur = kw.get('dur', 1.25)
        fn = BEATS[sbt](s0, **skw)
        def cold(T_, u, d, fn=fn, s0=s0, s1=s1, a0=a0, dur=dur):
            Ts = a0 + u; o = {k_: v_ for k_, v_ in fn(Ts, Ts - s0, s1 - s0).items() if v_ is not None}
            for k_ in ('label', 'title', 'bubbles'): o.pop(k_, None)
            for k_ in ('flash', 'shake', 'punch', 'lines'):          # re-time the source's timed effects onto the cold-open clock
                if k_ in o:
                    v = o[k_]; o[k_] = (v - a0 + float(st)) if isinstance(v, (int, float)) else (v[0] - a0 + float(st),) + tuple(v[1:])
            o['nocap'] = True
            if u > dur - .1: o['fx'] = 'blue'; o['glitch'] = (float(st) + dur - .1, .1)
            EX['last'] = o; return o
        shot(name, R(st))(cold)
    _build0(rest)

# ---------------------------------------------------------------- faster decals (warp only the decal's bounding box)
def _draw_decal_fast(fr, cam, img, corners):
    h, w = img.shape[:2]; dst = np.float32([story.project(cam, c) for c in corners]); src = np.float32([[0, 0], [w, 0], [w, h], [0, h]])
    x0, y0 = max(0, int(np.floor(dst[:, 0].min())) - 2), max(0, int(np.floor(dst[:, 1].min())) - 2)
    x1, y1 = min(W, int(np.ceil(dst[:, 0].max())) + 2), min(H, int(np.ceil(dst[:, 1].max())) + 2)
    if x1 <= x0 or y1 <= y0: return
    Mx = cv2.getPerspectiveTransform(src, dst - np.float32([x0, y0])); warp = cv2.warpPerspective(img, Mx, (x1 - x0, y1 - y0), flags=cv2.INTER_LINEAR)
    a = warp[..., 3:].astype(np.float32) / 255; reg = fr[y0:y1, x0:x1]
    fr[y0:y1, x0:x1] = (reg.astype(np.float32) * (1 - a) + warp[..., :3].astype(np.float32) * a).astype(np.uint8)
story.draw_decal = _draw_decal_fast

# =============================================================== BOTS (16 Dec 2026, 'Scrap Boy': P1 the only one without it / S6 the creature everyone fears trusts only him)
# World props from props_bot.py (Boltmore, a city of giant robots: MK pills, the Great Forge, mech() giant robots, Goliath, Old Rust,
# the scrapyard at DQ with broken robots, Knox Steele, old Gus). Generic pieces worth reusing: a giant companion that wakes up
# (rust_fix modes), a rival's giant going rogue (goliath_rogue / goliath_smash / robots_fall / knox_falls), a giant arriving with Jake
# on its shoulder (rust_arrive), catch + one punch (rust_catch / rust_punch), the signature tag flip in front of the giant (bot_flip),
# and the sting where a field of sleeping robots wakes in Jake's colour (yard_wake / yard_ring).
import props_bot as PB
GP = qp(3.0, 0, 4.2); RP = qp(-2.6, 0, 11.6)            # Goliath's and Old Rust's fight spots (open floor south of the dais)
YG = to_yaw(GP, RP); YR = to_yaw(RP, GP)
KG = qp(5.6, 0, 10.4)                                   # Knox at Goliath's feet (intro)
def teal(k=1.): return (.5 * k, 2.0 * k, 1.6 * k)
def red(k=1.): return (2.0 * k, .35 * k, .25 * k)
def bot_crowd(b, T_, cam, look, n=6, seed=1, react='happy', jump=0., scared=0., spots=None):
    return G.acrowd(b, spots or FLOOR, T_, look, react, jump=jump, scared=scared, seed=seed, cam=cam, cull=3.)
@beat
def bot_hook(t0, title=None):
    """HOOK (P1): Jake in the middle of the crowd holding his one tiny bolt; everyone's MK pill glowing, giant robots towering behind them
    (two of them waving); his MK 0 is a broken red gear. Title pops at once; quick pull back."""
    def f(T_, u, d):
        b = B(); sym(b, T_); o = jake(b, JH, 0., expr='sad', head=(0, .1, 0), arms={'r': (-1.6, -.15)}, bolt_hand='r', blink=blink(T_))
        cam = cam_on(JH, 0., 'medium', side=8, dist=3.4); cam['tgt'] = (cam['tgt'][0], cam['tgt'][1] + .55, cam['tgt'][2]); cam['eye'] = (cam['eye'][0], cam['eye'][1] - .35, cam['eye'][2])
        cam = mv(cam, cam['eye'], lerp(cam['tgt'], cam['eye'], 1.45), u, min(d, 1.6))
        G.acrowd(b, HOOKR, T_, CFG['symbol_top'](), 'happy', seed=5, cam=cam, cull=2.0)
        for i, (p, yw, s, ci) in enumerate(((qp(-2.5, 0, 5.4), .25, 1.5, 1), (qp(2.6, 0, 4.9), -.25, 1.55, 3))):
            c = PB.BOTCOLS[ci]; PB.mech(b, p, yw, s, c[0], c[1], eye='#9FF4FF', arms={'r' if i else 'l': (-2.5 + .35 * math.sin(T_ * 5 + i), .5)}, head=(.2 * math.sin(T_ * 1.3 + i), 0))
        L = ctg_m(cam, [p for p in HOOKR if math.dist(p, cam['eye']) > math.dist(JH, cam['eye']) + .6], 3, .34, near=(pt(o['head']), 470)) + [htag(cam, o, CFG['hero_tag'], .42, 1., .55)]
        P.burst(b, pt(o['r'], (0, .15, .1)), T_, t0 + .25 + (int((T_ - t0) / .9)) * .9, '#DDE4F0', n=6, r=.25, size=.05)
        return dict(dyn=b, cam=cam, env=CFG['day'], tone='pop', bloom=.3, decals=kz(L), title=(title or CFG['title'], .05, 2.6, 300))
    return f
@beat
def bot_close(t0):
    """punch-in close-up on Jake in the hook crowd, his one bolt held up, MK 0 over him ('Except me.')"""
    def f(T_, u, d):
        b = B(); sym(b, T_); o = jake(b, JH, 0., expr='sad', head=(0, .12, 0), arms={'r': (-1.55, -.25)}, bolt_hand='r', blink=blink(T_))
        cam = cam_on(JH, 0., 'close', side=-12); cam = mv(cam, cam['eye'], lerp(cam['eye'], cam['tgt'], .15), u, d)
        G.acrowd(b, HOOKR[4:], T_, CFG['symbol_top'](), 'happy', seed=5, cam=cam)
        return dict(dyn=b, cam=cam, env=CFG['day'], tone='pop', decals=kz([htag(cam, o, CFG['hero_tag'], .13, 1. + .35 * math.exp(-u * 6), .42)]), punch=(t0, 1.06, (540, 700)))
    return f
@beat
def rider_close(t0):
    """close: Jake sitting on Old Rust's shoulder, jaw set, its blazing teal eye beside him, the square below"""
    def f(T_, u, d):
        b = B(); sym(b, T_); o = PB.old_rust(b, RP, YR, wake=2.); jo = rider(b, o, T_, expr='angry', arms={'l': (-1.2, .3)}, blink=blink(T_))
        aura(b, jo, T_, .6, TEAL_H); hp = pt(jo['head']); fw = (math.sin(YR), 0, math.cos(YR))
        cam = dict(eye=lerp((hp[0] + fw[0] * 3.4 - .8, hp[1] - .1, hp[2] + fw[2] * 3.4), (hp[0] + fw[0] * 3.0 - .7, hp[1] - .1, hp[2] + fw[2] * 3.0), ease(u / d)), tgt=(hp[0], hp[1] - .45, hp[2]), fov=54)
        return dict(dyn=b, cam=cam, env=dict(CFG['day'], lights=[(o['eye'], 6., teal(1.))]), tone='pop', bloom=.4, decals=kz([htag(cam, jo, CFG['hero_tag'], .2, 1., .55)]))
    return f
def ctg_m(cam, spots, seed=0, h=.42, k=1., near=None):
    sp = spots
    if near is not None:
        hx, hy_ = story.project(cam, near[0]); sp = []
        for p in spots:
            x_, y_ = story.project(cam, (p[0], p[1] + 2.75, p[2]))
            if abs(x_ - hx) > near[1] or abs(y_ - hy_) > near[1] * .55: sp.append(p)
    return PB.mtags_for(cam, sp, k, seed, h=h)
@beat
def bot_example(t0, kind='barber', txt='40', cue=None, label=None):
    """the rule on one everyday archetype with their giant robot: barber (the robot snips with car-sized scissors over the chair) |
    gran (Grandma Rosa riding in her robot's palm, waving); the person's MK pill pops on the cue"""
    def f(T_, u, d):
        b = B(); c = R(cue, t0 + .4)
        if kind == 'barber':
            bp = (-5.4, .16, -20.); G.barber(b, (-5.3, .16, -18.4), math.pi / 2, T_)
            o = G.boone(b, bp, math.pi / 2 - .4, expr='happy', arms={'l': (-1.4, -.2)}, mouth=.3 * abs(math.sin(T_ * 7)), blink=blink(T_))
            cu = A.person(b, (-5.3, .16 + .6 - .8, -18.4), math.pi / 2, 'c2', sit=1., expr='shock', head=(.4, .1, 0), blink=0.)
            b.addM(cu['root'] @ T((0, A.LEG + .45, .05)) @ Sc((.95, .9, .7)), '#F4F1EA', mesh=RBOX)
            rb = PB.mech(b, (-8.4, .16, -19.2), math.pi / 2 + .25, 1.05, '#F15BB5', '#F4F1EA', eye='#9FF4FF', arms={'r': (-1.75, .15)}, head=(0, .4, 0))
            fp = rb['fist_r']; op = .35 * abs(math.sin(T_ * 9))                               # giant scissors snipping
            for sg in (-1, 1): b.addM(T((fp[0], fp[1] - .2, fp[2])) @ Rm(rotY(math.pi / 2 + .25)) @ Rm(rotZ(sg * op)) @ T((0, 0, .9)) @ Sc((.12, .08, 1.8)), '#C9CCD4', emis=.1)
            G.acrowd(b, [(-6.4, .16, -23.4), (-4.0, .16, -15.6)], T_, pt(o['head']), 'happy', seed=2)
            cam = dict(eye=lerp((1.2, 2.2, -14.6), (.6, 2.3, -15.4), ease(u / d)), tgt=(-6.4, 3.0, -19.4), fov=60); lab = label or 'MR. BOONE'; env = CFG['street']
        else:
            rp_ = (1.6, 0., -29.); yw = -.35 + .08 * math.sin(T_ * .9); wk = (T_ - t0) * 5.
            rb = PB.mech(b, (rp_[0] - .3 * u, 0, rp_[2] + .9 * u), yw, 1.15, '#9B5DE5', '#FEE440', eye='#9FF4FF', walk=wk, arms={'l': (-1.45, -.05)}, head=(0, .25, 0))
            hp_ = rb['fist_l']; o = A.person(b, (hp_[0], hp_[1] + .3, hp_[2]), yw, 'gran', sit=1., expr='happy', arms={'r': (-2.6 + .3 * math.sin(T_ * 8), -.3)}, head=bob(T_), blink=blink(T_))
            b.add((hp_[0], hp_[1] + .3, hp_[2]), (.9, .12, .9), '#FEE440')
            G.acrowd(b, [(-5.4, .16, -28.), (5.6, .16, -24.5), (-6.0, .16, -33.)], T_, hp_, 'happy', jump=.4, seed=3)
            cam = dict(eye=lerp((-2.6, 2.3, -18.8), (-2.2, 2.4, -19.8), ease(u / d)), tgt=(rp_[0] - .2, 3.7, rp_[2] + .5), fov=60); lab = label or 'GRANDMA ROSA'; env = CFG['street']
        L = [htag(cam, o, (txt, PB.GOLDM if int(txt) >= 80 else PB.CYAN), .5, pop(T_, c - .05, .3), .75)]
        return dict(dyn=b, cam=cam, env=env, tone='pop', label=(lab, t0 + .1), decals=kz(L))
    return f
@beat
def rival_robot(t0, cue=None):
    """low angle: Knox at the feet of his giant Goliath, arms crossed, smug; Goliath towers behind, gold eyes; MK 99 pops on the cue"""
    def f(T_, u, d):
        T_now[0] = T_; b = B(); sym(b, T_); y = to_yaw(KG, JH) - .2
        o = rival(b, KG, y, expr='happy', arms={'l': (-.9, -.6), 'r': (-.9, -.6)}, head=(0, -.18, 0), blink=blink(T_))
        PB.goliath(b, (KG[0] + 1.6, 0, KG[2] - 3.4), y + .2, arms={'l': (-.3, .2), 'r': (-.3, .2)}, head=(0, .12, 0))
        cam = dict(eye=lerp((KG[0] - 3.6, .9, KG[2] + 1.6), (KG[0] - 3.2, 1.0, KG[2] + 1.4), ease(u / d)), tgt=(KG[0] + .5, 3.0, KG[2] - 1.0), fov=64)
        G.acrowd(b, [qp(x, 0, z) for x, z in ((2.4, 13.4), (8.4, 12.6), (1.6, 8.6))], T_, (KG[0], 5, KG[2]), 'happy', jump=.5, seed=7, cam=cam)
        return dict(dyn=b, cam=cam, env=CFG['day'], tone='pop', bloom=.3, label=(CFG['rival_name'], t0 + .1, 250),
                    decals=kz([htag(cam, o, CFG['rival_tag'], .5, pop(T_, R(cue, t0 + .4) - .05, .3), .8)]), shake=(R(cue, t0 + .4), .3, 4))
    return f
@beat
def goliath_tower(t0):
    """wide: Goliath next to the clock tower, taller than it; tiny people around its feet; slow tilt up"""
    def f(T_, u, d):
        b = B(); sym(b, T_); x, _, z = PB.CLOCK; gp = (x + 5.2, 0, z + 2.0)
        PB.goliath(b, gp, .5, s=4.6, arms={'r': (-2.7 + .2 * math.sin(T_ * 3), .4)}, head=(0, -.2, 0))
        cam = dict(eye=lerp(qp(-2, 1.6, 16), qp(-2.2, 1.8, 15), ease(u / d)), tgt=lerp((gp[0], 11, gp[2]), (gp[0], 17, gp[2]), ease(u / d)), fov=66)
        G.acrowd(b, FLOOR[:14], T_, (gp[0], 12, gp[2]), 'shock', seed=4, cam=cam, cull=4.)
        return dict(dyn=b, cam=cam, env=CFG['day'], tone='pop', bloom=.3)
    return f
@beat
def forge_roar(t0, cue=None, spit=None):
    """Jake at the Great Forge: it roars (flames, shake) on the cue... and spits out one tiny bolt on `spit`; the bolt bounces to his feet"""
    def f(T_, u, d):
        c = R(cue, t0 + .5); sp = R(spit, t0 + 2.); rr = ease((T_ - c) / .3) * (1 - ease((T_ - sp) / .4))
        b = B(); sym(b, T_, roar=rr); jp = qp(0, DAIS_H, 4.0)
        o = jake(b, jp, math.pi, expr='shock' if T_ > sp + .4 else 'worried', arms={'l': (-.6, .5), 'r': (-.6, -.5)} if T_ > c else None, blink=0.)
        if T_ > sp:                                                         # the bolt flies out and bounces
            k = (T_ - sp); m = PB.forge_mouth(); z = m[2] + min(k, .6) * 2.0; y = m[1] - 1.6 * min(k, .6) + .4 * abs(math.sin(k * 9)) * math.exp(-k * 3)
            y = max(y, DAIS_H + .08); PB.bolt(b, (m[0] + .1, y, z), 2.2, k * 6)
            P.burst(b, (m[0], y, z), T_, sp, '#FFC24A', n=8, r=.6, size=.08)
        cam = dict(eye=lerp(qp(4.6, 1.5, 7.6), qp(4.0, 1.6, 6.8), ease(u / d)), tgt=qp(.1, 2.3, 2.6), fov=58)
        crowd_all(b, T_, cam, 'shock' if T_ > c else 'neutral', look=jp)
        return dict(dyn=b, cam=cam, env=dict(CFG['day'], lights=[(PB.forge_mouth(), 9., (2.0 * rr + .3, 1.0 * rr + .15, .2))]), tone='pop', bloom=.4,
                    flash=c, shake=(c, .8, 9), punch=(sp + .5, 1.08, (540, 900)))
    return f
@beat
def scrap_day(t0, cue=None):
    """the scrapyard by day: Jake hauling a heavy scrap plate past the slumped robots, two passers-by laughing at the fence; MK 0 over him"""
    def f(T_, u, d):
        b = B(); x, y, z = DQ; p = (x - 1.5 + .9 * u, 0, z + 3.5 - .3 * u)
        o = jake(b, p, 1.3, walk=wp(u), expr='sad', arms={'l': (-1.0, .3), 'r': (-1.0, -.3)}, blink=blink(T_))
        hp = lerp(pt(o['l']), pt(o['r']), .5); b.addM(T((hp[0] + .2, hp[1] + .1, hp[2])) @ Rm(rotY(1.3)) @ Sc((1.2, .7, .08)), '#7A5236', tex=.3)
        for i, q in enumerate(((x + 4.0, 0, z + 9.5), (x + 5.2, 0, z + 9.0))):
            G.extra(b, q, to_yaw(q, p), i + 2, expr='happy', mouth=.5 + .3 * math.sin(T_ * 12 + i), arms={'r': (-1.5, .05)}, head=(0, -.08 * abs(math.sin(T_ * 9 + i)), 0), blink=blink(T_, i))
        cam = dict(eye=lerp((x + 3.4, 2.4, z + 13.), (x + 2.6, 2.2, z + 11.6), ease(u / d)), tgt=(x - .2, 1.6, z + 1.), fov=56)
        return dict(dyn=b, cam=cam, env=CFG['day'], tone='pop', decals=kz([htag(cam, o, CFG['hero_tag'], .42, pop(T_, R(cue, t0 + .3)), .7)]))
    return f
def yenv(b, k=1., extra=(), amb=.95):
    """scrapyard night light: the yard lamps + a big moon fill so robots read"""
    x, y, z = DQ; L = [((lp[0], 8.6, lp[2]), 16., (1.3 * k, 1.15 * k, .8 * k)) for lp in PB.YARD_LAMPS]
    return dict(NIGHT_INT, amb=amb, sun=(.2, .22, .32), shc=DQ, lights=L + [((x, 9, z + 6), 22., (.55, .6, .9))] + list(extra))
def rust_m(b, T_, wake=0., sit=1., **kw):
    return PB.old_rust(b, PB.RUST, 0., wake=wake, sit=sit, **kw)
@beat
def rust_reveal(t0, cue=None, view=0):
    """night: the back of the yard; Old Rust slumped against the scrap, huge and dark; Jake small in front looking up (view 0: low wide;
    view 1: over Jake's shoulder, high, Rust filling the frame)"""
    def f(T_, u, d):
        b = B(); x, y, z = DQ; jp = (PB.RUST[0] + 1.3, 0, PB.RUST[2] + 4.4)
        rust_m(b, T_, 0., head=(0, .35, 0)); PB.steam(b, (PB.RUST[0] - 1.5, 2.5, PB.RUST[2] + .5), T_, .6)
        o = jake(b, jp, to_yaw(jp, PB.RUST), expr='worried', head=(0, -.35, 0), blink=blink(T_))
        if view: cam = dict(eye=lerp((jp[0] + 1.1, 2.3, jp[2] + 2.4), (jp[0] + .9, 2.3, jp[2] + 1.9), ease(u / d)), tgt=(PB.RUST[0], 3.4, PB.RUST[2]), fov=58)
        else: cam = dict(eye=lerp((PB.RUST[0] + 3.4, .7, PB.RUST[2] + 11.5), (PB.RUST[0] + 3.0, .8, PB.RUST[2] + 10.2), ease(u / d)), tgt=(PB.RUST[0] + .4, 3.0, PB.RUST[2]), fov=58)
        return dict(dyn=b, cam=cam, env=yenv(b), tone='night', bloom=.35, label=None if view else ('OLD RUST', t0 + .2))
    return f
@beat
def rust_scary(t0, cue=None):
    """close on Old Rust's dark, dented face: one cracked eye, steam hiss; punch-in on the cue (the legend)"""
    def f(T_, u, d):
        b = B(); c = R(cue, t0 + .5); o = rust_m(b, T_, .12 * (int(T_ * 7) % 3 == 0), head=(0, .35, 0)); e = o['eye']
        PB.steam(b, (e[0] + 1.2, e[1] - .8, e[2]), T_, .7)
        cam = dict(eye=lerp((e[0] + 1.4, e[1] - .3, e[2] + 5.6), (e[0] + 1.0, e[1] - .2, e[2] + 4.4), ease(u / d)), tgt=(e[0], e[1] - .3, e[2]), fov=50)
        return dict(dyn=b, cam=cam, env=yenv(b, .8, [((e[0], e[1] + 1, e[2] + 3), 6., (.6, .7, 1.1))]), tone='night', bloom=.3, punch=(c, 1.1, (540, 800)), shake=(c, .3, 5))
    return f
@beat
def rust_fix(t0, mode='talk', cue=None):
    """night repairs, getting closer each time: talk (Jake sits on its foot, chatting) | weld (welding sparks on its arm) |
    eye (close: one eye flickers on, teal) | finger (its huge finger twitches by Jake; he jumps) | lift (it picks him up in its palm,
    gently; Jake laughs) | smile (Jake in its palm by its face, both eyes soft teal)"""
    def f(T_, u, d):
        b = B(); x, y, z = DQ; c = R(cue, t0 + .6); ex = []; env_extra = []
        if mode in ('talk', 'weld'):
            o = rust_m(b, T_, 0., head=(0, .35, 0))
            if mode == 'talk':
                jp = (PB.RUST[0] + 2.2, .55, PB.RUST[2] + 4.0)
                jo = jake(b, jp, to_yaw(jp, o['eye']) - .3, sit=1., expr='happy', mouth=talk(T_, t0 + .2, t0 + d), arms={'r': (-1.2 + .3 * math.sin(T_ * 4), -.3)}, head=(0, -.25, 0), blink=blink(T_))
                b.add((jp[0], .25, jp[2]), (1.2, .5, 1.0), '#6A4A36')
                env_extra = [((jp[0] + 1.5, 3.0, jp[2] + 2.5), 9., (1.4, 1.3, 1.2)), (o['eye'], 6., (.6, .7, 1.))]
                mid = lerp(pt(jo['head']), o['eye'], .3); cam = dict(eye=lerp((PB.RUST[0] + 6.6, 2.0, PB.RUST[2] + 6.4), (PB.RUST[0] + 6.0, 2.1, PB.RUST[2] + 5.6), ease(u / d)), tgt=mid, fov=56)
            else:
                fp = o['fist_r']; jp = (fp[0] + 1.4, 0, fp[2] - .5)
                jo = jake(b, jp, to_yaw(jp, fp), expr='angry', arms={'r': (-1.5, -.1), 'l': (-1.3, .2)}, blink=0.)
                hp = pt(jo['r']); sp_ = lerp(hp, fp, .45)
                for i in range(10):
                    a = i * 2.1 + T_ * 30; r = .2 + ((T_ * 6 + i * .13) % 1) * .7
                    b.add((sp_[0] + math.cos(a) * r, sp_[1] + abs(math.sin(a)) * r * .6, sp_[2] + math.sin(a) * r), (.05, .05, .05), '#FFE6A0', mesh=SPH, emis=1., fog=.1)
                b.add(sp_, (.18, .18, .18), '#FFFFFF', mesh=SPH, emis=1.); env_extra = [(sp_, 5., (1.6, 1.5, 1.2))]
                cam = dict(eye=lerp((fp[0] - 1.2, 1.9, fp[2] + 5.4), (fp[0] - 1.0, 1.9, fp[2] + 4.7), ease(u / d)), tgt=(fp[0] + .8, 1.3, fp[2] - .2), fov=56)
            ex = [htag(cam, jo, CFG['hero_tag'], .34, 1., .7)]
        elif mode == 'eye':
            on = ease((T_ - c) / .25) * (.6 + .4 * (int(T_ * 9) % 4 != 0) if T_ < c + .8 else 1.)
            o = rust_m(b, T_, .9 * on, head=(0, .35, 0)); e = o['eye']
            jp = (e[0] + .6, 0, e[2] + 3.4); jake(b, jp, to_yaw(jp, e), expr='shock' if T_ > c else 'neutral', head=(0, -.45, 0), blink=0.)
            cam = dict(eye=lerp((e[0] - .6, e[1] - .2, e[2] + 4.6), (e[0] - .4, e[1] - .15, e[2] + 3.6), ease(u / d)), tgt=(e[0], e[1] - .25, e[2]), fov=48)
            env_extra = [(e, 4., teal(.9 * on))]
        elif mode == 'finger':
            o = rust_m(b, T_, .9, arms={'r': (-.9 - .25 * ease((T_ - c) / .3) * (1 + .3 * math.sin(T_ * 20) * (T_ < c + .5)), .35)}, head=(0, .45, 0))
            fp = o['fist_r']; jp = (fp[0] + 1.5, 0, fp[2] - .3)
            jo = jake(b, jp, to_yaw(jp, fp), expr='shock' if T_ > c else 'neutral', jump=hop(T_, c + .05, .45, .35), arms={'l': (-1.2, 1.3), 'r': (-1.2, -1.3)} if T_ > c else None, blink=0.)
            cam = dict(eye=(fp[0] + .7, 1.8, fp[2] + 5.8), tgt=(fp[0] + 1.1, 1.5, fp[2] - .1), fov=56); ex = [htag(cam, jo, CFG['hero_tag'], .3, 1., .7)]
            env_extra = [(o['eye'], 5., teal(.7))]
        else:   # lift / smile
            k = ease((T_ - c) / 1.2) if mode == 'lift' else 1.
            o = rust_m(b, T_, 1.0, arms={'r': (-.5 - 1.1 * k, .3 - .25 * k)}, head=(0, .45 - .4 * k, 0))
            fp = o['fist_r']; jp = (fp[0], fp[1] + .32, fp[2])
            b.add((fp[0], fp[1] + .3, fp[2]), (1.1, .14, 1.1), '#8A5A3A')
            jo = jake(b, jp, .5 if mode == 'smile' else 0.3, sit=.0, expr='happy', arms={'l': (-2.5, .5), 'r': (-2.5, -.5)} if mode == 'lift' and k > .6 else None, blink=blink(T_))
            if mode == 'lift':
                cam = dict(eye=lerp((PB.RUST[0] + 2.8, 1.5, PB.RUST[2] + 10.5), (PB.RUST[0] + 2.4, 1.7, PB.RUST[2] + 9.4), ease(u / d)), tgt=(PB.RUST[0] + .9, 1.6 + 2.2 * k, PB.RUST[2] + 2.), fov=60)
            else:
                e = o['eye']; mid = lerp(e, (jp[0], jp[1] + 1.5, jp[2]), .65); cam = dict(eye=lerp((mid[0] + 1.6, mid[1] - .4, mid[2] + 6.8), (mid[0] + 1.3, mid[1] - .3, mid[2] + 6.0), ease(u / d)), tgt=mid, fov=54)
                P.burst(b, head_top(jo, .2), T_, t0 + .3, TEAL_H, n=10, r=1.0)
            env_extra = [(o['eye'], 6., teal(.8)), (jp, 5., (.8, .8, 1.))]
            ex = [htag(cam, jo, CFG['hero_tag'], .3, 1., .7)]
        return dict(dyn=b, cam=cam, env=yenv(b, 1., env_extra), tone='night', bloom=.4, decals=kz(ex), shake=(c, .3, 4) if mode in ('finger', 'lift') else None)
    return f
TEAL_H = PB.TEAL
def side_cam(a, c, dist=3.6, h=1.7, fov=54, south=True, lift=0.):
    """camera looking at the midpoint of a and c from the side (perpendicular to a-c), on the open (+z) side"""
    m = lerp(a, c, .5); dx, dz = c[0] - a[0], c[2] - a[2]; L = math.hypot(dx, dz) or 1.; nx, nz = -dz / L, dx / L
    if (nz < 0) == south: nx, nz = -nx, -nz
    return dict(eye=(m[0] + nx * dist, h, m[2] + nz * dist), tgt=(m[0], m[1] + lift, m[2]), fov=fov)
def parade_bots(b, T_, n=4, march=True):
    for i, (x, z, ci) in enumerate(((-7.5, -1.0, 0), (-7.0, 8.0, 2), (7.6, 13.0, 4), (-2.0, 16.5, 6))[:n]):
        c = PB.BOTCOLS[ci]; PB.mech(b, qp(x, 0, z), math.pi / 2 if x < 0 else -math.pi / 2, 1.2, c[0], c[1], eye='#9FF4FF', walk=(T_ * 4 + i) if march else 0.,
                                    arms={'l': (-2.6 + .3 * math.sin(T_ * 6 + i), .4)} if i % 2 else None)
@beat
def parade_wide(t0):
    """the Robot Parade: bunting, confetti, robots marching round the square, the crowd cheering; Goliath glowing in the middle"""
    def f(T_, u, d):
        b = B(); sym(b, T_); parade_bots(b, T_)
        PB.goliath(b, GP, YG + .4, arms={'l': (-2.7, .4), 'r': (-2.7, .4)}, head=(0, -.15, 0))
        cam = dict(eye=lerp(qp(-8, 5.5, 27), qp(-6, 5.0, 24), ease(u / d)), tgt=qp(1, 4.5, 4), fov=62)
        G.acrowd(b, FLOOR, T_, (GP[0], 6, GP[2]), 'happy', jump=.6, seed=6, cam=cam, cull=4.)
        rg = np.random.default_rng(int(T_ * 8))
        for i in range(36): b.add(qp(rg.uniform(-10, 10), 11 - ((T_ - t0) * 3 + i * .6) % 11, rg.uniform(-4, 18)), (.18, .18, .03), PB.BOTCOLS[i % 8][0], emis=.5)
        return dict(dyn=b, cam=cam, env=CFG['day'], tone='pop', bloom=.3, decals=kz(ctg_m(cam, FLOOR, 2, .4)))
    return f
def gol(b, T_, rogue=0., **kw):
    o = PB.goliath(b, GP, YG, rogue=rogue, **kw)
    if rogue > .5: PB.steam(b, (GP[0] - .8, 6.5, GP[2]), T_, 1.); PB.steam(b, (GP[0] + 1.2, 6.0, GP[2] - .4), T_ + .5, .9)
    return o
def knox_on(b, o, T_, **kw):
    s = o['shoulder_r']; return CFG['rival'](b, (s[0], s[1] - .05, s[2]), YG, **kw)
@beat
def knox_ride(t0, cue=None):
    """low: Knox on Goliath's shoulder slams a big red lever forward on the cue; Goliath's chest flares, steam bursts out"""
    def f(T_, u, d):
        T_now[0] = T_; b = B(); sym(b, T_); c = R(cue, t0 + .5); k = ease((T_ - c) / .3)
        o = gol(b, T_, .0, chest='#FFFFFF' if T_ > c else None, arms={'l': (-.4, .2), 'r': (-.4, .2)})
        ko = knox_on(b, o, T_, expr='angry' if T_ > c else 'happy', arms={'r': (-1.0 - .9 * k, -.1)}, blink=0.)
        hp = pt(ko['r']); b.addM(T((hp[0], hp[1] - .3, hp[2])) @ Rm(rotX(-.6 * k)) @ Sc((.08, .6, .08)), '#C62828', mesh=CYL); b.add((hp[0], hp[1] + .05, hp[2]), (.16, .16, .16), '#FF3A2A', mesh=SPH, emis=.4)
        PB.steam(b, (GP[0], 6.8, GP[2]), T_, k)
        e = o['eye']; cam = dict(eye=lerp(qp(-1.6, 1.4, 14.5), qp(-1.2, 1.5, 13.2), ease(u / d)), tgt=(GP[0], 6.6, GP[2]), fov=58)
        return dict(dyn=b, cam=cam, env=dict(CFG['day'], lights=[(o['eye'], 8., (1.6 * k, 1.2 * k, .4))]), tone='pop', bloom=.4, shake=(c, .5, 6),
                    decals=kz([htag(cam, ko, CFG['rival_tag'], .5, 1., .8)]))
    return f
@beat
def goliath_rogue(t0, cue=None):
    """close on Goliath's head: the gold eyes flicker... and go RED on the cue (punch, shake, red light)"""
    def f(T_, u, d):
        b = B(); sym(b, T_); c = R(cue, t0 + .6); rg_ = 1. if T_ > c else (.0 if int(T_ * 14) % 3 else .9)
        o = gol(b, T_, rg_, head=(0, .1, 0)); e = o['eye']
        fw = (math.sin(YG), 0, math.cos(YG))
        cam = dict(eye=lerp((e[0] + fw[0] * 6 + 1.2, e[1] - .6, e[2] + fw[2] * 6), (e[0] + fw[0] * 4.6 + .9, e[1] - .4, e[2] + fw[2] * 4.6), ease(u / d)), tgt=(e[0], e[1] - .4, e[2]), fov=50)
        return dict(dyn=b, cam=cam, env=dict(CFG['day'], lights=[(e, 6., red(1.2 * rg_))]), tone='pop', bloom=.45, punch=(c, 1.12, (540, 700)), shake=(c, .5, 8), flash=c)
    return f
@beat
def goliath_smash(t0, cue=None):
    """Goliath (red eyes, steam) brings both fists down on the square: shockwave ring, dust, flying tiles, the crowd screaming"""
    def f(T_, u, d):
        b = B(); sym(b, T_); c = R(cue, t0 + .5); k = ease((T_ - c + .45) / .45)
        o = gol(b, T_, 1., arms={'l': (-2.8 + 2.3 * k, .25), 'r': (-2.8 + 2.3 * k, .25)}, lean=.25 * k, head=(0, .2, 0))
        hit = (GP[0] + math.sin(YG) * 3.2, .1, GP[2] + math.cos(YG) * 3.2)
        if T_ > c:
            q = eo((T_ - c) / .5); b.add(hit, (16 * q, .04, 16 * q), '#FFD9A0', mesh=CYL, emis=.8 * (1 - q), fog=.2)
            rg = np.random.default_rng(4)
            for i in range(14):
                a = rg.uniform(0, 6.3); v = rg.uniform(2, 6); tt = T_ - c
                b.addM(T((hit[0] + math.cos(a) * v * tt, .2 + v * tt - 5 * tt * tt + .2, hit[2] + math.sin(a) * v * tt)) @ Rm(rotX(tt * 8 + i)) @ Sc((.4, .1, .4)), '#C9C0AE')
        cam = dict(eye=lerp(qp(-6.5, 1.6, 19), qp(-5.8, 1.7, 17.5), ease(u / d)), tgt=(GP[0], 4.2, GP[2]), fov=62)
        G.acrowd(b, [p for p in FLOOR if p[2] - Q[2] > 9], T_, o['eye'], 'shock', scared=1., seed=6, cam=cam, cull=3.)
        return dict(dyn=b, cam=cam, env=dict(CFG['day'], lights=[(o['eye'], 8., red(1.))]), tone='pop', bloom=.4, flash=c, shake=(c, .8, 12),
                    puffs=[(hit, c, 1.6)])
    return f
@beat
def robots_fall(t0, cue=None, ground=None):
    """four parade robots charge Goliath and grab it; it shrugs and they fly off and crash down on the cue (dust, shake)"""
    def f(T_, u, d):
        b = B(); sym(b, T_); c = R(ground, t0 + 1.4); o = gol(b, T_, 1., arms={'l': (-1.6, 1.3 * ease((T_ - c + .4) / .4)), 'r': (-1.6, 1.3 * ease((T_ - c + .4) / .4))})
        for i, (a0, ci) in enumerate(((-1.4, 0), (1.5, 2), (2.6, 4), (-2.5, 6))):
            cc = PB.BOTCOLS[ci]; a = YG + a0
            if T_ < c - .4:
                k = ease((T_ - t0) / max(.4, c - .4 - t0)); r = 9 - 5.4 * k
                PB.mech(b, (GP[0] + math.sin(a) * r, 0, GP[2] + math.cos(a) * r), a + math.pi, 1.15, cc[0], cc[1], eye='#9FF4FF', walk=T_ * 8 + i, arms={'l': (-1.6, .1), 'r': (-1.6, .1)}, lean=.2)
            else:
                k = clamp((T_ - c + .4) / .55); r = 3.6 + 5.5 * eo(k); hh = 3.5 * 4 * k * (1 - k)
                PB.mech(b, (GP[0] + math.sin(a) * r, hh, GP[2] + math.cos(a) * r), a + math.pi, 1.15, cc[0], cc[1], eye='#9FF4FF', eye_k=1. - .9 * (k >= 1),
                        lean=-1.5 * k, arms={'l': (-2.6, .8), 'r': (-2.6, .8)})
        cam = dict(eye=lerp(qp(-7.5, 4.5, 18), qp(-7.0, 5.0, 16.8), ease(u / d)), tgt=(GP[0], 3.2, GP[2]), fov=64)
        return dict(dyn=b, cam=cam, env=dict(CFG['day'], lights=[(o['eye'], 8., red(1.))]), tone='pop', bloom=.4, shake=(c + .15, .7, 11),
                    puffs=[((GP[0] + math.sin(YG + a0) * 9, .3, GP[2] + math.cos(YG + a0) * 9), c + .15, 1.4) for a0 in (-1.4, 1.5, 2.6, -2.5)])
    return f
@beat
def knox_falls(t0, cue=None):
    """Knox tumbles off Goliath's shoulder and lands sitting in a fruit-stall awning (no injury), stunned; his MK 99 flickers"""
    def f(T_, u, d):
        T_now[0] = T_; b = B(); sym(b, T_); c = R(cue, t0 + .3); o = gol(b, T_, 1.)
        s = o['shoulder_r']; land = qp(10.6, 0, 9.0); k = clamp((T_ - c) / .8)
        p = (lerp(s, land, k)[0], max(0., s[1] * (1 - k) - 0 + 3 * k * (1 - k)), lerp(s, land, k)[2])
        ko = CFG['rival'](b, p, YG + 4 * k, expr='shock', arms={'l': (-2.6, .7), 'r': (-2.6, -.7)} if k < 1 else {'l': (-.5, .4), 'r': (-.5, -.4)}, sit=1. if k >= 1 else 0., blink=0.)
        if k >= 1: b.add((land[0], .3, land[2]), (2.2, .6, 1.6), '#E53935'); b.add((land[0] + .6, .7, land[2] + .3), (.3, .3, .3), '#FFB74D', mesh=SPH)
        cam = dict(eye=lerp(qp(6.6, 2.2, 18.0), qp(7.0, 2.1, 17.2), ease(u / d)), tgt=lerp(qp(5.4, 5.2, 5.), qp(10.0, 1.4, 9.2), ease(u / d)), fov=60)
        fl = 1. if T_ < c + .8 else float(int(T_ * 20) % 2)
        return dict(dyn=b, cam=cam, env=CFG['day'], tone='pop', bloom=.3, shake=(c + .8, .5, 8), puffs=[((land[0], .3, land[2]), c + .8, 1.)],
                    decals=kz([htag(cam, ko, CFG['rival_tag'], .45, fl, .7)]))
    return f
@beat
def bot_flee(t0):
    """everyone runs toward the camera away from the red-eyed Goliath; Jake alone stands still in the middle with his MK 0"""
    def f(T_, u, d):
        b = B(); sym(b, T_); o = gol(b, T_, 1., arms={'l': (-2.2 + .5 * math.sin(T_ * 4), .3), 'r': (-1.0, .3)}, head=(.3 * math.sin(T_ * 2), .1, 0))
        jo = jake(b, JX, to_yaw(JX, GP), expr='neutral', blink=blink(T_))
        rg = np.random.default_rng(3)
        for i in range(16):
            x = rg.uniform(-6, 6); z = rg.uniform(-1, 9) + (T_ - t0) * 4.2 + i * .3
            if abs(x - JX[0] + Q[0]) < 1.0 and abs(z - JX[2] + Q[2]) < 1.3: x += 1.8
            if z > 17: continue
            A.person(b, (Q[0] + x, 0, Q[2] + z), 0., G.CLOOKS[i % 8], walk=wp((T_ + i * .21) * 1.8), expr='shock', arms={'l': (-1.0, .3), 'r': (-1.0, -.3)}, blink=0.)
        cam = dict(eye=lerp(qp(.2, 2.3, 22.5), qp(.1, 2.2, 21.), ease(u / d)), tgt=qp(.6, 3.6, 6.), fov=58)
        return dict(dyn=b, cam=cam, env=dict(CFG['day'], lights=[(o['eye'], 8., red(1.))]), tone='pop', bloom=.3, decals=kz([htag(cam, jo, CFG['hero_tag'], .45, 1.)]), shake=(t0, d, 2))
    return f
@beat
def hero_alone(t0):
    """'Except me.' low front: Jake alone in the emptied square, jaw set, MK 0 over him; red-eyed Goliath looming behind"""
    def f(T_, u, d):
        b = B(); sym(b, T_); o = gol(b, T_, 1., head=(0, .25, 0)); jo = jake(b, JX, .1, expr='angry', head=(0, -.08, 0), blink=blink(T_))
        cam = dict(eye=lerp((JX[0] + .5, 1.0, JX[2] + 3.6), (JX[0] + .45, 1.05, JX[2] + 3.1), ease(u / d)), tgt=(JX[0] + .6, 2.7, JX[2] - 2.), fov=60)
        return dict(dyn=b, cam=cam, env=dict(CFG['day'], lights=[(o['eye'], 9., red(1.))]), tone='pop', bloom=.35, decals=kz([htag(cam, jo, CFG['hero_tag'], .36, 1., 1.25)]))
    return f
def rust_walk(b, T_, t0, cue, p0, p1, dur=2.2, wake=2., **kw):
    k = clamp((T_ - R(cue, t0)) / dur); p = lerp(p0, p1, ease(k))
    return PB.old_rust(b, p, YR, wake=wake, walk=(T_ - t0) * 3.2 if k < 1 else 0., **kw), k
def rider(b, o, T_, **kw):
    s = o['shoulder_l']; return jake(b, (s[0], s[1] - .55, s[2]), YR, sit=1., **kw)
@beat
def rust_arrive(t0, cue=None, ride=None):
    """THE ARRIVAL: footsteps shake the square; Old Rust walks in out of the dust, both eyes blazing teal, Jake on its shoulder
    (low angle from behind the cowering crowd)"""
    def f(T_, u, d):
        b = B(); sym(b, T_); o, k = rust_walk(b, T_, t0, t0, qp(-6.5, 0, 24.), RP, d * .9)
        jo = rider(b, o, T_, expr='angry', arms={'l': (-1.2, .3)}, blink=0.); aura(b, o, T_, 1., TEAL_H, 2.4)
        gol(b, T_, 1.)
        cam = dict(eye=lerp(qp(1.4, .8, 3.6), qp(1.2, .9, 4.4), ease(u / d)), tgt=lerp(qp(-5.6, 4.4, 20), (RP[0], 4.6, RP[2]), ease(u / d)), fov=62)
        steps = [t0 + .35 + i * .7 for i in range(int(d / .7) + 1)]; st_ = max([s for s in steps if s <= T_] or [t0])
        G.acrowd(b, [qp(x, 0, z) for x, z in ((4.6, 13.5), (6.8, 15.6), (-8.4, 14.2), (-9.6, 17.0))], T_, o['eye'], 'shock', scared=1., seed=11, cam=cam)
        return dict(dyn=b, cam=cam, env=dict(CFG['day'], lights=[(o['eye'], 9., teal(1.)), (GP, 8., red(.8))]), tone='pop', bloom=.45, shake=(st_, .3, 7),
                    puffs=[((p_[0], .2, p_[2]), st_, .8) for p_ in [pt(o['root'])]], decals=kz([htag(cam, jo, CFG['hero_tag'], .34, 1., .7)]))
    return f
@beat
def rust_catch(t0, cue=None):
    """Goliath swings a huge red-glowing fist; Old Rust catches it on the cue: white flash, teal shockwave, both freeze, sparks"""
    def f(T_, u, d):
        b = B(); sym(b, T_); c = R(cue, t0 + .7); k = ease((T_ - t0) / max(.3, c - t0))
        og = gol(b, T_, 1., arms={'r': (-.2 - 1.45 * k, .9 - .9 * k), 'l': (-.5, .3)}, lean=.15 * k)
        orr = PB.old_rust(b, RP, YR, wake=2., arms={'l': (-1.0 - .75 * ease((T_ - c + .3) / .3), .2)}, lean=-.05)
        jo = rider(b, orr, T_, expr='angry', blink=0.)
        hit = lerp(og['fist_r'], orr['fist_l'], .5)
        if T_ > c:
            q = eo((T_ - c) / .5); P.burst(b, hit, T_, c, TEAL_H, n=16, r=2.4); P.burst(b, hit, T_, c + .05, '#FFFFFF', n=10, r=1.4)
            b.addM(T(hit) @ Rm(rotY(YR)) @ Rm(rotX(math.pi / 2)) @ Sc((5 * q, .05, 5 * q)), TEAL_H, mesh=CYL, emis=1. * (1 - q), fog=.2)
        cam = side_cam((RP[0], 4.2, RP[2]), (GP[0], 4.2, GP[2]), 10.5 - 1.2 * u / d, 2.4, 62, south=True); cam['tgt'] = (hit[0], hit[1] - .6, hit[2])
        return dict(dyn=b, cam=cam, env=dict(CFG['day'], lights=[(hit, 9., teal(1.4 * (T_ > c))), (og['eye'], 7., red(.9))]), tone='pop', bloom=.5, flash=c, shake=(c, .7, 12), lines=(c, c + .5))
    return f
@beat
def rust_punch(t0, cue=None, dark=None):
    """one punch: Old Rust's teal-glowing fist drives into Goliath's chest; Goliath's red eyes go dark on `dark` and it topples back (boom, dust)"""
    def f(T_, u, d):
        b = B(); sym(b, T_); c = R(cue, t0 + .3); dk = R(dark, c + .8); kp = ease((T_ - c) / .25); kf = ease((T_ - dk) / .9)
        og = PB.goliath(b, (GP[0] - math.sin(YG) * 1.8 * kf, 0, GP[2] - math.cos(YG) * 1.8 * kf), YG, rogue=1. if T_ < dk else 0., eye_k=1. if T_ < dk else 0., lean=-1.2 * kf,
                        arms={'l': (-1.0 - 1.2 * kf, .6), 'r': (-1.0 - 1.2 * kf, .6)})
        orr = PB.old_rust(b, RP, YR, wake=2., arms={'r': (-1.55 * kp - .2, .15)}, lean=.12 * kp)
        rider(b, orr, T_, expr='angry', blink=0.); fp = orr['fist_r']
        b.add(fp, (1.4, 1.4, 1.4), TEAL_H, mesh=SPH, emis=.8 * kp, fog=.2)
        P.burst(b, fp, T_, c + .2, TEAL_H, n=18, r=2.6)
        cam = dict(eye=lerp(qp(2.0, 7.2, 20.0), qp(1.8, 7.0, 19.0), ease(u / d)), tgt=(GP[0] - 1.2, 3.4, GP[2] + 1.5), fov=62)
        return dict(dyn=b, cam=cam, env=dict(CFG['day'], lights=[(fp, 9., teal(1.5 * kp))]), tone='pop', bloom=.5, flash=c + .2, shake=(dk + .9, .9, 14) if T_ > dk + .5 else (c + .2, .6, 12),
                    puffs=[((GP[0] - math.sin(YG) * 4, .3, GP[2] - math.cos(YG) * 4), dk + .9, 2.0)], lines=(c + .2, c + .7))
    return f
@beat
def bot_flip(t0, cue=None):
    """THE SIGNATURE SHOT: Jake in front of Old Rust (kneeling behind him, eyes blazing teal), teal aura exploding, facing the lens;
    the crowd and Knox frozen in shock behind the camera side; his MK 0 shakes, smashes and flips to MK MAX on the cue"""
    def f(T_, u, d):
        T_now[0] = T_; b = B(); sym(b, T_); c = R(cue, t0 + .8)
        rp_ = (JM[0], 0, JM[2] - 2.6); orr = PB.old_rust(b, rp_, 0., wake=2., crouch=1., arms={'l': (-.9, .6), 'r': (-.9, .6)}, head=(0, .2, 0))
        jo = jake(b, JM, 0., expr='angry' if T_ < c + .5 else 'happy', arms={'l': (-.4, .7), 'r': (-.4, -.7)}, head=(0, -.04, 0), blink=0.)
        glow_eyes(b, jo, 1., TEAL_H); aura(b, jo, T_, 1.5, TEAL_H, 1.2); sparks(b, JM, T_, TEAL_H, 24, 2.2, 5.)
        P.burst(b, head_top(jo, .8), T_, c, '#FF5A4A', n=16, r=1.4); P.burst(b, head_top(jo, .8), T_, c + .05, TEAL_H, n=20, r=2.2)
        cam = dict(eye=lerp((JM[0] - .5, 1.3, JM[2] + 3.1), (JM[0] - .45, 1.35, JM[2] + 2.75), ease(u / d)), tgt=(JM[0], 2.6, JM[2] - .4), fov=60)
        jit = .03 * math.sin(T_ * 70) * (T_ < c); tp = head_top(jo, 1.05); tp = (tp[0] + jit, tp[1], tp[2])
        tg = PB.mtag(cam, tp, '0', PB.ZEROM, .42 * (1 + .25 * clamp((T_ - c + .6) / .6)), 1.) if T_ < c else PB.mtag(cam, tp, 'MAX', PB.TEALM, .5 * (1 + .5 * math.exp(-(T_ - c) * 5)), pop(T_, c, .25))
        return dict(dyn=b, cam=cam, env=dict(CFG['day'], lights=[(pt(jo['root'], (0, 1.4, .6)), 8., teal(1.4)), (orr['eye'], 8., teal(1.))]), tone='pop', bloom=.5, flash=c,
                    shake=(c, .8, 12), lines=(c, c + .6), punch=(c, 1.1, (540, 820)), decals=kz([tg]))
    return f
@beat
def crowd_turns(t0, cue=None):
    """reverse of the flip: the whole square from behind Jake and Old Rust; silence (frozen, shocked) then they go crazy on the cue"""
    def f(T_, u, d):
        b = B(); sym(b, T_); c = R(cue, t0 + 1.); rp_ = (JM[0], 0, JM[2] - 2.6)
        jo = jake(b, JM, math.pi, expr='happy', arms={'l': (-2.6, .5), 'r': (-2.6, -.5)} if T_ > c else None, blink=blink(T_)); aura(b, jo, T_, .8, TEAL_H)
        cam = dict(eye=lerp(qp(.9, 4.4, 4.6), qp(.7, 4.0, 5.4), ease(u / d)), tgt=qp(0, 1.2, 16.), fov=64)
        G.acrowd(b, FLOOR + HOOKR, T_, JM, 'happy' if T_ > c else 'shock', jump=1. if T_ > c else 0., seed=6, cam=cam, cull=3.)
        if T_ > c:
            rg = np.random.default_rng(int(T_ * 8))
            for i in range(36): b.add(qp(rg.uniform(-9, 9), 10 - ((T_ - c) * 4 + i * .6) % 10, rg.uniform(4, 22)), (.16, .16, .03), PB.BOTCOLS[i % 8][0], emis=.6)
        return dict(dyn=b, cam=cam, env=CFG['day'], tone='pop', bloom=.35, flash=c, shake=(c, .5, 6), decals=kz([htag(cam, jo, ('MAX', PB.TEALM), .45, 1., .8)]))
    return f
@beat
def emma_cheer(t0, text='', dur=2.4):
    """Emma in the cheering crowd, jumping, both arms up, shouting (bubble)"""
    def f(T_, u, d):
        b = B(); sym(b, T_); ep = qp(-3.4, 0, 14.0)
        o = emma(b, ep, to_yaw(ep, JM) + .5, expr='happy', arms={'l': (-2.6, .4), 'r': (-2.6, -.4)}, mouth=talk(T_, t0 + .1, t0 + dur), jump=hop(((T_ - t0) % .7), 0., .3, .5), blink=0.)
        cam = cam_on(ep, to_yaw(ep, JM) + .5, 'medium', side=-12)
        G.acrowd(b, [qp(x, 0, z) for x, z in ((-5.6, 12.4), (-1.6, 12.0), (-6.0, 16.0), (-1.0, 16.5))], T_, JM, 'happy', jump=1., seed=12, cam=cam)
        return dict(dyn=b, cam=cam, env=CFG['day'], tone='pop', nocap=True, bubbles=[(text, t0 + .12, t0 + dur + .1, head_top(o, .6), 'r')],
                    decals=kz([htag(cam, o, ('71', PB.CYAN), .3, 1., .6) if T_ < t0 + .1 else None]))
    return f
@beat
def knox_stare(t0):
    """Knox sitting in the squashed stall, mouth open, staring up at Jake and Old Rust; his MK 99 suddenly looks small"""
    def f(T_, u, d):
        T_now[0] = T_; b = B(); sym(b, T_); land = qp(10.6, 0, 9.0)
        o = CFG['rival'](b, land, to_yaw(land, JM), sit=1., expr='shock', head=(0, -.3, 0), arms={'l': (-.5, .4), 'r': (-.5, -.4)}, blink=blink(T_))
        b.add((land[0], .3, land[2]), (2.2, .6, 1.6), '#E53935')
        hp_ = pt(o['head']); fa = to_yaw(land, JM) + .6
        cam = dict(eye=lerp((hp_[0] + math.sin(fa) * 2.6, hp_[1] + .35, hp_[2] + math.cos(fa) * 2.6), (hp_[0] + math.sin(fa) * 2.3, hp_[1] + .3, hp_[2] + math.cos(fa) * 2.3), ease(u / d)), tgt=(hp_[0], hp_[1] - .25, hp_[2]), fov=50)
        return dict(dyn=b, cam=cam, env=CFG['day'], tone='pop', decals=kz([htag(cam, o, CFG['rival_tag'], .3, 1., .55)]), sweat=(head_top(o, .1), t0 + .2))
    return f
YC = (DQ[0], 0., DQ[2] - 3.0)
JX = qp(.4, 0, 12.0)                                      # Jake's stand in the emptied square (far from Goliath)                              # Jake's spot in the middle of the yard (sting)
@beat
def yard_night(t0):
    """night: Jake walks back into the dark scrapyard with Old Rust behind him; the broken robots all around, eyes dark"""
    def f(T_, u, d):
        b = B(); k = ease(u / d); p = lerp((YC[0] + .4, 0, YC[2] + 5.0), YC, k)
        jo = jake(b, p, math.pi, walk=wp(u), expr='happy', blink=blink(T_))
        PB.old_rust(b, (p[0] + 2.4, 0, p[2] + 3.6), math.pi, wake=2., walk=(T_ - t0) * 2.5, eye_k=.7)
        cam = dict(eye=lerp((YC[0] - 1.5, 3.4, YC[2] - 11.5), (YC[0] - 1.2, 3.0, YC[2] - 10.0), ease(u / d)), tgt=(YC[0] + .6, 2.2, YC[2] + 1.), fov=62)
        return dict(dyn=b, cam=cam, env=yenv(b, 1., [], amb=1.05), tone='night', bloom=.4)
    return f
@beat
def yard_wake(t0, cue=None):
    """the broken robots' eyes snap on, one after another, all in Jake's teal; Jake turning round in the middle (high wide)"""
    def f(T_, u, d):
        b = B(); c = R(cue, t0 + .6); jo = jake(b, YC, math.pi + .9 * math.sin((T_ - t0) * .9), expr='shock' if T_ > c else 'neutral', blink=0.)
        PB.yard_eyes(b, T_, 1., TEAL_H, True, c)
        cam = dict(eye=lerp((YC[0] + 6, 9.5, YC[2] + 12), (YC[0] + 4.5, 8.5, YC[2] + 10), ease(u / d)), tgt=(YC[0], 1.5, YC[2] - 4), fov=64)
        return dict(dyn=b, cam=cam, env=yenv(b, .8, [((YC[0], 3, YC[2] - 6), 16., teal(.8 * clamp((T_ - c) / 1.)))], amb=1.0), tone='night', bloom=.5, shake=(c, .3, 4))
    return f
@beat
def yard_whip(t0):
    """fast whip-in to Jake's eyes reflecting teal (the yard is looking at him)"""
    def f(T_, u, d):
        b = B(); o = jake(b, YC, math.pi, expr='shock', blink=0.); PB.yard_eyes(b, T_, 1., TEAL_H, False)
        e = pt(o['head'], (0, .25, .26)); fw = (0, 0, -1.); k = eo(u / .35)
        cam = dict(eye=lerp((e[0] + .4, e[1] + .1, e[2] - 2.6), (e[0], e[1], e[2] - .95), k), tgt=e, fov=46)
        return dict(dyn=b, cam=cam, env=yenv(b, .6, [((e[0], e[1] + .3, e[2] - 1.5), 4., teal(1.))]), tone='night', bloom=.4, lines=(t0, t0 + .35), shake=(t0 + .3, .3, 8))
    return f
@beat
def yard_ring(t0, cue=None):
    """THE STING (rhymes frame 0: Jake in the middle of a crowd of robots, but now they're HIS): low behind Jake, a ring of huge
    broken robots facing him, every eye blazing teal; they all lift their heads on the cue; held to the cut"""
    def f(T_, u, d):
        b = B(); c = R(cue, t0 + .5); jo = jake(b, YC, math.pi, expr='neutral', blink=0.)
        for i, (p_, yw, s, sit) in enumerate(PB.YARD_BOTS):
            PB.bot_eyes_m(b, PB.bot_head_m(p_, yw, s, head=(0, 0), sit=sit), TEAL_H, 1.)
        cam = dict(eye=lerp((YC[0] + .3, 1.7, YC[2] + 5.8), (YC[0] + .2, 1.7, YC[2] + 5.0), ease(u / d)), tgt=(YC[0], 2.7, YC[2] - 8), fov=70)
        return dict(dyn=b, cam=cam, env=yenv(b, .5, [((YC[0], 3, YC[2] - 8), 18., teal(1.)), ((YC[0], 2, YC[2] + 2), 5., (.6, .7, 1.))], amb=1.0), tone='night', bloom=.55,
                    punch=(c, 1.08, (540, 800)), shake=(c, .4, 6))
    return f
@beat
def street_mock(t0, cue=None):
    """the street: Jake pushing a squeaky cart of scrap; people on both sides point and laugh; a giant robot strolls past behind; MK 0 pops"""
    def f(T_, u, d):
        b = B(); p = (-.8, 0, -27.2 + .9 * u); o = jake(b, p, 0., walk=wp(u), expr='sad', head=(0, .15, 0), arms={'l': (-1.2, .25), 'r': (-1.2, -.25)}, blink=blink(T_))
        cp = (p[0], .55, p[2] + 1.1); b.add(cp, (1.1, .5, .9), '#7A5236', tex=.3)
        for i, (dx, dz, cc) in enumerate(((-.3, .1, '#5E6470'), (.25, -.15, '#8A6A44'), (0, .05, '#9A7A54'))): b.addM(T((cp[0] + dx, cp[1] + .35 + i * .12, cp[2] + dz)) @ Rm(rotY(i)) @ Sc((.5, .2, .4)), cc)
        for sx in (-1, 1): b.add((cp[0] + sx * .5, .18, cp[2]), (.12, .36, .36), '#2A2A30', mesh=CYL, R=rotZ(math.pi / 2))
        for i, q in enumerate(((-4.6, .16, -24.6), (-5.4, .16, -27.4), (3.4, .16, -25.2), (4.4, .16, -28.0))):
            G.extra(b, q, to_yaw(q, p), i + 1, expr='happy', mouth=.5 + .3 * math.sin(T_ * 12 + i), arms={'r' if q[0] < 0 else 'l': (-1.5, .05)}, head=(0, -.08 * abs(math.sin(T_ * 9 + i)), 0), blink=blink(T_, i))
        c = PB.BOTCOLS[5]; PB.mech(b, (6.5 - (T_ - t0) * 1.4, 0, -40.), -math.pi / 2, 1.2, c[0], c[1], eye='#9FF4FF', walk=(T_ - t0) * 4.)
        cam = dict(eye=lerp((.6, 2.0, -19.6), (.4, 1.9, -20.6), ease(u / d)), tgt=(-.6, 1.9, -27.), fov=58)
        return dict(dyn=b, cam=cam, env=CFG['street'], tone='pop', decals=kz([htag(cam, o, CFG['hero_tag'], .45, pop(T_, R(cue, t0 + .3)), .7)]))
    return f

# =============================================================== WINGS (17 Dec 2026, 'Chicken Boy': P2 ranked at the very bottom / S5 his power was too big to measure)
# World props from props_wing.py (Featherfall, a town in a forest of giant glowing trees; everyone gets wings at nineteen; wingspan
# pills; Jake's tiny chick wings; the Great Tree with its top branch; the Thornstorm; Talon Gale; old Wren; Mr. Pip; the sky bird).
# Generic pieces worth reusing: a hook with a visible physical zero on the hero (wing_hook), a power that pops out tiny (wing_pop),
# a commute gag (stairs_mock), night practice from a height with a soft landing (night_climb / night_jump / practice_fall), a storm
# crisis (storm_roll / tree_struck / rival_blown / flyers_blown / branch_crack), the unfold of a hidden huge power (wings_burst /
# wings_full / storm_split), a mid-air catch (air_catch), the signature pill flip (wing_flip), and a sting where something bigger
# opens its eyes far away behind the hero (sky_watch / sky_eyes).
import props_wing as PW
import props_rz as PR
def gold(k=1.): return (2.0 * k, 1.6 * k, .7 * k)
def wcrowd(b, T_, cam, look, spots=None, react='happy', seed=1, **kw):
    return G.acrowd(b, spots or FLOOR, T_, look, react, seed=seed, cam=cam, cull=3., **kw)
def wtg(cam, spots, seed=0, h=.42, near=None):
    sp = spots
    if near is not None:
        hx, hy_ = story.project(cam, near[0]); sp = []
        for p in spots:
            x_, y_ = story.project(cam, (p[0], p[1] + 2.75, p[2]))
            if abs(x_ - hx) > near[1] or abs(y_ - hy_) > near[1] * .55: sp.append(p)
    return PW.wtags_for(cam, sp, 1., seed, h=h)
@beat
def wing_hook(t0, title=None):
    """HOOK (P2, frame 0 = Jake's zero): Jake in the middle of the crowd, everyone with big colourful wings and a wingspan pill,
    flyers crossing the sky; Jake's two tiny yellow chick wings flap uselessly, his pill a red broken '0 M'. Title pops at once."""
    def f(T_, u, d):
        b = B(); sym(b, T_); o = jake(b, JH, 0., expr='sad', head=(0, .1, 0), blink=blink(T_))
        cam = cam_on(JH, 0., 'medium', side=24, dist=4.6); cam['tgt'] = (cam['tgt'][0], cam['tgt'][1] + .55, cam['tgt'][2]); cam['eye'] = (cam['eye'][0], cam['eye'][1] - .2, cam['eye'][2])
        cam = mv(cam, cam['eye'], lerp(cam['tgt'], cam['eye'], 1.15), u, min(d, 2.4))
        G.acrowd(b, HOOKR, T_, CFG['symbol_top'](), 'happy', seed=5, cam=cam, cull=2.0)
        PW.sky_flyers(b, T_, 5)
        L = wtg(cam, [p for p in HOOKR if math.dist(p, cam['eye']) > math.dist(JH, cam['eye']) + .6], 3, .34, near=(pt(o['head']), 470)) + [htag(cam, o, CFG['hero_tag'], .36, 1., .8)]
        return dict(dyn=b, cam=cam, env=CFG['day'], tone='pop', bloom=.3, decals=kz(L), title=(title or CFG['title'], .05, 2.6, 300))
    return f
@beat
def wing_close(t0):
    """'I got... these.' 3/4 back close on Jake: his two tiny chick wings flap madly (nothing happens), a single feather drifts down"""
    def f(T_, u, d):
        b = B(); sym(b, T_); o = jake(b, JH, 0., expr='worried', head=(-.5, .05, 0), flap=.5 + .5 * math.sin(T_ * 26), blink=blink(T_))
        hp = pt(o['head']); cam = dict(eye=lerp((hp[0] - 2.2, hp[1] + .1, hp[2] - 2.6), (hp[0] - 1.9, hp[1] + .1, hp[2] - 2.3), ease(u / d)), tgt=(hp[0], hp[1] - .3, hp[2]), fov=50)
        G.acrowd(b, HOOKR[4:], T_, pt(o['head']), 'happy', laugh=.6, seed=5, cam=cam)
        fz = (hp[0] + .4, hp[1] - .5 - (T_ - t0) * .5, hp[2] - .2); b.addM(T(fz) @ Rm(rotZ(T_ * 3)) @ Sc((.08, .2, .02)), '#FFE24A', mesh=SPH)
        return dict(dyn=b, cam=cam, env=CFG['day'], tone='pop', decals=kz([htag(cam, o, CFG['hero_tag'], .16, 1. + .35 * math.exp(-u * 6), .45)]), punch=(t0 + .1, 1.06, (540, 760)))
    return f
@beat
def pip_fly(t0, cue=None, txt='4'):
    """Mr. Pip the mailman flies down the street at rooftop height dropping letters into chimneys; people waving; pill 4 M pops on the cue"""
    def f(T_, u, d):
        b = B(); c = R(cue, t0 + .6); p = (.6 - .3 * u, 3.4 + .2 * math.sin(T_ * 4), -20 + 3.0 * u)
        o = PW.pip(b, p, .2, lean=.9, arms={'l': (-.4, .3), 'r': (-1.2, -.6 + .3 * math.sin(T_ * 6))}, expr='happy', blink=blink(T_))
        for i in range(3):
            k = ((T_ - t0) * 1.2 + i * .33) % 1.; b.addM(T((p[0] + .4, p[1] - .4 - k * 4, p[2] - 1 - k)) @ Rm(rotZ(k * 6 + i)) @ Sc((.34, .24, .03)), '#F4F1EA')
        G.acrowd(b, [(-5.4, .16, -18.), (5.6, .16, -15.5), (-6.0, .16, -24.), (6.2, .16, -22.)], T_, p, 'happy', jump=.4, seed=3)
        PW.sky_flyers(b, T_, 3, centre=(0, -30))
        cam = dict(eye=lerp((-1.6, 2.0, -11.0), (-1.4, 2.1, -11.6), ease(u / d)), tgt=(p[0], p[1] + 1.0, p[2]), fov=58)
        return dict(dyn=b, cam=cam, env=CFG['street'], tone='pop', label=('MR. PIP', t0 + .1), decals=kz([htag(cam, o, (txt, PW.SKYC), .5, pop(T_, c - .05, .3), .75)]))
    return f
@beat
def rival_wings(t0, cue=None):
    """low angle: Talon spreads his huge bronze eagle wings, hair glinting, gold sparks; the crowd looks up; 12 M pops on the cue"""
    def f(T_, u, d):
        T_now[0] = T_; b = B(); sym(b, T_); y = to_yaw(KL, JH) - .2; k = ease((T_ - t0) / .8)
        o = rival(b, KL, y, expr='happy', arms={'l': (-.9, -.6), 'r': (-.9, -.6)}, head=(0, -.15, 0), blink=blink(T_), wing_open=.4 + .6 * k)
        sparks(b, KL, T_, '#FFD54A', 16, 1.6, 3.4)
        cam = dict(eye=lerp((KL[0] - 2.9, .8, KL[2] + 3.0), (KL[0] - 2.6, .9, KL[2] + 2.7), ease(u / d)), tgt=(KL[0], 2.3, KL[2]), fov=62)
        G.acrowd(b, [qp(x, 0, z) for x, z in ((1.0, 4.2), (6.4, 4.6), (7.6, 10.2))], T_, (KL[0], 3, KL[2]), 'shock', seed=7, cam=cam)
        PW.sky_flyers(b, T_, 3)
        return dict(dyn=b, cam=cam, env=CFG['day'], tone='pop', bloom=.3, label=(CFG['rival_name'], t0 + .1, 250),
                    decals=kz([htag(cam, o, CFG['rival_tag'], .5, pop(T_, R(cue, t0 + .4) - .05, .3), .85)]), shake=(R(cue, t0 + .4), .3, 4))
    return f
@beat
def tree_glow(t0, cue=None, pop_=None):
    """Jake on the dais under the Great Tree; the tree glows (gold light rains on him) on the cue... and two tiny wings POP out on `pop_`"""
    def f(T_, u, d):
        c = R(cue, t0 + .3); pc = R(pop_, t0 + 2.); g_ = ease((T_ - c) / .5)
        b = B(); sym(b, T_, glow=.6 * g_); jp = JT
        ch = T_ > pc
        o = jake(b, jp, 0., expr='shock' if ch else 'happy', chick=ch, flap=(.2 + .6 * math.exp(-(T_ - pc) * 4) * abs(math.sin(T_ * 30))) if ch else None, head=(0, -.25 * (not ch), 0), blink=0.)
        for i in range(18):
            a = i * 2.4 + T_; v = ((T_ * .8 + i * .137) % 1.)
            b.add((jp[0] + math.sin(a) * 1.4 * (1 - v), jp[1] + 8 - v * 7, jp[2] + math.cos(a) * 1.4 * (1 - v)), (.09, .09, .09), PW.GOLDW, mesh=SPH, emis=g_, fog=.1)
        cam = dict(eye=lerp(qp(2.6, 1.6, 8.2), qp(2.1, 1.7, 7.2), ease(u / d)), tgt=(jp[0], jp[1] + 1.6, jp[2]), fov=56)
        crowd_all(b, T_, cam, 'shock' if ch else 'neutral', look=jp)
        return dict(dyn=b, cam=cam, env=dict(CFG['day'], lights=[((jp[0], jp[1] + 4, jp[2] + 1), 8., gold(1.2 * g_))]), tone='pop', bloom=.4,
                    puffs=[(pt(o['root'], (0, 1.3, -.3)), pc, .7)], punch=(pc, 1.1, (540, 820)), shake=(pc, .3, 5))
    return f
@beat
def chick_close(t0):
    """close from behind-left: the tiny wings twitch... flap... a single yellow feather falls off (the crowd gasps)"""
    def f(T_, u, d):
        b = B(); sym(b, T_, dark=.3); o = jake(b, JT, 0., expr='sad', head=(-.6, .1, 0), flap=.3 + .3 * abs(math.sin(T_ * 18)), blink=blink(T_))
        hp = pt(o['head']); cam = dict(eye=(hp[0] - 2.1, hp[1] + .1, hp[2] - 2.5), tgt=(hp[0] - .1, hp[1] - .35, hp[2] - .2), fov=50)
        fz = (hp[0] + .3, hp[1] - .6 - (T_ - t0) * .35, hp[2] - .3); b.addM(T(fz) @ Rm(rotZ(T_ * 2)) @ Sc((.08, .2, .02)), '#FFE24A', mesh=SPH)
        return dict(dyn=b, cam=cam, env=CFG['day'], tone='pop')
    return f
@beat
def stairs_mock(t0, cue=None):
    """the street: everyone flies to work over the rooftops; Jake trudges up a long wooden stair round a tree, two flyers laugh at him"""
    def f(T_, u, d):
        b = B(); jp = PW.stair_pos(.25 + .3 * u)
        o = jake(b, jp, math.pi, walk=wp(u) * 1.2, expr='sad', blink=blink(T_))
        for i in range(2):
            q = (jp[0] - 1.8 - i * .9, jp[1] + 1.4 + .3 * math.sin(T_ * 3 + i), jp[2] - 1.2 + i * .6)
            PW.flyer(b, q, to_yaw(q, jp), i + 2, T_, lean=.3, expr='happy', mouth=.5 + .3 * math.sin(T_ * 12 + i), head=(0, -.1 * abs(math.sin(T_ * 9 + i)), 0))
        PW.sky_flyers(b, T_, 5, centre=(0, -22))
        cam = dict(eye=lerp((-1.5, 3.4, jp[2] + 6.2), (-1.2, 3.6, jp[2] + 5.4), ease(u / d)), tgt=(jp[0] - .6, jp[1] + 1.4, jp[2] - 1.), fov=60)
        return dict(dyn=b, cam=cam, env=CFG['street'], tone='pop', decals=kz([htag(cam, o, CFG['hero_tag'], .42, pop(T_, R(cue, t0 + .3)), .7)]))
    return f
@beat
def emma_side(t0, cue=None, emma_txt='5'):
    """Jake and Emma on a street bench; she bumps his shoulder and smiles; her pink wings vs his chick wings"""
    def f(T_, u, d):
        b = B(); jp = (-5.6, .16, -12.0); ep = (-5.6, .16, -10.9)
        jo = jake(b, jp, math.pi / 2 + .25, expr='sad', head=(.3, .15, 0), blink=blink(T_))
        eo_ = emma(b, ep, math.pi / 2 - .35, expr='smile', arms={'l': (-1.1, -.2)}, mouth=.3 * abs(math.sin(T_ * 6)), blink=blink(T_, 3))
        G.acrowd(b, [(5.6, .16, -16.), (6.0, .16, -6.), (-6.0, .16, -21.)], T_, ep, 'happy', seed=10)
        PW.sky_flyers(b, T_, 3, centre=(0, -14))
        cam = dict(eye=lerp((-.6, 2.0, -9.0), (-.9, 1.95, -9.8), ease(u / d)), tgt=(-5.6, 1.6, -11.5), fov=52)
        return dict(dyn=b, cam=cam, env=CFG['street'], tone='pop', label=('EMMA', t0 + .1),
                    decals=kz([htag(cam, jo, CFG['hero_tag'], .34, 1.), htag(cam, eo_, (emma_txt, PW.SKYC), .34, pop(T_, R(cue, t0 + .3)))]))
    return f
WREN_P = qp(-3.4, 0, 6.2)
@beat
def wren_sweep(t0, text=None, dur=4.5, label='OLD WREN', blue=False, view=0):
    """golden evening under the Great Tree: old Wren sweeping a drift of fallen feathers, Jake beside her; text = her speech bubble"""
    def f(T_, u, d):
        b = B(); sym(b, T_); jp = qp(-1.9, 0, 7.4)
        o = PW.wren(b, WREN_P, to_yaw(WREN_P, jp) + .3, expr='smile', mouth=talk(T_, t0 + .1, t0 + dur) if text else 0., blink=blink(T_, 2))
        for i in range(14):
            a = i * 2.3; r = .4 + (i % 4) * .25; b.addM(T((WREN_P[0] + .6 + math.sin(a) * r, .05, WREN_P[2] + .5 + math.cos(a) * r)) @ Rm(rotY(a)) @ Sc((.1, .03, .32)), PW.WCOL[i % 8][0])
        jo = jake(b, jp, to_yaw(jp, WREN_P), expr='neutral', blink=blink(T_))
        hw = (WREN_P[0], WREN_P[1] + 1.95, WREN_P[2])
        fy = to_yaw(WREN_P, jp) + .3 + (.75 if text else 1.0); fv = (math.sin(fy), math.cos(fy))
        if text: cam = dict(eye=(hw[0] + fv[0] * 3.0, hw[1] + .1, hw[2] + fv[1] * 3.0), tgt=(hw[0], hw[1] - .35, hw[2]), fov=52)
        elif view: cam = dict(eye=lerp((hw[0] + fv[0] * 4.4, hw[1] + .2, hw[2] + fv[1] * 4.4), (hw[0] + fv[0] * 3.9, hw[1] + .2, hw[2] + fv[1] * 3.9), ease(u / d)), tgt=lerp(hw, (jp[0], hw[1] - .3, jp[2]), .35), fov=56)
        else: cam = dict(eye=lerp(qp(-.4, 2.0, 12.4), qp(-.7, 1.9, 11.6), ease(u / d)), tgt=qp(-2.7, 1.6, 6.6), fov=54)
        L = [htag(cam, o, CFG.get('mentor_tag'), .34, pop(T_, t0 + .4)), None if text else htag(cam, jo, CFG['hero_tag'], .32, 1.)]
        env = dict(CFG['eve'], lights=[(qp(-2, 4, 9), 10., (1.4, 1.1, .7))])
        out = dict(dyn=b, cam=cam, env=dict(env, amb=1.6) if blue else env, tone='eve', bloom=.3, decals=kz(L), fx='blue' if blue else None)
        if text: out.update(nocap=True, bubbles=[(text, t0 + .12, t0 + dur + .05, head_top(o, .6), 'l')])
        elif label and not blue: out['label'] = (label, t0 + .15)
        return out
    return f
def nenv(extra=(), amb=1.25):
    x, y, z = PR.TW
    return dict(CFG['night'], amb=amb, shc=Q, lights=[((x, y + 18, z + 4), 18., (.5, 1.0, .9)), ((x + 4, y + 13, z + 10), 12., (.8, .8, 1.1))] + list(extra))
MOON = qp(-22, 46, 70)
@beat
def night_climb(t0):
    """night: Jake climbing the spiral steps of the Great Tree, the canopy glowing turquoise and pink, the moon behind"""
    def f(T_, u, d):
        b = B(); sym(b, T_); x, y, z = PR.TW; k = 6 + 10 * (u / d); a = k * .5 + .3; r = 2.15 - k * .03
        p = (x + math.sin(a) * r, y + .5 + k * .55 + .07, z + math.cos(a) * r); jo = jake(b, p, a + math.pi / 2, walk=wp(u) * 1.3, expr='angry', blink=blink(T_))
        NV.moon(b, (x + 30, y + 30, z + 60), 6.)
        ra = (math.sin(a), math.cos(a)); cam = dict(eye=lerp((p[0] + ra[0] * 7 - ra[1] * 2, p[1] + .6, p[2] + ra[1] * 7 + ra[0] * 2), (p[0] + ra[0] * 6 - ra[1] * 2, p[1] + .9, p[2] + ra[1] * 6 + ra[0] * 2), ease(u / d)), tgt=(p[0], p[1] + 1.0, p[2]), fov=58)
        return dict(dyn=b, cam=cam, env=nenv(), tone='night', bloom=.4, decals=kz([htag(cam, jo, CFG['hero_tag'], .34, 1., .6)]))
    return f
@beat
def night_jump(t0, cue=None):
    """Jake on the tip of the top branch against the moon; he takes a breath and JUMPS on the cue (the town lights far below)"""
    def f(T_, u, d):
        b = B(); sym(b, T_); c = R(cue, t0 + .5); tp = PW.branch_tip(); k = clamp((T_ - c) / .7)
        p = (tp[0] + .5 * k, tp[1] + 1.2 * math.sin(math.pi * min(k, .5)) - 6 * max(0, k - .5) ** 2, tp[2] + 1.6 * k)
        jo = jake(b, p, .15, expr='angry' if T_ < c else 'shock', arms={'l': (-2.6, .5), 'r': (-2.6, -.5)} if T_ > c else None, flap=(.5 + .5 * math.sin(T_ * 30)) if T_ > c else None, blink=0.)
        NV.moon(b, (tp[0] - 4, tp[1] + 4, tp[2] + 36), 7.)
        cam = dict(eye=(tp[0] + 4.8, tp[1] + .2, tp[2] + 4.6), tgt=(tp[0] + .2, tp[1] + 1.0, tp[2] + .4), fov=58)
        return dict(dyn=b, cam=cam, env=nenv(), tone='night', bloom=.4)
    return f
LEAFPILE = qp(2.6, 0, 9.8)
def leaf_pile(b, k=0.):
    x, y, z = LEAFPILE
    for i in range(16): a = i * 2.3; r = (i % 4) * .3; b.add((x + math.sin(a) * r, .3 + .15 * (i % 3), z + math.cos(a) * r), (1.0, .7, 1.0), ['#3FC27A', '#FFB15A', '#FF7AD9', '#9BFF6A'][i % 4], mesh=SPH, emis=.15)
@beat
def practice_fall(t0, mode='rock', cue=None):
    """night practice: rock (Jake plummets straight into a leaf pile, leaves explode) | slow (he drifts down slowly, tiny wings a blur,
    surprised grin) | glow (close from behind: his back starts to glow gold through his top)"""
    def f(T_, u, d):
        b = B(); sym(b, T_); leaf_pile(b); x, y, z = LEAFPILE; c = R(cue, t0 + .3)
        if mode == 'rock':
            k = clamp((T_ - t0) / max(.4, c + .55 - t0)); p = (x, max(.6, 13 * (1 - k * k)), z)
            jo = jake(b, p, 0., expr='shock', arms={'l': (-2.7, .6), 'r': (-2.7, -.6)}, flap=.5 + .5 * math.sin(T_ * 40), blink=0.)
            land = t0 + max(.4, c + .55 - t0)
            cam = dict(eye=(x + 3.4, 1.4, z + 6.2), tgt=(x, 2.4 + 2.5 * (1 - k), z), fov=60)
            return dict(dyn=b, cam=cam, env=nenv(amb=1.05), tone='night', bloom=.35, shake=(land, .4, 9), puffs=[((x, .8, z), land, 1.6)], label=('NIGHT 1', t0 + .05))
        if mode == 'slow':
            p = (x + .3 * math.sin(T_ * 2), 6.5 - 4.2 * (u / d), z)
            jo = jake(b, p, .3, expr='happy', arms={'l': (-1.3, .9), 'r': (-1.3, -.9)}, flap=.5 + .5 * math.sin(T_ * 50), blink=blink(T_))
            for i in range(6): b.addM(T((p[0] + math.sin(i * 2 + T_) * .8, p[1] + .5 + i * .3, p[2] - .2)) @ Rm(rotZ(T_ * 2 + i)) @ Sc((.06, .16, .02)), '#FFE24A', mesh=SPH)
            cam = dict(eye=(x + 2.8, p[1] + .1, z + 4.6), tgt=(p[0], p[1] + 1.0, p[2]), fov=54)
            return dict(dyn=b, cam=cam, env=nenv(amb=1.05), tone='night', bloom=.35, label=('NIGHT 10', t0 + .05))
        jp = (x - .6, .55, z - 1.4); g_ = ease((T_ - c) / .8)
        jo = jake(b, jp, math.pi + .3, sit=1., expr='shock', head=(-.7, .1, 0), chick=True, glow_back=g_, blink=0.)
        hp = pt(jo['head']); cam = dict(eye=(hp[0] - 1.8, hp[1] + .3, hp[2] - 2.8), tgt=(hp[0] - .1, hp[1] - .45, hp[2]), fov=54)
        return dict(dyn=b, cam=cam, env=nenv([(pt(jo['root'], (0, 1.1, -.4)), 4., gold(1.3 * g_))], amb=1.0), tone='night', bloom=.5, label=('NIGHT 30', t0 + .05), punch=(c, 1.06, (540, 860)))
    return f
@beat
def back_ghost(t0, cue=None):
    """'Something huge.' Jake from behind in the dark: a faint outline of HUGE folded wings flickers on his back, far bigger than him"""
    def f(T_, u, d):
        b = B(); sym(b, T_); x, y, z = LEAFPILE; jp = (x - .6, 0., z - 1.4); c = R(cue, t0 + .4)
        jo = jake(b, jp, math.pi, expr='shock', head=(0, -.2, 0), glow_back=1., blink=0.)
        fl = (.6 + .4 * math.sin(T_ * 25)) * ease((T_ - c) / .3)
        if fl > .05: PW.hero_wings(b, PW.kid_torso(jo), span=4.0, open_=.55, k=1.)
        cam = dict(eye=lerp((jp[0] + 1.0, 2.4, jp[2] - 7.8), (jp[0] + .8, 2.2, jp[2] - 6.6), ease(u / d)), tgt=(jp[0], 2.6, jp[2]), fov=60)
        return dict(dyn=b, cam=cam, env=nenv([(pt(jo['root'], (0, 1.3, -.4)), 6., gold(1.2 * max(fl, .3)))], amb=.95), tone='night', bloom=.55, shake=(c, .3, 4))
    return f
def senv(extra=(), k=1., amb=1.05):
    return dict(CFG['storm'], amb=amb, shc=Q, lights=[(qp(0, 14, 10), 30., (.6, .6, .9))] + list(extra))
@beat
def storm_roll(t0, cue=None):
    """wide over the square: black clouds roll in over the forest, wind streaks, the crowd turns and points up, flyers struggling"""
    def f(T_, u, d):
        b = B(); sym(b, T_); k = ease((T_ - t0) / 1.6); PW.storm_clouds(b, T_, .4 + .6 * k); PW.wind_streaks(b, T_, qp(0, 0, 6), k=k)
        cam = dict(eye=lerp(qp(-7, 3.2, 26), qp(-6, 3.6, 23.5), ease(u / d)), tgt=qp(1, 11, -4), fov=64)
        G.acrowd(b, FLOOR, T_, PW.STC, 'shock', scared=1., seed=6, cam=cam, cull=4.)
        PW.sky_flyers(b, T_, 3, speed=1.2)
        return dict(dyn=b, cam=cam, env=senv(), tone='eve', bloom=.35, shake=(t0, d, 2))
    return f
@beat
def tree_struck(t0, cue=None):
    """lightning hits the Great Tree on the cue: white flash, a glowing scar, the canopy glow dies out, sparks rain"""
    def f(T_, u, d):
        b = B(); c = R(cue, t0 + .3); hit = T_ > c; dk = ease((T_ - c - .2) / .8) if hit else 0.
        sym(b, T_, dark=dk, struck=max(0., 1 - (T_ - c) * .8) if hit else 0.); PW.storm_clouds(b, T_, 1.)
        top = PW.tree_top()
        if c <= T_ < c + .35: PW.lightning_bolt(b, (top[0] + 2, top[1] + 16, top[2]), (top[0] + .3, top[1] - 4, top[2] + 2.6), 1., seed=int(T_ * 20))
        if hit: P.burst(b, (top[0], top[1] - 5, top[2] + 2.7), T_, c, '#FFFFFF', n=16, r=3.)
        cam = dict(eye=lerp(qp(4, 2.2, 22), qp(3.4, 2.4, 20), ease(u / d)), tgt=qp(0, 12, -1.5), fov=64)
        G.acrowd(b, FLOOR, T_, top, 'shock', scared=1., seed=6, cam=cam, cull=4.)
        return dict(dyn=b, cam=cam, env=senv([(qp(0, 18, 2), 25., (2.5, 2.5, 3.) if c <= T_ < c + .25 else (0, 0, 0))]), tone='eve', bloom=.5, flash=c, shake=(c, .7, 12))
    return f
TAL_AIR = qp(4, 9, 0)
@beat
def rival_storm(t0, cue=None):
    """Talon launches off the square and flies straight at the storm, wings beating; then the wind slaps him back out of the sky
    (cue = 'threw'): he tumbles down into the blue stall awning (safe), feathers flying"""
    def f(T_, u, d):
        T_now[0] = T_; b = B(); sym(b, T_, dark=1.); PW.storm_clouds(b, T_, 1.); PW.wind_streaks(b, T_, qp(0, 0, 4), k=1.)
        c = R(cue, t0 + 1.4); land = qp(15.5, 0, 15)
        if T_ < c:
            k = ease((T_ - t0) / max(.5, c - t0)); p = lerp(qp(3.4, 0, 9), TAL_AIR, k)
            o = rival(b, p, math.pi, lean=.8 * k, expr='angry', wing_open=1., wing_flap=.6 * math.sin(T_ * 10), blink=0.)
        else:
            k = clamp((T_ - c) / 1.1); p = (lerp(TAL_AIR, land, k)[0], max(.9, TAL_AIR[1] * (1 - k) + 3 * k * (1 - k)), lerp(TAL_AIR, land, k)[2])
            o = rival(b, p, math.pi + 5 * k, lean=-1.2 * (k < 1), expr='shock', sit=1. if k >= 1 else 0., wing_open=.2, wing_flap=1.2 * math.sin(T_ * 20), blink=0.,
                      arms={'l': (-2.6, .7), 'r': (-2.6, -.7)})
            for i in range(8): b.addM(T((p[0] + math.sin(i * 2.1 + T_ * 3) * 1.4, p[1] + .5 + i * .2, p[2] + math.cos(i * 1.7) * .8)) @ Rm(rotZ(T_ * 5 + i)) @ Sc((.08, .26, .02)), '#E8C27A')
        cam = dict(eye=lerp(qp(-3, 2.0, 22), qp(-2.6, 2.2, 21), ease(u / d)), tgt=lerp((TAL_AIR[0], 6, TAL_AIR[2] + 4), (land[0] - 3, 3, land[2] - 2), ease((T_ - c) / 1.2) if T_ > c else 0.), fov=64)
        return dict(dyn=b, cam=cam, env=senv(), tone='eve', bloom=.35, shake=(c, .6, 10), puffs=[((land[0], 1.0, land[2]), c + 1.1, 1.2)])
    return f
@beat
def flyers_blown(t0, cue=None):
    """every flyer in the sky gets blown down, tumbling softly onto the square and the stall roofs; the crowd ducks; wind streaks"""
    def f(T_, u, d):
        b = B(); sym(b, T_, dark=1.); PW.storm_clouds(b, T_, 1.); PW.wind_streaks(b, T_, qp(0, 0, 6), n=60, k=1.)
        for i in range(7):
            k = clamp((T_ - t0 - i * .12) / 1.3); x0 = -9 + i * 3; p = qp(x0 + 6 * k, max(.0, 12 - 11.8 * k * k), -2 + i * 2 + 3 * k)
            PW.flyer(b, p, 1.2 + 4 * k, i, T_, lean=1.1 - 2.2 * k, flap_hz=16., expr='shock', blink=0.)
        cam = dict(eye=lerp(qp(-5, 2.0, 24), qp(-4.4, 2.1, 22.5), ease(u / d)), tgt=qp(.5, 5, 2), fov=64)
        G.acrowd(b, [p for p in FLOOR if p[2] - Q[2] > 9], T_, qp(0, 8, 0), 'shock', scared=1., seed=6, cam=cam, cull=3.)
        return dict(dyn=b, cam=cam, env=senv(), tone='eve', bloom=.35, shake=(t0, d, 4))
    return f
BR_A = None
def emma_branch(b, T_, c_crack=1e9, fall=0.):
    """a long side branch of the Great Tree with Emma clinging to its end; it cracks at c_crack and drops with `fall` 0..1"""
    x, y, z = PR.TW; a = (x - 2.3, y + 10.2, z + 1.4); e = (x - 6.6, y + 10.6, z + 3.4)
    if T_ < c_crack:
        PW.G_beam(b, np.array(a, np.float32), np.array(e, np.float32), .55, '#6A4226'); ep = (e[0] + .2, e[1] - 1.55, e[2])
        o = emma(b, ep, .6, expr='shock', arms={'l': (-2.9, .2), 'r': (-2.9, -.2)}, wing_open=.15, flap=.9 * math.sin(T_ * 18), blink=0.)
    else:
        m = (lerp(a, e, .45)); PW.G_beam(b, np.array(a, np.float32), np.array(m, np.float32), .55, '#6A4226')
        drop = 9.5 * fall * fall; e2 = (e[0], e[1] - drop, e[2]); m2 = (m[0], m[1] - drop * .8, m[2])
        PW.G_beam(b, np.array(m2, np.float32), np.array(e2, np.float32), .55, '#6A4226'); ep = (e2[0] + .2, e2[1] - 1.55, e2[2])
        o = emma(b, ep, .6 + 3 * fall, expr='shock', arms={'l': (-2.9, .5), 'r': (-2.9, -.5)}, wing_open=.1, flap=1.2 * math.sin(T_ * 22), blink=0.)
    return o, e
@beat
def branch_crack(t0, cue=None):
    """storm close-up up the tree: Emma clinging to the end of a long branch, pink wings useless in the wind; CRACK on the cue, she drops"""
    def f(T_, u, d):
        b = B(); sym(b, T_, dark=1.); PW.storm_clouds(b, T_, 1.); c = R(cue, t0 + .6); fall = clamp((T_ - c - .15) / .9)
        o, e = emma_branch(b, T_, c, fall); PW.wind_streaks(b, T_, (e[0], e[1] - 8, e[2]), n=24, R=8.)
        cam = dict(eye=(e[0] + 3.2, e[1] - 2.6, e[2] + 7.2), tgt=(e[0] + .4, e[1] - 1.6 - 3 * fall * fall, e[2]), fov=58)
        return dict(dyn=b, cam=cam, env=senv([(e, 7., (.9, .8, 1.))]), tone='eve', bloom=.35, flash=c, shake=(c, .5, 10), punch=(c, 1.08, (540, 700)))
    return f
@beat
def crowd_freeze(t0):
    """everyone frozen, staring up in horror, nobody moving; wind tearing at their wings (high front over the crowd)"""
    def f(T_, u, d):
        b = B(); sym(b, T_, dark=1.); PW.storm_clouds(b, T_, 1.); PW.wind_streaks(b, T_, qp(0, 0, 10), k=1.)
        cam = dict(eye=lerp(qp(1.5, 5.6, 2.6), qp(1.2, 5.2, 3.4), ease(u / d)), tgt=qp(0, 1.0, 15.), fov=62)
        G.acrowd(b, FLOOR + HOOKR, T_, qp(-4, 9, 0), 'shock', seed=6, cam=cam, cull=3.)
        return dict(dyn=b, cam=cam, env=senv(), tone='eve', bloom=.3)
    return f
JX = qp(.4, 0, 12.0)
@beat
def hero_stand(t0):
    """'Except me.' low front: Jake alone stepping out of the frozen crowd, jaw set, chick wings tucked, 0 M over him, the storm behind"""
    def f(T_, u, d):
        b = B(); sym(b, T_, dark=1.); PW.storm_clouds(b, T_, 1.); jo = jake(b, JX, .1, walk=wp(u) * .6 if u < .8 else 0., expr='angry', head=(0, -.08, 0), blink=blink(T_))
        cam = dict(eye=lerp((JX[0] + .5, 1.0, JX[2] + 3.6), (JX[0] + .45, 1.05, JX[2] + 3.1), ease(u / d)), tgt=(JX[0] + .5, 2.5, JX[2] - 2.), fov=60)
        G.acrowd(b, [qp(x, 0, z) for x, z in ((-2.2, 10.6), (2.8, 10.4), (-3.4, 13.2))], T_, qp(-4, 9, 0), 'shock', seed=8, cam=cam)
        return dict(dyn=b, cam=cam, env=senv([((JX[0], 3, JX[2] + 2), 6., (1., .9, .8))]), tone='eve', bloom=.35, decals=kz([htag(cam, jo, CFG['hero_tag'], .36, 1., .7)]))
    return f
@beat
def hero_climb(t0):
    """Jake sprinting up the spiral steps in the gale, leaves whipping past (fast tilt up)"""
    def f(T_, u, d):
        b = B(); sym(b, T_, dark=1.); PW.storm_clouds(b, T_, 1.); x, y, z = PR.TW; k = 12 + 13 * (u / d); a = k * .5 + .3; r = 2.15 - k * .03
        p = (x + math.sin(a) * r, y + .5 + k * .55 + .07, z + math.cos(a) * r); jake(b, p, a + math.pi / 2, walk=wp(u) * 2.2, expr='angry', lean=.2, blink=0.)
        PW.wind_streaks(b, T_, p, n=24, R=6.)
        ra = (math.sin(a), math.cos(a)); cam = dict(eye=(p[0] + ra[0] * 9 - ra[1] * 1.5, p[1] - .4, p[2] + ra[1] * 9 + ra[0] * 1.5), tgt=(p[0], p[1] + 1.2, p[2]), fov=62)
        return dict(dyn=b, cam=cam, env=senv([(p, 6., (.9, .9, 1.1))]), tone='eve', bloom=.35, lines=(t0, t0 + d))
    return f
HV = qp(-3.2, 7.2, 7.0)                        # where Jake hovers with his wings open (near Emma's fall line, in front of the tree)
@beat
def hero_leap(t0, cue=None):
    """Jake runs off the end of the top branch into the storm and drops toward Emma (low angle from the square)"""
    def f(T_, u, d):
        b = B(); sym(b, T_, dark=1.); PW.storm_clouds(b, T_, 1.); tp = PW.branch_tip(); c = R(cue, t0 + .2); k = clamp((T_ - c) / .9)
        p = (tp[0] - 2 * k, tp[1] + .8 * math.sin(math.pi * min(k, .4) / .4 * .5) - 4.5 * k * k, tp[2] + .4 * k)
        jake(b, p, -.6, expr='angry', arms={'l': (-2.4, .6), 'r': (-2.4, -.6)} if T_ > c else None, lean=.5 * k, blink=0.)
        cam = dict(eye=lerp((tp[0] + 5.5, tp[1] - 3.5, tp[2] + 7.5), (tp[0] + 5.0, tp[1] - 3.3, tp[2] + 6.8), ease(u / d)), tgt=(tp[0] - 1, tp[1] - 1.2, tp[2]), fov=58)
        G.acrowd(b, [p_ for p_ in FLOOR if p_[2] - Q[2] > 12][:6], T_, tp, 'shock', seed=9, cam=cam)
        return dict(dyn=b, cam=cam, env=senv([(tp, 8., (.8, .8, 1.))]), tone='eve', bloom=.35, lines=(c, c + .5))
    return f
@beat
def wings_burst(t0, cue=None, grow=None):
    """THE UNFOLD: mid-air close on Jake falling: gold light cracks out of his back on the cue, the tiny wings split open and keep
    growing (grow cue) into huge glowing gold wings that fill the frame; flash, shake, feathers of light"""
    def f(T_, u, d):
        b = B(); PW.storm_clouds(b, T_, 1.); c = R(cue, t0 + .4); gc = R(grow, c + .9)
        k = 0. if T_ < c else min(1., .08 + .4 * eo((T_ - c) / .5) + .52 * eo((T_ - gc) / .9))
        p = (HV[0], HV[1] + 1.2 * (1 - eo((T_ - c) / .6)), HV[2])
        jo = jake(b, p, .25, expr='angry', big=k, big_open=.4 + .6 * k, big_flap=.2 * math.sin(T_ * 6), chick=T_ < c, glow_back=1. if T_ < c + .3 else 0., arms={'l': (-.6, .5), 'r': (-.6, -.5)}, blink=0.)
        if T_ > c: glow_eyes(b, jo, 1., PW.GOLDW); P.burst(b, pt(PW.kid_torso(jo), (0, .4, -.3)), T_, c, '#FFFFFF', n=18, r=2.2); P.burst(b, pt(PW.kid_torso(jo), (0, .4, -.3)), T_, gc, PW.GOLDW, n=22, r=4.)
        hp = pt(jo['head']); dist = 3.2 + 6.5 * k
        cam = dict(eye=(hp[0] + .6, hp[1] - .4, hp[2] + dist), tgt=(hp[0], hp[1] - .3 + .6 * k, hp[2]), fov=56)
        return dict(dyn=b, cam=cam, env=senv([(pt(jo['root'], (0, 1.3, -.4)), 8. + 6 * k, gold(1.5 * (T_ > c)))], amb=.8), tone='eve', bloom=.55,
                    flash=c, shake=(c, .6, 12) if T_ < gc else (gc, .6, 10), lines=(c, c + .5))
    return f
@beat
def wings_full(t0):
    """'Twenty metres of glowing gold.' wide low angle from the square: Jake hovering in the storm with his giant gold wings spread,
    gold light on the faces of the crowd below"""
    def f(T_, u, d):
        b = B(); sym(b, T_, dark=1.); PW.storm_clouds(b, T_, 1.); jo = jake(b, HV, .15, big=1., big_flap=.35 * math.sin(T_ * 3.2), expr='angry', blink=0.)
        aura(b, jo, T_, 1., PW.GOLDW, 1.2); glow_eyes(b, jo, 1., PW.GOLDW)
        cam = dict(eye=lerp(qp(-1.0, 1.0, 21), qp(-1.4, 1.2, 19.5), ease(u / d)), tgt=(HV[0], HV[1] + .6, HV[2]), fov=66)
        G.acrowd(b, [p for p in FLOOR if p[2] - Q[2] > 10], T_, HV, 'shock', seed=6, cam=cam, cull=3.)
        return dict(dyn=b, cam=cam, env=senv([(pt(jo['root'], (0, 1.3, 0)), 22., gold(1.6))], amb=.8), tone='eve', bloom=.55)
    return f
@beat
def storm_split(t0, cue=None, split=None):
    """ONE FLAP: the giant wings beat down on the cue (shockwave ring of gold), and the black clouds tear apart on `split`: sunlight pours in"""
    def f(T_, u, d):
        b = B(); sym(b, T_, dark=1. - .8 * ease((T_ - R(split, t0 + 1.)) / 1.)); c = R(cue, t0 + .3); sc = R(split, c + .6); sk = eo((T_ - sc) / 1.2)
        fk = ease((T_ - c + .25) / .25) - ease((T_ - c - .2) / .5)
        PW.storm_clouds(b, T_, 1., split=sk)
        jo = jake(b, HV, .15, big=1., big_flap=.7 - 1.6 * fk, expr='angry', blink=0.); glow_eyes(b, jo, 1., PW.GOLDW)
        if T_ > c:
            P.burst(b, HV, T_, c, PW.GOLDW, n=28, r=9., size=.35, dur=.8); P.burst(b, HV, T_, c + .1, '#FFFFFF', n=18, r=6., size=.25, dur=.6)
        cam = dict(eye=lerp(qp(1.0, 2.6, 21), qp(.6, 2.8, 19.5), ease(u / d)), tgt=(HV[0], HV[1] + 5, HV[2] - 4), fov=68)
        env = senv([(pt(jo['root'], (0, 1.3, 0)), 22., gold(1.6))], amb=.75 + .4 * sk) if sk < .6 else dict(CFG['day'], lights=[(pt(jo['root'], (0, 1.3, 0)), 16., gold(1.))])
        return dict(dyn=b, cam=cam, env=env, tone='night' if sk < .6 else 'pop', bloom=.55, flash=c, shake=(c, .8, 14), lines=(c, c + .6))
    return f
@beat
def air_catch(t0, text='', dur=2.4, cue=None):
    """Jake swoops and catches Emma in his arms in mid-air, gold wings spread, sun behind; Emma's speech bubble"""
    def f(T_, u, d):
        b = B(); sym(b, T_, dark=.2); PW.storm_clouds(b, T_, 1., split=1.)
        p = (HV[0] - .6 + .4 * math.sin(T_ * .8), HV[1] - 1.5, HV[2]); jo = jake(b, p, .3, big=1., big_flap=.25 * math.sin(T_ * 3), expr='happy', arms={'l': (-1.4, .4), 'r': (-1.4, -.4)}, blink=blink(T_))
        ep = pt(jo['root'], (.25, -.15, .55)); eo_ = emma(b, ep, .3 + math.pi / 2, sit=1., expr='shock', mouth=talk(T_, t0 + .1, t0 + dur) if text else 0., wing_open=.3, blink=0.)
        hp = pt(jo['head']); cam = dict(eye=lerp((hp[0] + .6, hp[1] - .9, hp[2] + 7.4), (hp[0] + .5, hp[1] - .85, hp[2] + 6.8), ease(u / d)), tgt=(hp[0], hp[1] - .2, hp[2]), fov=60)
        out = dict(dyn=b, cam=cam, env=dict(CFG['day'], lights=[(pt(jo['root'], (0, 1.3, 0)), 10., gold(1.2))]), tone='pop', bloom=.45)
        if text: out.update(nocap=True, bubbles=[(text, t0 + .12, t0 + dur + .05, head_top(eo_, .5), 'l')])
        return out
    return f
@beat
def wing_flip(t0, cue=None):
    """THE SIGNATURE SHOT: Jake landed in the middle of the square with Emma beside him, giant gold wings spread, facing the lens;
    the crowd frozen in shock behind; his '0 M' shakes, smashes and flips to 'MAX' on the cue"""
    def f(T_, u, d):
        T_now[0] = T_; b = B(); sym(b, T_, glow=.4); c = R(cue, t0 + .8)
        jo = jake(b, JM, 0., big=1., big_flap=.15 * math.sin(T_ * 3), expr='angry' if T_ < c + .4 else 'happy', arms={'l': (-.4, .6), 'r': (-.4, -.6)}, blink=0.)
        glow_eyes(b, jo, 1., PW.GOLDW); aura(b, jo, T_, .8, PW.GOLDW, 1.2); sparks(b, JM, T_, PW.GOLDW, 24, 2.2, 5.)
        emma(b, (JM[0] - 1.3, 0, JM[2] - .9), .3, expr='happy', blink=blink(T_))
        P.burst(b, head_top(jo, .8), T_, c, '#FF5A4A', n=16, r=1.4); P.burst(b, head_top(jo, .8), T_, c + .05, PW.GOLDW, n=20, r=2.2)
        cam = dict(eye=lerp((JM[0] - .35, 1.3, JM[2] + 4.0), (JM[0] - .3, 1.35, JM[2] + 3.5), ease(u / d)), tgt=(JM[0], 1.95, JM[2] - .4), fov=62)
        G.acrowd(b, [qp(x, 0, z) for x, z in ((-3.2, 4.6), (2.8, 4.4), (-1.0, 3.2), (1.6, 2.9), (4.4, 6.0), (-4.6, 6.4))], T_, JM, 'shock', seed=13, cam=cam)
        jit = .03 * math.sin(T_ * 70) * (T_ < c); tp = head_top(jo, 1.05); tp = (tp[0] + jit, tp[1], tp[2])
        tg = PW.wtag(cam, tp, '0', PW.ZEROW, .42 * (1 + .25 * clamp((T_ - c + .6) / .6)), 1.) if T_ < c else PW.wtag(cam, tp, 'MAX', PW.MAXW, .5 * (1 + .5 * math.exp(-(T_ - c) * 5)), pop(T_, c, .25))
        return dict(dyn=b, cam=cam, env=dict(CFG['day'], lights=[(pt(jo['root'], (0, 1.4, .9)), 6., gold(.7))]), tone='pop', bloom=.22, flash=c,
                    shake=(c, .8, 12), lines=(c, c + .6), punch=(c, 1.1, (540, 820)), decals=kz([tg]))
    return f
@beat
def wing_cheer(t0, cue=None):
    """reverse: the whole square from behind Jake's giant wings; frozen silence, then they go crazy on the cue (feather confetti)"""
    def f(T_, u, d):
        b = B(); sym(b, T_, glow=.3); c = R(cue, t0 + 1.)
        jo = jake(b, JM, math.pi, big=1., big_flap=.12 * math.sin(T_ * 3), expr='happy', arms={'l': (-2.6, .5), 'r': (-2.6, -.5)} if T_ > c else None, blink=blink(T_))
        cam = dict(eye=lerp(qp(.9, 5.4, 2.6), qp(.7, 5.0, 3.6), ease(u / d)), tgt=qp(0, 1.2, 16.), fov=66)
        G.acrowd(b, FLOOR + HOOKR, T_, JM, 'happy' if T_ > c else 'shock', jump=1. if T_ > c else 0., seed=6, cam=cam, cull=3.)
        if T_ > c:
            rg = np.random.default_rng(int(T_ * 8))
            for i in range(36): b.addM(T(qp(rg.uniform(-9, 9), 10 - ((T_ - c) * 3 + i * .6) % 10, rg.uniform(4, 22))) @ Rm(rotZ(i + T_ * 3)) @ Sc((.08, .26, .02)), PW.WCOL[i % 8][0], emis=.5)
        return dict(dyn=b, cam=cam, env=CFG['day'], tone='pop', bloom=.35, flash=c, shake=(c, .5, 6), decals=kz([htag(cam, jo, ('MAX', PW.MAXW), .45, 1., .9)]))
    return f
@beat
def rival_stare2(t0):
    """Talon sitting in the squashed blue awning, feathers in his hair, mouth open, staring; his 12 M flickers and looks tiny"""
    def f(T_, u, d):
        T_now[0] = T_; b = B(); sym(b, T_); land = qp(15.5, 0, 15)
        o = rival(b, (land[0], .9, land[2]), to_yaw(land, JM), sit=1., expr='shock', head=(0, -.2, 0), arms={'l': (-.5, .4), 'r': (-.5, -.4)}, wing_open=.15, wing_flap=0., blink=blink(T_))
        hp_ = pt(o['head']); fa = to_yaw(land, JM) + .6
        for i in range(3): b.addM(T((hp_[0] - .2 + i * .2, hp_[1] + .42, hp_[2])) @ Rm(rotZ(i - 1)) @ Sc((.05, .2, .02)), '#E8C27A')
        cam = dict(eye=lerp((hp_[0] + math.sin(fa) * 4.2, hp_[1] + .4, hp_[2] + math.cos(fa) * 4.2), (hp_[0] + math.sin(fa) * 3.8, hp_[1] + .35, hp_[2] + math.cos(fa) * 3.8), ease(u / d)), tgt=(hp_[0], hp_[1] - .25, hp_[2]), fov=56)
        fl = 1. if (T_ - t0) < .6 else float(int(T_ * 16) % 2)
        return dict(dyn=b, cam=cam, env=CFG['day'], tone='pop', decals=kz([htag(cam, o, CFG['rival_tag'], .26, fl, .55)]), sweat=(head_top(o, .1), t0 + .2))
    return f
@beat
def wren_smile(t0):
    """old Wren in the cheering crowd, leaning on her broom, a knowing smile up at Jake's wings"""
    def f(T_, u, d):
        b = B(); sym(b, T_); o = PW.wren(b, WREN_P, to_yaw(WREN_P, JM) + .2, expr='smile', head=(0, -.25, 0), blink=blink(T_, 2))
        fy = to_yaw(WREN_P, JM) - .2; hw = (WREN_P[0], WREN_P[1] + 1.95, WREN_P[2]); cam = dict(eye=lerp((hw[0] + math.sin(fy) * 3.6, hw[1] + .1, hw[2] + math.cos(fy) * 3.6), (hw[0] + math.sin(fy) * 3.2, hw[1] + .1, hw[2] + math.cos(fy) * 3.2), ease(u / d)), tgt=(hw[0], hw[1] - .35, hw[2]), fov=54)
        G.acrowd(b, [qp(x, 0, z) for x, z in ((-5.4, 5.0), (-1.6, 4.4), (-5.8, 8.2))], T_, JM, 'happy', jump=.6, seed=14, cam=cam)
        return dict(dyn=b, cam=cam, env=CFG['day'], tone='pop', decals=kz([htag(cam, o, CFG.get('mentor_tag'), .3, 1., .6)]))
    return f
@beat
def sky_watch(t0, k_open=None, cue=None):
    """evening: from behind Jake standing on the tip of the top branch, giant gold wings folded, looking out over the glowing forest
    to a bank of clouds; with k_open the sky bird's eyes open in the clouds on the cue (THE STING, rhymes frame 0: something
    bigger than him, far away), held to the cut"""
    def f(T_, u, d):
        b = B(); sym(b, T_); tp = PW.branch_tip(); jp = (tp[0] - .3, tp[1], tp[2] - .4)
        jo = jake(b, jp, -.05, big=.32, big_open=0., expr='neutral', head=(0, -.25, 0), blink=0.)
        c = R(cue, t0 + .3); ko = eo((T_ - c) / .5) if k_open else 0.
        PW.sky_bird(b, T_, ko)
        rg = np.random.default_rng(3)
        for i in range(26):
            a = rg.uniform(-1, 1); p = (PW.SKYB[0] + a * 60, PW.SKYB[1] + rg.uniform(-16, 8), PW.SKYB[2] + rg.uniform(4, 26)); s = rg.uniform(10, 18)
            if abs(p[0] - PW.SKYB[0]) < 28: continue
            b.add(p, (s, s * .5, s), ['#9A6A8A', '#7A5A86', '#B07A8A'][i % 3], mesh=SPH, fog=.12)
        tg0 = lerp((jp[0], jp[1] + 1.4, jp[2]), PW.SKYB, .3); cam = dict(eye=lerp((jp[0] + .9, jp[1] + .9, jp[2] - 4.4), (jp[0] + .8, jp[1] + 1.0, jp[2] - 3.9), ease(u / d)), tgt=tg0, fov=62)
        return dict(dyn=b, cam=cam, env=dict(CFG['eve'], sc=(0, 0, 0), lights=[(pt(jo['root'], (0, 1.3, -.4)), 6., gold(.8))] + ([(PW.SKYB, 60., (1.2 * ko, 1.6 * ko, 2.0 * ko))] if ko else [])),
                    tone='eve', bloom=.45, punch=(c, 1.06, (540, 700)) if k_open else None, shake=(c, .4, 5) if k_open else None)
    return f
@beat
def whip_jake(t0):
    """fast whip-in to Jake's eyes (sunset light), he senses something above"""
    def f(T_, u, d):
        b = B(); sym(b, T_); tp = PW.branch_tip(); jp = (tp[0] - .3, tp[1], tp[2] - .4); o = jake(b, jp, math.pi - .2, big=.32, big_open=0., expr='shock', head=(0, .15, 0), blink=0.)
        e = pt(o['head'], (0, .25, .26)); fw = (math.sin(math.pi - .2), 0, math.cos(math.pi - .2)); k = eo(u / .35)
        cam = dict(eye=lerp((e[0] + fw[0] * 3.0 + .4, e[1] + .1, e[2] + fw[2] * 3.0), (e[0] + fw[0] * 1.7, e[1], e[2] + fw[2] * 1.7), k), tgt=e, fov=46)
        return dict(dyn=b, cam=cam, env=dict(CFG['eve'], sc=(0, 0, 0), lights=[((e[0] + fw[0] * 1.5, e[1] + .4, e[2] + fw[2] * 1.5), 4., (1.2, 1.0, .9))]), tone='eve', bloom=.35, lines=(t0, t0 + .35), shake=(t0 + .3, .3, 8))
    return f
@beat
def commute_sky(t0):
    """'Everyone flew to work.' low on the street looking up: a sky full of commuters flying over the rooftops, briefcases, coffee"""
    def f(T_, u, d):
        b = B(); rg = np.random.default_rng(2)
        for i in range(12):
            x = rg.uniform(-7, 7); y = rg.uniform(5, 13); z0 = rg.uniform(-40, -12); p = (x, y + .3 * math.sin(T_ * 2 + i), z0 + (T_ - t0) * 5.)
            o = PW.flyer(b, p, math.pi * 0 + .1 * math.sin(i), i, T_, lean=1.2, expr='happy')
            if i % 3 == 0: hp = pt(o['r']); b.add((hp[0], hp[1] - .15, hp[2]), (.3, .22, .1), '#6A4422')
        cam = dict(eye=lerp((0.5, 1.4, -2.0), (0.3, 1.5, -3.0), ease(u / d)), tgt=(0, 8.5, -24), fov=66)
        return dict(dyn=b, cam=cam, env=CFG['street'], tone='pop', bloom=.25)
    return f

# =============================================================== LAVA (18 Dec 2026, 'Broom Boy', P5 the lowest job / S3 the lowest job taught him the one skill that saves everyone)
# World props from props_lava.py (Cinderpeak, a village on a volcano; everyone gets a lava hammer at nineteen; HEAT pills; Jake's broom;
# the Ember Stone; the lava river down the street; the wind wall; Magnus Slagg; old Hollis; Granny Ottie; the magma beast).
# Generic pieces worth reusing: a hook where everyone uses the power and the hero's attempt fails in the same shot (lava_hook), a gift
# that pops into the hero's hands (broom_gift), an in-world job sign (job_sign), a work montage that turns into training (sweep_day /
# practice2), an eruption crisis with a river that rolls down the street and the strong ones failing against it (volcano_wake ->
# hammers_fail), the hero planting his tool and pushing the disaster back (broom_plant -> lava_back), the pill flip (heat_flip), and
# a sting where the creature the town feared opens its eyes and bows to the hero (beast_bow).
import props_lava as PL
LV_J = (0., 0., -22.)                          # Jake's sweeping spot in the street
LV_E = (.9, 0., -29.)                          # Emma in the street when the lava turns
LV_H = (0., 0., -32.6)                         # Jake's hero spot (facing -z, between Emma and the lava)
LV_STOP = -36.5                                # where the lava front stops
LV_SIDE = [(x, .16, z) for x, z in ((-6.1, -18), (6.0, -20.5), (-5.8, -24), (6.2, -26), (-6.0, -14.5), (5.9, -15.5), (-6.2, -29), (6.1, -31), (-5.9, -11), (6.0, -10.5))]
def lvenv(key='day', extra=(), **kw): return dict(CFG[key], lights=list(CFG[key].get('lights', [])) + list(extra), **kw)
def wcol(k=1.): return (.9 * k, 1.9 * k, 2.1 * k)
def lcol(k=1.): return (2.2 * k, .9 * k, .3 * k)
def ltags(cam, spots, seed=0, h=.42, near=None):
    sp = spots
    if near is not None:
        hx, hy_ = story.project(cam, near[0]); sp = []
        for p in spots:
            x_, y_ = story.project(cam, (p[0], p[1] + 2.75, p[2]))
            if abs(x_ - hx) > near[1] or abs(y_ - hy_) > near[1] * .55: sp.append(p)
    return PL.htags_for(cam, sp, 1., seed, h=h)
def lava_t(T_, t0, t1, z0, z1): return lerp((z0,), (z1,), ease((T_ - t0) / max(.01, t1 - t0)))[0]
@beat
def lava_hook(t0, title=None, swing=.25):
    """HOOK (P5, frame 0 = Jake's zero HAPPENING): the plaza, everyone slamming their glowing lava hammers (sparks fly), Jake in the
    middle swings his broom down at `swing` s and a grey ash cloud bursts into his face; HEAT pills, his a red broken 'HEAT 0'."""
    def f(T_, u, d):
        PL.SLAM[0] = 1.; b = B(); sym(b, T_); sw = t0 + swing
        k = ease((T_ - t0) / max(.01, swing)); ax = -2.3 + 1.75 * k if T_ < sw + .05 else -.55
        o = jake(b, JH, 0., expr='shock' if T_ > sw + .1 else 'angry', arms={'r': (ax, -.25), 'l': (ax + .2, .35)}, head=(0, .1, 0), blink=0.,
                 mouth=.5 * abs(math.sin(T_ * 14)) if T_ > sw + .15 else 0.)
        bh = o['broom']; PL.ash_puff(b, (bh[0], max(.3, bh[1]), bh[2] + .2), T_, sw, .9, n=26, r=.9, rise=1.0)
        cam = cam_on(JH, 0., 'medium', side=14, dist=5.2); cam['tgt'] = (cam['tgt'][0], cam['tgt'][1] + .45, cam['tgt'][2]); cam['eye'] = (cam['eye'][0], cam['eye'][1] + .9, cam['eye'][2])
        cam = mv(cam, cam['eye'], lerp(cam['tgt'], cam['eye'], 1.12), u, min(d, 2.4))
        G.acrowd(b, HOOKR, T_, (JH[0], 1.0, JH[2] - 3), 'happy', seed=5, cam=cam, cull=2.0)
        PL.SLAM[0] = 0.
        L = ltags(cam, [p for p in HOOKR if math.dist(p, cam['eye']) > math.dist(JH, cam['eye']) + .6], 3, .34, near=(pt(o['head']), 470)) + [htag(cam, o, CFG['hero_tag'], .36, 1., .8)]
        return dict(dyn=b, cam=cam, env=lvenv('day', [((JH[0], 1.5, JH[2] + 1), 6., lcol(.5))]), tone='pop', bloom=.3, decals=kz(L),
                    title=(title or CFG['title'], .05, 2.4, 300), shake=(sw, .3, 6))
    return f
@beat
def broom_close(t0):
    """'I got... a broom.' close 3/4 front on Jake coughing in the ash, holding his broom up, hammers sparking behind him"""
    def f(T_, u, d):
        PL.SLAM[0] = 1.; b = B(); sym(b, T_)
        o = jake(b, JH, 0., expr='sad', arms={'r': (-1.25, -.35)}, head=(.25, .2, 0), mouth=.4 * abs(math.sin(T_ * 10)), blink=blink(T_))
        hp = pt(o['head']); PL.ash_puff(b, (hp[0] + .3, hp[1] - .2, hp[2] + .4), T_, t0 - .6, 1., n=12, r=.7, rise=.8)
        cam = dict(eye=lerp((hp[0] + 1.3, hp[1] - .1, hp[2] + 3.0), (hp[0] + 1.1, hp[1] - .1, hp[2] + 2.6), ease(u / d)), tgt=(hp[0] + (.15 if cx > 0 else .55), hp[1] - .3, hp[2] + .3 * (cx < 0)), fov=52 if cx > 0 else 60)
        G.acrowd(b, HOOKR[2:], T_, hp, 'happy', laugh=.5, seed=5, cam=cam)
        PL.SLAM[0] = 0.
        return dict(dyn=b, cam=cam, env=CFG['day'], tone='pop', decals=kz([htag(cam, o, CFG['hero_tag'], .2, 1. + .35 * math.exp(-u * 6), .45)]), punch=(t0 + .1, 1.06, (540, 760)))
    return f
OTTIE_P = (-4.2, .16, -16.)
@beat
def ottie_nut(t0, cue=None):
    """street: Granny Ottie at her doorstep taps a walnut on a stool with her lava hammer: CRACK, sparks, she grins; HEAT 40 pops on the cue"""
    def f(T_, u, d):
        b = B(); c = R(cue, t0 + 1.); hit = t0 + .55 + (.9 * int((T_ - t0 - .55) / .9) if T_ > t0 + .55 else 0)
        ph = ((T_ - t0) % .9) / .9; ax = -2.2 + 1.4 * ease(clamp((ph - .45) / .15)) if ph > .45 else -.8 - 1.4 * ease(ph / .45)
        o = PL.ottie(b, OTTIE_P, math.pi / 2 - .35, expr='happy', arms={'r': (ax, .1)}, blink=blink(T_))
        st = (OTTIE_P[0] + .85, .16, OTTIE_P[2] + .45); b.add((st[0], .45, st[2]), (.55, .58, .55), '#6A4A32', mesh=CYL)
        hp = o.get('hammer') or pt(o['r'])
        nut = (st[0], .82, st[2]); cr = (T_ - t0) > .62
        for sx in ((-1, 1) if cr else (0,)): b.addM(T((nut[0] + sx * .1, nut[1], nut[2])) @ Sc((.13 if not cr else .08, .12, .13)), '#A0703A', mesh=SPH)
        PL.sparks_at(b, nut, T_, hit + .05, n=12, r=.8)
        G.acrowd(b, [(-6.0, .16, -21.), (5.6, .16, -19.), (6.2, .16, -25.)], T_, OTTIE_P, 'happy', seed=3)
        cam = dict(eye=lerp((.4, 1.5, -12.6), (.1, 1.5, -13.2), ease(u / d)), tgt=(OTTIE_P[0] + .4, 1.0, OTTIE_P[2]), fov=52)
        return dict(dyn=b, cam=cam, env=CFG['street'], tone='pop', label=('GRANNY OTTIE', t0 + .1), shake=(hit + .05, .15, 3),
                    decals=kz([htag(cam, o, ('40', PL.ORNG), .4, pop(T_, c - .05, .3), .75)]))
    return f
MAG_P = (2.4, .16, -18.)
@beat
def magnus_low(t0, cue=None):
    """low angle on Magnus Slagg resting his GIANT obsidian hammer on his shoulder, molten head glowing, gold sparks; HEAT 99 on the cue"""
    def f(T_, u, d):
        T_now[0] = T_; b = B(); y = -.5
        o = rival(b, MAG_P, y, expr='happy', arms={'r': (-2.8, -.35)}, head=(0, -.15, 0), blink=blink(T_))
        sparks(b, MAG_P, T_, '#FFC24A', 16, 1.6, 3.4)
        cam = dict(eye=lerp((MAG_P[0] - 1.9, .55, MAG_P[2] + 3.4), (MAG_P[0] - 1.7, .6, MAG_P[2] + 3.0), ease(u / d)), tgt=(MAG_P[0], 2.1, MAG_P[2]), fov=62)
        G.acrowd(b, [(-1.4, .16, -23.), (4.6, .16, -24.), (-2.6, .16, -26.)], T_, (MAG_P[0], 2.5, MAG_P[2]), 'shock', seed=7, cam=cam)
        return dict(dyn=b, cam=cam, env=lvenv('street', [((MAG_P[0], 3., MAG_P[2] + 1), 5., lcol(.6))]), tone='pop', bloom=.3, label=(CFG['rival_name'], t0 + .1, 250),
                    decals=kz([htag(cam, o, CFG['rival_tag'], .5, pop(T_, R(cue, t0 + .4) - .05, .3), .85)]), shake=(R(cue, t0 + .4), .3, 4))
    return f
@beat
def boulder_split(t0, cue=None):
    """Magnus swings his giant hammer down on a boulder bigger than him: ONE HIT, it splits in two and the halves slide apart; lava sparks"""
    def f(T_, u, d):
        T_now[0] = T_; b = B(); c = R(cue, t0 + .8); k = clamp((T_ - c) / .5); bp = (MAG_P[0] - .2, 0., MAG_P[2] - 2.4)
        ax = -2.9 + 2.0 * ease(clamp((T_ - c + .2) / .2))
        o = rival(b, MAG_P, math.pi, expr='angry', arms={'r': (ax, -.1), 'l': (ax, .1)}, blink=0.)
        for sx in (-1, 1): PL.rock(b, (bp[0] + sx * (.7 + 1.4 * eo(k)) * (T_ > c), 1.2, bp[2] - .3 * k), 1.5, sx * .3 * k)
        if T_ > c: P.burst(b, (bp[0], 1.4, bp[2]), T_, c, '#FFC24A', n=22, r=2.4); PL.ash_puff(b, (bp[0], .6, bp[2]), T_, c, 1.2, n=16, r=1.6)
        cam = dict(eye=lerp((MAG_P[0] + 5.6, 1.5, MAG_P[2] - .6), (MAG_P[0] + 5.0, 1.55, MAG_P[2] - .8), ease(u / d)), tgt=(MAG_P[0] - .2, 1.6, MAG_P[2] - 1.3), fov=58)
        G.acrowd(b, [(-5.8, .16, -22.), (5.8, .16, -23.), (-6.0, .16, -15.5)], T_, bp, 'shock' if T_ < c + .3 else 'happy', jump=.6 * (T_ > c + .3), seed=8, cam=cam)
        return dict(dyn=b, cam=cam, env=CFG['street'], tone='pop', bloom=.3, flash=c, shake=(c, .5, 12), punch=(c, 1.08, (540, 900)))
    return f
@beat
def broom_gift(t0, cue=None):
    """on the dais: a beam from the Ember Stone onto Jake's open hands... a plain straw broom POPS into them on the cue; the crowd gasps"""
    def f(T_, u, d):
        c = R(cue, t0 + 1.); g_ = ease((T_ - t0) / .4) * (1 - ease((T_ - c - .2) / .4)); b = B(); sym(b, T_, glow=.5 * g_, gift=g_)
        has = T_ > c
        o = jake(b, JT, 0., broom_=has, expr='shock' if has else 'happy', arms={'r': (-1.3, -.2), 'l': (-1.3, .2)}, head=(0, -.1 if has else -.3, 0), blink=0.)
        if has: P.burst(b, pt(o['r']), T_, c, '#FFE8B0', n=16, r=1.2)
        cam = dict(eye=lerp(qp(1.6, 1.6, 7.4), qp(1.3, 1.65, 6.6), ease(u / d)), tgt=(JT[0], JT[1] + 1.0, JT[2]), fov=56)
        crowd_all(b, T_, cam, 'shock' if has else 'neutral', look=JT)
        return dict(dyn=b, cam=cam, env=lvenv('day', [((JT[0], JT[1] + 3, JT[2] + 1), 6., (1.6 * g_, 1.3 * g_, .8 * g_))]), tone='pop', bloom=.35,
                    punch=(c, 1.1, (540, 820)), shake=(c, .3, 5))
    return f
SIGN_C = {}
def sign_img(txt, col=(255, 236, 200), bg=(58, 38, 26)):
    k = (txt, col, bg)
    if k not in SIGN_C:
        f = ImageFont.truetype(FB, 120); L = txt.split('\n'); bbs = [f.getbbox(l) for l in L]; w = max(bb[2] - bb[0] for bb in bbs) + 120; lh = 150; h = lh * len(L) + 80
        im = Image.new('RGBA', (w, h), bg + (255,)); dr = ImageDraw.Draw(im); dr.rectangle([8, 8, w - 8, h - 8], outline=(140, 96, 60, 255), width=14)
        for i, (l, bb) in enumerate(zip(L, bbs)): dr.text(((w - (bb[2] - bb[0])) / 2 - bb[0], 40 + i * lh + (lh - (bb[3] - bb[1])) / 2 - bb[1]), l, font=f, fill=col + (255,))
        a = np.array(im).astype(np.float32); a[..., :3] *= a[..., 3:] / 255; SIGN_C[k] = np.clip(a, 0, 255).astype(np.uint8)
    return SIGN_C[k]
def wall_sign(img, c, w, axis='z', facing=1.):
    """a flat in-world sign centred at c, width w, on a plane facing +x (axis 'x') or +z (axis 'z')"""
    h = w * img.shape[0] / img.shape[1]
    if axis == 'z': return (img, [(c[0] - w / 2 * facing, c[1] + h / 2, c[2]), (c[0] + w / 2 * facing, c[1] + h / 2, c[2]), (c[0] + w / 2 * facing, c[1] - h / 2, c[2]), (c[0] - w / 2 * facing, c[1] - h / 2, c[2])])
    return (img, [(c[0], c[1] + h / 2, c[2] + w / 2 * facing), (c[0], c[1] + h / 2, c[2] - w / 2 * facing), (c[0], c[1] - h / 2, c[2] - w / 2 * facing), (c[0], c[1] - h / 2, c[2] + w / 2 * facing)])
CART_P = (-2.2, 0., -20.4)
def ash_cart(b, p, full=1.):
    b.add((p[0], .75, p[2]), (1.2, .7, 1.8), '#5A4A3A', tex=.3); b.add((p[0], 1.12, p[2]), (1.1, .1 + .25 * full, 1.7), '#7A7672', mesh=RBOX)
    for sz in (-1, 1): b.add((p[0] + .65, .35, p[2] + sz * .6), (.12, .6, .6), '#2A2420', mesh=CYL, R=rotZ(math.pi / 2))
    b.add((p[0] - .4, 1.0, p[2] + 1.3), (.06, .06, 1.0), '#6A4A2A', mesh=CYL, R=rotX(math.pi / 2))
@beat
def job_sign(t0):
    """'Ash Sweeper. The lowest job on the mountain.' Jake in the street beside a battered ash cart; its in-world sign reads ASH SWEEPER;
    a neighbour holds her nose"""
    def f(T_, u, d):
        b = B(); ash_cart(b, CART_P); o = jake(b, (CART_P[0] + .9, 0, CART_P[2] + .8), -.4, expr='sad', arms={'r': (-.5, -.2)}, blink=blink(T_))
        G.acrowd(b, [(2.4, .16, -17.6), (5.8, .16, -24.)], T_, CART_P, 'angry', seed=12)
        cam = dict(eye=lerp((3.0, 1.5, -14.2), (2.6, 1.5, -15.0), ease(u / d)), tgt=(CART_P[0] + .3, 1.0, CART_P[2]), fov=54)
        sg = wall_sign(sign_img('ASH\nSWEEPER'), (CART_P[0] + .61, .82, CART_P[2]), 1.3, 'x', 1.)
        return dict(dyn=b, cam=cam, env=CFG['street'], tone='pop', decals=kz([sg, htag(cam, o, CFG['hero_tag'], .34, 1., .7)]))
    return f
@beat
def dust_mock(t0, cue=None):
    """'For three years I was Dust Boy.' Jake sweeps the street; two hammer guys walk past, one flicks ash at him with his hammer, both laugh"""
    def f(T_, u, d):
        b = B(); jp = LV_J; sw = math.sin(T_ * 7)
        o = jake(b, jp, -1.2, expr='sad', arms={'r': (-.6 + .3 * sw, -.25 + .3 * sw), 'l': (-.7, .3)}, blink=blink(T_))
        PL.ash_puff(b, (jp[0] - 1.0, .3, jp[2] + .3), T_, t0 + .2, .8, n=10, r=.8)
        for i in range(2):
            q = (jp[0] + 2.6 - (T_ - t0) * 1.1 + i * .9, 0., jp[2] - 1.8 + i * .7)
            PL.person_h(b, q, -math.pi / 2, ['c3', 'c6'][i], walk=wp(u) * (.9 + .1 * i), expr='happy', mouth=.5 + .3 * math.sin(T_ * 12 + i), blink=blink(T_, i))
        cam = dict(eye=lerp((jp[0] + 1.4, 1.6, jp[2] + 4.6), (jp[0] + 1.1, 1.6, jp[2] + 4.0), ease(u / d)), tgt=(jp[0] + .4, 1.1, jp[2] - .6), fov=56)
        return dict(dyn=b, cam=cam, env=CFG['street'], tone='pop', decals=kz([htag(cam, o, CFG['hero_tag'], .36, pop(T_, R(cue, t0 + .3)), .7)]))
    return f
FORGES = [(-6.2, .16, z) for z in (-12, -17, -22, -27)] + [(6.2, .16, z) for z in (-14, -19, -24, -29)]
@beat
def forge_row(t0):
    """'Everyone forged.' low down the street: a row of smiths hammering glowing metal on anvils on both pavements, sparks everywhere"""
    def f(T_, u, d):
        PL.SLAM[0] = 1.; b = B()
        for i, p in enumerate(FORGES):
            a = (p[0] - math.copysign(1.0, p[0]), .16, p[2]); b.add((a[0], .55, a[2]), (.5, .8, .5), '#2A2624'); b.add((a[0], 1.0, a[2]), (.9, .2, .45), '#3A3634')
            b.add((a[0], 1.14, a[2]), (.5, .08, .16), PL.LAVA2, emis=1.)
        G.acrowd(b, FORGES, T_, (0, 1., -20), 'happy', seed=11)
        PL.SLAM[0] = 0.
        cam = dict(eye=lerp((.4, .8, -7.0), (.4, .85, -8.4), ease(u / d)), tgt=(0, 1.6, -22), fov=60)
        return dict(dyn=b, cam=cam, env=lvenv('street', [((0, 1.5, -18), 10., lcol(.5))]), tone='pop', bloom=.3)
    return f
@beat
def sweep_alone(t0):
    """'I swept.' high wide: the long street at dusk, everyone gone, Jake a small figure sweeping a trail of ash, volcano glowing behind"""
    def f(T_, u, d):
        b = B(); jp = (LV_J[0] - .5, 0, LV_J[2] - 6); sw = math.sin(T_ * 7)
        o = jake(b, jp, math.pi + .3, walk=wp(u) * .4, expr='sad', arms={'r': (-.6 + .3 * sw, -.25 + .3 * sw)}, blink=blink(T_))
        for i in range(8): b.add((jp[0] + .4 * math.sin(i), .05, jp[2] - 1 - i * 1.3), (1.6, .08, 1.0), '#8A8680', mesh=SPH)
        cam = dict(eye=lerp((2.4, 5.2, jp[2] + 9.0), (2.2, 5.0, jp[2] + 8.0), ease(u / d)), tgt=(jp[0], 1.0, jp[2] - 3.), fov=58)
        return dict(dyn=b, cam=cam, env=CFG['eve'], tone='eve', bloom=.3, decals=kz([htag(cam, o, CFG['hero_tag'], .34, 1., .7)]))
    return f
@beat
def emma_bench(t0, cue=None, emma_txt='55'):
    """Jake and Emma on a street bench; she bumps his shoulder and smiles; her lava hammer on her knee vs his broom"""
    def f(T_, u, d):
        b = B(); jp = (-5.6, .16, -12.0); ep = (-5.6, .16, -10.9)
        jo = jake(b, jp, math.pi / 2 + .25, expr='sad', head=(.3, .15, 0), arms={'r': (-.4, -.1)}, blink=blink(T_))
        eo_ = emma(b, ep, math.pi / 2 - .35, expr='smile', arms={'l': (-1.1, -.2)}, mouth=.3 * abs(math.sin(T_ * 6)), blink=blink(T_, 3))
        PL.hammer(b, eo_['r'], .8, .8)
        G.acrowd(b, [(5.6, .16, -16.), (6.0, .16, -6.), (-6.0, .16, -21.)], T_, ep, 'happy', seed=10)
        cam = dict(eye=lerp((-.6, 2.0, -9.0), (-.9, 1.95, -9.8), ease(u / d)), tgt=(-5.6, 1.4, -11.5), fov=52)
        return dict(dyn=b, cam=cam, env=CFG['street'], tone='pop', label=('EMMA', t0 + .1),
                    decals=kz([htag(cam, jo, CFG['hero_tag'], .34, 1.), htag(cam, eo_, (emma_txt, PL.ORNG), .34, pop(T_, R(cue, t0 + .3)))]))
    return f
HOL_P = qp(-3.4, 0, 6.2)
@beat
def hollis_sweep(t0, text=None, dur=4.5, label='OLD HOLLIS', view=0):
    """golden evening on the plaza under the Ember Stone: old Hollis sweeping ash with his worn broom, Jake beside him; text = his bubble"""
    def f(T_, u, d):
        b = B(); sym(b, T_); jp = qp(-1.9, 0, 7.4); sw = .25 * math.sin(T_ * 5)
        o = PL.hollis(b, HOL_P, to_yaw(HOL_P, jp) + .3, expr='smile', arms={'r': (-.6 + sw, -.2)}, mouth=talk(T_, t0 + .1, t0 + dur) if text else 0., blink=blink(T_, 2))
        for i in range(10): a = i * 2.3; r = .4 + (i % 4) * .25; b.add((HOL_P[0] + .6 + math.sin(a) * r, .06, HOL_P[2] + .5 + math.cos(a) * r), (.5, .1, .4), '#8A8680', mesh=SPH)
        jo = jake(b, jp, to_yaw(jp, HOL_P), expr='neutral', arms={'r': (-.4, -.1)}, blink=blink(T_))
        hw = (HOL_P[0], HOL_P[1] + 1.95, HOL_P[2])
        fy = to_yaw(HOL_P, jp) + .3 + (.75 if text else 1.0); fv = (math.sin(fy), math.cos(fy))
        if text: cam = dict(eye=(hw[0] + fv[0] * 3.0, hw[1] + .1, hw[2] + fv[1] * 3.0), tgt=(hw[0], hw[1] - .35, hw[2]), fov=52)
        elif view: cam = dict(eye=lerp((hw[0] + fv[0] * 4.4, hw[1] + .2, hw[2] + fv[1] * 4.4), (hw[0] + fv[0] * 3.9, hw[1] + .2, hw[2] + fv[1] * 3.9), ease(u / d)), tgt=lerp(hw, (jp[0], hw[1] - .3, jp[2]), .35), fov=56)
        else: cam = dict(eye=lerp(qp(-.4, 2.0, 12.4), qp(-.7, 1.9, 11.6), ease(u / d)), tgt=qp(-2.7, 1.5, 6.6), fov=54)
        L = [htag(cam, o, CFG.get('mentor_tag'), .34, pop(T_, t0 + .4)), None if text else htag(cam, jo, CFG['hero_tag'], .32, 1.)]
        out = dict(dyn=b, cam=cam, env=lvenv('eve', [(qp(-2, 4, 9), 10., (1.4, 1.0, .6))]), tone='eve', bloom=.3, decals=kz(L))
        if text: out.update(nocap=True, bubbles=[(text, t0 + .12, t0 + dur + .05, head_top(o, .6), 'l')])
        elif label: out['label'] = (label, t0 + .15)
        return out
    return f
ROOF_P = (-10.4, 6.1, -22.)
@beat
def sweep_day(t0, mode='street'):
    """the work montage: street (fast sweeps, ash flying, determined) | roof (on a red roof ridge sweeping ash off) | path (zig-zag
    path up the volcano, Jake sweeping as he climbs, the village far below)"""
    def f(T_, u, d):
        b = B(); sw = math.sin(T_ * 9)
        if mode == 'street':
            jp = (LV_J[0] + .6, 0, LV_J[2] + 2); o = jake(b, jp, -1.0, expr='angry', arms={'r': (-.6 + .35 * sw, -.3 + .35 * sw)}, blink=blink(T_))
            PL.ash_puff(b, (jp[0] - 1.1, .3, jp[2]), T_, t0 + .1, .9, n=12, r=1.0); PL.ash_puff(b, (jp[0] - 1.1, .3, jp[2]), T_, t0 + .8, .9, n=12, r=1.0)
            cam = dict(eye=lerp((jp[0] - 2.4, 1.2, jp[2] + 2.6), (jp[0] - 2.1, 1.25, jp[2] + 2.2), ease(u / d)), tgt=(jp[0], 1.0, jp[2]), fov=54)
            return dict(dyn=b, cam=cam, env=CFG['street'], tone='pop', lines=(t0, t0 + .3))
        if mode == 'roof':
            o = jake(b, ROOF_P, math.pi / 2, expr='angry', arms={'r': (-.6 + .35 * sw, -.3 + .35 * sw)}, blink=blink(T_))
            PL.ash_puff(b, (ROOF_P[0] + 1.0, ROOF_P[1] - .3, ROOF_P[2]), T_, t0 + .2, 1., n=12, r=1.2, rise=.3)
            cam = dict(eye=lerp((ROOF_P[0] + 5.2, ROOF_P[1] + .6, ROOF_P[2] + 3.6), (ROOF_P[0] + 4.6, ROOF_P[1] + .6, ROOF_P[2] + 3.0), ease(u / d)), tgt=(ROOF_P[0], ROOF_P[1] + 1.0, ROOF_P[2]), fov=56)
            return dict(dyn=b, cam=cam, env=CFG['street'], tone='pop')
        x, _, z = PL.VOLC; jp = (x + 8 - 1.2 * u, 7., z + 63.5)
        o = jake(b, jp, -math.pi / 2 - .3, walk=wp(u) * .8, expr='angry', arms={'r': (-.6 + .35 * sw, -.3 + .35 * sw)}, blink=blink(T_))
        PL.ash_puff(b, (jp[0] - .9, 7.3, jp[2] + .3), T_, t0 + .3, .8, n=10, r=.8)
        cam = dict(eye=lerp((jp[0] - 2.6, 10.6, jp[2] - 5.2), (jp[0] - 2.3, 10.3, jp[2] - 4.6), ease(u / d)), tgt=(jp[0] + 1.2, 6.2, jp[2] + 7.), fov=62)
        return dict(dyn=b, cam=cam, env=CFG['street'], tone='pop', bloom=.3)
    return f
ROCK_SRC = (3.4, 9., -24.)
@beat
def practice2(t0, mode='roof', cue=None, label=None):
    """the spark: roof (one sweep and the ash on a whole roof blasts off in one cloud) | rock (a rock tumbles off a roof at Jake; he
    sweeps once and it flies away over the houses) | glow (night: the bristles start to glow cyan, Jake stares)"""
    def f(T_, u, d):
        b = B(); c = R(cue, t0 + .6)
        if mode == 'roof':
            ax = -1.4 + 1.1 * ease((T_ - c) / .2)
            o = jake(b, ROOF_P, math.pi / 2, expr='happy' if T_ > c + .3 else 'angry', arms={'r': (ax, -.6 + .7 * ease((T_ - c) / .2))}, blink=0.)
            for i in range(10):
                q = (ROOF_P[0] + .6 + (i % 5) * .9, ROOF_P[1] - .2 - (i % 5) * .25, ROOF_P[2] - 2 + (i // 5) * 3)
                if T_ < c: b.add(q, (.9, .25, 1.2), '#8A8680', mesh=SPH)
            PL.ash_puff(b, (ROOF_P[0] + 3, ROOF_P[1] - .4, ROOF_P[2]), T_, c, 3., n=26, r=4., rise=2.)
            cam = dict(eye=(ROOF_P[0] + 8.5, ROOF_P[1] + .2, ROOF_P[2] + 4.6), tgt=(ROOF_P[0] + 1.4, ROOF_P[1] + .4, ROOF_P[2]), fov=58)
            return dict(dyn=b, cam=cam, env=CFG['street'], tone='pop', label=(label or 'DAY 100', t0 + .05), shake=(c, .3, 6), lines=(c, c + .3))
        if mode == 'rock':
            jp = (LV_J[0] + 1.2, 0, LV_J[2] - 2); ax = -1.6 + 1.2 * ease((T_ - c) / .18)
            o = jake(b, jp, math.pi - .5, expr='shock' if T_ < c else 'happy', arms={'r': (ax, -.5 + .6 * ease((T_ - c) / .18))}, blink=0.)
            hit = (jp[0] - .2, 1.6, jp[2] - 1.2)
            if T_ < c: k = clamp((T_ - t0) / max(.1, c - t0)); rp = lerp(ROCK_SRC, hit, k)
            else: k = (T_ - c); rp = (hit[0] - 6 * k, hit[1] + 9 * k - 4 * k * k, hit[2] - 9 * k)
            PL.rock(b, rp, .55, T_ * 4)
            if T_ > c: P.burst(b, hit, T_, c, PL.WIND, n=12, r=1.4)
            cam = dict(eye=(jp[0] + 3.0, 1.3, jp[2] + 3.6), tgt=(jp[0] - .6, 2.2, jp[2] - 1.6), fov=60)
            return dict(dyn=b, cam=cam, env=CFG['street'], tone='pop', label=(label or 'DAY 500', t0 + .05), shake=(c, .3, 7), flash=c, lines=(c, c + .25))
        jp = LV_J; g_ = ease((T_ - c) / .7)
        o = jake(b, jp, .2, glow=g_, expr='shock', arms={'r': (-1.25, -.35)}, head=(.3, .25, 0), blink=0.)
        bh = o['broom']; b.add(bh, (.6 * g_, .6 * g_, .6 * g_), PL.WIND, mesh=SPH, emis=.6, fog=.3)
        hp = pt(o['head']); cam = dict(eye=lerp((hp[0] + 2.0, hp[1] - .1, hp[2] + 3.9), (hp[0] + 1.8, hp[1] - .1, hp[2] + 3.5), ease(u / d)), tgt=(hp[0] + .2, hp[1] - .65, hp[2]), fov=54)
        return dict(dyn=b, cam=cam, env=lvenv('night', [(bh, 5., wcol(1.2 * g_))]), tone='night', bloom=.5, label=(label or 'DAY 1000', t0 + .05), punch=(c, 1.06, (540, 860)))
    return f
@beat
def wind_test(t0):
    """night street: Jake sweeps the empty air and cyan wind ribbons whirl round him, ash spirals up, his hair blowing; Hollis watches from a doorway"""
    def f(T_, u, d):
        b = B(); jp = LV_J; sw = math.sin(T_ * 6)
        o = jake(b, jp, .3, glow=1., expr='happy', arms={'r': (-1.0 + .5 * sw, -.3 + .5 * sw), 'l': (-.9, .3)}, blink=blink(T_))
        PL.wind_swirl(b, o, T_, 1., 1.2)
        for i in range(14): a = T_ * 4 + i * .45; r = 1.6 + .3 * math.sin(i); b.add((jp[0] + math.sin(a) * r, .3 + (i * .3 + T_) % 4, jp[2] + math.cos(a) * r), (.2, .2, .2), '#8A8680', mesh=SPH)
        PL.hollis(b, (-6.0, .16, -27.), .6, expr='smile', blink=blink(T_, 2))
        cam = dict(eye=lerp((jp[0] + 2.4, 1.3, jp[2] + 4.6), (jp[0] + 2.0, 1.4, jp[2] + 3.8), ease(u / d)), tgt=(jp[0] - .6, 1.4, jp[2] - 1.5), fov=60)
        return dict(dyn=b, cam=cam, env=lvenv('night', [((jp[0], 1.5, jp[2]), 6., wcol(1.))]), tone='night', bloom=.5)
    return f
def eenv(extra=(), amb=None):
    e = dict(CFG['erupt'], lights=[(qp(0, 30, -60), 120., lcol(1.2))] + list(extra))
    if amb: e['amb'] = amb
    return e
@beat
def volcano_wake(t0, cue=None):
    """wide from the street: the volcano ERUPTS on the cue: lava fountains out of the crater, the sky goes red, the street shakes, people turn"""
    def f(T_, u, d):
        b = B(); c = R(cue, t0 + .6); PL.smoke(b, T_); PL.lava_burst(b, T_, c, k=1.)
        cam = dict(eye=lerp((1.0, 1.8, -4.0), (.8, 2.0, -6.0), ease(u / d)), tgt=(0, 34, -150), fov=60)
        G.acrowd(b, LV_SIDE, T_, PL.VTOP, 'shock', scared=float(T_ > c), seed=6, cam=cam, cull=3.)
        return dict(dyn=b, cam=cam, env=eenv() if T_ > c else CFG['street'], tone='eve' if T_ > c else 'pop', bloom=.45, flash=c, shake=(c, d, 7))
    return f
@beat
def lava_top(t0):
    """close on the crater rim: lava bursting over the top and spilling down the slope (from the square, low, the Ember Stone dark)"""
    def f(T_, u, d):
        b = B(); PL.smoke(b, T_); PL.lava_burst(b, T_, t0 - 1., k=1.3, n=34)
        cam = dict(eye=lerp((2.0, 2.4, -60.), (1.6, 2.8, -66.), ease(u / d)), tgt=(PL.VTOP[0], 52, PL.VTOP[2]), fov=46)
        G.acrowd(b, [(x, .16, z - 52) for x, _, z in LV_SIDE], T_, PL.VTOP, 'shock', scared=1., seed=6, cam=cam, cull=3.)
        return dict(dyn=b, cam=cam, env=eenv(), tone='eve', bloom=.5, shake=(t0, d, 5))
    return f
@beat
def lava_down(t0, z0=-95., z1=-62.):
    """high over the street: the river of lava rolls down the street toward the camera, people running from it on both pavements"""
    def f(T_, u, d):
        b = B(); zf = lava_t(T_, t0, t0 + d, z0, z1); PL.lava_flow(b, T_, zf)
        for i, p in enumerate(LV_SIDE[:8]):
            q = (p[0], .16, p[2] - 18 + (T_ - t0) * 4.5); PL.person_h(b, q, 0., G.CLOOKS[i % len(G.CLOOKS)], walk=wp(u * 2.4 + i * .3), arms={'l': (-1.2, .2), 'r': (-1.2, -.2)}, expr='shock', blink=0.)
        cam = dict(eye=lerp((2.4, 9.0, zf + 22), (2.0, 8.4, zf + 20), ease(u / d)), tgt=(0, 0, zf - 8), fov=62)
        return dict(dyn=b, cam=cam, env=eenv([((0, 2, zf), 14., lcol(1.))]), tone='eve', bloom=.45, shake=(t0, d, 3))
    return f
@beat
def magnus_charge(t0, z0=-60.):
    """low angle: Magnus runs AT the lava with his giant hammer raised, coat flying, roaring; the lava front glowing ahead"""
    def f(T_, u, d):
        T_now[0] = T_; b = B(); zf = z0 + 3 * (u / d); PL.lava_flow(b, T_, zf)
        p = (.4, 0, zf + 7 - 3.0 * (u / d))
        o = rival(b, p, math.pi, walk=wp(u * 2.2), lean=.2, expr='angry', arms={'r': (-2.8, -.2), 'l': (-2.6, .2)}, mouth=.6, blink=0.)
        cam = dict(eye=lerp((p[0] + 1.6, .6, p[2] + 4.2), (p[0] + 1.5, .65, p[2] + 3.8), ease(u / d)), tgt=(p[0] - .3, 2.2, p[2] - 3), fov=62)
        return dict(dyn=b, cam=cam, env=eenv([((0, 2, zf), 12., lcol(1.2))]), tone='eve', bloom=.45, lines=(t0, t0 + d))
    return f
@beat
def magnus_smash(t0, cue=None, splash=None, z0=-57.):
    """Magnus smashes his hammer into the lava on the cue... it SPLASHES up twice as big; on `splash` the wave knocks him back on his
    backside into the ash (safe); the river keeps coming"""
    def f(T_, u, d):
        T_now[0] = T_; b = B(); c = R(cue, t0 + .4); sc = R(splash, c + .8); zf = z0 + 2.5 * (u / d); PL.lava_flow(b, T_, zf)
        kb = clamp((T_ - sc) / .5); p = (.4, 0, zf + 1.6 + 3.2 * eo(kb))
        ax = -2.9 + 2.2 * ease((T_ - c + .15) / .15)
        o = rival(b, p, math.pi, expr='angry' if T_ < sc else 'shock', sit=1. if kb >= 1 else 0., lean=-.6 * kb * (kb < 1), arms={'r': (ax, -.1), 'l': (ax, .1)} if T_ < sc else {'l': (-2.5, .5), 'r': (-2.5, -.5)}, blink=0.)
        if T_ > c:
            w = ease((T_ - c) / .5)
            for i in range(20):
                a = i / 19 * math.pi; r = 1.2 + 2.6 * w
                b.add((p[0] + math.cos(a) * r, .4 + math.sin(a) * (1.2 + 2.8 * w) * (1 - .3 * (i % 2)), zf + .2), (.7, .7, .7), PL.LAVA2 if i % 2 else PL.LAVA, mesh=SPH, emis=1., fog=.1)
        cam = dict(eye=lerp((p[0] + 4.4, 1.6, zf + 6.4), (p[0] + 4.0, 1.7, zf + 5.8), ease(u / d)), tgt=(p[0] - .6, 1.6, zf + .6), fov=60)
        return dict(dyn=b, cam=cam, env=eenv([((0, 2, zf + 1), 12., lcol(1.3))]), tone='eve', bloom=.5, flash=c, shake=(c, .6, 12), punch=(sc, 1.06, (540, 900)))
    return f
@beat
def hammers_fail(t0, z0=-53.):
    """'Every hammer in town hit it.' a row of villagers slamming hammers into the lava front; sparks and splashes, the river keeps rolling"""
    def f(T_, u, d):
        PL.SLAM[0] = 1.; b = B(); zf = z0 + 3 * (u / d); PL.lava_flow(b, T_, zf)
        sp = [(x, 0, zf + 1.4 + .3 * (i % 2)) for i, x in enumerate((-3.4, -2.0, -.6, .8, 2.2, 3.6))]
        G.acrowd(b, sp, T_, (0, 0, zf - 4), 'angry', seed=2)
        for i, p in enumerate(sp): PL.sparks_at(b, (p[0], .5, zf + .3), (T_ * 1.6 + i * .3) % 1., .0, n=8, r=.9)
        PL.SLAM[0] = 0.
        cam = dict(eye=lerp((4.6, 2.4, zf + 7.4), (4.0, 2.2, zf + 6.4), ease(u / d)), tgt=(-.5, 1.0, zf + .5), fov=62)
        return dict(dyn=b, cam=cam, env=eenv([((0, 2, zf + 1), 12., lcol(1.3))]), tone='eve', bloom=.45, shake=(t0, d, 4))
    return f
@beat
def lava_flee(t0, z0=-48.):
    """'Nothing worked.' / 'Everyone ran.' low in the street: everyone running past the camera away from the glowing front"""
    def f(T_, u, d):
        b = B(); zf = z0 + 2 * (u / d); PL.lava_flow(b, T_, zf)
        for i in range(9):
            x = -3.6 + i * .9; q = (x, 0, zf + 3 + ((T_ - t0) * 5.0 + i * 1.7) % 12)
            PL.person_h(b, q, 0., G.CLOOKS[(i * 3) % len(G.CLOOKS)], walk=wp(u * 2.6 + i * .2), arms={'l': (-1.3, .2), 'r': (-1.3, -.2)}, expr='shock', blink=0.)
        cam = dict(eye=(1.0, 1.0, zf + 17), tgt=(0, 1.6, zf), fov=62)
        return dict(dyn=b, cam=cam, env=eenv([((0, 2, zf + 1), 14., lcol(1.2))]), tone='eve', bloom=.45, shake=(t0, d, 3))
    return f
@beat
def emma_trapped(t0, cue=None, z0=-46., z1=-41.):
    """'...right at Emma.' Emma alone in the middle of the street, frozen, the lava front towering toward her; punch-in on the cue"""
    def f(T_, u, d):
        b = B(); zf = lava_t(T_, t0, t0 + d, z0, z1); PL.lava_flow(b, T_, zf); c = R(cue, t0 + .8)
        o = emma(b, LV_E, math.pi, expr='shock', arms={'l': (-1.4, .3), 'r': (-1.4, -.3)}, blink=0.)
        PL.hammer(b, o['r'], .8, .9)
        hp = pt(o['head']); cam = dict(eye=lerp((hp[0] + 3.6, 1.5, hp[2] - 1.0), (hp[0] + 3.2, 1.5, hp[2] - 1.2), ease(u / d)), tgt=(hp[0] - .6, 1.4, hp[2] - 3.2), fov=60)
        return dict(dyn=b, cam=cam, env=eenv([((0, 2, zf + 1), 12., lcol(1.4))]), tone='eve', bloom=.45, punch=(c, 1.08, (540, 760)), shake=(c, .3, 5))
    return f
@beat
def hero_stand2(t0, z0=-41.):
    """'Except me.' low front: Jake walking against the fleeing crowd, broom in hand, jaw set, HEAT 0 over him, red glow behind"""
    def f(T_, u, d):
        b = B(); zf = z0 + .5 * (u / d); PL.lava_flow(b, T_, zf); jp = (0., 0, LV_E[2] + 6 - 1.5 * (u / d))
        o = jake(b, jp, math.pi, walk=wp(u) * .7, expr='angry', arms={'r': (-.35, -.15)}, blink=blink(T_))
        for i in range(4):
            q = ((-1) ** i * (1.2 + .4 * i), 0, jp[2] - 3 + ((T_ - t0) * 4 + i * 1.6) % 8); PL.person_h(b, q, 0., G.CLOOKS[(i * 5) % len(G.CLOOKS)], walk=wp(u * 2.4 + i), expr='shock', blink=0.)
        cam = dict(eye=lerp((jp[0] + .4, .7, jp[2] - 3.2), (jp[0] + .35, .75, jp[2] - 2.8), ease(u / d)), tgt=(jp[0] + .2, 1.6, jp[2] + 2.), fov=60)
        return dict(dyn=b, cam=cam, env=eenv([((jp[0], 2, jp[2] - 3), 10., lcol(1.2))], amb=.9), tone='eve', bloom=.4, decals=kz([htag(cam, o, CFG['hero_tag'], .34, 1., .7)]))
    return f
@beat
def hero_front(t0, z0=-40.5, z1=LV_STOP + 1.2):
    """'I stepped in front of the lava.' from behind Emma: Jake steps between her and the lava, small against the glowing wall"""
    def f(T_, u, d):
        b = B(); zf = lava_t(T_, t0, t0 + d + .5, z0, z1); PL.lava_flow(b, T_, zf); k = ease(u / min(d, 1.2))
        jp = lerp((LV_E[0] + 1.6, 0, LV_E[2] - .2), LV_H, k)
        o = jake(b, jp, math.pi, walk=wp(u) * (k < 1), expr='angry', arms={'r': (-.4, -.2)}, blink=0.)
        emma(b, LV_E, math.pi, expr='shock', blink=0.)
        cam = dict(eye=lerp((LV_E[0] + 3.4, 1.7, LV_E[2] + 2.8), (LV_E[0] + 3.1, 1.7, LV_E[2] + 2.4), ease(u / d)), tgt=(LV_H[0] - .4, 1.3, LV_H[2] - 2.5), fov=60)
        return dict(dyn=b, cam=cam, env=eenv([((0, 2, zf + 1), 12., lcol(1.4))]), tone='eve', bloom=.45)
    return f
@beat
def broom_plant(t0, cue=None):
    """'I planted my broom.' insert: the broom handle stamps down on the stones on the cue, a cyan crack of light runs out, ash jumps"""
    def f(T_, u, d):
        b = B(); zf = LV_STOP + 1.2; PL.lava_flow(b, T_, zf); c = R(cue, t0 + .3); k = ease((T_ - c + .2) / .2)
        o = jake(b, LV_H, math.pi, glow=float(T_ > c), expr='angry', arms={'r': (-.9 + .45 * k, -.05)}, blink=0.)
        bh = o['broom']
        if T_ > c:
            P.burst(b, (bh[0], .1, bh[2]), T_, c, PL.WIND, n=18, r=1.8)
            for i in range(6): a = i * 1.05; L = 1.6 * ease((T_ - c) / .3); b.addM(T((bh[0] + math.sin(a) * L / 2, .03, bh[2] + math.cos(a) * L / 2)) @ Rm(rotY(a)) @ Sc((.05, .02, L)), PL.WIND, emis=1.)
        cam = dict(eye=(bh[0] - 2.6, .9, bh[2] - 1.0), tgt=(bh[0], .75, bh[2] + .3), fov=56)
        return dict(dyn=b, cam=cam, env=eenv([((bh[0], .6, bh[2]), 4., wcol(1.2 * (T_ > c)))]), tone='eve', bloom=.5, flash=c, shake=(c, .3, 8), punch=(c, 1.08, (540, 960)))
    return f
@beat
def hero_sweep(t0, cue=None):
    """'And I swept.' medium 3/4 front: Jake's eyes go cyan, wind whips round him, he heaves the glowing broom back and swings on the cue"""
    def f(T_, u, d):
        b = B(); zf = LV_STOP + 1.2; PL.lava_flow(b, T_, zf); c = R(cue, t0 + .6)
        ax = -.9 - 1.0 * ease((T_ - t0) / .4) + 1.8 * ease((T_ - c) / .18)
        o = jake(b, LV_H, math.pi, glow=1., expr='angry', arms={'r': (ax, -.9 + 1.4 * ease((T_ - c) / .18)), 'l': (-.8, .3)}, blink=0.)
        glow_eyes(b, o, 1., PL.WIND); PL.wind_swirl(b, o, T_, 1., 1.0)
        hp = pt(o['head']); cam = dict(eye=lerp((hp[0] + 2.9, hp[1] - .2, hp[2] - 1.7), (hp[0] + 2.6, hp[1] - .2, hp[2] - 1.6), ease(u / d)), tgt=(hp[0] - .2, hp[1] - .45, hp[2] - .3), fov=58)
        return dict(dyn=b, cam=cam, env=eenv([(pt(o['root'], (0, 1.2, -.5)), 6., wcol(1.3))]), tone='eve', bloom=.55, shake=(c, .5, 10), lines=(c, c + .4))
    return f
@beat
def wind_blast(t0, cue=None):
    """'One sweep... and a wall of wind slammed into the river.' wide from behind Jake: a cyan wall of wind races up the street and SLAMS
    into the lava on the cue (flash, the front sprays back)"""
    def f(T_, u, d):
        b = B(); zf = LV_STOP + 1.2; PL.lava_flow(b, T_, zf); c = R(cue, t0 + .8)
        o = jake(b, LV_H, math.pi, glow=1., expr='angry', arms={'r': (-.5, .5), 'l': (-.8, .3)}, blink=0.)
        PL.wind_wall(b, T_, (LV_H[0], 0, LV_H[2] - .5), math.pi, k=ease((T_ - t0) / max(.2, c - t0)), L=abs(zf - LV_H[2]) + .3)
        if T_ > c: P.burst(b, (0, 1.8, zf), T_, c, '#FFFFFF', n=26, r=4.); P.burst(b, (0, 1.4, zf), T_, c + .05, PL.LAVA2, n=22, r=3.)
        cam = dict(eye=lerp((1.6, 2.4, LV_H[2] + 6.4), (1.4, 2.6, LV_H[2] + 5.6), ease(u / d)), tgt=(0, 1.6, zf - 4), fov=64)
        return dict(dyn=b, cam=cam, env=eenv([((0, 2, LV_H[2] - 2), 10., wcol(1.2))]), tone='eve', bloom=.55, flash=c, shake=(c, .7, 14), lines=(t0, c + .4))
    return f
@beat
def lava_back(t0, cue=None, z0=LV_STOP + 1.2, z1=-80.):
    """'The lava stopped. Then it rolled backwards.' low over Jake's shoulder: the front halts, then rolls back up the street (cue), the
    wind still pushing; the street behind it steams"""
    def f(T_, u, d):
        b = B(); c = R(cue, t0 + 1.); zf = z0 if T_ < c else lava_t(T_, c, t0 + d + 1.5, z0, z1); PL.lava_flow(b, T_, zf)
        o = jake(b, LV_H, math.pi, glow=1., expr='angry', arms={'r': (-.6 + .3 * math.sin(T_ * 5), .3)}, blink=0.); PL.wind_swirl(b, o, T_, .7, 1.0)
        PL.wind_wall(b, T_, (LV_H[0], 0, LV_H[2] - .5), math.pi, k=1., L=abs(zf - LV_H[2]))
        cam = dict(eye=lerp((-1.3, 1.9, LV_H[2] + 3.0), (-1.1, 2.0, LV_H[2] + 2.6), ease(u / d)), tgt=(0, 1.4, zf - 2), fov=58)
        return dict(dyn=b, cam=cam, env=eenv([((0, 2, zf + 1), 12., lcol(1.)), ((0, 2, LV_H[2] - 1), 6., wcol(1.))]), tone='eve', bloom=.5)
    return f
@beat
def lava_home(t0):
    """'Up the mountain. Back into the volcano.' wide from the square: the lava streams climb back UP the slope into the crater, a cyan
    wind spiral over the peak; the red sky clears"""
    def f(T_, u, d):
        b = B(); k = ease(u / d); x, y, z = PL.VTOP
        for i in range(16):
            a = i * .4; ph = (T_ * .5 + i / 16) % 1.; r = 30 * (1 - ph)
            b.add((x + math.sin(a) * r, y - 34 * (1 - ph), z + math.cos(a) * r), (2.4, 2.4, 2.4), PL.LAVA2 if i % 2 else PL.LAVA, mesh=SPH, emis=1., fog=.4)
        for i in range(24): a = T_ * 2 + i * .6; r = 10 + i * .6; b.addM(T((x + math.sin(a) * r, y + 4 + i * .8, z + math.cos(a) * r)) @ Rm(rotY(a + math.pi / 2)) @ Sc((.4, .4, 6.)), PL.WIND, emis=1., fog=.3)
        cam = dict(eye=lerp((1.6, 2.2, -24.), (1.3, 2.6, -28.), ease(u / d)), tgt=(x, 40, z), fov=50)
        G.acrowd(b, LV_SIDE, T_, PL.VTOP, 'shock', seed=6, cam=cam, cull=3.)
        env = eenv() if k < .5 else CFG['eve']
        return dict(dyn=b, cam=cam, env=env, tone='eve', bloom=.5)
    return f
@beat
def emma_jake(t0, text='', dur=2.6):
    """Emma beside Jake in the steaming street, staring at him, her bubble; his broom still glowing"""
    def f(T_, u, d):
        b = B(); jp = LV_H; ep = (LV_H[0] + 1.1, 0, LV_H[2] + .9)
        jo = jake(b, jp, math.pi - .5, glow=.8, expr='happy', blink=blink(T_))
        eo_ = emma(b, ep, to_yaw(ep, jp), expr='shock', mouth=talk(T_, t0 + .1, t0 + dur), blink=0.)
        for i in range(10): b.add((-2 + i * .5, .2 + ((T_ * .6 + i * .3) % 1.) * 2, LV_H[2] - 3 - i * .7), (.5, .5, .5), '#B8B0AC', mesh=SPH, fog=.6)
        hp = pt(eo_['head']); cam = dict(eye=lerp((hp[0] + 1.5, hp[1] - .1, hp[2] - 4.0), (hp[0] + 1.3, hp[1] - .1, hp[2] - 3.6), ease(u / d)), tgt=lerp(hp, pt(jo['head']), .5), fov=56)
        return dict(dyn=b, cam=cam, env=CFG['eve'], tone='eve', bloom=.35, nocap=True, bubbles=[(text, t0 + .12, t0 + dur + .05, head_top(eo_, .5), 'r')])
    return f
LV_M = (0., 0., -26.)                     # Jake's spot for the flip (street, the crowd coming back behind him)
@beat
def heat_flip(t0, cue=None):
    """THE SIGNATURE SHOT: Jake in the middle of the street facing the lens, glowing broom planted, wind swirling; the crowd frozen behind;
    his red 'HEAT 0' shakes, smashes and flips to a cyan 'MAX' on the cue"""
    def f(T_, u, d):
        T_now[0] = T_; b = B(); c = R(cue, t0 + .8)
        jo = jake(b, LV_M, 0., glow=1., expr='angry' if T_ < c + .4 else 'happy', arms={'r': (-.45, -.25)}, blink=0.)
        glow_eyes(b, jo, 1., PL.WIND); PL.wind_swirl(b, jo, T_, .8, 1.1); sparks(b, LV_M, T_, PL.WIND, 20, 2.0, 4.)
        emma(b, (LV_M[0] - 1.2, 0, LV_M[2] - .9), .3, expr='happy', blink=blink(T_))
        P.burst(b, head_top(jo, .8), T_, c, '#FF5A4A', n=16, r=1.4); P.burst(b, head_top(jo, .8), T_, c + .05, PL.WIND, n=20, r=2.2)
        cam = dict(eye=lerp((LV_M[0] - .3, 1.2, LV_M[2] + 3.6), (LV_M[0] - .25, 1.25, LV_M[2] + 3.1), ease(u / d)), tgt=(LV_M[0], 1.55, LV_M[2] - .4), fov=62)
        G.acrowd(b, [(x, 0, LV_M[2] - z) for x, z in ((-3.0, 4.0), (2.6, 3.8), (-1.2, 2.8), (1.5, 2.5), (4.2, 5.4), (-4.4, 5.8))], T_, LV_M, 'shock', seed=13, cam=cam)
        jit = .03 * math.sin(T_ * 70) * (T_ < c); tp = head_top(jo, 1.0); tp = (tp[0] + jit, tp[1], tp[2])
        tg = PL.htag_(cam, tp, '0', PL.ZEROH, .38 * (1 + .25 * clamp((T_ - c + .6) / .6)), 1.) if T_ < c else PL.htag_(cam, tp, 'MAX', PL.MAXH, .46 * (1 + .5 * math.exp(-(T_ - c) * 5)), pop(T_, c, .25))
        return dict(dyn=b, cam=cam, env=lvenv('eve', [(pt(jo['root'], (0, 1.4, .9)), 6., wcol(.8))]), tone='eve', bloom=.3, flash=c,
                    shake=(c, .8, 12), lines=(c, c + .6), punch=(c, 1.1, (540, 820)), decals=kz([tg]))
    return f
@beat
def street_cheer(t0, cue=None, view=0):
    """reverse: the whole street from behind Jake; frozen silence, then they go crazy on the cue, hammers in the air, ash confetti
    (view=1: low among the crowd, looking back at Jake)"""
    def f(T_, u, d):
        b = B(); c = R(cue, t0 + 1.)
        jo = jake(b, LV_M, math.pi, glow=1., expr='happy', arms={'l': (-2.6, .5)} if T_ > c else None, blink=blink(T_))
        sp = [(x, 0, LV_M[2] - z) for x, z in ((-3.0, 4.0), (2.6, 3.8), (-1.2, 2.8), (1.5, 2.5), (4.2, 5.4), (-4.4, 5.8), (-2.0, 7.0), (.6, 6.6), (3.0, 8.0), (-3.6, 8.6))] + LV_SIDE
        cam = dict(eye=lerp((LV_M[0] + .7, 3.4, LV_M[2] + 3.2), (LV_M[0] + .6, 3.2, LV_M[2] + 2.4), ease(u / d)), tgt=(0, 1.2, LV_M[2] - 9), fov=64)
        if view: cam = dict(eye=lerp((LV_M[0] + 1.6, 1.1, LV_M[2] - 7.5), (LV_M[0] + 1.4, 1.2, LV_M[2] - 6.6), ease(u / d)), tgt=(LV_M[0], 1.6, LV_M[2]), fov=58)
        G.acrowd(b, sp, T_, LV_M, 'happy' if T_ > c else 'shock', jump=1. if T_ > c else 0., seed=6, cam=cam, cull=2.5)
        if T_ > c:
            rg = np.random.default_rng(int(T_ * 8))
            for i in range(30): b.addM(T((rg.uniform(-6, 6), 7 - ((T_ - c) * 3 + i * .5) % 7, LV_M[2] - rg.uniform(2, 14))) @ Rm(rotZ(i + T_ * 3)) @ Sc((.1, .1, .02)), [PL.WIND, PL.LAVA2, '#FFFFFF'][i % 3], emis=.6)
        return dict(dyn=b, cam=cam, env=CFG['eve'], tone='eve', bloom=.35, flash=c, shake=(c, .5, 6), decals=kz([htag(cam, jo, ('MAX', PL.MAXH), .3, 1., .9)] if not view else []))
    return f
@beat
def magnus_drop(t0, cue=None):
    """Magnus sitting in the ash, covered in grey, staring; his giant hammer slips from his hand and THUDS on the cue; HEAT 99 flickers"""
    def f(T_, u, d):
        T_now[0] = T_; b = B(); p = (2.6, .0, LV_M[2] - 6); c = R(cue, t0 + .6); k = clamp((T_ - c) / .3)
        o = rival(b, p, to_yaw(p, LV_M), sit=1., expr='shock', head=(0, -.15, 0), hammer_k=0., arms={'r': (-.2, -.5)}, blink=blink(T_))
        hp = pt(o['r']); hy_ = max(.3, hp[1] + .4 - 1.2 * k * k)
        PL.hammer(b, T((hp[0], hy_, hp[2])) @ Rm(rotZ(-1.2 * k)), 1.6, .5)
        if T_ >= c: PL.ash_puff(b, (hp[0], .2, hp[2]), T_, c + .25, .8, n=14, r=1.)
        hp_ = pt(o['head']); fa = to_yaw(p, LV_M) - .6
        cam = dict(eye=lerp((hp_[0] + math.sin(fa) * 3.8, hp_[1] + .3, hp_[2] + math.cos(fa) * 3.8), (hp_[0] + math.sin(fa) * 3.4, hp_[1] + .3, hp_[2] + math.cos(fa) * 3.4), ease(u / d)), tgt=(hp_[0], hp_[1] - .4, hp_[2]), fov=56)
        fl = 1. if (T_ - t0) < .6 else float(int(T_ * 16) % 2)
        return dict(dyn=b, cam=cam, env=CFG['eve'], tone='eve', shake=(c, .3, 6), decals=kz([htag(cam, o, CFG['rival_tag'], .26, fl, .85)]), sweat=(head_top(o, .1), t0 + .2))
    return f
@beat
def hollis_nod(t0):
    """old Hollis at the edge of the cheering crowd, leaning on his broom, a slow proud nod at Jake"""
    def f(T_, u, d):
        b = B(); p = (-5.9, .16, LV_M[2] - 3); o = PL.hollis(b, p, to_yaw(p, LV_M) + .2, expr='smile', head=(0, -.15 + .12 * math.sin(T_ * 3), 0), blink=blink(T_, 2))
        fy = to_yaw(p, LV_M) - .2; hw = (p[0], p[1] + 1.95, p[2])
        cam = dict(eye=lerp((hw[0] + math.sin(fy) * 3.6, hw[1] + .1, hw[2] + math.cos(fy) * 3.6), (hw[0] + math.sin(fy) * 3.2, hw[1] + .1, hw[2] + math.cos(fy) * 3.2), ease(u / d)), tgt=(hw[0], hw[1] - .35, hw[2]), fov=54)
        G.acrowd(b, [(-5.6, .16, LV_M[2] - 6.5), (-3.0, 0, LV_M[2] - 5.0), (-6.2, .16, LV_M[2] + 1)], T_, LV_M, 'happy', jump=.6, seed=14, cam=cam)
        return dict(dyn=b, cam=cam, env=CFG['eve'], tone='eve', decals=kz([htag(cam, o, CFG.get('mentor_tag'), .3, 1., .6)]))
    return f
@beat
def hero_close(t0):
    """'A broom never stops.' close on Jake smiling, the glowing broom over his shoulder, wind ribbons, sunset behind"""
    def f(T_, u, d):
        b = B(); o = jake(b, LV_M, .4, glow=1., expr='happy', arms={'r': (-2.5, -.3)}, blink=blink(T_)); PL.wind_swirl(b, o, T_, .5, .9)
        hp = pt(o['head']); cam = dict(eye=lerp((hp[0] + 1.5, hp[1] - .15, hp[2] + 2.8), (hp[0] + 1.3, hp[1] - .15, hp[2] + 2.4), ease(u / d)), tgt=(hp[0] + .1, hp[1] - .4, hp[2]), fov=54)
        G.acrowd(b, [(x, 0, LV_M[2] - z) for x, z in ((-2.0, 4.0), (2.6, 4.8), (.4, 6.2))], T_, LV_M, 'happy', jump=.5, seed=4, cam=cam)
        return dict(dyn=b, cam=cam, env=lvenv('eve', [(hp, 4., wcol(.6))]), tone='eve', bloom=.35)
    return f
LEDGE = (CAVE[0], 0., CAVE[2] + 9.5)
def cenv(k=1., extra=()):
    return dict(cave_env(), amb=.9, lights=[((CAVE[0], 2.5, CAVE[2] - 2), 30., lcol(1.3))] + list(extra))
@beat
def beast_rise(t0):
    """'Then, deep inside the volcano...' inside the crater: a lake of lava, Jake small on a rock ledge in the foreground (back to us),
    the lava bulging as something huge rises (eyes still shut)"""
    def f(T_, u, d):
        b = B(); k = ease(u / d)
        jake(b, LEDGE, math.pi, glow=.6, expr='neutral', blink=0.); b.add((LEDGE[0], -.3, LEDGE[2]), (3.2, .6, 3.), '#2A2220', mesh=RBOX)
        PL.magma_beast(b, T_, 0., bow=0.)
        cam = dict(eye=lerp((LEDGE[0] + 1.6, 2.6, LEDGE[2] + 6.4), (LEDGE[0] + 1.3, 2.3, LEDGE[2] + 5.4), ease(u / d)), tgt=(CAVE[0], 3.6, CAVE[2] - 3), fov=58)
        return dict(dyn=b, cam=cam, env=cenv(), tone='night', bloom=.45, shake=(t0, d, 3))
    return f
@beat
def whip_eyes2(t0):
    """fast whip-in to Jake's eyes on the ledge, lava light on his face"""
    def f(T_, u, d):
        b = B(); o = jake(b, LEDGE, math.pi, glow=.6, expr='shock', head=(0, .1, 0), blink=0.)
        e = pt(o['head'], (0, .25, .26)); fw = (0, 0, -1); k = eo(u / .35)
        cam = dict(eye=lerp((e[0] + .4, e[1] + .1, e[2] - 3.4), (e[0], e[1], e[2] - 2.5), k), tgt=e, fov=46)
        return dict(dyn=b, cam=cam, env=cenv(extra=[((e[0], e[1] + .3, e[2] - 1.5), 4., lcol(.8))]), tone='night', bloom=.35, lines=(t0, t0 + .35), shake=(t0 + .3, .3, 8))
    return f
@beat
def beast_bow(t0, cue=None, bow=None):
    """THE STING (rhymes frame 0: Jake and his broom): from behind-left of Jake on the ledge, the magma beast's eyes snap open on the cue
    (cyan-white, on the FRONT of its face, both in frame) and on `bow` the huge head slowly bows to him; held to the cut"""
    def f(T_, u, d):
        b = B(); c = R(cue, t0 + .3); bc = R(bow, c + 1.); ko = eo((T_ - c) / .45); bk = ease((T_ - bc) / .9)
        jake(b, LEDGE, math.pi, glow=.8, expr='neutral', arms={'r': (-.4, -.2)}, blink=0.); b.add((LEDGE[0], -.3, LEDGE[2]), (3.2, .6, 3.), '#2A2220', mesh=RBOX)
        ep = PL.magma_beast(b, T_, ko, bow=bk)
        cam = dict(eye=lerp((LEDGE[0] - 1.3, 2.3, LEDGE[2] + 3.8), (LEDGE[0] - 1.1, 2.2, LEDGE[2] + 3.2), ease(u / d)), tgt=(CAVE[0], 4.4 - 1.2 * bk, CAVE[2] - 3), fov=56)
        return dict(dyn=b, cam=cam, env=cenv(extra=[(ep, 10., wcol(1.2 * ko))] if ko > .05 else ()), tone='night', bloom=.5,
                    punch=(c, 1.06, (540, 760)), shake=(bc, .5, 5))
    return f
@beat
def heat_zero(t0, cue=None):
    """'Heat, zero.' medium front on Jake on the dark dais holding his new broom; his red broken HEAT 0 pill SLAMS in big on the cue"""
    def f(T_, u, d):
        c = R(cue, t0); b = B(); sym(b, T_, dark=1.); o = jake(b, JT, 0., expr='shock', arms={'r': (-.5, -.25)}, blink=0.)
        hp = pt(o['head']); cam = dict(eye=lerp((hp[0] + .5, hp[1] - .2, hp[2] + 3.6), (hp[0] + .45, hp[1] - .2, hp[2] + 3.2), ease(u / d)), tgt=(hp[0], hp[1] - .25, hp[2]), fov=56)
        crowd_all(b, T_, cam, 'shock', look=JT)
        return dict(dyn=b, cam=cam, env=dict(CFG['day'], amb=.6), tone='day', decals=kz([htag(cam, o, CFG['hero_tag'], .3, pop(T_, c - .02, .3), .7)]),
                    punch=(c, 1.1, (540, 700)), shake=(c, .35, 10), nocap=True)
    return f
@beat
def magnus_taunt(t0, text='', dur=3.2):
    """Magnus on the plaza floor pointing up at Jake with his giant hammer, sneering; his speech bubble (adult-height camera)"""
    def f(T_, u, d):
        T_now[0] = T_; b = B(); sym(b, T_, dark=1.); y = to_yaw(KL, JT)
        o = rival(b, KL, y, expr='happy', arms={'l': (-1.55, .1)}, mouth=talk(T_, t0 + .1, t0 + dur), blink=blink(T_))
        hp = pt(o['head']); fa = y - .7
        cam = dict(eye=lerp((hp[0] + math.sin(fa) * 3.6, hp[1] - .1, hp[2] + math.cos(fa) * 3.6), (hp[0] + math.sin(fa) * 3.2, hp[1] - .1, hp[2] + math.cos(fa) * 3.2), ease(u / d)), tgt=(hp[0], hp[1] - .45, hp[2]), fov=56)
        G.acrowd(b, [qp(x, 0, z) for x, z in ((5.6, 9.8), (6.4, 6.0), (1.8, 10.6))], T_, JT, 'happy', laugh=.6, seed=9, cam=cam)
        return dict(dyn=b, cam=cam, env=CFG['day'], tone='pop', nocap=True, bubbles=[(text, t0 + .12, t0 + dur + .1, head_top(o, .6), 'r')])
    return f

# =============================================================== DRAKE (19 Dec 2026, 'Gecko Boy', P1 the only one without it / S2 an ancient creature chooses the zero)
# World props from props_drake.py (Skyroost: a dragon-rider town; ring the Roost Bell at nineteen and a dragon chooses you; RANK pills;
# Jake got Pip the gecko; Draven Kross + Ashfang; old Bram of the stables; Grimmaw the wild dragon; Pip grows into a giant golden dragon).
# Generic pieces worth reusing: PD.dragon() is a generic blocky dragon (any size/colour, wings, jaw, fire, eyes on the FRONT); a hook where
# everyone's companions do the power and the hero's tiny one fails in his face (drake_hook); a companion that drops from the sky
# (gecko_gift); a hidden-power glimpse as a giant SHADOW on a wall (shadow_wall, PD.shadow_img); a sky monster that lands in the square
# (grimmaw_*), the rival flicked into a haystack (tail_swat), the companion GROWING into a giant around the hero (pip_grow), a roar
# shockwave (gold_roar), the pill flip with the giant behind (drake_flip) and a sting where huge eyes open inside a far mountain (peak_eyes).
import props_drake as PD
GM = qp(0, 0, 21.)                             # where Grimmaw lands (plaza, south), facing -z
EM = qp(2.0, 0, 10.2)                          # Emma when Grimmaw lands
JS = qp(0, 0, 12.2)                            # Jake's hero spot (between Emma and Grimmaw, facing +z)
GD = qp(0, 0, 5.0)                             # the golden dragon's root (Jake stands between its front legs)
HAYP = qp(-7.6, 0, 20.)                        # the plaza haystack (Draven lands here)
DRG = [(qp(-2.7, 0, 8.6), .35, 0), (qp(2.8, 0, 8.2), -.35, 1), (qp(-5.6, 0, 15.5), 1.2, 2), (qp(5.8, 0, 16.0), -1.3, 3), (qp(-1.8, 0, 6.0), .1, 4)]
FLY = [(-9., 11., 2., 0), (8., 13., -4., 2), (-2., 15., -10., 5)]
GRIM = dict(col='#6E8E6A', col2='#3E5A44', belly='#C9B48A', eye='#FF4A2A')
ASH = dict(col='#1E1E26', col2='#3A0E12', belly='#5A2A2E', eye='#FFD040')
GOLD = dict(col=PD.GOLDP, col2='#C47E12', belly='#FFE9A8', eye='#FFFFFF', glow=1.)
GS, GKS = 2.4, 3.6                              # Grimmaw's and the golden dragon's scale
def denv(key='day', extra=(), **kw): return dict(CFG[key], lights=list(CFG[key].get('lights', [])) + list(extra), **kw)
def gcol(k=1.): return (2.0 * k, 1.55 * k, .5 * k)
def fcol(k=1.): return (2.2 * k, 1.0 * k, .3 * k)
def dtg(cam, spots, seed=0, h=.42, near=None):
    sp = spots
    if near is not None:
        hx, hy_ = story.project(cam, near[0]); sp = []
        for p in spots:
            x_, y_ = story.project(cam, (p[0], p[1] + 2.75, p[2]))
            if abs(x_ - hx) > near[1] or abs(y_ - hy_) > near[1] * .55: sp.append(p)
    return PD.dtags_for(cam, sp, 1., seed, h=h)
def crowd_dragons(b, T_, fire=0., froze=0., which=None, cam=None):
    """the plaza's dragons next to their riders; fire > 0: they breathe fire up into the sky; froze: heads down, eyes squeezed"""
    for i, (p, y, ci) in enumerate(DRG):
        if which is not None and i not in which: continue
        if cam is not None and math.dist(p, cam['eye']) < 3.5: continue
        c = PD.DCOLS[ci]; ph = i * 1.3
        o = PD.drag_at(b, p, y, T_, 1.05, col=c[0], col2=c[1], belly=c[2], neck=.9 * fire * (1 - froze) - .6 * froze, jaw=.9 * fire, wing=1. - .9 * froze,
                       eye_open=1. - .8 * froze, ph=ph, flap=.25 * math.sin(T_ * (9 if fire else 1.6) + ph))
        if fire > 0 and not froze:
            hd = o['head']; dv = (hd[0, 2], hd[1, 2] + .9, hd[2, 2]); PD.fire_breath(b, o['mouth'], dv, T_ + ph, T_ - 1., L=4.5, k=fire, n=18)
def sky_dragons(b, T_, n=3, rider=True, scared=0.):
    for i, (x, y, z, ci) in enumerate(FLY[:n]):
        c = PD.DCOLS[ci]; xx = x + ((T_ * 3 + i * 7) % 30) - 15; p = qp(xx, y + .6 * math.sin(T_ * 2 + i), z)
        M = T(p) @ Rm(rotY(math.pi / 2)) @ Rm(rotX(.1)) @ Sc((1.1, 1.1, 1.1))
        o = PD.dragon(b, M, T_, col=c[0], col2=c[1], belly=c[2], flap=math.sin(T_ * 7 + i), fly=1.)
        if rider: A.person(b, (o['back'][0], o['back'][1] - .9, o['back'][2]), math.pi / 2, G.CLOOKS[i * 3 % 8], sit=1., expr='shock' if scared else 'happy', blink=0.)
@beat
def drake_hook(t0, title=None, puff=.3):
    """HOOK (frame 0 = Jake's zero HAPPENING): the plaza, every dragon blasting fire into the sky, riders cheering, Jake in the middle
    holding tiny Pip up on his palm... Pip's fire is a sad little smoke puff in Jake's face at `puff` s; rank pills, his a grey 'RANK 0'"""
    def f(T_, u, d):
        PD.TIME[0] = T_; b = B(); sym(b, T_); pf = t0 + puff
        o = jake(b, JH, 0., pip='hand', expr='shock' if T_ > pf + .1 else 'happy', arms={'r': (-1.9, -.35)}, head=(0, .12, 0), blink=0.,
                 mouth=.5 * abs(math.sin(T_ * 14)) if T_ > pf + .15 else 0.)
        PD.smoke_puff(b, (o['pip'][0], o['pip'][1] + .1, o['pip'][2] + .05), T_, pf, 1.2, n=16, r=.35, rise=.6)
        cam = cam_on(JH, 0., 'medium', side=12, dist=5.4); cam['tgt'] = (cam['tgt'][0], cam['tgt'][1] + .6, cam['tgt'][2]); cam['eye'] = (cam['eye'][0], cam['eye'][1] + .7, cam['eye'][2])
        cam = mv(cam, cam['eye'], lerp(cam['tgt'], cam['eye'], 1.1), u, min(d, 2.4))
        crowd_dragons(b, T_, fire=1., cam=cam); sky_dragons(b, T_, 2)
        sp = [p for p in HOOKR if min(math.dist(p, q[0]) for q in DRG) > 1.8]
        G.acrowd(b, sp, T_, (JH[0], 3.0, JH[2] - 3), 'happy', jump=.5, seed=5, cam=cam, cull=2.0)
        L = [htag(cam, o, CFG['hero_tag'], .36, 1., .8)]
        return dict(dyn=b, cam=cam, env=denv('day', [((JH[0], 4, JH[2] - 3), 10., fcol(.5))]), tone='pop', bloom=.3, decals=kz(L),
                    title=(title or CFG['title'], .05, 2.4, 300), shake=(pf, .25, 4))
    return f
@beat
def gecko_close(t0):
    """'I got... a gecko.' close on Jake coughing in the smoke, Pip on his palm blinking, dragon fire roaring behind"""
    def f(T_, u, d):
        PD.TIME[0] = T_; b = B(); sym(b, T_)
        o = jake(b, JH, 0., pip='hand', expr='sad', arms={'r': (-1.6, -.4)}, head=(.2, .15, 0), mouth=.4 * abs(math.sin(T_ * 10)), blink=blink(T_))
        PD.smoke_puff(b, (o['pip'][0] - .1, o['pip'][1] + .3, o['pip'][2]), T_, t0 - .5, 1., n=10, r=.5)
        hp = pt(o['head']); cam = dict(eye=lerp((hp[0] + 1.2, hp[1] - .2, hp[2] + 3.1), (hp[0] + 1.0, hp[1] - .2, hp[2] + 2.7), ease(u / d)), tgt=(hp[0] + .15, hp[1] - .45, hp[2]), fov=52)
        crowd_dragons(b, T_, fire=1., which=(0, 1, 4), cam=cam)
        return dict(dyn=b, cam=cam, env=CFG['day'], tone='pop', bloom=.3, decals=kz([htag(cam, o, CFG['hero_tag'], .22, 1. + .35 * math.exp(-u * 6), .45)]), punch=(t0 + .1, 1.06, (540, 760)))
    return f
PELL_P = (-4.2, .16, -16.)
@beat
def pell_toast(t0, cue=None, view=0):
    """street: Granny Pell holds a slice of bread on a fork; her little red dragon puffs fire and it toasts golden; RANK 40 pops"""
    def f(T_, u, d):
        b = B(); c = R(cue, t0 + 1.)
        o = PD.pell(b, PELL_P, math.pi / 2 - .3, expr='happy', arms={'r': (-1.3, .25)}, blink=blink(T_))
        hp = pt(o['r']); br = (hp[0] + .55, hp[1] + .1, hp[2] + .1)
        b.add((hp[0] + .28, hp[1], hp[2] + .05), (.5, .03, .03), '#B0B4BC')
        k = clamp((T_ - t0 - .3) / .8); b.add(br, (.32, .34, .06), lerp_col('#F4E2B0', '#B8742A', k), mesh=RBOX)
        dp = (PELL_P[0] + .3, .16, PELL_P[2] - 1.9); od = PD.drag_at(b, dp, to_yaw(dp, br), T_, .75, col='#C2452E', col2='#8E2A22', belly='#F2C9A0', jaw=.8, neck=.5)
        PD.fire_breath(b, od['mouth'], (br[0] - od['mouth'][0], br[1] - od['mouth'][1], br[2] - od['mouth'][2]), T_, t0 + .2, L=.9, k=.6, n=12, w=.15)
        G.acrowd(b, [(-6.0, .16, -21.), (5.6, .16, -19.)], T_, PELL_P, 'happy', seed=3)
        cam = dict(eye=lerp((.4, 1.5, -12.0), (.1, 1.5, -12.6), ease(u / d)), tgt=(PELL_P[0] + .8, 1.1, PELL_P[2]), fov=50)
        if view: cam = dict(eye=lerp((br[0] + 1.4, br[1] + .3, br[2] + 2.0), (br[0] + 1.2, br[1] + .25, br[2] + 1.7), ease(u / d)), tgt=(br[0] + .3, br[1] + .1, br[2]), fov=52)
        return dict(dyn=b, cam=cam, env=CFG['street'], tone='pop', label=('GRANNY PELL', t0 + .1) if not view else None,
                    decals=kz([htag(cam, o, ('40', PD.TEAL), .4, pop(T_, c - .05, .3), .75)]))
    return f
def lerp_col(a, b_, k):
    a = [int(a[i:i + 2], 16) for i in (1, 3, 5)]; c = [int(b_[i:i + 2], 16) for i in (1, 3, 5)]
    return '#%02X%02X%02X' % tuple(int(x + (y - x) * k) for x, y in zip(a, c))
DRV_P = qp(3.6, 0, 9.)
@beat
def draven_low(t0, cue=None, cue2=None, view=0):
    """low angle on Draven Kross in front of Ashfang, the huge black dragon rearing up behind him and ROARING fire on cue2; RANK 99 on cue"""
    def f(T_, u, d):
        T_now[0] = T_; b = B(); sym(b, T_); c2 = R(cue2, t0 + 1.6)
        o = rival(b, DRV_P, .35, expr='happy', arms={'r': (-.3, -.2), 'l': (-.2, .3)}, blink=blink(T_))
        ap = (DRV_P[0] + 1.6, 0, DRV_P[2] - 3.2); r_ = ease((T_ - c2 + .4) / .4)
        oa = PD.drag_at(b, ap, -.2, T_, 1.9, neck=.3 + .9 * r_, jaw=.9 * r_, flap=.4 * math.sin(T_ * 3), **ASH)
        if T_ > c2:
            hd = oa['head']; PD.fire_breath(b, oa['mouth'], (hd[0, 2], hd[1, 2] + 1.2, hd[2, 2]), T_, c2, L=7., k=1.3, n=24)
        cam = dict(eye=lerp((DRV_P[0] - 1.9, .6, DRV_P[2] + 4.2), (DRV_P[0] - 1.7, .65, DRV_P[2] + 3.7), ease(u / d)), tgt=(DRV_P[0] + .6, 3.2, DRV_P[2] - 1.5), fov=64)
        if view: cam = dict(eye=lerp((DRV_P[0] - 5.5, 1.4, DRV_P[2] + 9.5), (DRV_P[0] - 5.0, 1.5, DRV_P[2] + 8.5), ease(u / d)), tgt=(ap[0], 4.2, ap[2]), fov=62)
        G.acrowd(b, [qp(-1.4, 0, 14.), qp(-3.6, 0, 12.)], T_, (DRV_P[0], 2.5, DRV_P[2]), 'shock', seed=7, cam=cam)
        return dict(dyn=b, cam=cam, env=denv('day', [((ap[0], 5, ap[2] + 2), 10., fcol(1.2 * (T_ > c2)))]), tone='pop', bloom=.35, label=None if view else (CFG['rival_name'], t0 + .1, 250),
                    decals=kz([htag(cam, o, CFG['rival_tag'], .5, pop(T_, R(cue, t0 + .4) - .05, .3), .85)]), shake=(c2, .5, 8))
    return f
@beat
def bell_ring(t0, cue=None):
    """'I rang the great bell, like everyone else...' Jake on the dais heaves the bell rope; the huge bell swings and BONGS (rings of light),
    he looks up at the sky; the crowd waits"""
    def f(T_, u, d):
        PD.HOLD[0] = False; b = B(); c = R(cue, t0 + .5); k = T_ - c
        sw = .35 * math.sin(max(0., k) * 4.) * math.exp(-max(0., k) * .6) if k > 0 else 0.
        sym(b, T_, swing=sw)
        jp = qp(.4, DAIS_H, .4); pull = ease(clamp((T_ - c + .3) / .3)) * (1 - ease(clamp((T_ - c) / .5)))
        o = jake(b, jp, math.pi, pip=False, expr='happy', arms={'r': (-2.6 + .9 * pull, -.1), 'l': (-2.5 + .9 * pull, .1)}, head=(0, .35 * (T_ > c + .5), 0), blink=blink(T_))
        if k > 0:
            bc = (PR.TW[0], PR.TW[1] + 5.6, PR.TW[2])
            for j in range(3):
                kk = (k * 1.2 - j * .3)
                if 0 < kk < 1: r_ = .8 + 6 * kk; [b.add((bc[0] + math.sin(a) * r_, bc[1] + math.cos(a) * r_ * .6, bc[2] + 1.0), (.2, .2, .2), PD.GOLDW, mesh=SPH, emis=1., fog=.2) for a in np.linspace(0, 2 * math.pi, 28)]
        cam = dict(eye=lerp(qp(1.6, 1.4, 8.6), qp(1.4, 1.6, 7.6), ease(u / d)), tgt=qp(0, 4.2, -.5), fov=60)
        crowd_all(b, T_, cam, 'happy', look=jp)
        PD.HOLD[0] = True
        return dict(dyn=b, cam=cam, env=CFG['day'], tone='pop', bloom=.3, shake=(c, .4, 5))
    return f
@beat
def gecko_gift(t0, cue=None):
    """'...and down came a gecko.' Jake with cupped hands under the bell, a beam of light... and a tiny gecko plops into his palms on
    the cue; he stares; the crowd leans in"""
    def f(T_, u, d):
        PD.TIME[0] = T_; c = R(cue, t0 + 1.); g_ = ease((T_ - t0) / .4) * (1 - ease((T_ - c - .2) / .4)); b = B(); sym(b, T_, glow=.4 * g_, gift=g_)
        o = jake(b, JT, 0., pip=False, expr='shock' if T_ > c + .2 else 'happy', arms={'r': (-1.35, -.25), 'l': (-1.35, .25)}, head=(0, -.25, 0), blink=0.)
        hp = lerp(pt(o['r']), pt(o['l']), .5)
        y = hp[1] + max(0., 4. * (1 - ease((T_ - (c - .6)) / .6))) if T_ < c else hp[1] - .1
        PD.gecko(b, T((hp[0], y, hp[2] + .1)) @ Sc((1.4, 1.4, 1.4)), T_, eyes=1. - .9 * blink(T_, 1))
        if T_ > c: P.burst(b, (hp[0], hp[1] + .1, hp[2]), T_, c, PD.GOLDW, n=10, r=.7)
        cam = dict(eye=lerp(qp(.9, 2.2, 6.6), qp(.7, 2.1, 5.8), ease(u / d)), tgt=(JT[0], JT[1] + 1.3, JT[2]), fov=54)
        crowd_all(b, T_, cam, 'shock' if T_ > c else 'neutral', look=JT)
        return dict(dyn=b, cam=cam, env=denv('day', [((JT[0], JT[1] + 3, JT[2] + 1), 6., (1.6 * g_, 1.3 * g_, .8 * g_))]), tone='pop', bloom=.35, punch=(c, 1.12, (540, 900)))
    return f
@beat
def lizard_mock(t0, cue=None):
    """'They called me Lizard Boy.' street: two riders swoop low over Jake on their dragons, laughing and pointing; Pip on his shoulder
    flashes gold eyes for a few frames (the hidden sign nobody notices)"""
    def f(T_, u, d):
        PD.TIME[0] = T_; b = B(); jp = (0., 0, -22.); ge = 1. if .55 < (T_ - t0) < .7 else 0.
        o = jake(b, jp, -1.0, expr='sad', blink=blink(T_), gold_eye=ge)
        for i in range(2):
            c_ = PD.DCOLS[(i * 2 + 1) % 6]; q = (jp[0] + 6 - (T_ - t0) * 4.5 + i * 2.2, 3.4 + i * .8, jp[2] - 2.2 + i * 1.6)
            M = T(q) @ Rm(rotY(-math.pi / 2)) @ Sc((1.1, 1.1, 1.1)); od = PD.dragon(b, M, T_, col=c_[0], col2=c_[1], belly=c_[2], flap=math.sin(T_ * 8 + i), fly=1.)
            A.person(b, (od['back'][0], od['back'][1] - .9, od['back'][2]), -math.pi / 2 + .6, G.CLOOKS[(i * 5 + 1) % 8], sit=1., expr='happy', arms={'r': (-1.5, -.3)},
                     mouth=.5 + .3 * math.sin(T_ * 12 + i), blink=0.)
        cam = dict(eye=lerp((jp[0] + 1.6, 1.4, jp[2] + 4.8), (jp[0] + 1.3, 1.5, jp[2] + 4.2), ease(u / d)), tgt=(jp[0] + .2, 2.0, jp[2] - .8), fov=60)
        return dict(dyn=b, cam=cam, env=CFG['street'], tone='pop', decals=kz([htag(cam, o, CFG['hero_tag'], .36, pop(T_, R(cue, t0 + .3)), .75)]))
    return f
@beat
def pip_name(t0, label='PIP'):
    """'I named the gecko Pip.' close: Pip on Jake's finger, Jake smiles a little; Pip licks his own eye"""
    def f(T_, u, d):
        PD.TIME[0] = T_; b = B(); jp = (-5.6, .16, -12.0)
        o = jake(b, jp, math.pi / 2 + .2, pip='hand', expr='smile', arms={'r': (-1.5, -.45)}, head=(-.25, .18, 0), blink=blink(T_))
        q = o['pip']; cam = dict(eye=lerp((q[0] + 1.6, q[1] + .15, q[2] + .9), (q[0] + 1.35, q[1] + .1, q[2] + .75), ease(u / d)), tgt=(q[0] - .25, q[1] + .05, q[2] - .05), fov=50)
        G.acrowd(b, [(5.6, .16, -16.), (6.0, .16, -8.)], T_, jp, 'happy', seed=10)
        return dict(dyn=b, cam=cam, env=CFG['street'], tone='pop', label=(label, t0 + .15) if label else None)
    return f
@beat
def emma_pip(t0, cue=None, emma_txt='62'):
    """'Only my sister Emma believed in me.' Jake and Emma on a step; her blue dragon curled behind them; she lets Pip climb her finger"""
    def f(T_, u, d):
        PD.TIME[0] = T_; b = B(); jp = (-5.6, .16, -12.0); ep = (-5.6, .16, -10.9)
        jo = jake(b, jp, math.pi / 2 + .25, pip=False, expr='smile', head=(.3, .15, 0), arms={'r': (-.4, -.1)}, blink=blink(T_))
        eo_ = emma(b, ep, math.pi / 2 - .35, expr='smile', arms={'r': (-1.3, -.3)}, mouth=.3 * abs(math.sin(T_ * 6)), blink=blink(T_, 3))
        PD.gecko(b, eo_['r'] @ T((0, -.12, .06)) @ Sc((1.3, 1.3, 1.3)), T_)
        PD.drag_at(b, (-6.6, .16, -9.0), math.pi / 2 + .6, T_, .9, col='#3A7BD5', col2='#2A5AA0', belly='#CFE6FF', neck=.2)
        G.acrowd(b, [(5.6, .16, -16.), (6.0, .16, -6.)], T_, ep, 'happy', seed=10)
        cam = dict(eye=lerp((-.9, 2.0, -9.6), (-1.2, 1.95, -10.3), ease(u / d)), tgt=(-5.6, 1.4, -11.4), fov=50)
        return dict(dyn=b, cam=cam, env=CFG['street'], tone='pop', label=('EMMA', t0 + .1),
                    decals=kz([htag(cam, jo, CFG['hero_tag'], .34, 1.), htag(cam, eo_, (emma_txt, PD.TEAL), .34, pop(T_, R(cue, t0 + .3)))]))
    return f
BRAM_P = (PD.STB[0] - 2.2, 0., PD.STB[2] - 1.0)
@beat
def bram_stable(t0, text=None, dur=4.0, label='OLD BRAM', view=0):
    """the dragon stable: old Bram forking hay, dragons' heads poking out of the stalls, Jake with Pip beside him; text = his bubble"""
    def f(T_, u, d):
        PD.TIME[0] = T_; b = B(); x, y, z = PD.STB; jp = (x - .6, 0, z + .4); fk = .3 * math.sin(T_ * 4)
        o = PD.bram(b, BRAM_P, to_yaw(BRAM_P, jp) + .2, fork=not (text or view), expr='smile', arms={'r': (-.9 + fk, -.2)}, mouth=talk(T_, t0 + .1, t0 + dur) if text else 0., blink=blink(T_, 2))
        jo = jake(b, jp, to_yaw(jp, BRAM_P), expr='neutral', blink=blink(T_))
        for i, (sx, zz) in enumerate(((-1, -2.6), (1, -2.6), (1, -.2), (-1, 2.2))):
            c_ = PD.DCOLS[i]; PD.dragon(b, T((x + sx * 4.6, 0, z + zz)) @ Rm(rotY(-sx * math.pi / 2)) @ Sc((.9, .9, .9)), T_, col=c_[0], col2=c_[1], belly=c_[2], wing=0., neck=.6, ph=i)
        hw = (BRAM_P[0], 1.95, BRAM_P[2]); fy = to_yaw(BRAM_P, jp) + (.7 if text else .9); fv = (math.sin(fy), math.cos(fy))
        if text or view: cam = dict(eye=(hw[0] + fv[0] * 2.9, hw[1] + .1, hw[2] + fv[1] * 2.9), tgt=(hw[0], hw[1] - .35, hw[2]), fov=54)
        else: cam = dict(eye=lerp((x + 1.6, 2.2, z + 4.4), (x + 1.3, 2.1, z + 3.8), ease(u / d)), tgt=(x - 1.4, 1.3, z - 1.2), fov=60)
        out = dict(dyn=b, cam=cam, env=denv('day', PD.stable_lamp(b, .8), amb=.95, shc=PD.STB), tone='pop', bloom=.25, decals=kz([None if text else htag(cam, jo, CFG['hero_tag'], .3, 1.)]))
        if text: out.update(nocap=True, bubbles=[(text, t0 + .12, t0 + dur + .05, head_top(o, .6), 'l')])
        elif label and not view: out['label'] = (label, t0 + .15)
        return out
    return f
_SHI = {}
def shadow_img():
    if 'd' not in _SHI:
        w, h = 1400, 900; im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im); a = (30, 20, 26, 190)
        d.polygon([(380, 520), (560, 430), (900, 440), (1050, 520), (1000, 640), (600, 650), (420, 620)], fill=a)          # body
        d.polygon([(900, 470), (1010, 260), (1080, 200), (1200, 190), (1240, 240), (1150, 270), (1060, 330), (1000, 500)], fill=a)   # neck + head
        d.polygon([(1180, 190), (1230, 120), (1215, 200)], fill=a); d.polygon([(1130, 200), (1150, 120), (1160, 205)], fill=a)    # horns
        d.polygon([(600, 450), (500, 120), (640, 200), (760, 60), (820, 250), (950, 140), (900, 450)], fill=a)              # wing
        d.polygon([(420, 560), (200, 640), (60, 600), (120, 680), (260, 700), (430, 620)], fill=a)                          # tail
        for x0 in (480, 620, 820, 940): d.rectangle([x0, 630, x0 + 50, 800], fill=a)
        d.ellipse([1178, 212, 1198, 226], fill=(255, 210, 80, 235))
        arr = np.array(im).astype(np.float32); arr[..., :3] *= arr[..., 3:] / 255; _SHI['d'] = np.clip(arr, 0, 255).astype(np.uint8)
    return _SHI['d']
@beat
def shadow_wall(t0, cue=None, view=0):
    """'That night, by the lamp, I saw Pip's shadow on the wall. It wasn't a gecko. It was huge.' night stable: Pip on the crate by the
    lamp; on the plaster wall behind, his shadow is a GIANT dragon (wings, horns, one gold eye); Jake on a hay bale stares (view 1: close on Jake)"""
    def f(T_, u, d):
        PD.TIME[0] = T_; b = B(); x, y, z = PD.STB; c = R(cue, t0 + .8); k = ease((T_ - c + .3) / .5)
        cr = (x + 1.6, .9, z - 1.2); PD.gecko(b, T((cr[0] - .35, cr[1] + .02, cr[2] + .1)) @ Rm(rotY(-.6)) @ Sc((1.4, 1.4, 1.4)), T_)
        jp = (x - 1.0, .3, z + 1.4); o = jake(b, jp, -2.6, pip=False, sit=1., expr='shock' if T_ > c else 'neutral', head=(0, .2, 0), blink=0. if T_ > c else blink(T_))
        sg = wall_sign(shadow_img(), (x + .2, 2.7 + .1 * k, z - 3.98), 6.4 * (.25 + .75 * k), 'z', 1.)
        if view == 1: hp = pt(o['head']); cam = dict(eye=(hp[0] - .9, hp[1] + .1, hp[2] - 2.6), tgt=(hp[0], hp[1] - .25, hp[2]), fov=50)
        elif view == 2: cam = dict(eye=lerp((x + 1.0, 1.4, z + 1.6), (x + .9, 1.5, z + 1.0), ease(u / d)), tgt=(x + .4, 2.5, z - 4.), fov=60)
        else: cam = dict(eye=lerp((x - 2.6, 1.6, z + 4.0), (x - 2.3, 1.7, z + 3.4), ease(u / d)), tgt=(x + .4, 2.2, z - 3.5), fov=62)
        env = dict(CFG['night'], amb=.75, shc=PD.STB, lights=PD.stable_lamp(b, 1.) + [((x - 1, 2.5, z + 2), 6., (.35, .4, .7))])
        return dict(dyn=b, cam=cam, env=env, tone='night', bloom=.4, decals=[sg], punch=(c, 1.06, (540, 700)) if view != 1 else None)
    return f
@beat
def train_day(t0, mode='spark', cue=None, label=None):
    """the spark montage: spark (street forge: Pip on Jake's palm sneezes ONE spark and the cold forge ROARS alight, the smith jumps) |
    quiet (stable: every dragon in the stalls stops and goes silent, heads pulled back, as Jake walks in with Pip) |
    gold (night close: Pip on Jake's palm, his eyes turn blazing gold, gold light on Jake's face)"""
    def f(T_, u, d):
        PD.TIME[0] = T_; b = B(); c = R(cue, t0 + .6)
        if mode == 'spark':
            jp = (PD.FORGE[0] + 2.4, 0, PD.FORGE[2] + 1.4); lit = ease((T_ - c - .25) / .25)
            o = jake(b, jp, -1.0, pip='hand', expr='happy' if T_ > c + .4 else 'neutral', arms={'r': (-1.4, -.2)}, blink=blink(T_))
            q = o['pip']
            if c < T_ < c + .3: kk = (T_ - c) / .3; b.add(lerp(q, (PD.FORGE[0], 1.75, PD.FORGE[2]), kk), (.12, .12, .12), PD.FIRE2, mesh=SPH, emis=1., fog=.1)
            PD.forge(b, lit * (1 + .1 * math.sin(T_ * 20)))
            sm = (PD.FORGE[0] - .4, .16, PD.FORGE[2] + 1.6); A.person(b, sm, math.pi * .8, 'c4', expr='shock' if T_ > c + .3 else 'neutral', jump=hop(T_, c + .3, .4, .4), blink=0.)
            cam = dict(eye=(jp[0] + 1.6, 1.6, jp[2] + 4.4), tgt=(PD.FORGE[0] + 1.0, 1.4, PD.FORGE[2] + .6), fov=58)
            return dict(dyn=b, cam=cam, env=denv('street', [((PD.FORGE[0], 2, PD.FORGE[2] + 1), 8., fcol(1.5 * lit))]), tone='pop', bloom=.4,
                        label=(label or 'DAY 10', t0 + .05), flash=c + .3, shake=(c + .3, .35, 7))
        if mode == 'quiet':
            x, y, z = PD.STB; jp = lerp((x - .2, 0, z + 3.6), (x - .2, 0, z + 1.4), ease(u / d)); q = clamp((T_ - c) / .3)
            o = jake(b, jp, math.pi, walk=wp(u) * .7, expr='neutral', blink=blink(T_))
            for i, (sx, zz) in enumerate(((-1, -2.6), (1, -2.6), (1, -.2), (-1, -.2), (-1, 2.2), (1, 2.2))):
                c_ = PD.DCOLS[i]; PD.dragon(b, T((x + sx * 4.6 + sx * .5 * q, 0, z + zz)) @ Rm(rotY(-sx * math.pi / 2)) @ Sc((.9, .9, .9)), T_ * (1 - q) + c * q, col=c_[0], col2=c_[1], belly=c_[2],
                                            wing=0., neck=.6 - .9 * q, jaw=.5 * (1 - q) * abs(math.sin(T_ * 5 + i)), ph=i, eye_open=1.)
            cam = dict(eye=(x, 3.4, z - 3.8), tgt=(x, .9, z + 1.5), fov=72)
            return dict(dyn=b, cam=cam, env=denv('day', PD.stable_lamp(b, .8), amb=.95, shc=PD.STB), tone='pop', label=(label or 'DAY 50', t0 + .05), punch=(c, 1.05, (540, 900)))
        jp = (0., 0, -22.); g_ = ease((T_ - c) / .5)
        o = jake(b, jp, .2, pip='hand', gold_eye=g_, expr='shock', arms={'r': (-1.75, -.3)}, head=(0, .15, 0), blink=0.)
        q = o['pip']; cam = dict(eye=lerp((q[0] + .7, q[1] + .25, q[2] + 1.9), (q[0] + .55, q[1] + .2, q[2] + 1.6), ease(u / d)), tgt=(q[0] - .1, q[1] + .3, q[2] - .3), fov=52)
        return dict(dyn=b, cam=cam, env=denv('night', [(q, 4., gcol(1.4 * g_))], amb=.9), tone='night', bloom=.5, label=(label or 'DAY 100', t0 + .05), punch=(c, 1.08, (540, 900)))
    return f
def genv(extra=(), amb=.92):
    return dict(CFG['grim'], lights=list(extra), amb=amb)
@beat
def grimmaw_come(t0, cue=None, view=0):
    """'Then Grimmaw came.' from the plaza looking north: over the snowy mountains a HUGE grey dragon flies toward town, red eyes,
    its shadow sweeping; the crowd turns and points"""
    def f(T_, u, d):
        PD.TIME[0] = T_; b = B(); sym(b, T_); k = ease(u / max(d, 2.))
        p = lerp(qp(0, 36, -60), qp(0, 22, -22), k); M = T(p) @ Rm(rotY(0.)) @ Rm(rotX(.15)) @ Sc((3.2, 3.2, 3.2))
        PD.dragon(b, M, T_, flap=math.sin(T_ * 3), fly=1., jaw=.4, **GRIM)
        cam = dict(eye=lerp(qp(1.0, 1.8, 22.), qp(.8, 2.2, 20.5), ease(u / d)), tgt=lerp(qp(0, 30, -60), qp(0, 22, -40), k), fov=58)
        if view: cam = dict(eye=qp(9., 2.0, 8.), tgt=(p[0], p[1] + 2., p[2]), fov=44)
        G.acrowd(b, SOUTH[:10] + ROPE_E[:4], T_, p, 'shock', scared=1., seed=6, cam=cam, cull=3.)
        return dict(dyn=b, cam=cam, env=genv(), tone='pop', bloom=.3, shake=(t0 + .3, d, 3), label=None if view else ('GRIMMAW', t0 + .4))
    return f
@beat
def dragons_froze(t0, cue=None):
    """'Every dragon in town froze. Riders fell into the hay.' the street: dragons on the pavements frozen, heads down, eyes squeezed shut;
    two riders slide off their dragons' backs and drop into the haystacks (puffs of straw) on the cue"""
    def f(T_, u, d):
        PD.TIME[0] = T_; b = B(); c = R(cue, t0 + .8)
        for i, (x, z) in enumerate(((-4.4, -27.), (4.2, -33.), (-4.0, -40.), (4.6, -24.))):
            c_ = PD.DCOLS[i]; PD.drag_at(b, (x, .16, z), (math.pi / 2 if x < 0 else -math.pi / 2) + .4, T_, 1.1, col=c_[0], col2=c_[1], belly=c_[2], wing=.1, neck=-.6, eye_open=.15, ph=i)
        for i, hp_ in enumerate(PD.HAY):
            k = clamp((T_ - c - i * .25) / .45); q = (hp_[0] - .8 * (hp_[0] > 0) + .8 * (hp_[0] < 0), 4.2 - 3.2 * k * k, hp_[2])
            A.person(b, q, math.pi * (.5 if hp_[0] < 0 else -.5), G.CLOOKS[(i * 3 + 2) % 8], expr='shock', arms={'l': (-2.6, .5), 'r': (-2.6, -.5)}, blink=0.)
            if k >= 1: P.burst(b, (hp_[0], 1.6, hp_[2]), T_, c + i * .25 + .45, '#F0D470', n=14, r=1.4)
        cam = dict(eye=lerp((1.0, 3.6, -16.), (.8, 3.4, -18.), ease(u / d)), tgt=(0, 1.6, -32.), fov=60)
        return dict(dyn=b, cam=cam, env=genv(), tone='pop', shake=(c + .45, .3, 5))
    return f
@beat
def draven_charge(t0):
    """'Draven flew Ashfang straight at it...' low angle from the plaza: Draven on Ashfang's back, roaring, diving across the sky at
    Grimmaw (huge, above)"""
    def f(T_, u, d):
        T_now[0] = T_; PD.TIME[0] = T_; b = B(); sym(b, T_); k = u / d
        gp = qp(-2, 24, -10); PD.dragon(b, T(gp) @ Rm(rotY(.3)) @ Rm(rotX(.1)) @ Sc((3.6, 3.6, 3.6)), T_, flap=math.sin(T_ * 2.5), fly=1., **GRIM)
        ap = lerp(qp(9, 8, 12), qp(3, 14, 2), k); M = T(ap) @ Rm(rotY(-2.6)) @ Rm(rotX(-.35)) @ Sc((1.9, 1.9, 1.9))
        oa = PD.dragon(b, M, T_, flap=math.sin(T_ * 9), fly=1., jaw=.8, **ASH)
        o = PD.draven(b, (oa['back'][0], oa['back'][1] - 1.1, oa['back'][2]), -2.6, sit=1., expr='angry', arms={'r': (-2.4, -.3)}, mouth=.6, blink=0.)
        cam = dict(eye=lerp(qp(4, 1.2, 20), qp(3.6, 1.3, 19), ease(u / d)), tgt=lerp(qp(6, 9, 8), qp(2, 14, 0), k), fov=62)
        return dict(dyn=b, cam=cam, env=genv(), tone='pop', bloom=.3, lines=(t0, t0 + d))
    return f
@beat
def tail_swat(t0, cue=None):
    """'...and Grimmaw flicked them into a haystack with one swipe of its tail.' wide: Grimmaw's tail whips round on the cue, Ashfang and
    Draven tumble out of the sky and THUMP into the plaza haystack (straw everywhere; nobody hurt)"""
    def f(T_, u, d):
        T_now[0] = T_; PD.TIME[0] = T_; b = B(); sym(b, T_); c = R(cue, t0 + .6); k = clamp((T_ - c) / .9)
        gp = qp(2, 20, -6); PD.dragon(b, T(gp) @ Rm(rotY(-.8)) @ Sc((3.6, 3.6, 3.6)), T_, flap=math.sin(T_ * 2.5), fly=1., tail=-1.4 + 2.8 * ease(clamp((T_ - c + .2) / .3)), **GRIM)
        a0 = qp(-1, 16, 2); a1 = (HAYP[0] + 1.2, 1.4, HAYP[2])
        if T_ < c: ap = lerp(qp(3, 14, 6), a0, clamp((T_ - t0) / max(.1, c - t0)))
        else: ap = (a0[0] + (a1[0] - a0[0]) * k, a0[1] + (a1[1] - a0[1]) * k * k, a0[2] + (a1[2] - a0[2]) * k)
        M = T(ap) @ Rm(rotY(-2.6 + 6 * k)) @ Rm(rotX(3 * k)) @ Sc((1.6, 1.6, 1.6)); oa = PD.dragon(b, M, T_, flap=math.sin(T_ * 12), fly=1., **ASH)
        if T_ < c: PD.draven(b, (oa['back'][0], oa['back'][1] - 1.0, oa['back'][2]), -2.6, sit=1., expr='angry', blink=0.)
        else:
            dp = lerp((ap[0] + .5, ap[1] + 1., ap[2]), (HAYP[0], .9, HAYP[2]), k)
            PD.draven(b, dp, 1.0 + 4 * k, expr='shock', arms={'l': (-2.6, .6), 'r': (-2.6, -.6)}, blink=0.)
        PD.haystack(b, HAYP, 1.0, squash=clamp((T_ - c - .9) / .15) * (1 - clamp((T_ - c - 1.1) / .3)))
        if T_ > c + .9: P.burst(b, (HAYP[0], 1.8, HAYP[2]), T_, c + .9, '#F0D470', n=26, r=2.2)
        cam = dict(eye=lerp(qp(6, 3.0, 30), qp(5.6, 3.2, 28.5), ease(u / d)), tgt=qp(-2, 8, 10), fov=64)
        G.acrowd(b, SOUTH[:8], T_, gp, 'shock', scared=1., seed=6, cam=cam)
        return dict(dyn=b, cam=cam, env=genv(), tone='pop', flash=c, shake=(c + .9, .4, 10), lines=(c, c + .3))
    return f
@beat
def ash_runs(t0):
    """'Ashfang ran.' Ashfang scrambling away across the plaza with its tail between its legs, Draven sitting stunned in the hay"""
    def f(T_, u, d):
        T_now[0] = T_; PD.TIME[0] = T_; b = B(); sym(b, T_)
        ap = lerp(qp(-4, 0, 17), qp(4, 0, 4), u / d); PD.drag_at(b, ap, 2.4, T_ * 3, 1.6, wing=.2, neck=-.4, eye_open=.3, tail=-.8, **ASH)
        PD.haystack(b, HAYP, 1.); PD.draven(b, (HAYP[0], .7, HAYP[2] + .6), .6, sit=1., expr='shock', head=(0, -.1, .2), blink=0.)
        cam = dict(eye=lerp(qp(3.5, 1.6, 21), qp(3.2, 1.7, 20), ease(u / d)), tgt=(ap[0] - 1.2, 1.4, ap[2] + 1.5), fov=60)
        return dict(dyn=b, cam=cam, env=genv(), tone='pop', stars=(pt(T((HAYP[0], 2.6, HAYP[2] + .6))), t0 + .1))
    return f
def gland_y(T_, t0, c): return 26. * (1 - ease(clamp((T_ - t0) / max(.2, c - t0))))
@beat
def grimmaw_land(t0, cue=None):
    """'Then Grimmaw landed in the square...' low wide from behind the bell: Grimmaw drops out of the sky and SLAMS down on the plaza (cue),
    a ring of dust, people flying back from the shockwave (safe), stalls shaking"""
    def f(T_, u, d):
        PD.TIME[0] = T_; b = B(); sym(b, T_); c = R(cue, t0 + .7); y = gland_y(T_, t0, c)
        PD.dragon(b, T((GM[0], y, GM[2])) @ Rm(rotY(math.pi)) @ Sc((GS, GS, GS)), T_, flap=math.sin(T_ * 4) if y > 0 else .1, fly=float(y > 2), jaw=.6 * (T_ > c), neck=.3, **GRIM)
        if T_ > c: PD.gold_ring(b, (GM[0], 0, GM[2]), T_, c, R=10., col='#D9C9A0')
        G.acrowd(b, [qp(x, 0, z) for x, z in ((-4, 13), (3.5, 12), (-2, 16.5), (5.5, 15), (-6, 11))], T_, GM, 'shock', scared=1., seed=8, jump=.4 * (T_ > c))
        cam = dict(eye=lerp(qp(-1.2, 1.0, 5.5), qp(-1.0, 1.1, 6.2), ease(u / d)), tgt=qp(0, 5.5, 20), fov=64)
        return dict(dyn=b, cam=cam, env=genv(), tone='pop', bloom=.3, shake=(c, .7, 14), flash=c)
    return f
@beat
def emma_front(t0, cue=None):
    """'...right in front of Emma.' Emma alone, frozen, Grimmaw's giant head lowering toward her, red eyes, smoke from its nostrils"""
    def f(T_, u, d):
        PD.TIME[0] = T_; b = B(); sym(b, T_); c = R(cue, t0 + .6)
        og = PD.dragon(b, T(GM) @ Rm(rotY(math.pi)) @ Sc((GS, GS, GS)), T_, neck=.3 - .5 * ease(u / d), jaw=.3, head_yaw=.15, **GRIM)
        o = emma(b, EM, math.pi * .9, expr='shock', arms={'l': (-1.4, .3), 'r': (-1.4, -.3)}, blink=0.)
        hp = pt(o['head']); cam = dict(eye=lerp((hp[0] - 2.8, 1.3, hp[2] - 3.4), (hp[0] - 2.5, 1.3, hp[2] - 3.0), ease(u / d)), tgt=(hp[0] + .8, 3.4, hp[2] + 4.5), fov=62)
        PD.smoke_puff(b, og['mouth'], T_, t0 + .3, 3., n=10, r=1.2)
        return dict(dyn=b, cam=cam, env=genv(), tone='pop', punch=(c, 1.08, (540, 760)), shake=(c, .3, 5), sweat=(head_top(o, .1), t0 + .3))
    return f
@beat
def crowd_run(t0):
    """'Everyone ran.' low on the plaza: everyone running past the camera away from Grimmaw (huge behind them)"""
    def f(T_, u, d):
        PD.TIME[0] = T_; b = B(); sym(b, T_)
        PD.dragon(b, T(GM) @ Rm(rotY(math.pi)) @ Sc((GS, GS, GS)), T_, neck=-.2, jaw=.7 * abs(math.sin(T_ * 2)), **GRIM)
        for i in range(9):
            x = -3.6 + i * .9; q = qp(x, 0, 18 - ((T_ - t0) * 5.0 + i * 1.7) % 12)
            A.person(b, q, math.pi, G.CLOOKS[(i * 3) % 8], walk=wp(u * 2.6 + i * .2), arms={'l': (-1.3, .2), 'r': (-1.3, -.2)}, expr='shock', blink=0.)
        cam = dict(eye=qp(1.0, 1.0, 2.0), tgt=qp(0, 3.2, 18), fov=64)
        return dict(dyn=b, cam=cam, env=genv(), tone='pop', shake=(t0, d, 3))
    return f
@beat
def hero_walk(t0):
    """'Except me.' low front: Jake walking against the fleeing crowd toward Grimmaw, Pip on his shoulder, jaw set, RANK 0 over him"""
    def f(T_, u, d):
        PD.TIME[0] = T_; b = B(); sym(b, T_); jp = lerp(qp(0, 0, 7.5), qp(0, 0, 9.3), u / d)
        o = jake(b, jp, 0., walk=wp(u) * .7, expr='angry', blink=blink(T_))
        for i in range(4):
            q = qp((-1) ** i * (1.2 + .4 * i), 0, jp[2] - Q[2] + 3 - ((T_ - t0) * 4 + i * 1.6) % 8); A.person(b, q, math.pi, G.CLOOKS[(i * 5) % 8], walk=wp(u * 2.4 + i), expr='shock', blink=0.)
        cam = dict(eye=lerp((jp[0] + .4, .8, jp[2] + 3.2), (jp[0] + .35, .85, jp[2] + 2.8), ease(u / d)), tgt=(jp[0] + .2, 1.6, jp[2] - 2.), fov=60)
        return dict(dyn=b, cam=cam, env=genv(amb=.9), tone='pop', decals=kz([htag(cam, o, CFG['hero_tag'], .34, 1., .7)]))
    return f
@beat
def hero_shield(t0):
    """'I stepped in front of my sister.' from behind Emma: Jake steps between her and Grimmaw, tiny against the giant head"""
    def f(T_, u, d):
        PD.TIME[0] = T_; b = B(); sym(b, T_); k = ease(u / min(d, 1.2))
        jp = lerp((EM[0] - 1.4, 0, EM[2] + .2), JS, k)
        PD.dragon(b, T(GM) @ Rm(rotY(math.pi)) @ Sc((GS, GS, GS)), T_, neck=-.2, jaw=.4, **GRIM)
        jake(b, jp, 0., walk=wp(u) * (k < 1), expr='angry', blink=0.); emma(b, EM, 0., expr='shock', blink=0.)
        cam = dict(eye=lerp((EM[0] + 1.2, 1.8, EM[2] - 3.2), (EM[0] + 1.0, 1.8, EM[2] - 2.8), ease(u / d)), tgt=(JS[0], 4.0, JS[2] + 6.), fov=62)
        return dict(dyn=b, cam=cam, env=genv(), tone='pop')
    return f
@beat
def pip_raise(t0, cue=None):
    """'I held up Pip. And I whispered, "Now."' low angle behind-right of Jake: he lifts Pip high on his palm toward Grimmaw's huge face;
    on the cue (Now) a tiny gold glint"""
    def f(T_, u, d):
        PD.TIME[0] = T_; b = B(); sym(b, T_); c = R(cue, t0 + 1.2); k = ease((T_ - t0) / .5)
        PD.dragon(b, T(GM) @ Rm(rotY(math.pi)) @ Sc((GS, GS, GS)), T_, neck=-.3, jaw=.3, eye_open=1., **GRIM)
        o = jake(b, JS, 0., pip='hand', gold_eye=float(T_ > c), expr='angry', arms={'r': (-1.3 - 1.2 * k, -.2)}, head=(0, -.25, 0), mouth=talk(T_, c, c + .4), blink=0.)
        q = o['pip']; cam = dict(eye=lerp((JS[0] - 1.4, .9, JS[2] - 2.6), (JS[0] - 1.2, 1.0, JS[2] - 2.2), ease(u / d)), tgt=(q[0] + .3, q[1] + 1.4, q[2] + 3.), fov=60)
        if T_ > c: P.burst(b, q, T_, c, PD.GOLDP, n=10, r=.5)
        return dict(dyn=b, cam=cam, env=genv([(q, 3., gcol(float(T_ > c)))]), tone='pop', bloom=.3)
    return f
@beat
def pip_blaze(t0):
    """'Pip's eyes blazed gold.' insert: Pip on Jake's palm, eyes SNAP to blazing gold, gold light floods the frame"""
    def f(T_, u, d):
        PD.TIME[0] = T_; b = B(); sym(b, T_); g_ = eo((T_ - t0 - .15) / .3)
        o = jake(b, JS, 0., pip='hand', gold_eye=g_, glow=.4 * g_, expr='angry', arms={'r': (-2.5, -.2)}, head=(0, -.25, 0), blink=0.)
        q = o['pip']; cam = dict(eye=lerp((q[0] + .4, q[1] - .3, q[2] + 1.9), (q[0] + .35, q[1] - .25, q[2] + 1.6), ease(u / d)), tgt=(q[0], q[1] + .1, q[2]), fov=46)
        return dict(dyn=b, cam=cam, env=genv([(q, 3., gcol(1.5 * g_))]), tone='pop', bloom=.5, flash=t0 + .15, punch=(t0 + .15, 1.12, (540, 960)), shake=(t0 + .15, .3, 6))
    return f
def gold_scale(T_, c1, c2, c3):
    """Pip's size: grows on c1, again on c2, full giant on c3"""
    return .1 + .8 * eob(clamp((T_ - c1) / .4)) + 1.0 * eob(clamp((T_ - c2) / .4)) + (GKS - 1.9) * eob(clamp((T_ - c3) / .7))
@beat
def pip_grow(t0, c1=None, c2=None, c3=None, view=0):
    """'Then he grew. And grew. Until a golden dragon three times bigger than Grimmaw coiled around me.' wide low side angle: Pip leaps
    off Jake's palm and GROWS in three pops into a giant golden dragon coiled around Jake; Grimmaw rears back"""
    def f(T_, u, d):
        PD.TIME[0] = T_; b = B(); sym(b, T_); a1, a2, a3 = R(c1, t0 + .3), R(c2, t0 + 1.2), R(c3, t0 + 2.4); s = gold_scale(T_, a1, a2, a3)
        back = ease(clamp((T_ - a3) / .8))
        PD.dragon(b, T((GM[0], 0, GM[2] + 3 * back)) @ Rm(rotY(math.pi)) @ Sc((GS, GS, GS)), T_, neck=-.2 + .8 * back, jaw=.4, eye_open=1. - .5 * back, **GRIM)
        jake(b, JS, 0., pip=False, expr='shock', arms={'r': (-2.0, -.2)}, head=(0, .3 * back, 0), blink=0.)
        gp = lerp((JS[0], 1.6, JS[2] + .3), GD, clamp((s - .1) / 2.)); PD.dragon(b, T(gp) @ Sc((s, s, s)), T_, flap=.6 * math.sin(T_ * 3), wing=.3 + .7 * back, neck=.6, **GOLD)
        for cc in (a1, a2, a3): P.burst(b, (gp[0], gp[1] + 1.2 * s, gp[2]), T_, cc, PD.GOLDW, n=20, r=1.5 + s)
        cam = dict(eye=lerp(qp(14., 1.2, 14.), qp(16., 1.6, 13.), ease(u / d)), tgt=qp(0, 3.5 + 2.5 * back, 13.), fov=64)
        if view == 1: cam = dict(eye=lerp(qp(-2.2, 1.0, 17.0), qp(-2.0, 1.1, 16.4), ease(u / d)), tgt=qp(0, 2.2, 10.), fov=60)
        elif view == 2: cam = dict(eye=lerp(qp(7., 3.5, 25.), qp(7.5, 4., 26.5), ease(u / d)), tgt=qp(0, 6., 9.), fov=64)
        return dict(dyn=b, cam=cam, env=genv([((GD[0], 5, GD[2]), 18., gcol(.4 + .9 * clamp(s / 3)))], amb=.9), tone='pop', bloom=.45,
                    flash=a3, shake=(a3, .8, 12), punch=(a2, 1.06, (540, 900)))
    return f
@beat
def gold_roar(t0, cue=None):
    """'One roar...' low front of the golden dragon over Jake: its jaws open on the cue, a gold shockwave ring + golden fire into the sky,
    the whole frame shakes"""
    def f(T_, u, d):
        PD.TIME[0] = T_; b = B(); sym(b, T_); c = R(cue, t0 + .3)
        og = PD.dragon(b, T(GD) @ Sc((GKS, GKS, GKS)), T_, jaw=ease((T_ - c + .2) / .2), neck=.9, flap=.8 * math.sin(T_ * 5), **GOLD)
        o = jake(b, JS, 0., pip=False, glow=1., expr='angry', arms={'r': (-.4, -.3), 'l': (-.4, .3)}, blink=0.); glow_eyes(b, o, 1., PD.GOLDP)
        if T_ > c:
            hd = og['head']; PD.fire_breath(b, og['mouth'], (hd[0, 2], hd[1, 2] + .7, hd[2, 2]), T_, c, L=16., k=2., col=PD.GOLDP, col2=PD.GOLDW, n=30, w=1.2)
            PD.gold_ring(b, (JS[0], 0, JS[2] + 1), T_, c, R=14.)
        cam = dict(eye=lerp(qp(2.6, .9, 19.), qp(2.4, 1.0, 18.), ease(u / d)), tgt=qp(0, 8.5, 10.), fov=66)
        return dict(dyn=b, cam=cam, env=genv([((GD[0], 8, GD[2] + 6), 24., gcol(1.4))], amb=.95), tone='pop', bloom=.55, flash=c, shake=(c, 1.2, 16), lines=(c, c + .6))
    return f
@beat
def grimmaw_flat(t0, cue=None):
    """'...and Grimmaw dropped flat on the stones.' over the golden dragon's shoulder: Grimmaw drops flat, belly on the stones, head down,
    eyes squeezed shut, wings over its head; dust puffs"""
    def f(T_, u, d):
        PD.TIME[0] = T_; b = B(); sym(b, T_); c = R(cue, t0 + .3); k = ease((T_ - c) / .35)
        gp = (GM[0], -1.2 * k, GM[2] + 3); PD.dragon(b, T(gp) @ Rm(rotY(math.pi)) @ Sc((GS, GS, GS)), T_, neck=.6 - 1.6 * k, sit=k, wing=1. - .7 * k, eye_open=1. - .9 * k, **GRIM)
        PD.dragon(b, T(GD) @ Sc((GKS, GKS, GKS)), T_, neck=.9, jaw=.3, **GOLD)
        if T_ > c: PD.gold_ring(b, (gp[0], 0, gp[2]), T_, c + .2, R=8., col='#D9C9A0')
        cam = dict(eye=lerp(qp(-5.5, 9.5, 4.), qp(-5.0, 9.0, 5.), ease(u / d)), tgt=qp(0, 2.5, 24.), fov=58)
        return dict(dyn=b, cam=cam, env=genv([((GD[0], 8, GD[2] + 6), 24., gcol(1.1))], amb=.95), tone='pop', bloom=.4, shake=(c + .1, .5, 9))
    return f
@beat
def grimmaw_leave(t0):
    """'Then it flew back to the mountains and never came back.' from the plaza: Grimmaw flapping away, smaller and smaller, toward the
    snowy peaks; the golden dragon watches; the sky clears"""
    def f(T_, u, d):
        PD.TIME[0] = T_; b = B(); sym(b, T_); k = ease(u / d)
        p = lerp(qp(0, 14, -8), qp(0, 50, -110), k); PD.dragon(b, T(p) @ Rm(rotY(math.pi)) @ Rm(rotX(-.2)) @ Sc((GS, GS, GS)), T_, flap=math.sin(T_ * 4), fly=1., **GRIM)
        PD.dragon(b, T(GD) @ Rm(rotY(math.pi)) @ Sc((GKS, GKS, GKS)), T_, neck=.9, **GOLD)
        cam = dict(eye=qp(3.5, 2.0, 32.), tgt=lerp(qp(0, 12, -2), qp(0, 30, -60), k), fov=60)
        return dict(dyn=b, cam=cam, env=CFG['day'] if k > .5 else genv(amb=.9), tone='pop', bloom=.3)
    return f
@beat
def emma_gasp(t0, text='', dur=2.6):
    """Emma staring up at Jake and the golden dragon towering behind him, her speech bubble"""
    def f(T_, u, d):
        PD.TIME[0] = T_; b = B(); sym(b, T_)
        PD.dragon(b, T(GD) @ Sc((GKS, GKS, GKS)), T_, neck=.6, **GOLD)
        jo = jake(b, JS, math.pi - .4, pip=False, glow=.6, expr='happy', blink=blink(T_))
        eo_ = emma(b, EM, to_yaw(EM, JS), expr='shock', mouth=talk(T_, t0 + .1, t0 + dur), blink=0.)
        hp = pt(eo_['head']); cam = dict(eye=lerp((hp[0] + 1.8, hp[1] + .1, hp[2] + 3.8), (hp[0] + 1.6, hp[1] + .1, hp[2] + 3.4), ease(u / d)), tgt=lerp(hp, pt(jo['head']), .45), fov=58)
        return dict(dyn=b, cam=cam, env=denv('day', [((GD[0], 6, GD[2]), 14., gcol(.8))]), tone='pop', bloom=.35, nocap=True, bubbles=[(text, t0 + .12, t0 + dur + .05, head_top(eo_, .5), 'r')])
    return f
@beat
def drake_flip(t0, cue=None):
    """THE SIGNATURE SHOT: Jake facing the lens, gold eyes, the giant golden dragon coiled behind him with its head right over his; the crowd
    frozen; his grey 'RANK 0' shakes, smashes and flips to a gold 'MAX' on the cue"""
    def f(T_, u, d):
        T_now[0] = T_; PD.TIME[0] = T_; b = B(); sym(b, T_); c = R(cue, t0 + .8)
        PD.dragon(b, T(GD) @ Sc((GKS, GKS, GKS)), T_, neck=1.2, jaw=.3 + .5 * (T_ > c), flap=.5 * math.sin(T_ * 3), **GOLD)
        jo = jake(b, JS, 0., pip=False, glow=1., expr='angry' if T_ < c + .4 else 'happy', arms={'r': (-.4, -.25)}, blink=0.); glow_eyes(b, jo, 1., PD.GOLDP)
        sparks(b, JS, T_, PD.GOLDP, 20, 2.0, 4.)
        P.burst(b, head_top(jo, .8), T_, c, '#9A9AA0', n=16, r=1.4); P.burst(b, head_top(jo, .8), T_, c + .05, PD.GOLDP, n=20, r=2.2)
        cam = dict(eye=lerp((JS[0] - .4, 1.3, JS[2] + 5.4), (JS[0] - .3, 1.35, JS[2] + 4.8), ease(u / d)), tgt=(JS[0], 2.9, JS[2] - 1.), fov=66)
        G.acrowd(b, [qp(x, 0, JS[2] - Q[2] + z) for x, z in ((-3.6, 1.0), (3.4, 1.4), (-5.2, -1.5), (5.0, -1.8))], T_, JS, 'shock', seed=13, cam=cam)
        emma(b, EM, to_yaw(EM, JS), expr='happy', blink=blink(T_))
        jit = .03 * math.sin(T_ * 70) * (T_ < c); tp = head_top(jo, 1.0); tp = (tp[0] + jit, tp[1], tp[2])
        tg = PD.dtag_(cam, tp, '0', PD.ZEROH, .38 * (1 + .25 * clamp((T_ - c + .6) / .6)), 1.) if T_ < c else PD.dtag_(cam, tp, 'MAX', PD.MAXH, .46 * (1 + .5 * math.exp(-(T_ - c) * 5)), pop(T_, c, .25))
        return dict(dyn=b, cam=cam, env=denv('day', [(pt(jo['root'], (0, 1.4, .9)), 6., gcol(.8))]), tone='pop', bloom=.35, flash=c,
                    shake=(c, .8, 12), lines=(c, c + .6), punch=(c, 1.1, (540, 820)), decals=kz([tg]))
    return f
@beat
def town_cheer(t0, cue=None, view=0):
    """the plaza from behind Jake and the golden dragon: silence, then the crowd goes wild on the cue, dragons fire gold-and-orange into
    the sky, confetti (view=1: low among the crowd, looking back at Jake + the dragon)"""
    def f(T_, u, d):
        PD.TIME[0] = T_; b = B(); sym(b, T_); c = R(cue, t0 + 1.)
        PD.dragon(b, T(GD) @ Sc((GKS, GKS, GKS)), T_, neck=.8, **GOLD)
        jo = jake(b, JS, 0., pip=False, glow=.8, expr='happy', arms={'l': (-2.6, .5)} if T_ > c else None, blink=blink(T_))
        sp = [qp(x, 0, JS[2] - Q[2] + z) for x, z in ((-3.0, 4.0), (2.6, 3.8), (-1.2, 3.0), (1.5, 2.8), (4.2, 5.4), (-4.4, 5.8), (-2.0, 7.0), (.6, 6.6), (3.0, 8.0), (-3.6, 8.6))]
        if view: cam = dict(eye=lerp(qp(1.6, 1.1, 21.), qp(1.4, 1.2, 20.), ease(u / d)), tgt=qp(0, 4., 9.), fov=62)
        else: cam = dict(eye=lerp(qp(4.2, 2.6, 13.6), qp(4.0, 2.7, 14.4), ease(u / d)), tgt=qp(-1, 1.6, 24.), fov=64)
        G.acrowd(b, sp, T_, JS, 'happy' if T_ > c else 'shock', jump=1. if T_ > c else 0., seed=6, cam=cam, cull=2.5)
        if T_ > c:
            crowd_dragons(b, T_, fire=1., which=(2, 3))
            rg = np.random.default_rng(int(T_ * 8))
            for i in range(30): b.addM(T((JS[0] + rg.uniform(-6, 6), 7 - ((T_ - c) * 3 + i * .5) % 7, JS[2] + rg.uniform(1, 12))) @ Rm(rotZ(i + T_ * 3)) @ Sc((.1, .1, .02)), [PD.GOLDP, '#2EA8A0', '#FFFFFF'][i % 3], emis=.6)
        return dict(dyn=b, cam=cam, env=CFG['day'], tone='pop', bloom=.35, flash=c, shake=(c, .5, 6))
    return f
@beat
def draven_hay(t0, cue=None):
    """'Draven fell off his haystack.' Draven on top of the haystack, mouth open, slides off backwards and lands on his bottom on the cue;
    his RANK 99 flickers"""
    def f(T_, u, d):
        T_now[0] = T_; b = B(); sym(b, T_); c = R(cue, t0 + .6); k = clamp((T_ - c) / .35)
        PD.haystack(b, HAYP, 1.)
        p = (HAYP[0] + 1.8 * k, 1.9 - 1.9 * k * k, HAYP[2] + 1.2 * k)
        o = PD.draven(b, p, .7, sit=1., expr='shock', arms={'l': (-2.2, .6), 'r': (-2.2, -.6)} if 0 < k < 1 else None, lean=-.4 * k * (k < 1), blink=0.)
        hp_ = pt(o['head']); cam = dict(eye=lerp((hp_[0] + 2.6, 1.7, hp_[2] + 3.4), (hp_[0] + 2.3, 1.6, hp_[2] + 3.0), ease(u / d)), tgt=(HAYP[0] + .9, 1.2, HAYP[2] + .5), fov=56)
        fl = 1. if (T_ - t0) < .6 else float(int(T_ * 16) % 2)
        if k >= 1: P.burst(b, (p[0], .3, p[2]), T_, c + .35, '#F0D470', n=12, r=1.)
        return dict(dyn=b, cam=cam, env=CFG['day'], tone='pop', shake=(c + .35, .3, 6), decals=kz([htag(cam, o, CFG['rival_tag'], .3, fl, .85)]))
    return f
@beat
def bram_smile(t0):
    """old Bram at the edge of the cheering crowd, leaning on his pitchfork, a slow proud smile and nod at Jake"""
    def f(T_, u, d):
        PD.TIME[0] = T_; b = B(); sym(b, T_); p = qp(-5.6, 0, 15.5)
        o = PD.bram(b, p, to_yaw(p, JS) + .2, fork=False, expr='smile', head=(0, -.15 + .12 * math.sin(T_ * 3), 0), blink=blink(T_, 2))
        fy = to_yaw(p, JS) - .2; hw = (p[0], 1.95, p[2])
        cam = dict(eye=lerp((hw[0] + math.sin(fy) * 3.6, hw[1] + .1, hw[2] + math.cos(fy) * 3.6), (hw[0] + math.sin(fy) * 3.2, hw[1] + .1, hw[2] + math.cos(fy) * 3.2), ease(u / d)), tgt=(hw[0], hw[1] - .35, hw[2]), fov=54)
        G.acrowd(b, [qp(-6.4, 0, 19.), qp(-3.6, 0, 18.5), qp(-7.0, 0, 13.)], T_, JS, 'happy', jump=.6, seed=14, cam=cam)
        return dict(dyn=b, cam=cam, env=CFG['day'], tone='pop', decals=kz([htag(cam, o, CFG.get('mentor_tag'), .3, 1., .6)]))
    return f
@beat
def pip_curl(t0, cue=None):
    """'Pip curled back up on my shoulder.' the golden dragon shrinks in a swirl of gold sparks down to tiny Pip, who lands on Jake's
    shoulder and curls up; Jake smiles (sunset light)"""
    def f(T_, u, d):
        PD.TIME[0] = T_; b = B(); sym(b, T_); c = R(cue, t0 + .9); k = ease((T_ - t0) / max(.3, c - t0))
        if T_ < c:
            s = 4.4 * (1 - k) + .15 * k; gp = lerp(GD, (JS[0], 2.6, JS[2]), k); PD.dragon(b, T(gp) @ Sc((s, s, s)), T_, neck=.6, **GOLD)
        o = jake(b, JS, .35, pip=T_ >= c, glow=0., expr='happy', blink=blink(T_))
        if T_ >= c: P.burst(b, o.get('pip') or pt(o['head']), T_, c, PD.GOLDW, n=14, r=.8)
        hp = pt(o['head']); cam = dict(eye=lerp((hp[0] + 1.9, hp[1] + .2, hp[2] + 4.2), (hp[0] + 1.5, hp[1] + .05, hp[2] + 3.0), ease(u / d)), tgt=(hp[0] - .2, hp[1] - .1, hp[2] - .5), fov=54)
        return dict(dyn=b, cam=cam, env=CFG['eve'], tone='eve', bloom=.4)
    return f
@beat
def whip_jake(t0):
    """fast whip-in to Jake's eyes (and Pip's beside them on his shoulder), sunset on his face"""
    def f(T_, u, d):
        PD.TIME[0] = T_; b = B(); sym(b, T_); o = jake(b, JS, math.pi, expr='shock', head=(0, .1, 0), blink=0.)
        e = pt(o['head'], (-.1, .25, .26)); k = eo(u / .3)
        cam = dict(eye=lerp((e[0] + .4, e[1] + .1, e[2] - 3.2), (e[0] - .05, e[1], e[2] - 1.7), k), tgt=e, fov=46)
        return dict(dyn=b, cam=cam, env=CFG['eve'], tone='eve', bloom=.35, lines=(t0, t0 + .3), shake=(t0 + .28, .25, 7))
    return f
@beat
def peak_eyes(t0, cue=None):
    """THE STING (rhymes frame 0: Jake + Pip): from behind Jake at the edge of the plaza, Pip on his shoulder, the snowy mountains at
    sunset... inside the tallest peak two colossal eyes (gold-white, FRONT of a giant dark head) open on the cue; held to the cut"""
    def f(T_, u, d):
        PD.TIME[0] = T_; b = B(); sym(b, T_); c = R(cue, t0 + .3); ko = eo((T_ - c) / .5)
        jp = qp(8, 0, 14.6); o = jake(b, jp, math.pi + .15, expr='neutral', blink=0.)
        ep = PD.mountain_eyes(b, T_, ko, c=(Q[0] + 30, 62., Q[2] - 140.), s=1.6)
        cam = dict(eye=lerp((jp[0] - .5, 2.3, jp[2] + 2.6), (jp[0] - .45, 2.25, jp[2] + 2.2), ease(u / d)), tgt=lerp((jp[0], 1.6, jp[2]), ep, .045), fov=64)
        return dict(dyn=b, cam=cam, env=denv('eve', [(ep, 60., gcol(.6 * ko))] if ko > .05 else ()), tone='eve', bloom=.5, punch=(c, 1.06, (540, 700)), shake=(c, .4, 4))
    return f
XMULTI = {'drake_hook', 'pell_toast', 'draven_low', 'bell_ring', 'gecko_gift', 'lizard_mock', 'emma_pip', 'bram_stable', 'train_day', 'grimmaw_come', 'dragons_froze',
          'draven_charge', 'tail_swat', 'ash_runs', 'grimmaw_land', 'emma_front', 'crowd_run', 'hero_walk', 'hero_shield', 'pip_raise', 'pip_grow', 'gold_roar',
          'grimmaw_flat', 'grimmaw_leave', 'emma_gasp', 'drake_flip', 'town_cheer', 'bram_smile', 'pip_curl', 'peak_eyes'}
XCLOSE = {'gecko_close', 'pip_name', 'pip_blaze', 'whip_jake', 'draven_hay'}
XPLACE = {'pell_toast': 'street', 'lizard_mock': 'street', 'pip_name': 'street', 'emma_pip': 'street', 'dragons_froze': 'street', 'bram_stable': 'stable',
          'shadow_wall': 'stable', 'train_day': 'street'}

# =============================================================== ICE (20 Dec 2026, 'Icicle Boy', P3 the useless power / S5 his blade was too big to measure)
# World props from props_ice.py (Frosthold, an ice-fortress town on a glacier; at nineteen everyone pulls an ice sword out of the Glacier
# Heart; BLADE pills; Jake's icicle; the frozen lake; the Frost Titan; the giant aurora blade; Viktor Kael; old Sven; Granny Frida).
# Generic pieces worth reusing: a hook where everyone swings their power and the hero's tiny version SNAPS in the same shot (ice_hook),
# a hidden-power glimpse nobody notices (glacier_hum: the far glacier pulses in the hero's colour), the reveal that the small thing is only
# the tip of something huge under the ice (tip_reveal), a giant monster crisis where every weapon shatters on it (titan_* / swords_fail),
# a weapon that grows out of the ground into a 60 m blade attached to the hero's hand (pull_blade / blade_rise / one_swing), the monster
# crumbling to snow (titan_crumble), the pill flip (blade_flip), and a sting where a hundred eyes open across the far glacier (glacier_sting).
import props_ice as PI
IJ = (0., 0., -22.)                            # Jake's spot in the street (mockery / hum)
IT = (0., 0., -47.)                            # the Titan's stand in the street (facing +z, toward the town)
IE = (.9, 0., -36.8)                           # Emma when the fist rises
IH = (0., 0., -39.0)                           # Jake's hero spot (between Emma and the Titan, facing -z)
IM = (0., 0., -26.)                            # the flip spot (crowd behind him)
ISIDE = [(x, .16, z) for x, z in ((-6.1, -18), (6.0, -20.5), (-5.8, -24), (6.2, -26), (-6.0, -14.5), (5.9, -15.5), (-6.2, -29), (6.1, -31), (-5.9, -11), (6.0, -10.5))]
def ienv(key='day', extra=(), **kw): return dict(CFG[key], lights=list(CFG[key].get('lights', [])) + list(extra), **kw)
def acol(k=1.): return (.7 * k, 2.0 * k, 1.2 * k)                        # aurora-green light
def icol(k=1.): return (1.0 * k, 1.5 * k, 2.1 * k)                       # ice-blue light
def itags(cam, spots, seed=0, h=.42, near=None):
    sp = spots
    if near is not None:
        hx, hy_ = story.project(cam, near[0]); sp = []
        for p in spots:
            x_, y_ = story.project(cam, (p[0], p[1] + 2.75, p[2]))
            if abs(x_ - hx) > near[1] or abs(y_ - hy_) > near[1] * .55: sp.append(p)
    return PI.btags_for(cam, sp, 1., seed, h=h)
def tenv(extra=(), amb=None):
    e = dict(CFG['frost'], lights=[(qp(0, 30, -60), 120., icol(.8))] + list(extra))
    if amb: e['amb'] = amb
    return e
@beat
def ice_hook(t0, title=None, swing=.3, side=14):
    """HOOK (P3, frame 0 = Jake's zero HAPPENING): the plaza, everyone slashing glowing ice swords (frost sparkles), Jake in the middle
    swings his tiny icicle at `swing` s and the tip SNAPS off and drops; BLADE pills, his a red broken 'BLADE 0'"""
    def f(T_, u, d):
        PI.SWING[0] = 1.; PI.TIME[0] = T_; b = B(); sym(b, T_); sw = t0 + swing
        k = ease((T_ - t0) / max(.01, swing)); ax = -2.5 + 1.6 * k if T_ < sw + .05 else -.9
        o = jake(b, JH, 0., snap=float(T_ > sw), expr='shock' if T_ > sw + .1 else 'angry', arms={'r': (ax, -.35), 'l': (-.3, .3)}, head=(.1 if T_ > sw + .2 else 0., .15 if T_ > sw + .2 else 0., 0), blink=0.)
        if T_ > sw:                                                   # the snapped tip falls, tumbling
            tp = o['icicle']; v = T_ - sw; q = (tp[0] + .15 * v, max(.06, tp[1] - 4.9 * v * v), tp[2] + .25 * v)
            b.addM(T(q) @ Rm(rotZ(v * 9)) @ Rm(rotX(math.pi)) @ Sc((.08, .2, .08)), PI.ICE, mesh=WEDGE, emis=.3)
            if q[1] <= .07: PI.frost(b, q, T_, sw + math.sqrt(max(0., tp[1] - .06) / 4.9), n=8, r=.4)
        cam = cam_on(JH, 0., 'medium', side=side, dist=4.6); cam['tgt'] = (cam['tgt'][0], cam['tgt'][1] + .35, cam['tgt'][2]); cam['eye'] = (cam['eye'][0], cam['eye'][1] + .9, cam['eye'][2])
        cam = mv(cam, cam['eye'], lerp(cam['tgt'], cam['eye'], 1.12), u, min(d, 2.4))
        G.acrowd(b, HOOKR, T_, (JH[0], 1.0, JH[2] - 3), 'happy', seed=5, cam=cam, cull=2.0)
        PI.SWING[0] = 0.
        L = itags(cam, [p for p in HOOKR if math.dist(p, cam['eye']) > math.dist(JH, cam['eye']) + .6], 3, .34, near=(pt(o['head']), 470)) + [htag(cam, o, CFG['hero_tag'], .36, 1., .8)]
        return dict(dyn=b, cam=cam, env=ienv('day', [((JH[0], 1.5, JH[2] + 1), 6., icol(.4))]), tone='pop', bloom=.3, decals=kz(L),
                    title=(title or CFG['title'], .05, 2.4, 300), shake=(sw, .25, 5), punch=(sw, 1.05, (540, 900)))
    return f
@beat
def icicle_close(t0, snap=1., cx=1.):
    """'I got... an icicle.' close 3/4 front on Jake holding up his snapped little icicle, a drop of water falling off it, swords flashing behind"""
    def f(T_, u, d):
        PI.SWING[0] = 1.; PI.TIME[0] = T_; b = B(); sym(b, T_)
        o = jake(b, JH, 0., snap=snap, drip=((T_ - t0) * 1.3) % 1., expr='sad' if snap else 'worried', arms={'r': (-1.35, -.4)}, head=(.25, .2, 0), mouth=.3 * abs(math.sin(T_ * 10)), blink=blink(T_))
        hp = pt(o['head'])
        cam = dict(eye=lerp((hp[0] + 1.3 * cx, hp[1] - .1, hp[2] + 3.1 + 1.1 * (cx < 0)), (hp[0] + 1.1 * cx, hp[1] - .1, hp[2] + 2.7 + 1.0 * (cx < 0)), ease(u / d)), tgt=(hp[0] + .15, hp[1] - .45, hp[2]), fov=52)
        G.acrowd(b, HOOKR[2:], T_, hp, 'happy', laugh=.5, seed=5, cam=cam)
        PI.SWING[0] = 0.
        return dict(dyn=b, cam=cam, env=CFG['day'], tone='pop', decals=kz([htag(cam, o, CFG['hero_tag'], .22, 1. + .35 * math.exp(-u * 6), .66)]), punch=(t0 + .1, 1.06, (540, 760)))
    return f
FRIDA_P = (-4.2, .16, -16.)
@beat
def frida_bread(t0, cue=None, label='GRANNY FRIDA', tag='40'):
    """street: Granny Frida at her doorstep slices a long loaf on a stool with her ice sword: SHING, slices fly, frost sparkles; BLADE 40"""
    def f(T_, u, d):
        PI.TIME[0] = T_; b = B(); c = R(cue, t0 + 1.); ph = ((T_ - t0) % .8) / .8
        ax = -2.4 + 1.6 * ease(clamp((ph - .5) / .14)) if ph > .5 else -.8 - 1.6 * ease(ph / .5)
        o = PI.frida(b, FRIDA_P, math.pi / 2 - .35, expr='happy', arms={'r': (ax, .15)}, blink=blink(T_))
        st = (FRIDA_P[0] + .9, .16, FRIDA_P[2] + .5); b.add((st[0], .45, st[2]), (.6, .58, .6), '#6A4A32', mesh=CYL)
        n = 1 + int((T_ - t0) / .8)
        for i in range(6):
            q = (st[0] - .3 + i * .12 + (.08 * i if i < n else 0), .82, st[2]); b.addM(T(q) @ Sc((.1, .16, .2)), '#D89A4A', mesh=RBOX)
        PI.frost(b, (st[0], .9, st[2]), T_, t0 + .4 + .8 * int(max(0., T_ - t0 - .4) / .8), n=10, r=.6)
        G.acrowd(b, [(-6.0, .16, -21.), (5.6, .16, -19.), (6.2, .16, -25.)], T_, FRIDA_P, 'happy', seed=3)
        cam = dict(eye=lerp((.4, 1.5, -12.6), (.1, 1.5, -13.2), ease(u / d)), tgt=(FRIDA_P[0] + .4, 1.0, FRIDA_P[2]), fov=52)
        return dict(dyn=b, cam=cam, env=CFG['street'], tone='pop', label=(label, t0 + .1),
                    decals=kz([htag(cam, o, (tag, PI.ICEH), .4, pop(T_, c - .05, .3), .75)]))
    return f
VIK_P = (2.4, .16, -18.)
@beat
def viktor_low(t0, cue=None):
    """low angle on Viktor Kael resting his GIANT violet greatsword on his shoulder, frost swirling; BLADE 99 on the cue"""
    def f(T_, u, d):
        T_now[0] = T_; PI.TIME[0] = T_; b = B()
        o = rival(b, VIK_P, -.5, expr='happy', arms={'r': (-2.8, -.35)}, head=(0, -.15, 0), blink=blink(T_))
        sparks(b, VIK_P, T_, PI.VIO2, 16, 1.6, 3.4)
        cam = dict(eye=lerp((VIK_P[0] - 1.9, .55, VIK_P[2] + 3.6), (VIK_P[0] - 1.7, .6, VIK_P[2] + 3.2), ease(u / d)), tgt=(VIK_P[0], 2.1, VIK_P[2]), fov=62)
        G.acrowd(b, [(-1.4, .16, -23.), (4.6, .16, -24.), (-2.6, .16, -26.)], T_, (VIK_P[0], 2.5, VIK_P[2]), 'shock', seed=7, cam=cam)
        return dict(dyn=b, cam=cam, env=ienv('street', [((VIK_P[0], 3., VIK_P[2] + 1), 5., (1.4, 1.0, 2.0))]), tone='pop', bloom=.3, label=(CFG['rival_name'], t0 + .1, 250),
                    decals=kz([htag(cam, o, CFG['rival_tag'], .5, pop(T_, R(cue, t0 + .4) - .05, .3), .85)]), shake=(R(cue, t0 + .4), .3, 4))
    return f
@beat
def iceberg_split(t0, cue=None):
    """Viktor swings his greatsword down on an ice block bigger than him: ONE CUT, it splits in two and the halves slide apart; frost burst"""
    def f(T_, u, d):
        T_now[0] = T_; PI.TIME[0] = T_; b = B(); c = R(cue, t0 + .8); k = clamp((T_ - c) / .5); bp = (VIK_P[0] - .2, 0., VIK_P[2] - 2.6)
        ax = -2.9 + 2.1 * ease(clamp((T_ - c + .2) / .2))
        o = rival(b, VIK_P, math.pi, expr='angry', arms={'r': (ax, -.1), 'l': (ax, .1)}, blink=0.)
        PI.ice_block(b, (bp[0], 1.2, bp[2] - .3), 2.0, eo(k) * (T_ > c))
        if T_ > c: P.burst(b, (bp[0], 1.6, bp[2]), T_, c, PI.VIO2, n=22, r=2.4); PI.snow_burst(b, (bp[0], .6, bp[2]), T_, c, 1.2, n=16, r=1.8)
        cam = dict(eye=lerp((VIK_P[0] + 7.6, 2.0, VIK_P[2] + 1.2), (VIK_P[0] + 7.0, 2.0, VIK_P[2] + .9), ease(u / d)), tgt=(VIK_P[0] - .4, 1.6, VIK_P[2] - 1.5), fov=58)
        G.acrowd(b, [(-5.8, .16, -22.), (5.8, .16, -23.), (-6.0, .16, -15.5)], T_, bp, 'shock' if T_ < c + .3 else 'happy', jump=.6 * (T_ > c + .3), seed=8, cam=cam)
        return dict(dyn=b, cam=cam, env=CFG['street'], tone='pop', bloom=.3, flash=c, shake=(c, .5, 12), punch=(c, 1.08, (540, 900)))
    return f
@beat
def icicle_gift(t0, cue=None):
    """on the dais: Jake pulls with both hands at the Glacier Heart... out pops a tiny icicle on the cue (he stumbles back); the crowd gasps"""
    def f(T_, u, d):
        PI.TIME[0] = T_; c = R(cue, t0 + 1.); g_ = ease((T_ - t0) / .4) * (1 - ease((T_ - c - .2) / .4)); b = B(); sym(b, T_, glow=.5 * g_, gift=g_)
        has = T_ > c; kb = eo(clamp((T_ - c) / .3))
        o = jake(b, (JT[0], JT[1], JT[2] + .35 * kb), math.pi, icicle_=has, expr='shock' if has else 'angry', lean=-.25 * kb if has else .15,
                 arms={'r': (-1.5, -.1), 'l': (-1.5, .1)} if not has else {'r': (-2.0, -.2), 'l': (-.6, .4)}, blink=0.)
        if has: P.burst(b, o.get('icicle') or pt(o['r']), T_, c, CFG.get('gift_col', '#E8FBFF'), n=16, r=1.2, size=CFG.get('gift_size', .22))
        cam = dict(eye=lerp(qp(2.6, 1.8, 7.6), qp(2.2, 1.85, 6.8), ease(u / d)), tgt=(JT[0], JT[1] + 1.2, JT[2] - .6), fov=56)
        crowd_all(b, T_, cam, 'shock' if has else 'neutral', look=JT)
        return dict(dyn=b, cam=cam, env=ienv('day', [((JT[0], JT[1] + 3, JT[2] - 1), 6., icol(1.2 * g_))]), tone='pop', bloom=.35,
                    punch=(c, 1.1, (540, 820)), shake=(c, .3, 5))
    return f
@beat
def blade_zero(t0, cue=None, drip=None):
    """'Blade, zero. It was dripping.' medium front on Jake on the dark dais, his icicle held up; red broken BLADE 0 SLAMS in on the cue;
    on `drip` a fat drop falls off the tip (close punch)"""
    def f(T_, u, d):
        PI.TIME[0] = T_; c = R(cue, t0); dc = R(drip, t0 + 1.5); b = B(); sym(b, T_, dark=1.)
        o = jake(b, JT, 0., drip=clamp((T_ - dc) / .5) if T_ > dc else 0., expr='shock' if T_ < dc else 'sad', arms={'r': (-1.2, -.35)}, blink=0.)
        hp = pt(o['head']); cam = dict(eye=lerp((hp[0] + .5, hp[1] - .25, hp[2] + 3.4), (hp[0] + .45, hp[1] - .25, hp[2] + 3.0), ease(u / d)), tgt=(hp[0] + .05, hp[1] - .35, hp[2]), fov=56)
        crowd_all(b, T_, cam, 'shock', look=JT)
        return dict(dyn=b, cam=cam, env=dict(CFG['day'], amb=.62), tone='day', decals=kz([htag(cam, o, CFG['hero_tag'], .3, pop(T_, c - .02, .3), .7)]),
                    punch=(c, 1.1, (540, 700)), shake=(c, .35, 10), nocap=True)
    return f
@beat
def drip_mock(t0, cue=None):
    """'They called me Drip Boy.' street: Jake with his dripping icicle; two sword guys walk past, one flicks snow at him with his sword, both laugh"""
    def f(T_, u, d):
        PI.TIME[0] = T_; b = B(); jp = IJ
        o = jake(b, jp, -1.2, drip=((T_ - t0) * 1.2) % 1., expr='sad', arms={'r': (-1.0, -.25)}, blink=blink(T_))
        PI.snow_burst(b, (jp[0] + .4, 1.3, jp[2] - .3), T_, t0 + .5, .7, n=12, r=.7)
        for i in range(2):
            q = (jp[0] + 2.6 - (T_ - t0) * 1.1 + i * .9, 0., jp[2] - 1.8 + i * .7)
            PI.person_i(b, q, -math.pi / 2, ['c3', 'c6'][i], walk=wp(u) * (.9 + .1 * i), expr='happy', mouth=.5 + .3 * math.sin(T_ * 12 + i), blink=blink(T_, i))
        cam = dict(eye=lerp((jp[0] + 1.4, 1.6, jp[2] + 4.6), (jp[0] + 1.1, 1.6, jp[2] + 4.0), ease(u / d)), tgt=(jp[0] + .4, 1.1, jp[2] - .6), fov=56)
        return dict(dyn=b, cam=cam, env=CFG['street'], tone='pop', decals=kz([htag(cam, o, CFG['hero_tag'], .36, pop(T_, R(cue, t0 + .3)), .7)]))
    return f
@beat
def glacier_hum(t0, cue=None, view=0):
    """HIDDEN SIGN (nobody notices): view 0 = over Jake's shoulder down the street to the far glacier; when he grips the icicle on the cue
    the whole glacier pulses aurora-green for a moment and snow trickles off the roofs, passers-by don't look; view 1 = close on the icicle
    humming in his fist (tiny green shimmer, vibration lines)"""
    def f(T_, u, d):
        PI.TIME[0] = T_; b = B(); c = R(cue, t0 + .4); pul = math.exp(-((T_ - c - .35) / .3) ** 2) if T_ > c else 0.
        if view == 0:
            jp = (IJ[0] + .6, 0, IJ[2] - 2.)
            o = jake(b, jp, math.pi - .1, glow=.25 * pul, expr='neutral', arms={'r': (-1.0, -.2)}, blink=blink(T_))
            PI.glacier_glow(b, pul)
            for i in range(4):
                q = ((-1) ** i * 5.8, .16, jp[2] - 4 - i * 3 + (T_ - t0) * (1 if i % 2 else -1)); PI.person_i(b, q, 0. if i % 2 else math.pi, G.CLOOKS[i], walk=wp(u + i), expr='neutral', blink=blink(T_, i))
            if pul > .05:
                for i in range(10): b.add(((-1) ** i * 8.5, 5 - ((T_ - c) * 4 + i * .3) % 5, jp[2] - 6 - i * 2.5), (.15, .15, .15), '#FFFFFF', mesh=SPH, fog=.3)
            cam = dict(eye=lerp((jp[0] + .9, 2.0, jp[2] + 3.2), (jp[0] + .8, 2.1, jp[2] + 2.8), ease(u / d)), tgt=(0, 9., jp[2] - 60), fov=56)
            return dict(dyn=b, cam=cam, env=ienv('street', [(pt(o['root'], (0, 1, 0)), 4., acol(.8 * pul))]), tone='pop', bloom=.15 + .25 * pul, shake=(c + .3, .4, 2))
        jp = IJ; o = jake(b, jp, .3, glow=.3 + .4 * pul, expr='neutral', arms={'r': (-1.3, -.3)}, head=(.3, .3, 0), blink=blink(T_))
        tp = o['icicle']; jit = .01 * math.sin(T_ * 90)
        for i in range(3): b.addM(T((tp[0] + .12 + .05 * i + jit, tp[1] + .1, tp[2])) @ Sc((.01, .08 + .03 * i, .01)), PI.AUR2, emis=1.)
        hp = pt(o['head']); cam = dict(eye=lerp((tp[0] + .9, tp[1] + .35, tp[2] + 1.6), (tp[0] + .75, tp[1] + .3, tp[2] + 1.3), ease(u / d)), tgt=lerp(tp, hp, .35), fov=50)
        return dict(dyn=b, cam=cam, env=ienv('street', [(tp, 2.5, acol(1.))]), tone='pop', bloom=.4)
    return f
@beat
def emma_bench2(t0, cue=None, emma_txt='58'):
    """Jake and Emma on a snowy street bench; she bumps his shoulder and smiles; her ice sword on her knee vs his little icicle"""
    def f(T_, u, d):
        PI.TIME[0] = T_; b = B(); jp = (-5.6, .16, -12.0); ep = (-5.6, .16, -10.9)
        jo = jake(b, jp, math.pi / 2 + .25, expr='sad', head=(.3, .15, 0), arms={'r': (-.6, -.1)}, blink=blink(T_))
        eo_ = emma(b, ep, math.pi / 2 - .35, expr='smile', arms={'l': (-1.1, -.2), 'r': (-.7, .1)}, mouth=.3 * abs(math.sin(T_ * 6)), blink=blink(T_, 3))
        G.acrowd(b, [(5.6, .16, -16.), (6.0, .16, -6.), (-6.0, .16, -21.)], T_, ep, 'happy', seed=10)
        cam = dict(eye=lerp((-.6, 2.0, -9.0), (-.9, 1.95, -9.8), ease(u / d)), tgt=(-5.6, 1.4, -11.5), fov=52)
        return dict(dyn=b, cam=cam, env=CFG['street'], tone='pop', label=('EMMA', t0 + .1),
                    decals=kz([htag(cam, jo, CFG['hero_tag'], .34, 1.), htag(cam, eo_, (emma_txt, PI.ICEH), .34, pop(T_, R(cue, t0 + .3)))]))
    return f
SVEN_P = qp(-3.4, 0, 6.2)
@beat
def sven_carve(t0, text=None, dur=4.0, label='OLD SVEN', view=0):
    """golden evening on the plaza under the Glacier Heart: old Sven chiselling an ice swan, Jake beside him; text = his bubble"""
    def f(T_, u, d):
        PI.TIME[0] = T_; b = B(); sym(b, T_); jp = qp(-1.9, 0, 7.4); sc = (SVEN_P[0] + .9, 0, SVEN_P[2] + .6)
        tap = .2 * abs(math.sin(T_ * 7)) if not text else 0.
        o = PI.sven(b, SVEN_P, to_yaw(SVEN_P, jp) + .3, expr='smile', arms={'r': (-1.0 - tap, -.2)}, mouth=talk(T_, t0 + .1, t0 + dur) if text else 0., blink=blink(T_, 2))
        PI.sculpture(b, sc)
        if not text: PI.frost(b, (sc[0], 1.4, sc[2]), T_, t0 + .2 + .5 * int(max(0., T_ - t0 - .2) / .5), n=6, r=.4)
        jo = jake(b, jp, to_yaw(jp, SVEN_P), expr='neutral', arms={'r': (-.5, -.1)}, blink=blink(T_))
        hw = (SVEN_P[0], SVEN_P[1] + 1.95, SVEN_P[2])
        fy = to_yaw(SVEN_P, jp) + .3 + (.75 if text else 1.0); fv = (math.sin(fy), math.cos(fy))
        if text: cam = dict(eye=(hw[0] + fv[0] * 3.0, hw[1] + .1, hw[2] + fv[1] * 3.0), tgt=(hw[0], hw[1] - .35, hw[2]), fov=52)
        elif view: cam = dict(eye=lerp((hw[0] + fv[0] * 4.4, hw[1] + .2, hw[2] + fv[1] * 4.4), (hw[0] + fv[0] * 3.9, hw[1] + .2, hw[2] + fv[1] * 3.9), ease(u / d)), tgt=lerp(hw, (jp[0], hw[1] - .3, jp[2]), .35), fov=56)
        else: cam = dict(eye=lerp(qp(-.4, 2.0, 12.4), qp(-.7, 1.9, 11.6), ease(u / d)), tgt=qp(-2.7, 1.5, 6.6), fov=54)
        L = [htag(cam, o, CFG.get('mentor_tag'), .34, pop(T_, t0 + .4)), None if text else htag(cam, jo, CFG['hero_tag'], .32, 1.)]
        out = dict(dyn=b, cam=cam, env=ienv('eve', [(qp(-2, 4, 9), 10., (1.4, 1.0, .7))]), tone='eve', bloom=.3, decals=kz(L))
        if text: out.update(nocap=True, bubbles=[(text, t0 + .12, t0 + dur + .05, head_top(o, .6), 'l')])
        elif label: out['label'] = (label, t0 + .15)
        return out
    return f
def lake_env(extra=(), k=1.): return ienv('night', [((PI.LAKE[0], 8, PI.LAKE[2] - 10), 40., (.4, .9, .7))] + list(extra))
LJ = (PI.LAKE[0] - 1.0, 0., PI.LAKE[2] - 4.)
@beat
def lake_train(t0):
    """'So I trained. Every night, alone, on the frozen lake.' high wide: the frozen lake at night under green aurora, pines, Jake a small
    figure slashing his icicle in the middle"""
    def f(T_, u, d):
        PI.TIME[0] = T_; b = B(); sw = math.sin(T_ * 6)
        o = jake(b, LJ, .4, expr='angry', arms={'r': (-1.5 + .9 * sw, -.4 + .4 * sw)}, blink=blink(T_)); PI.aurora(b, T_, 1., (LJ[0], 50, LJ[2] - 90))
        cam = dict(eye=lerp((LJ[0] + 4, 4.5, LJ[2] + 11), (LJ[0] + 3.4, 4.2, LJ[2] + 9.5), ease(u / d)), tgt=(LJ[0], 1.4, LJ[2]), fov=56)
        return dict(dyn=b, cam=cam, env=lake_env(), tone='night', bloom=.4, decals=kz([htag(cam, o, CFG['hero_tag'], .34, 1., .7)]))
    return f
@beat
def practice3(t0, mode='falls', cue=None, label=None):
    """the spark at the lake: falls (one slash and the frozen waterfall is cut clean in half, the top slides) | fire (he holds the
    icicle in the campfire: flames lick it, it doesn't melt, he grins) | glow (the icicle starts to glow green, and so does the glacier)"""
    def f(T_, u, d):
        PI.TIME[0] = T_; b = B(); c = R(cue, t0 + .6); PI.aurora(b, T_, 1., (LJ[0], 50, LJ[2] - 90))
        if mode == 'falls':
            fx, _, fz = PI.FALLS; jp = (fx + 1.6, 0, fz + 2.4); ax = -2.6 + 2.0 * ease((T_ - c) / .16)
            o = jake(b, jp, to_yaw(jp, PI.FALLS), expr='happy' if T_ > c + .3 else 'angry', arms={'r': (ax, .5 - .9 * ease((T_ - c) / .16))}, blink=0.)
            PI.waterfall(b, float(T_ > c), T_, ease((T_ - c - .3) / .6))
            if T_ > c: PI.frost(b, (fx, 4.2, fz + .8), T_, c, PI.AUR2, n=16, r=1.4); PI.snow_burst(b, (fx, .3, fz + 1), T_, c + .6, 1., n=14, r=1.6)
            cam = dict(eye=(fx + 6.5, 2.4, fz + 11.), tgt=(fx + .5, 3.8, fz), fov=60)
            return dict(dyn=b, cam=cam, env=lake_env([((fx, 3, fz + 2), 6., acol(.6))]), tone='night', label=(label or 'DAY 10', t0 + .05), shake=(c, .3, 7), flash=c, lines=(c, c + .3))
        if mode == 'fire':
            fx, _, fz = PI.FIRE; jp = (fx - .9, 0, fz - .7); PI.campfire(b, T_)
            o = jake(b, jp, to_yaw(jp, PI.FIRE), expr='worried' if T_ < c else 'happy', arms={'r': (-1.25, -.05)}, blink=blink(T_))
            hp = pt(o['head']); cam = dict(eye=lerp((fx + 1.4, 1.5, fz + 2.6), (fx + 1.2, 1.45, fz + 2.2), ease(u / d)), tgt=lerp(PI.FIRE, hp, .5), fov=52)
            return dict(dyn=b, cam=cam, env=lake_env([((fx, .8, fz), 6., (2.2, 1.2, .4))]), tone='night', bloom=.4, label=(label or 'DAY 50', t0 + .05))
        g_ = ease((T_ - c) / .7)
        o = jake(b, LJ, math.pi - .4, glow=g_, expr='shock', arms={'r': (-1.35, -.35)}, head=(.2, .2, 0), blink=0.)
        gx, gy, gz = (LJ[0] + 10, 0, LJ[2] - 34)
        for k in range(5): b.add((gx - 14 + k * 5, 6 + 3 * (k % 2), gz), (8.2, 14.4 + 4 * (k % 3), 6.2), PI.AUR, mesh=WEDGE, emis=.35 * clamp((T_ - c - .6) / .5), fog=.5)
        tp = o['icicle']; cam = dict(eye=lerp((LJ[0] + 2.6, 1.6, LJ[2] - 2.6), (LJ[0] + 2.3, 1.6, LJ[2] - 2.3), ease(u / d)), tgt=(LJ[0] - .2, 1.3, LJ[2]), fov=58)
        return dict(dyn=b, cam=cam, env=lake_env([(tp, 5., acol(1.3 * g_))]), tone='night', bloom=.5, label=(label or 'DAY 100', t0 + .05), punch=(c, 1.05, (540, 860)))
    return f
@beat
def tip_reveal(t0, cue=None):
    """'My icicle wasn't small. It was just the tip.' high over Jake on the lake, crane up: under the ice beneath him a GIANT blade shape glows
    green, his icicle is its tip"""
    def f(T_, u, d):
        PI.TIME[0] = T_; b = B(); c = R(cue, t0 + .6); k = ease((T_ - c) / .6)
        o = jake(b, LJ, math.pi, glow=1., expr='shock', arms={'r': (-.4, -.2)}, head=(0, -.4, 0), blink=0.)
        PI.under_blade(b, max(.15, k), T_); PI.aurora(b, T_, 1., (LJ[0], 50, LJ[2] - 90))
        cam = dict(eye=lerp((LJ[0] + 2.5, 3.0, LJ[2] + 4.5), (LJ[0] + 6., 15., LJ[2] + 11.), ease(u / d)), tgt=lerp((LJ[0], 1., LJ[2]), (LJ[0], 0., LJ[2] - 16), ease(u / d)), fov=60)
        return dict(dyn=b, cam=cam, env=lake_env([((LJ[0], .5, LJ[2] - 18), 30., acol(1.2 * k))]), tone='night', bloom=.5, shake=(c, .4, 4))
    return f
@beat
def titan_wake(t0, cue=None):
    """from the north edge of the plaza looking at the glacier face: it CRACKS on the cue and the Frost Titan heaves itself out of the ice,
    eyes blazing blue; the people in front turn and scream"""
    def f(T_, u, d):
        PI.TIME[0] = T_; b = B(); c = R(cue, t0 + .5); k = eo((T_ - c + .2) / 1.0)
        gp = qp(0, -11 + 11 * k, -46.); PI.titan(b, gp, 0., 3.0, eye_k=clamp((T_ - c) / .3), arms={'l': (-.8 - .8 * k, .3), 'r': (-1.2 - .6 * k, .3)}, lean=.35 * (1 - k))
        if T_ > c: PI.snow_burst(b, (gp[0], 2, gp[2] + 2), T_, c, 2.5, n=26, r=10., rise=5.); PI.shards(b, (gp[0], 6, gp[2] + 4), T_, c, n=24, r=10.)
        cam = dict(eye=lerp(qp(1.2, 1.8, -27.5), qp(1.0, 1.9, -29.), ease(u / d)), tgt=qp(0, 10, -46), fov=64)
        G.acrowd(b, [qp(x, 0, z) for x, z in ((-3.4, -31), (2.8, -32), (-1.2, -34), (4.4, -35), (-4.8, -36.5))], T_, gp, 'shock', scared=float(T_ > c), seed=6, cam=cam, cull=2.)
        return dict(dyn=b, cam=cam, env=tenv() if T_ > c else CFG['day'], tone='pop', bloom=.4, flash=c, shake=(c, d, 7))
    return f
@beat
def titan_march(t0, z0=-92., z1=-62., view=0):
    """the Titan marching down the street toward the town: view 0 = low from the street, people running past; view 1 = high from behind
    it, over its shoulder, the town ahead"""
    def f(T_, u, d):
        PI.TIME[0] = T_; b = B(); zf = lerp((z0,), (z1,), ease(u / d))[0]; o = PI.titan(b, (0, 0, zf), 0., 3.0, walk=wp(u * .45), t=T_)
        st = abs(math.sin(wp(u * .45))) < .12
        for i, p in enumerate(ISIDE[:7]):
            q = (p[0], .16, zf + 16 + (T_ - t0) * 4.5 + i * 1.3); PI.person_i(b, q, 0., G.CLOOKS[i % len(G.CLOOKS)], walk=wp(u * 2.4 + i * .3), arms={'l': (-1.2, .2), 'r': (-1.2, -.2)}, expr='shock', blink=0.)
        if view == 0: cam = dict(eye=lerp((2.2, 1.0, zf + 24), (2.0, 1.1, zf + 22), ease(u / d)), tgt=(0, 8.5, zf), fov=64)
        else: cam = dict(eye=lerp((5.5, 19., zf - 9), (5., 18., zf - 7), ease(u / d)), tgt=(0, 2., zf + 26), fov=62)
        return dict(dyn=b, cam=cam, env=tenv(), tone='pop', bloom=.35, shake=(t0, d, 4))
    return f
@beat
def viktor_charge(t0):
    """low angle: Viktor runs AT the Titan's giant foot, greatsword raised, coat flying, roaring"""
    def f(T_, u, d):
        T_now[0] = T_; PI.TIME[0] = T_; b = B(); PI.titan(b, IT, 0., 3.0, t=T_)
        p = (.6, 0, IT[2] + 10 - 3.4 * (u / d))
        o = rival(b, p, math.pi, walk=wp(u * 2.2), lean=.2, expr='angry', arms={'r': (-2.8, -.2), 'l': (-2.6, .2)}, mouth=.6, blink=0.)
        cam = dict(eye=lerp((p[0] + 1.6, .6, p[2] + 4.2), (p[0] + 1.5, .65, p[2] + 3.8), ease(u / d)), tgt=(p[0] - .3, 3.0, p[2] - 4), fov=64)
        return dict(dyn=b, cam=cam, env=tenv(), tone='pop', bloom=.35, lines=(t0, t0 + d))
    return f
@beat
def sword_shatter(t0, cue=None, shat=None):
    """Viktor swings the greatsword into the Titan's foot on the cue... on `shat` the blade SHATTERS into violet shards and he lands on his
    backside in the snow (safe), holding a stump"""
    def f(T_, u, d):
        T_now[0] = T_; PI.TIME[0] = T_; b = B(); c = R(cue, t0 + .4); sc = R(shat, c + .5); PI.titan(b, IT, 0., 3.0, t=T_)
        kb = clamp((T_ - sc) / .45); p = (.6, 0, IT[2] + 5.2 + 2.6 * eo(kb))
        ax = -2.9 + 2.2 * ease((T_ - c + .15) / .15)
        o = rival(b, p, math.pi, broken=float(T_ > sc), expr='angry' if T_ < sc else 'shock', sit=1. if kb >= 1 else 0., lean=-.6 * kb * (kb < 1),
                  arms={'r': (ax, -.1), 'l': (ax, .1)} if T_ < sc else {'l': (-2.2, .5), 'r': (-1.6, -.4)}, blink=0.)
        if T_ > sc: PI.shards(b, (p[0] - .3, 1.4, p[2] - 1.6 - 2.6 * eo(kb)), T_, sc, n=22, r=2.6, col=PI.VIO); PI.snow_burst(b, (p[0], .3, p[2]), T_, sc + .45, 1., n=12, r=1.2)
        cam = dict(eye=lerp((p[0] + 6.4, 2.0, p[2] + 4.4), (p[0] + 6.0, 2.0, p[2] + 4.0), ease(u / d)), tgt=(p[0] - .6, 2.0, p[2] - 1.8), fov=60)
        return dict(dyn=b, cam=cam, env=tenv(), tone='pop', bloom=.4, flash=sc, shake=(sc, .6, 12), punch=(sc, 1.08, (540, 900)))
    return f
@beat
def swords_fail(t0):
    """'Every sword in town hit it.' a row of townsfolk slashing at the Titan's feet; blade after blade shatters into shards"""
    def f(T_, u, d):
        PI.SWING[0] = 1.; PI.TIME[0] = T_; b = B(); PI.titan(b, IT, 0., 3.0, t=T_)
        sp = [(x, 0, IT[2] + 4.6 + .3 * (i % 2)) for i, x in enumerate((-3.4, -2.0, -.6, .8, 2.2, 3.6))]
        G.acrowd(b, sp, T_, (0, 0, IT[2]), 'angry', seed=2)
        for i, p in enumerate(sp): PI.shards(b, (p[0], 1.0, IT[2] + 3.6), T_, t0 + .2 + i * .28, n=10, r=1.2)
        PI.SWING[0] = 0.
        cam = dict(eye=lerp((4.8, 2.2, IT[2] + 11.4), (4.2, 2.0, IT[2] + 10.4), ease(u / d)), tgt=(-.5, 3.0, IT[2] + 2.), fov=64)
        return dict(dyn=b, cam=cam, env=tenv(), tone='pop', bloom=.35, shake=(t0, d, 4))
    return f
@beat
def titan_flee(t0):
    """'You can't cut a mountain with a knife.' / 'Everyone ran.' low in the street: everyone running past the camera, broken hilts,
    the Titan's feet stomping behind"""
    def f(T_, u, d):
        PI.TIME[0] = T_; b = B(); PI.titan(b, (IT[0], 0, IT[2] - 2), 0., 3.0, walk=wp(u * .4), t=T_)
        for i in range(9):
            x = -3.6 + i * .9; q = (x, 0, IT[2] + 6 + ((T_ - t0) * 5.0 + i * 1.7) % 12)
            PI.person_i(b, q, 0., G.CLOOKS[(i * 3) % len(G.CLOOKS)], sword_=False, walk=wp(u * 2.6 + i * .2), arms={'l': (-1.3, .2), 'r': (-1.3, -.2)}, expr='shock', blink=0.)
        cam = dict(eye=(1.0, 1.0, IT[2] + 20), tgt=(0, 4.5, IT[2]), fov=64)
        return dict(dyn=b, cam=cam, env=tenv(), tone='pop', bloom=.35, shake=(t0, d, 4))
    return f
@beat
def titan_fist(t0, cue=None):
    """'Then the Titan raised its fist... right over Emma.' low from behind Emma: she is alone in the street, frozen, the Titan towering, its
    fist rising high above her (punch-in on the cue)"""
    def f(T_, u, d):
        PI.TIME[0] = T_; b = B(); c = R(cue, t0 + .8); k = ease((T_ - t0) / 1.2)
        PI.titan(b, IT, 0., 3.0, arms={'r': (-.3 - 2.5 * k, .15)}, head=(0., .25), t=T_)
        o = emma(b, IE, math.pi, expr='shock', arms={'l': (-1.4, .3), 'r': (-1.4, -.3)}, blink=0.)
        cam = dict(eye=lerp((IE[0] + 1.6, .9, IE[2] + 4.2), (IE[0] + 1.4, .9, IE[2] + 3.7), ease(u / d)), tgt=(IE[0] - .5, 6.5, IE[2] - 6), fov=64)
        return dict(dyn=b, cam=cam, env=tenv(), tone='pop', bloom=.35, punch=(c, 1.08, (540, 900)), shake=(c, .3, 5))
    return f
FIST = dict(r=(-2.8, .15))
@beat
def hero_walk2(t0):
    """'Except me.' low front: Jake walking against the fleeing crowd, little icicle in his fist, jaw set, BLADE 0 over him, the Titan behind"""
    def f(T_, u, d):
        PI.TIME[0] = T_; b = B(); jp = (0., 0, IE[2] + 5.5 - 1.5 * (u / d))
        PI.titan(b, IT, 0., 3.0, arms=FIST, head=(0., .25), t=T_)
        o = jake(b, jp, math.pi, walk=wp(u) * .7, expr='angry', arms={'r': (-.45, -.15)}, blink=blink(T_))
        for i in range(4):
            q = ((-1) ** i * (1.2 + .4 * i), 0, jp[2] - 3 + ((T_ - t0) * 4 + i * 1.6) % 8); PI.person_i(b, q, 0., G.CLOOKS[(i * 5) % len(G.CLOOKS)], sword_=False, walk=wp(u * 2.4 + i), expr='shock', blink=0.)
        cam = dict(eye=lerp((jp[0] + .4, .7, jp[2] - 3.2), (jp[0] + .35, .75, jp[2] - 2.8), ease(u / d)), tgt=(jp[0] + .2, 1.6, jp[2] + 2.), fov=60)
        return dict(dyn=b, cam=cam, env=tenv(amb=.9), tone='pop', bloom=.3, decals=kz([htag(cam, o, CFG['hero_tag'], .34, 1., .7)]))
    return f
@beat
def hero_front3(t0):
    """'I stepped in front of my sister.' from behind Emma: Jake steps between her and the Titan, tiny against its legs"""
    def f(T_, u, d):
        PI.TIME[0] = T_; b = B(); k = ease(u / min(d, 1.1)); PI.titan(b, IT, 0., 3.0, arms=FIST, head=(0., .25), t=T_)
        jp = lerp((IE[0] + 1.6, 0, IE[2] + .2), IH, k)
        jake(b, jp, math.pi, walk=wp(u) * (k < 1), expr='angry', arms={'r': (-.45, -.2)}, blink=0.)
        emma(b, IE, math.pi, expr='shock', blink=0.)
        cam = dict(eye=lerp((IE[0] + 2.4, 1.5, IE[2] + 3.8), (IE[0] + 2.2, 1.5, IE[2] + 3.3), ease(u / d)), tgt=(IH[0] - .2, 3.8, IH[2] - 4.), fov=62)
        return dict(dyn=b, cam=cam, env=tenv(), tone='pop', bloom=.3)
    return f
@beat
def grip_icicle(t0, cue=None):
    """'I gripped my icicle.' insert: his fist tightens round the icicle on the cue, it flares aurora-green, a green crack runs out over the snow"""
    def f(T_, u, d):
        PI.TIME[0] = T_; b = B(); c = R(cue, t0 + .3); g_ = float(T_ > c)
        o = jake(b, IH, math.pi, glow=g_, expr='angry', arms={'r': (-.9, -.1)}, blink=0.)
        tp = o['icicle']
        if T_ > c:
            P.burst(b, tp, T_, c, PI.AUR, n=16, r=1.2)
            for i in range(6): a = i * 1.05; L = 2.0 * ease((T_ - c) / .3); b.addM(T((IH[0] + math.sin(a) * L / 2, .03, IH[2] + math.cos(a) * L / 2)) @ Rm(rotY(a)) @ Sc((.05, .02, L)), PI.AUR, emis=1.)
        cam = dict(eye=(tp[0] - 1.1, tp[1] - .1, tp[2] - 1.9), tgt=(tp[0] + .1, tp[1] + .1, tp[2]), fov=50)
        return dict(dyn=b, cam=cam, env=tenv([(tp, 3., acol(1.3 * g_))]), tone='pop', bloom=.5, flash=c, shake=(c, .3, 7), punch=(c, 1.08, (540, 960)))
    return f
BLADE_L = 60.
@beat
def pull_blade(t0, cue=None):
    """'And I pulled.' medium 3/4 front low: Jake heaves his fist up on the cue, eyes green; the snow at his feet cracks open in green light"""
    def f(T_, u, d):
        PI.TIME[0] = T_; b = B(); c = R(cue, t0 + .4); k = ease((T_ - c) / .25)
        o = jake(b, IH, math.pi, glow=1., expr='angry', arms={'r': (-.9 - 1.9 * k, -.05)}, lean=-.1 * k, blink=0.)
        glow_eyes(b, o, 1., PI.AUR)
        if T_ > c:
            for i in range(8): a = i * .785; L = 3.5 * ease((T_ - c) / .4); b.addM(T((IH[0] + math.sin(a) * L / 2, .03, IH[2] + math.cos(a) * L / 2)) @ Rm(rotY(a)) @ Sc((.08, .03, L)), PI.AUR, emis=1.)
            PI.snow_burst(b, (IH[0], .1, IH[2] - .6), T_, c, .6, n=18, r=2.6, rise=.6)
        hp = pt(o['head']); cam = dict(eye=lerp((hp[0] + 2.4, .8, hp[2] - 2.6), (hp[0] + 2.2, .85, hp[2] - 2.3), ease(u / d)), tgt=(hp[0] - .1, hp[1] - .1, hp[2]), fov=58)
        return dict(dyn=b, cam=cam, env=tenv([(pt(o['root'], (0, 1.2, -.5)), 6., acol(1.3))]), tone='pop', bloom=.5, flash=c, shake=(c, .6, 10), lines=(c, c + .4))
    return f
def jake_blade(b, T_, yaw=math.pi, pitch=0., k=1., expr='angry'):
    o = jake(b, IH, math.pi, glow=1., expr=expr, arms={'r': (-2.8 + 1.0 * clamp(pitch / 1.4), -.05)}, blink=0.); glow_eyes(b, o, 1., PI.AUR)
    tp = o['icicle']; tip = PI.big_blade(b, tp, yaw, pitch, BLADE_L, 4., k, T_); return o, tip
@beat
def blade_rise(t0, c1=None, view=0):
    """'...out of the glacier rose a blade a hundred meters long. Glowing green.' the giant aurora blade erupts up out of the cracked
    snow from Jake's fist and keeps rising into the sky (from c1); view 0 = low behind Jake looking up the blade at the Titan, view 1 = wide
    side from a rooftop (the whole street, the Titan, the blade taller than it), view 2 = close on Jake's glowing face"""
    def f(T_, u, d):
        PI.TIME[0] = T_; b = B(); c = R(c1, t0 + .2); k = .02 + .98 * eo((T_ - c) / 1.4) if T_ > c else 0.
        PI.titan(b, IT, 0., 3.0, arms=FIST, head=(0., .25), lean=-.1 * k, t=T_)
        o, tip = jake_blade(b, T_, k=k)
        if T_ > c: PI.snow_burst(b, (IH[0], .2, IH[2] - 1.5), T_, c, 1.2, n=24, r=5., rise=2.)
        if view == 0: cam = dict(eye=lerp((IH[0] + 1.2, 1.0, IH[2] + 3.2), (IH[0] + 1.0, 1.0, IH[2] + 2.8), ease(u / d)), tgt=(IH[0] - .6, 9., IH[2] - 6), fov=68)
        elif view == 1: cam = dict(eye=lerp((24., 14., IH[2] + 10), (22., 13., IH[2] + 8), ease(u / d)), tgt=(0, 16., IH[2] - 4), fov=66)
        else:
            hp = pt(o['head']); cam = dict(eye=lerp((hp[0] + .9, hp[1] - .1, hp[2] - 2.2), (hp[0] + .8, hp[1] - .1, hp[2] - 1.9), ease(u / d)), tgt=(hp[0], hp[1] + .2, hp[2]), fov=54)
        return dict(dyn=b, cam=cam, env=tenv([(pt(o['root'], (0, 2, -1)), 14., acol(1.4 * max(k, .2)))], amb=.95), tone='pop', bloom=.55, flash=c, shake=(c, 1.0, 12))
    return f
@beat
def one_swing(t0, cue=None):
    """'One swing...' wide side: Jake brings the giant blade down in one arc on the cue; it slices through the Titan's raised fist and
    body in a flash of white light"""
    def f(T_, u, d):
        PI.TIME[0] = T_; b = B(); c = R(cue, t0 + .5); k = ease((T_ - c + .25) / .3)
        PI.titan(b, IT, 0., 3.0, arms=FIST, head=(0., .25), t=T_, eye_k=1. - .6 * float(T_ > c))
        o, tip = jake_blade(b, T_, pitch=1.35 * k)
        if T_ > c: P.burst(b, (0, 9, IT[2] + 1), T_, c, '#FFFFFF', n=30, r=6.); P.burst(b, (0, 9, IT[2] + 1), T_, c + .05, PI.AUR, n=26, r=7.)
        cam = dict(eye=lerp((-9.5, 15., IH[2] + 6.), (-9., 15.5, IH[2] + 5.), ease(u / d)), tgt=(0, 9., IH[2] - 6), fov=66)
        return dict(dyn=b, cam=cam, env=tenv([(pt(o['root'], (0, 2, -1)), 14., acol(1.4))], amb=.95), tone='pop', bloom=.55, flash=c, shake=(c, .8, 16), lines=(c - .25, c + .3))
    return f
@beat
def titan_crumble(t0, cue=None):
    """'...and the Titan crumbled into snow.' low over Jake's shoulder: the Titan's eyes go dark, it cracks and falls apart into ice chunks and
    a huge snow cloud; the blade fades back into his fist"""
    def f(T_, u, d):
        PI.TIME[0] = T_; b = B(); c = R(cue, t0 + .3); cr = clamp((T_ - c) / 1.4)
        PI.titan(b, IT, 0., 3.0, arms=FIST, head=(0., .25), eye_k=0., crumble=max(.001, cr) if T_ > c else 0., t=T_)
        o, tip = jake_blade(b, T_, pitch=1.35, k=1. - ease((T_ - t0) / max(.4, d * .7)), expr='angry')
        if T_ > c: PI.snow_burst(b, (IT[0], 1, IT[2] - 1), T_, c + .3, 2.5, n=30, r=12., rise=3.)
        cam = dict(eye=lerp((IH[0] - 1.4, 1.9, IH[2] + 3.0), (IH[0] - 1.2, 2.0, IH[2] + 2.6), ease(u / d)), tgt=(0, 6.5, IT[2]), fov=62)
        return dict(dyn=b, cam=cam, env=tenv([(pt(o['root'], (0, 2, -1)), 8., acol(.8))]), tone='pop', bloom=.45, shake=(c, 1.2, 9))
    return f
@beat
def emma_gasp2(t0, text='', dur=2.6):
    """Emma beside Jake in the settling snow, staring at him, her bubble; his icicle still glowing"""
    def f(T_, u, d):
        PI.TIME[0] = T_; b = B(); jp = IH; ep = (IH[0] + 1.1, 0, IH[2] + .9)
        jo = jake(b, jp, math.pi - .5, glow=.8, expr='happy', blink=blink(T_))
        eo_ = emma(b, ep, to_yaw(ep, jp), expr='shock', mouth=talk(T_, t0 + .1, t0 + dur), blink=0.)
        for i in range(14): b.add((-4 + i * .6, 6 - ((T_ * .8 + i * .37) % 1.) * 6, IH[2] - 2 - (i % 4) * 1.2), (.12, .12, .12), '#FFFFFF', mesh=SPH, fog=.3)
        hp = pt(eo_['head']); cam = dict(eye=lerp((hp[0] + 1.5, hp[1] - .1, hp[2] - 4.0), (hp[0] + 1.3, hp[1] - .1, hp[2] - 3.6), ease(u / d)), tgt=lerp(hp, pt(jo['head']), .5), fov=56)
        return dict(dyn=b, cam=cam, env=CFG['day'], tone='pop', bloom=.35, nocap=True, bubbles=[(text, t0 + .12, t0 + dur + .05, head_top(eo_, .5), 'r')])
    return f
@beat
def blade_flip(t0, cue=None):
    """THE SIGNATURE SHOT: Jake in the middle of the street facing the lens, the glowing icicle held up, green aurora motes swirling; the crowd
    frozen behind; his red 'BLADE 0' shakes, smashes and flips to a green 'MAX' on the cue"""
    def f(T_, u, d):
        T_now[0] = T_; PI.TIME[0] = T_; b = B(); c = R(cue, t0 + .8)
        jo = jake(b, IM, 0., glow=1., expr='angry' if T_ < c + .4 else 'happy', arms={'r': (-2.1, -.3)}, blink=0.)
        glow_eyes(b, jo, 1., PI.AUR); aura(b, jo, T_, .9, PI.AUR, .9); sparks(b, IM, T_, PI.AUR, 20, 2.0, 4.)
        emma(b, (IM[0] - 1.2, 0, IM[2] - .9), .3, expr='happy', blink=blink(T_))
        P.burst(b, head_top(jo, .8), T_, c, '#FF5A4A', n=16, r=1.4); P.burst(b, head_top(jo, .8), T_, c + .05, PI.AUR, n=20, r=2.2)
        cam = dict(eye=lerp((IM[0] - .3, 1.2, IM[2] + 3.6), (IM[0] - .25, 1.25, IM[2] + 3.1), ease(u / d)), tgt=(IM[0], 1.55, IM[2] - .4), fov=62)
        G.acrowd(b, [(x, 0, IM[2] - z) for x, z in ((-3.0, 4.0), (2.6, 3.8), (-1.2, 2.8), (1.5, 2.5), (4.2, 5.4), (-4.4, 5.8))], T_, IM, 'shock', seed=13, cam=cam)
        jit = .03 * math.sin(T_ * 70) * (T_ < c); tp = head_top(jo, 1.0); tp = (tp[0] + jit, tp[1], tp[2])
        tg = PI.btag_(cam, tp, '0', PI.ZEROH, .38 * (1 + .25 * clamp((T_ - c + .6) / .6)), 1.) if T_ < c else PI.btag_(cam, tp, 'MAX', PI.MAXH, .46 * (1 + .5 * math.exp(-(T_ - c) * 5)), pop(T_, c, .25))
        return dict(dyn=b, cam=cam, env=ienv('day', [(pt(jo['root'], (0, 1.4, .9)), 6., acol(.8))]), tone='pop', bloom=.3, flash=c,
                    shake=(c, .8, 12), lines=(c, c + .6), punch=(c, 1.1, (540, 820)), decals=kz([tg]))
    return f
@beat
def town_cheer2(t0, cue=None, view=0):
    """reverse: the whole street from behind Jake; frozen silence, then they go crazy on the cue, swords in the air, snow + green confetti
    (view=1: low among the crowd, looking back at Jake)"""
    def f(T_, u, d):
        PI.TIME[0] = T_; b = B(); c = R(cue, t0 + 1.)
        jo = jake(b, IM, math.pi, glow=1., expr='happy', arms={'r': (-2.6, -.4)} if T_ > c else None, blink=blink(T_))
        sp = [(x, 0, IM[2] - z) for x, z in ((-3.0, 4.0), (2.6, 3.8), (-1.2, 2.8), (1.5, 2.5), (4.2, 5.4), (-4.4, 5.8), (-2.0, 7.0), (.6, 6.6), (3.0, 8.0), (-3.6, 8.6))] + ISIDE
        cam = dict(eye=lerp((IM[0] + .7, 3.4, IM[2] + 3.2), (IM[0] + .6, 3.2, IM[2] + 2.4), ease(u / d)), tgt=(0, 1.2, IM[2] - 9), fov=64)
        if view: cam = dict(eye=lerp((IM[0] + 1.6, 1.1, IM[2] - 7.5), (IM[0] + 1.4, 1.2, IM[2] - 6.6), ease(u / d)), tgt=(IM[0], 1.6, IM[2]), fov=58)
        G.acrowd(b, sp, T_, IM, 'happy' if T_ > c else 'shock', jump=1. if T_ > c else 0., seed=6, cam=cam, cull=2.5)
        if T_ > c:
            rg = np.random.default_rng(int(T_ * 8))
            for i in range(30): b.addM(T((rg.uniform(-6, 6), 7 - ((T_ - c) * 3 + i * .5) % 7, IM[2] - rg.uniform(2, 14))) @ Rm(rotZ(i + T_ * 3)) @ Sc((.1, .1, .02)), [PI.AUR, '#FFFFFF', PI.ICE][i % 3], emis=.6)
        return dict(dyn=b, cam=cam, env=CFG['day'], tone='pop', bloom=.35, flash=c, shake=(c, .5, 6), decals=kz([htag(cam, jo, ('MAX', PI.MAXH), .3, 1., .9)] if not view else []))
    return f
@beat
def viktor_drop(t0, cue=None):
    """Viktor sitting in the snow, staring; the broken hilt of his greatsword slips from his hand and drops on the cue; BLADE 99 flickers"""
    def f(T_, u, d):
        T_now[0] = T_; PI.TIME[0] = T_; b = B(); p = (2.6, .0, IM[2] - 6); c = R(cue, t0 + .6); k = clamp((T_ - c) / .3)
        o = rival(b, p, to_yaw(p, IM), sit=1., sword_k=0., expr='shock', head=(0, -.15, 0), arms={'r': (-.2, -.5)}, blink=blink(T_))
        hp = pt(o['r']); hy_ = max(.12, hp[1] - 1.0 * k * k)
        PI.sword(b, T((hp[0], hy_, hp[2])) @ Rm(rotZ(-1.3 * k)), 1.4, .2, PI.VIO, PI.VIO2, broken=1.)
        if T_ >= c + .3: PI.snow_burst(b, (hp[0], .2, hp[2]), T_, c + .3, .7, n=10, r=.8)
        hp_ = pt(o['head']); fa = to_yaw(p, IM) - .6
        cam = dict(eye=lerp((hp_[0] + math.sin(fa) * 3.8, hp_[1] + .3, hp_[2] + math.cos(fa) * 3.8), (hp_[0] + math.sin(fa) * 3.4, hp_[1] + .3, hp_[2] + math.cos(fa) * 3.4), ease(u / d)), tgt=(hp_[0], hp_[1] - .4, hp_[2]), fov=56)
        fl = 1. if (T_ - t0) < .6 else float(int(T_ * 16) % 2)
        return dict(dyn=b, cam=cam, env=CFG['day'], tone='pop', shake=(c + .3, .3, 6), decals=kz([htag(cam, o, CFG['rival_tag'], .26, fl, .85)]), sweat=(head_top(o, .1), t0 + .2))
    return f
@beat
def sven_nod(t0):
    """old Sven at the edge of the cheering crowd, a slow proud nod at Jake"""
    def f(T_, u, d):
        PI.TIME[0] = T_; b = B(); p = (-5.9, .16, IM[2] - 3); o = PI.sven(b, p, to_yaw(p, IM) + .2, chisel=False, expr='smile', head=(0, -.15 + .12 * math.sin(T_ * 3), 0), blink=blink(T_, 2))
        fy = to_yaw(p, IM) - .2; hw = (p[0], p[1] + 1.95, p[2])
        cam = dict(eye=lerp((hw[0] + math.sin(fy) * 3.6, hw[1] + .1, hw[2] + math.cos(fy) * 3.6), (hw[0] + math.sin(fy) * 3.2, hw[1] + .1, hw[2] + math.cos(fy) * 3.2), ease(u / d)), tgt=(hw[0], hw[1] - .35, hw[2]), fov=54)
        G.acrowd(b, [(-5.6, .16, IM[2] - 6.5), (-3.0, 0, IM[2] - 5.0), (-6.2, .16, IM[2] + 1)], T_, IM, 'happy', jump=.6, seed=14, cam=cam)
        return dict(dyn=b, cam=cam, env=CFG['day'], tone='pop', decals=kz([htag(cam, o, CFG.get('mentor_tag'), .3, 1., .6)]))
    return f
@beat
def hero_close3(t0):
    """'It's how deep it goes.' close on Jake smiling, the glowing icicle up by his face, aurora motes, sunset behind"""
    def f(T_, u, d):
        PI.TIME[0] = T_; b = B(); o = jake(b, IM, .4, glow=1., expr='happy', arms={'r': (-2.0, -.4)}, blink=blink(T_)); aura(b, o, T_, .5, PI.AUR, .8)
        hp = pt(o['head']); cam = dict(eye=lerp((hp[0] + 1.6, hp[1] - .15, hp[2] + 3.0), (hp[0] + 1.4, hp[1] - .15, hp[2] + 2.6), ease(u / d)), tgt=(hp[0] + .1, hp[1] - .35, hp[2]), fov=54)
        G.acrowd(b, [(x, 0, IM[2] - z) for x, z in ((-2.0, 4.0), (2.6, 4.8), (.4, 6.2))], T_, IM, 'happy', jump=.5, seed=4, cam=cam)
        return dict(dyn=b, cam=cam, env=ienv('eve', [(hp, 4., acol(.6))]), tone='eve', bloom=.35)
    return f
SJ = qp(1.2, 0., -28.5)                           # Jake at the north end of the street for the sting (looking at the glacier)
@beat
def whip_jake2(t0):
    """fast whip-in to Jake's eyes (he turns toward the glacier), dusk light on his face"""
    def f(T_, u, d):
        PI.TIME[0] = T_; b = B(); o = jake(b, SJ, math.pi, glow=.6, expr='shock', head=(0, .12, 0), blink=0.)
        e = pt(o['head'], (0, .25, .26)); k = eo(u / .3)
        cam = dict(eye=lerp((e[0] + .4, e[1] + .1, e[2] - 3.2), (e[0] - .02, e[1], e[2] - 1.8), k), tgt=e, fov=46)
        return dict(dyn=b, cam=cam, env=CFG['eve'], tone='eve', bloom=.35, lines=(t0, t0 + .3), shake=(t0 + .28, .25, 7))
    return f
@beat
def glacier_sting(t0, cue=None):
    """THE STING (rhymes frame 0: Jake + his little icicle): from behind Jake at the north end of the street at dusk, the glacier far ahead...
    across its face a hundred pairs of blue eyes snap open on the cue (staggered), held to the cut"""
    def f(T_, u, d):
        PI.TIME[0] = T_; b = B(); c = R(cue, t0 + .3); ko = eo((T_ - c) / .9)
        o = jake(b, SJ, math.pi + .1, glow=.6, expr='neutral', arms={'r': (-.6, -.2)}, blink=0.)
        ep = PI.glacier_eyes(b, T_, ko, c=(SJ[0] - 1., 0., PI.GLAC[2]), sx_=16., y0=6., y1=26.)
        cam = dict(eye=lerp((SJ[0] - .6, 2.0, SJ[2] + 2.8), (SJ[0] - .55, 1.95, SJ[2] + 2.3), ease(u / d)), tgt=(SJ[0] - .8, 10.5, SJ[2] - 20), fov=66)
        return dict(dyn=b, cam=cam, env=ienv('eve', [(ep, 80., icol(.5 * ko))] if ko > .05 else ()), tone='eve', bloom=.5, punch=(c, 1.05, (540, 640)), shake=(c, .4, 4))
    return f
XMULTI |= {'ice_hook', 'frida_bread', 'viktor_low', 'iceberg_split', 'icicle_gift', 'drip_mock', 'glacier_hum', 'emma_bench2', 'sven_carve', 'titan_wake', 'titan_march',
           'viktor_charge', 'swords_fail', 'titan_flee', 'titan_fist', 'hero_walk2', 'hero_front3', 'blade_rise', 'one_swing', 'titan_crumble', 'emma_gasp2', 'blade_flip',
           'town_cheer2', 'sven_nod', 'hero_close3'}
XCLOSE |= {'icicle_close', 'grip_icicle', 'whip_jake2', 'viktor_drop'}
XPLACE.update({'frida_bread': 'street', 'drip_mock': 'street', 'glacier_hum': 'street', 'emma_bench2': 'street', 'lake_train': 'lake', 'practice3': 'lake',
               'tip_reveal': 'lake', 'titan_march': 'street', 'viktor_charge': 'street', 'sword_shatter': 'street', 'swords_fail': 'street', 'titan_flee': 'street',
               'titan_fist': 'street', 'hero_walk2': 'street', 'hero_front3': 'street', 'grip_icicle': 'street', 'pull_blade': 'street', 'blade_rise': 'street',
               'one_swing': 'street', 'titan_crumble': 'street', 'emma_gasp2': 'street', 'blade_flip': 'street', 'town_cheer2': 'street', 'viktor_drop': 'street',
               'sven_nod': 'street', 'hero_close3': 'street', 'whip_jake2': 'street', 'glacier_sting': 'street'})
@beat
def alt_cam(t0, beat=None, push=.7, orbit=.5, lift=0., **kw):
    """REUSE ANY BEAT WITH A NEW CAMERA (split a long shot without new code): runs BEATS[beat](t0, **kw) and moves its camera eye toward
    the target by `push` (1 = same distance), orbits it by `orbit` radians around the target, and lifts it by `lift` m"""
    f0 = BEATS[beat](t0, **kw)
    def f(T_, u, d):
        o = f0(T_, u, d); cam = dict(o['cam']); e = cam['eye']; tg = cam['tgt']
        dx, dy, dz = e[0] - tg[0], e[1] - tg[1], e[2] - tg[2]; c_, s_ = math.cos(orbit), math.sin(orbit)
        rx, rz = dx * c_ + dz * s_, -dx * s_ + dz * c_
        cam['eye'] = (tg[0] + rx * push, tg[1] + dy * push + lift, tg[2] + rz * push); o['cam'] = cam
        o.pop('label', None); o.pop('title', None)
        return o
    return f
# =============================================================== VOLT (22 Dec 2026, 'Candle Boy', P1 the only one without it / S4 the old forgotten way is the real power)
# Neon city Voltara: ICE beats re-skinned by props_volt.py + these new beats for the place OUTSIDE THE WALL (price scene, eyes in the dark, a monster that is
# scared of the hero's small thing, night practice), a monster that EATS the city's power (kane_throw / swallow / bolts_feed / lights_out), fire down its
# throat (fire_aim / fire_struggle / lantern_fill / eater_burst / lights_home) and the sting (candle_sting). PV is bound lazily (import props_volt in the film).
class _Lazy:
    def __getattr__(s, k):
        import props_volt; return getattr(props_volt, k)
PV = _Lazy()
OX, OZ = PI.LAKE[0], PI.LAKE[2]                 # the gate (wall along x at z = OZ, outside = +z)
def opt(x, y, z): return (OX + x, y, OZ + z)
def oenv(extra=(), **kw): return dict(CFG['night'], lights=list(extra), **kw)
def olight(p, k=1.): return (p, 6. + 2 * k, (1.9 * k, 1.05 * k, .35 * k))
def wsign(cam, txt=None):
    txt = txt or CFG.get('wall_sign', 'NO VOLTS? NO WALL!'); img = PV.sign_img(txt); return (img, [opt(-2.7, 9.05, 1.96), opt(2.7, 9.05, 1.96), opt(2.7, 7.55, 1.96), opt(-2.7, 7.55, 1.96)])
def cmv(a, a2, tg, u, d, fov=56, tg2=None): return dict(eye=lerp(a, a2, ease(u / d)), tgt=lerp(tg, tg2 or tg, ease(u / d)), fov=fov)
@beat
def volt_hook(t0, title=None, out=.2, side=-16, dist=4.3, up=.5):
    """HOOK (frame 0 = the zero HAPPENING): the plaza, everybody fires lightning into the sky, Jake thrusts up his candle too... and it blows OUT at `out` s"""
    def f(T_, u, d):
        PI.SWING[0] = 1.; b = B(); sym(b, T_); sw = t0 + out; k = ease(u / .3)
        o = jake(b, JH, 0., snap=float(T_ > sw), expr='angry' if T_ < sw + .12 else 'shock', arms={'r': (-1.75 - .1 * k, -.42), 'l': (-.3, .3)}, head=(-.25 if T_ > sw + .2 else 0., .05, 0), blink=0.)
        if T_ > sw: P.burst(b, o['icicle'], T_, sw, '#C9C4DA', n=12, r=.7, size=.16)
        cam = cam_on(JH, 0., 'medium', side=side, dist=dist); cam['tgt'] = (cam['tgt'][0], cam['tgt'][1] + .45, cam['tgt'][2]); cam['eye'] = (cam['eye'][0], cam['eye'][1] + up, cam['eye'][2])
        cam = mv(cam, cam['eye'], lerp(cam['tgt'], cam['eye'], 1.1), u, min(d, 2.4))
        G.acrowd(b, HOOKR, T_, (JH[0], 1.0, JH[2] - 3), 'happy', seed=5, cam=cam, cull=2.0); PI.SWING[0] = 0.
        fl = .5 + .5 * math.sin(T_ * 40)
        L = itags(cam, [p for p in HOOKR if math.dist(p, cam['eye']) > math.dist(JH, cam['eye']) + .6], 3, .34, near=(head_top(o, .7), 640)) + [htag(cam, o, CFG['hero_tag'], .36, 1., .85)]
        return dict(dyn=b, cam=cam, env=ienv('day', [((JH[0], 4.5, JH[2] - 2), 12., (.5 + .5 * fl, 1.1 + .6 * fl, 1.5 + .6 * fl))]), tone='pop', bloom=.3, decals=kz(L), title=(title or CFG['title'], .05, 2.3, 300), shake=(sw, .2, 4))
    return f
@beat
def eater_tease(t0, view=0):
    """STAKES: view 0 = outside the wall at night the monster prowls toward the lens, the bright city behind it; view 1 = Jake sitting on a mattress out there,
    his candle in his hand, two huge red eyes right behind him"""
    def f(T_, u, d):
        b = B()
        if view == 0:
            p = opt(-3.2, 0, 13 + 2.6 * u / d); cam = cmv(opt(3.2, 1.5, 36), opt(2.6, 1.5, 33.6), opt(-2.6, 7.4, 13), u, d, 60)
            PV.gate(b, 0.); PV.titan(b, p, to_yaw(p, cam['eye']), 2.35, walk=wp(u * .7), t=T_, mouth=.25 + .5 * ease((u - .5) / .5), bow=.35, belly=4, grow=1.)
            return dict(dyn=b, cam=cam, env=oenv([(opt(2, 6, 24), 26., (.75, .6, 1.3))]), tone='pop', bloom=.35, label=(CFG.get('monster_label', 'THE NIGHT EATER'), t0 + .5, 250), shake=(t0 + .6, .8, 5))
        jp = opt(0, -.02, 6.2); PV.bedroll(b, opt(0, 0, 6.6)); o = jake(b, (jp[0], .12, jp[2]), math.pi, sit=1., expr='worried', arms={'r': (-1.2, -.35)}, head=(.1 * math.sin(T_ * 3), 0, 0), blink=0.)
        k = eo((u - .15) / .3); PV.titan(b, opt(.6, 0, 19.), math.pi, 2.3, eye_k=k, bow=.9, mouth=.1, t=T_, belly=0, grow=1.)
        cam = cmv(opt(1.5, 1.5, 1.6), opt(1.2, 1.45, 2.2), opt(0, 2.6, 8), u, d, 60)
        return dict(dyn=b, cam=cam, env=oenv([olight(o['icicle'], .8), (opt(0, 6, 9), 14., (.5, .4, .9))]), tone='pop', bloom=.35)
    return f
@beat
def kane_blast(t0, cue=None, tag99=None):
    """the rival's FIRST appearance: at the shut gate, Jake held by the shoulder; one acid-green bolt and the portcullis flies up; pill VOLT 99"""
    def f(T_, u, d):
        T_now[0] = T_; b = B(); c = R(cue, t0 + 1.); k = eo((T_ - c - .1) / .35); PV.gate(b, k, 1. if c < T_ < c + .7 else 0., T_); PV.city_glow(b)
        kp = opt(.75, 0, -1.7); jp = opt(-.75, 0, -1.9); ax = -1.75 if T_ > c - .3 else -1.2
        o = rival(b, kp, -.1, expr='happy' if T_ > c + .4 else 'angry', arms={'r': (ax - .9 * (T_ > c - .3), .38), 'l': (-1.0, .9)}, sword_k=1., blink=blink(T_)); jake(b, jp, .15, expr='worried', arms={'r': (-1.0, -.2)}, blink=blink(T_, 2))
        if c < T_ < c + .5: PV.zap(b, o['sword'], opt(0, 2.6, .4), T_, .2, PV.LIM, n=6)
        G.acrowd(b, [opt(x, 0, z) for x, z in ((-2.0, -4.4), (2.1, -4.6), (0., -5.6))], T_, jp, 'happy', laugh=.7, seed=4)
        cam = cmv(opt(1.2, 1.5, 4.6), opt(.9, 1.5, 3.5), opt(.0, 1.75, -1.6), u, d, 58)
        return dict(dyn=b, cam=cam, env=oenv([(opt(0, 2.6, 1.2), 9., CFG.get('gate_fill', (1.5, 1.4, 1.9))), (opt(.4, 2.4, .8), 7., CFG.get('gate_light', (.7, 1.7, .3)) if T_ > c else (.1, .1, .1))]), tone='pop', bloom=.3, label=(CFG['rival_name'], t0 + .05, 250),
                    decals=kz([htag(cam, o, CFG['rival_tag'], .4, pop(T_, R(tag99, t0 + .5) - .05, .3), .72)]), flash=c, shake=(c, .4, 10), punch=(c, 1.07, (540, 900)))
    return f
@beat
def kane_shove(t0, cue=None):
    """he shoves Jake out through the gate: Jake flies, tumbles and lands on his backside in the dirt outside (the price)"""
    def f(T_, u, d):
        T_now[0] = T_; b = B(); c = R(cue, t0 + .1); k = eo((T_ - c) / .55); PV.gate(b, 1.); PV.city_glow(b)
        kp = opt(.2, 0, .7); o = rival(b, kp, 0., expr='angry' if T_ < c + .5 else 'happy', arms={'r': (-1.5, .1), 'l': (-1.5, .1)}, sword_k=0., lean=.2 * (T_ > c))
        z = 1.7 + 3.6 * k; jo = jake(b, opt(0, .5 * math.sin(math.pi * k), z), .2, sit=1. if k > .9 else 0., lean=-.5 * math.sin(math.pi * k), expr='shock', arms={'r': (-1.9, -.6), 'l': (-2.2, .7)}, blink=0.)
        if k > .9: PI.snow_burst(b, opt(0, .1, z), T_, c + .45, .8, n=14, r=1.2)
        G.acrowd(b, [opt(x, 0, z_) for x, z_ in ((-1.7, -2.4), (1.9, -2.8))], T_, opt(0, 1, 4), 'happy', laugh=.8, seed=9)
        cam = cmv(opt(8.8, 2.0, 7.6), opt(8.2, 1.9, 7.6), opt(0, 1.6, 3.5), u, d, 58)
        return dict(dyn=b, cam=cam, env=oenv([(opt(0, 3, 2.), 9., (1.0, .9, 1.4)), olight(jo['icicle'], .6)]), tone='pop', bloom=.3, shake=(c, .3, 9), lines=(c, c + .35),
                    decals=kz([htag(cam, jo, CFG['hero_tag'], .34, 1., .75)]))
    return f
@beat
def kane_say(t0, text='', dur=4.):
    """the rival in the open gateway, bolt on his shoulder, looking down at Jake: his taunt in a bubble"""
    def f(T_, u, d):
        T_now[0] = T_; b = B(); PV.gate(b, 1.); PV.city_glow(b); kp = opt(.1, 0, .8)
        o = rival(b, kp, .12, expr='happy', arms={'r': (-1.0, .5), 'l': (-.3 - .6 * abs(math.sin(T_ * 4)), .3)}, head=(0, .12, .06 * math.sin(T_ * 5)), mouth=talk(T_, t0 + .1, t0 + dur), blink=blink(T_))
        G.acrowd(b, [opt(x, 0, z_) for x, z_ in ((-1.6, -1.6), (1.9, -1.8), (-.6, -3.))], T_, opt(0, 1, 5), 'happy', laugh=.9, seed=9)
        jake(b, opt(-.75, 0, 3.6), math.pi - .1, sit=1., expr='sad', head=(0, -.2, 0), blink=0.)
        cam = cmv(opt(1.1, 1.75, 5.4), opt(.95, 1.75, 4.9), opt(-.05, 1.6, .8), u, d, 54)
        return dict(dyn=b, cam=cam, env=oenv([(opt(.5, 3, 3.), 8., (1.1, 1.0, 1.4))]), tone='pop', bloom=.25, nocap=True, bubbles=[(text, t0 + .12, t0 + dur + .05, head_top(o, .55), 'r')])
    return f
@beat
def gate_slam(t0, cue=None, label=None):
    """from behind Jake on the ground: the portcullis SLAMS down in front of him on the cue, the bright city shut away"""
    def f(T_, u, d):
        b = B(); c = R(cue, t0 + .3); k = 1 - clamp((T_ - c + .12) / .12) ** 2; PV.gate(b, k); PV.city_glow(b); jp = opt(-.1, 0, 4.8)
        o = jake(b, jp, math.pi, sit=1., expr='shock', arms={'r': (-1.2, -.4), 'l': (-1.5 if T_ > c else -.4, .2)}, blink=0.)
        if T_ > c: PI.snow_burst(b, opt(0, .1, .8), T_, c, 1.1, n=18, r=2.6)
        G.acrowd(b, [opt(x, 0, z_) for x, z_ in ((-1.5, -1.6), (.4, -2.0), (1.8, -1.7))], T_, jp, 'happy', seed=9)
        cam = cmv(opt(2.0, 1.7, 11.2), opt(1.7, 1.6, 10.4), opt(-.1, 4.2, 0), u, d, 60); out = dict(dyn=b, cam=cam, env=oenv([(opt(0, 3, 2.4), 10., (.9, .8, 1.4)), olight(o['icicle'], .6)]), tone='pop', bloom=.3, shake=(c, .4, 13), decals=[] if label else [wsign(cam)])
        if label: out['label'] = (label, t0 + .03)
        return out
    return f
@beat
def wall_watch(t0, react='neutral', laugh=0.):
    """low angle up at the top of the wall: the whole city leaning over to look down at him, bolts and pills glowing, Jake's head small at the bottom"""
    def f(T_, u, d):
        b = B(); PV.gate(b, 0.); PV.city_glow(b); sp = [opt(x, y, .35) for x, y in ((-8.4, 8.6), (-6.9, 8.6), (-5.4, 8.6), (-3.0, 9.3), (-1.8, 9.3), (-.6, 9.3), (.6, 9.3), (1.8, 9.3), (3.0, 9.3), (5.4, 8.6), (6.9, 8.6), (8.4, 8.6))]
        jp = opt(.2, 0, 7.4); o = jake(b, jp, math.pi, expr='sad', arms={'r': (-1.1, -.3)}, head=(0, -.35, 0), blink=0.)
        cam = cmv(opt(1.5, .9, 10.9), opt(1.3, .9, 10.3), opt(.3, 6.7, 0.), u, d, 54); G.acrowd(b, sp, T_, jp, react, laugh=laugh, seed=7, cam=cam)
        return dict(dyn=b, cam=cam, env=oenv([(opt(0, 10, 4), 16., (.8, .9, 1.4)), olight(o['icicle'], .6)]), tone='pop', bloom=.3, decals=kz(itags(cam, sp[::2], 3, .5)))
    return f
OJ = (PI.LAKE[0], 0., PI.LAKE[2] + 8.)
@beat
def night_eyes(t0, view=0, cue=None):
    """HIDDEN SIGN: view 0 two red eyes open far out in the dark behind his candle | 1 closer, step by step | 2 profile: the monster's face right in front of
    the little flame | 3 close on Jake lit by the candle | 4 it flinches back from the candle, claws over its eyes"""
    def f(T_, u, d):
        b = B(); c = R(cue, t0 + .3); PV.gate(b, 0.); fl = .75 + .1 * math.sin(T_ * 17)
        if view in (0, 1):
            o = jake(b, OJ, 0., expr='shock', arms={'r': (-1.35, -.4)}, blink=0.)
            if view == 0: PV.eyes_far(b, opt(.3, 8.2, 40), 1.9, eo((T_ - c) / .25)); cam = cmv(opt(1.0, 2.0, 4.6), opt(.9, 2.0, 5.0), opt(.15, 4.2, 30), u, d, 58); L = []
            else:
                n = int(u / .55); fr_ = ease((u / .55 % 1.) * 1.6); z = 33 - 4.2 * (n + fr_); PV.titan(b, opt(.5, 0, max(15., z)), math.pi, 2.5, walk=(n + fr_) * math.pi, bow=.5, t=T_, belly=2, grow=1.); cam = cmv(opt(1.2, 1.7, 4.6), opt(1.1, 1.6, 4.9), opt(.2, 5.6, 24), u, d, 62); L = [(opt(0, 9, 14), 16., (.4, .3, .8))]
            out = dict(dyn=b, cam=cam, env=oenv([olight(o['icicle'], fl)] + L), tone='pop', bloom=.4)
            if view == 0: out['shake'] = (c, .3, 6)
            else: out['shake'] = (t0, d, 5)
            return out
        if view == 3:
            o = jake(b, OJ, 0., expr='shock', arms={'r': (-1.45, -.25)}, blink=0.); hp = pt(o['head']); cam = cmv((hp[0] - .7, hp[1] + .1, hp[2] + 3.4), (hp[0] - .5, hp[1] + .1, hp[2] + 2.9), (hp[0] + .4, hp[1] - .1, hp[2]), u, d, 56)
            return dict(dyn=b, cam=cam, env=oenv([olight(o['icicle'], 1.)]), tone='pop', bloom=.35, sweat=(head_top(o, .1), t0 + .1))
        k = ease((u - .1) / .6) if view == 4 else 0.
        o = jake(b, OJ, .1, expr='shock' if view == 2 else ('shock' if u < .5 else 'happy'), arms={'r': (-1.5, -.1)}, lean=.12 * k, blink=0.)
        PV.titan(b, opt(0, 0, 14.4 + 1.2 * k), math.pi, 1.7, bow=1.15 - .9 * k, eye_k=1. - .6 * k, arms={'l': (-.4 - 1.9 * k, .1), 'r': (-.4 - 1.9 * k, .1)}, lean=-.2 * k, t=T_, belly=3, mouth=.1 + .25 * k, grow=1.)
        cam = cmv(opt(12.0, 2.2, 10.), opt(11.2, 2.2, 10.), opt(0, 2.8, 10.8), u, d, 60) if view == 2 else cmv(opt(14.2, 2.6, 11.), opt(13.6, 2.6, 11.), opt(0, 3.4, 12.), u, d, 62)
        out = dict(dyn=b, cam=cam, env=oenv([olight(o['icicle'], 1.), (opt(5, 5, 11), 16., (.7, .55, 1.1))]), tone='pop', bloom=.35)
        if view == 4: out['shake'] = (t0 + .1, .5, 6)
        return out
    return f
@beat
def gate_visit(t0, who='emma', text=None, dur=3.5, label=None):
    """someone at the bars from the city side, Jake outside with his candle: emma = she passes hot soup through; wick = the old candle maker (text = his bubble)"""
    def f(T_, u, d):
        b = B(); PV.gate(b, 0.); PV.city_glow(b); jp = opt(-.95, 0, 1.75)
        o = jake(b, jp, math.pi - .55, expr='smile' if who == 'emma' else 'neutral', arms={'r': (-1.0, .1), 'l': (-1.3 if who == 'emma' else -.3, .1)}, blink=blink(T_))
        if who == 'emma':
            w = emma(b, opt(.35, 0, -.45), -.25, sword_=False, expr='smile', arms={'r': (-1.45, .15), 'l': (-1.45, .1)}, blink=blink(T_, 3)); PV.soup(b, opt(-.05, 1.12, .72), T_)
            cam = cmv(opt(2.5, 1.75, 4.9), opt(2.2, 1.7, 4.4), opt(-.2, 1.2, .5), u, d, 54)
        else:
            w = PI.sven(b, opt(.35, 0, -.5), -.15 if text else -.4, expr='smile', arms={'r': (-1.1, .32)}, mouth=talk(T_, t0 + .1, t0 + dur) if text else 0., blink=blink(T_, 2))
            q = pt(w['r']); b.add((q[0], q[1] + .22, q[2]), (.14, .3, .14), '#FFF1D0', mesh=CYL, emis=.1); PV.flame(b, (q[0], q[1] + .38, q[2]), .26, T_)
            cam = cmv(opt(1.5, 2.0, 4.6), opt(1.35, 2.0, 4.2), opt(.1, 1.75, -.1), u, d, 50) if text else cmv(opt(2.9, 1.9, 5.2), opt(2.6, 1.85, 4.8), opt(-.4, 1.5, .4), u, d, 56)
        out = dict(dyn=b, cam=cam, env=oenv([olight(o['icicle'], .7), (opt(1.4, 2.6, 2.2), 6., (1.1, .95, 1.1))]), tone='pop', bloom=.3)
        if text: out.update(nocap=True, bubbles=[(text, t0 + .12, t0 + dur + .05, head_top(w, .5), 'l')])
        elif label: out['label'] = (label, t0 + .08, 250)
        return out
    return f
@beat
def breath_train(t0, mode='wide', cue=None, label=None):
    """THE SPARK outside the wall: wide | tall (one breath and the flame is as tall as him) | shield (fire spins round him, the monster's claw bounces off) |
    lamps (he breathes out and the dead lamps light up one after another into the dark)"""
    def f(T_, u, d):
        b = B(); c = R(cue, t0 + .8); PV.gate(b, 0.); jp = opt(0, 0, 10); L = []; out = {}
        if mode == 'wide':
            o = jake(b, jp, .3, expr='angry', arms={'r': (-1.35 - .1 * math.sin(T_ * 3), -.3)}, blink=blink(T_)); cam = cmv(opt(4.2, 4.0, 21), opt(3.6, 3.6, 19.5), opt(-.4, 3.0, 6), u, d, 58); L = [olight(o['icicle'], 1.)]
        elif mode == 'tall':
            k = eob((T_ - c) / .5) if T_ > c else 0.; o = jake(b, jp, .25, glow=0., expr='angry' if T_ < c else 'shock', arms={'r': (-1.3, -.55)}, mouth=.5 if T_ < c else .3, lean=-.08, blink=1. if T_ < c - .1 else 0.)
            q = o['icicle']; PV.flame(b, q, .3 + 2.0 * k, T_, w=.2 + .75 * k); cam = cmv(opt(2.4, 1.5, 15.2), opt(2.1, 1.5, 14.6), opt(.35, 1.75, 10), u, d, 56); L = [olight((q[0], q[1] + .8, q[2] + .6), .7 + .9 * k)]
        elif mode == 'shield':
            k = ease((T_ - c) / .5); o = jake(b, jp, .2, expr='angry' if T_ < c + .8 else 'happy', arms={'r': (-1.6, -.2)}, blink=0.)
            for i in range(int(84 * k)):
                a = i / 84 * 6 * math.pi + T_ * 4.6; y = .05 + 2.2 * i / 84; rr = 1.75 - .25 * abs(y - 1.2)
                PV.flame(b, (jp[0] + math.sin(a) * rr, y, jp[2] + math.cos(a) * rr), .85, T_, w=.42, seed=i)
            hz = 14.6 + 1.6 * eo((T_ - c - .7) / .3); PV.titan(b, opt(1.2, 0, hz + 2.4), math.pi + .1, 1.7, bow=.7, arms={'r': (-1.35 - .5 * ease((T_ - c - .7) / .2), .0)}, eye_k=1. - .5 * (T_ > c + .8), t=T_, belly=3, grow=1.)
            if T_ > c + .7: P.burst(b, opt(.4, 2.2, 12.2), T_, c + .7, PV.FLM, n=16, r=1.8)
            cam = cmv(opt(-7.8, 2.2, 6.6), opt(-7.2, 2.1, 6.8), opt(.4, 2.7, 12.4), u, d, 60); L = [olight(opt(0, 1.6, 10), 1.6 * k + .4), (opt(-3, 5, 11), 14., (.5, .4, .8))]
            if T_ > c + .6: out['shake'] = (c + .7, .3, 8)
        else:
            k = clamp((T_ - c) / 1.7); o = jake(b, opt(0, 0, 9.), .12, glow=.5 * k, expr='happy' if T_ > c + .4 else 'neutral', arms={'r': (-1.35, -.3)}, blink=0.); L = PV.olamps(b, T_, k)
            for i in range(14):
                v = (T_ - c) * 1.2 - i * .02; 
                if 0 < v < 1: b.add(opt(1.2 * math.sin(i * 2.1), 1.7 + .8 * math.sin(i), 10 + v * 28), (.16, .16, .16), PV.FLM2, mesh=SPH, emis=1., fog=.05)
            cam = cmv(opt(1.3, 2.5, 4.9), opt(1.15, 2.7, 4.3), opt(0, 2.6, 24), u, d, 60)
        out.update(dyn=b, cam=cam, env=oenv(L[:9]), tone='pop', bloom=.35)
        if label: out['label'] = (label, t0 + .03)
        return out
    return f
@beat
def eater_hungry(t0):
    """low front: the monster rears up outside the wall, eyes blazing, mouth opening wide, drool; it looks at the city"""
    def f(T_, u, d):
        b = B(); k = ease(u / .8); PV.gate(b, 0.); o = PV.titan(b, opt(0, 0, 25), math.pi, 3.0, bow=.7 - .5 * k, mouth=.15 + .8 * k, arms={'l': (-.4 - .7 * k, .5), 'r': (-.4 - .7 * k, .5)}, t=T_, belly=3, grow=1.)
        for i in range(5): q = o['mouth']; v = (T_ * .9 + i * .2) % 1.; b.add((q[0] + (i - 2) * .5, q[1] - 1.2 - 3.5 * v * v, q[2]), (.12, .4, .12), '#C9F6FF', mesh=SPH, emis=.4)
        cam = cmv(opt(3.2, 3.4, 10.), opt(2.8, 3.6, 11.4), opt(0, 9.4, 25), u, d, 62)
        return dict(dyn=b, cam=cam, env=oenv([(opt(1, 7, 14), 24., (.95, .75, 1.6))]), tone='pop', bloom=.35, shake=(t0, d, 6))
    return f
@beat
def over_wall(t0, cue=None):
    """from the plaza looking north: the monster steps over the city wall like a kerb (one foot lands inside on the cue); people scream and run at the lens"""
    def f(T_, u, d):
        b = B(); c = R(cue, t0 + .9); k = ease((T_ - t0 - .1) / max(.3, c - t0)); z = -66 + 15 * k; gp = qp(0, 2.6 * math.sin(math.pi * k), z)
        PV.titan(b, gp, 0., 3.4, walk=-1.4 + 3.4 * k, mouth=.4, bow=.25, t=T_, belly=3, grow=1.)
        if T_ > c: PI.snow_burst(b, qp(1.5, .2, -46), T_, c, 2., n=22, r=6., rise=3.)
        cam = cmv(qp(2.2, 1.7, -25.5), qp(2.0, 1.7, -27), qp(0, 8.6, -56), u, d, 62); G.acrowd(b, [qp(x, 0, zz + 4.5 * u) for x, zz in ((-3.6, -34), (3.6, -35.5), (-1.4, -38), (1.2, -40), (-5., -40))], T_, qp(0, 1, 0), 'shock', scared=1., jump=.5, seed=6, cam=cam, cull=2.6)
        return dict(dyn=b, cam=cam, env=tenv(), tone='pop', bloom=.35, shake=(c, .6, 15), flash=c)
    return f
def eater(b, T_, **k): return PV.titan(b, IT, 0., 3.0, t=T_, **k)
@beat
def kane_throw(t0, cue=None):
    """low behind Kane in the street: he hurls his biggest bolt, a thick acid-green zap straight at the monster's face"""
    def f(T_, u, d):
        T_now[0] = T_; b = B(); c = R(cue, t0 + .8); e = eater(b, T_, mouth=.15 + .85 * ease((T_ - c - .1) / .3)); p = (.9, 0, IT[2] + 14.); ax = -2.9 + 1.4 * ease((T_ - c + .1) / .12)
        o = rival(b, p, math.pi, expr='angry', arms={'r': (ax, -.1), 'l': (-1.2, .3)}, lean=.15, sword_k=float(T_ < c), mouth=.6, blink=0.)
        if T_ > c: PV.zap(b, pt(o['r']), e['mouth'], T_, .34, PV.LIM, n=9, amp=.4, forks=4)
        cam = cmv((p[0] + 1.9, 1.1, p[2] + 4.4), (p[0] + 1.7, 1.15, p[2] + 3.8), (.2, 6.2, IT[2]), u, d, 64)
        return dict(dyn=b, cam=cam, env=tenv([((0, 9, IT[2] + 7), 24., (.8, 1.8, .4) if T_ > c else (.5, .4, .9))]), tone='pop', bloom=.4, flash=c, shake=(c, .6, 12), lines=(c, c + .3))
    return f
@beat
def swallow(t0, cue=None):
    """on its face: the bolt pours into the wide-open mouth; on the cue it SNAPS shut, gulps, the light slides down into its glowing belly"""
    def f(T_, u, d):
        b = B(); c = R(cue, t0 + 1.2); sh = eo((T_ - c) / .12); m = 1. - .97 * sh if T_ > c else min(1., .5 + u); gu = .12 * math.sin(clamp((T_ - c - .1) / .5) * math.pi)
        e = eater(b, T_, mouth=m, head=(0, .12 - .3 * sh))
        if T_ < c: PV.zap(b, (5., 3., IT[2] + 15), e['mouth'], T_, .4, PV.LIM, n=9, forks=4)
        else:
            k = clamp((T_ - c - .1) / .6); q = lerp(e['mouth'], e['belly'], k); b.add((q[0], q[1], q[2] + .9 * math.sin(math.pi * k) + .5), (1.5 + gu, 1.3, .8), PV.LIM, mesh=SPH, emis=.9, fog=0.)
        cam = cmv((3.4, 6.4, IT[2] + 15.5), (3.0, 6.8, IT[2] + 14), (0, 9.6, IT[2] + 2), u, d, 58)
        return dict(dyn=b, cam=cam, env=tenv([((2, 9, IT[2] + 9), 22., (.9, 1.5, .6))]), tone='pop', bloom=.4, shake=(c, .35, 14), punch=(c, 1.1, (540, 800)))
    return f
@beat
def kane_shock(t0):
    """close on Kane, empty-handed, jaw dropped, the monster's huge belly glowing acid green behind him"""
    def f(T_, u, d):
        T_now[0] = T_; b = B(); p = (.9, 0, IT[2] + 12.); o = rival(b, p, .25, expr='shock', sword_k=0., arms={'l': (-.5, .3), 'r': (-1.2, .0)}, mouth=.7, blink=0.); eater(b, T_, mouth=.05)
        hp = pt(o['head']); cam = cmv((hp[0] + 1.6, hp[1] - .3, hp[2] + 3.6), (hp[0] + 1.4, hp[1] - .3, hp[2] + 3.1), (hp[0] - .35, hp[1] + .25, hp[2]), u, d, 56)
        return dict(dyn=b, cam=cam, env=tenv([((hp[0] + 1, hp[1] + .6, hp[2] + 2), 6., (1.1, 1.0, 1.2))]), tone='pop', bloom=.3, sweat=(head_top(o, .1), t0 + .1))
    return f
@beat
def eater_grin(t0):
    """it pats its glowing belly and grins right into the lens (its favourite food)"""
    def f(T_, u, d):
        b = B(); w = math.sin(T_ * 9); eater(b, T_, mouth=.22 + .1 * abs(w), head=(.06 * w, 0), arms={'r': (-.75 - .12 * w, -.55), 'l': (-.3, .4)})
        cam = cmv((-2.8, 3.4, IT[2] + 17), (-2.4, 3.8, IT[2] + 15), (0, 8.0, IT[2]), u, d, 60)
        return dict(dyn=b, cam=cam, env=tenv([((-1, 8, IT[2] + 10), 22., (1.0, .8, 1.4))]), tone='pop', bloom=.4)
    return f
@beat
def bolts_feed(t0):
    """the whole street throws lightning at it; every bolt bends into its mouth and it swells up bigger and bigger"""
    def f(T_, u, d):
        b = B(); e = eater(b, T_, mouth=1.); sp = [(x, 0, IT[2] + 11.5 + 1.2 * (i % 2)) for i, x in enumerate((-3.6, -2.2, -.8, .6, 2.0, 3.4))]
        for i, p in enumerate(sp):
            o = PI.person_i(b, p, math.pi, G.CLOOKS[i], sword_=False, expr='angry', arms={'r': (-2.1, -.1), 'l': (-2.1, .1)}, blink=0.)
            if (T_ * 2.2 + i * .37) % 1. < .6: PV.zap(b, pt(o['r']), e['mouth'], T_ + i, .17, PV.CY, n=7, forks=1, seed=i)
        cam = cmv((3.6, 2.0, IT[2] + 19.5), (3.2, 1.8, IT[2] + 18.5), (0, 6.6, IT[2] + 3), u, d, 64)
        return dict(dyn=b, cam=cam, env=tenv([((0, 9, IT[2] + 8), 24., (.6, 1.3, 1.7))]), tone='pop', bloom=.4, shake=(t0, d, 6))
    return f
@beat
def lights_out(t0, home=False):
    """high over the street: the neon dies block by block toward the lens, the monster's red eyes at the far end (home=True: the sparks rain down and every
    light in the city snaps back on)"""
    def f(T_, u, d):
        b = B(); cam = cmv((4.5, 17., 14), (4.0, 15.5, 10), (0, 3.5, -38), u, d, 62)
        if not home: eater(b, T_, mouth=.7)
        else: PV.spark_rain(b, (0, 14, -40), T_, t0 - .7, n=150, r=26., dur=5.); jake(b, IH, math.pi, glow=1., arms={'r': (-2.2, -.2)})
        sp = [(x, 0, z) for x, z in ((-2.5, -20), (2.2, -17), (-1.0, -13), (3.0, -24), (-3.2, -27))]; G.acrowd(b, sp, T_, IT if not home else (0, 9, -35), 'shock' if not home else 'happy', jump=float(home), seed=8, cam=cam)
        return dict(dyn=b, cam=cam, env=tenv([((0, 9, -30), 30., (1.6, 1.1, .6))] if home else ()), tone='pop', bloom=.4)
    return f
@beat
def lean_emma(t0, cue=None):
    """low behind Emma, alone in the dark street: the monster's huge head comes down right over her, mouth opening"""
    def f(T_, u, d):
        b = B(); c = R(cue, t0 + .9); eater(b, T_, mouth=.2 + .6 * ease((T_ - c + .2) / .4), arms={'l': (-.7, .5), 'r': (-.7, .5)})
        o = emma(b, IE, math.pi + .15, expr='shock', arms={'l': (-1.6, .3), 'r': (-1.6, -.3)}, sword_=False, blink=0.)
        cam = cmv((IE[0] + 1.7, .9, IE[2] + 4.6), (IE[0] + 1.5, .9, IE[2] + 4.0), (IE[0] - .5, 4.5, IE[2] - 5), u, d, 66)
        return dict(dyn=b, cam=cam, env=tenv([((IE[0] + 1, 3, IE[2] + 2.5), 9., (.9, .8, 1.3))]), tone='pop', bloom=.35, punch=(c, 1.08, (540, 900)), shake=(c, .3, 6))
    return f
@beat
def candle_insert(t0, calm=False):
    """close on the little candle in his fist, the two red eyes glowing far behind it (calm=True: after the win, the frozen crowd behind it)"""
    def f(T_, u, d):
        b = B(); p = IM if calm else IH; yw = 0. if calm else math.pi; o = jake(b, p, yw, expr='happy' if calm else 'angry', arms={'r': (-1.4, .05)}, blink=0.); q = o['icicle']; s = -1 if calm else 1
        if calm:
            G.acrowd(b, [(x, 0, IM[2] - z) for x, z in ((-2.4, 4.4), (-.9, 3.4), (.9, 3.6), (2.3, 4.6), (0., 6.))], T_, IM, 'shock', seed=13)
            cam = cmv((q[0] + .5, q[1] + .25, q[2] + 2.3), (q[0] + .4, q[1] + .22, q[2] + 1.9), (q[0], q[1] + .05, q[2]), u, d, 50)
        else: eater(b, T_, mouth=.3); cam = cmv((q[0] - .9, q[1] - .25, q[2] + 2.9), (q[0] - .8, q[1] - .25, q[2] + 2.5), (q[0] + .1, q[1] + .6, q[2]), u, d, 56)
        for i in range(6): v = (T_ * 1.3 + i * .17) % 1.; b.add((q[0] + .12 * math.sin(i * 2 + T_ * 5), q[1] + .25 + .6 * v, q[2]), (.03, .03, .03), PV.FLM2, mesh=SPH, emis=1.)
        return dict(dyn=b, cam=cam, env=(ienv('day', [olight(q, .5)]) if calm else tenv([olight(q, 1.)])), tone='pop', bloom=.35)
    return f
@beat
def mouth_over(t0, cue=None):
    """from behind Jake, tiny: the mouth opens over him as big as a garage"""
    def f(T_, u, d):
        b = B(); c = R(cue, t0 + .4); eater(b, T_, mouth=.25 + .75 * eo((T_ - c) / .5), arms={'l': (-.9, .7), 'r': (-.9, .7)}); o = jake(b, IH, math.pi, expr='angry', arms={'r': (-1.35, -.35)}, blink=0.)
        cam = cmv((IH[0] + 1.5, 1.0, IH[2] + 5.6), (IH[0] + 1.3, 1.0, IH[2] + 4.9), (IH[0] - .1, 5.6, IH[2] - 4), u, d, 66)
        return dict(dyn=b, cam=cam, env=tenv([olight(o['icicle'], 1.2), ((0, 6, IH[2] + 1), 12., (.8, .6, 1.2))]), tone='pop', bloom=.35, shake=(c, .6, 7))
    return f
@beat
def breath_in(t0):
    """front on Jake: eyes shut, chest up, one deep breath; the little flame pulls toward his face and glows brighter"""
    def f(T_, u, d):
        b = B(); k = ease(u / d); o = jake(b, IH, math.pi, glow=.1 + .7 * k, expr='neutral' if u < d - .3 else 'angry', arms={'r': (-1.35, -.2)}, lean=-.12 * k, blink=1. if u < d - .25 else 0., mouth=.35); hp = pt(o['head'])
        for i in range(16): v = (T_ * 1.4 + i / 16) % 1.; a = i * 2.4; r = 1.8 * (1 - v); b.add((hp[0] + math.cos(a) * r, hp[1] - .1 + math.sin(a) * r, hp[2] - .9 * (1 - v) - .3), (.05, .05, .05), PV.FLM2, mesh=SPH, emis=1.)
        cam = cmv((hp[0] - 1.1, hp[1] - .1, hp[2] - 3.7), (hp[0] - .8, hp[1] - .1, hp[2] - 2.9), (hp[0] - .05, hp[1] - .1, hp[2]), u, d, 52)
        return dict(dyn=b, cam=cam, env=tenv([olight(o['icicle'], .7 + k)]), tone='pop', bloom=.4)
    return f
def jake_fire(b, T_, aim=1., k=1., expr='angry', w=2.5):
    o = jake(b, IH, math.pi, glow=1., expr=expr, arms={'r': (-2.7 + .9 * aim, -.05)}, mouth=.5, blink=0.); glow_eyes(b, o, 1., PV.FLM); return o, o['icicle']
@beat
def fire_aim(t0, cue=None):
    """side: he swings the hundred-metre fire down out of the sky and drives it straight into the monster's open mouth on the cue"""
    def f(T_, u, d):
        b = B(); c = R(cue, t0 + .5); a = ease((T_ - t0) / max(.2, c - t0)); e = eater(b, T_, mouth=1., arms={'l': (-1.0 - .8 * (T_ > c), .7), 'r': (-1.0 - .8 * (T_ > c), .7)}); o, q = jake_fire(b, T_, a)
        up = (IH[0], 55., IH[2] + 4); tg = lerp(up, e['mouth'], a); PV.fire_col(b, q, tg, T_, 2.4 - .5 * a)
        if T_ > c: P.burst(b, e['mouth'], T_, c, PV.FLM2, n=26, r=4., size=.5)
        cam = cmv((9.6, 4.6, IH[2] + 6.5), (9.3, 4.8, IH[2] + 5.5), (-.4, 6.2, IH[2] - 2.5), u, d, 64)
        return dict(dyn=b, cam=cam, env=tenv([(pt(o['root'], (0, 3, -1)), 18., acol(1.6))], amb=.95), tone='pop', bloom=.4, flash=c, shake=(c, d, 13))
    return f
@beat
def fire_struggle(t0, view=0):
    """view 0 = its face: it tries to swallow, eyes bulging, fire spilling round its teeth; view 1 = Jake front, breathing out, hair lit gold, fire roaring up from his candle"""
    def f(T_, u, d):
        b = B(); m = .75 + .25 * math.sin(T_ * 16); e = eater(b, T_, mouth=m, lit=.12 + .12 * u / d, eye_k=1.25, head=(.12 * math.sin(T_ * 14), 0), arms={'l': (-1.9, .5), 'r': (-1.9, .5)}); o, q = jake_fire(b, T_, 1.); PV.fire_col(b, q, e['mouth'], T_, 2.0)
        if view == 0: cam = cmv((6.4, 5.4, IT[2] + 17.5), (5.8, 5.8, IT[2] + 16), (0, 9.4, IT[2] + 3), u, d, 60)
        else: hp = pt(o['head']); cam = cmv((hp[0] - 2.0, hp[1] - .3, hp[2] - 3.6), (hp[0] - 1.8, hp[1] - .3, hp[2] - 3.1), (hp[0] + .1, hp[1] + .5, hp[2]), u, d, 60)
        return dict(dyn=b, cam=cam, env=tenv([((q[0] + .5, q[1] + 1.4, q[2] + (-1.5 if view else 1.5)), 14., acol(1.4))], amb=.95), tone='pop', bloom=.4, shake=(t0, d, 9))
    return f
@beat
def lantern_fill(t0, cue=None):
    """wide front: it lights up from the inside like a paper lantern, brighter and brighter, fire out of every crack"""
    def f(T_, u, d):
        b = B(); k = ease(u / (d * .85)); eater(b, T_, mouth=1., lit=.25 + .75 * k, arms={'l': (-1.4 - k, .9), 'r': (-1.4 - k, .9)}, head=(.1 * math.sin(T_ * 20), -.3 * k)); o, q = jake_fire(b, T_, 1.)
        cam = cmv((2.6, 1.6, IH[2] + 11), (2.2, 1.6, IH[2] + 9.6), (0, 7.2, IT[2] + 2), u, d, 64)
        return dict(dyn=b, cam=cam, env=tenv([((0, 8, IT[2] + 8), 34., acol(.6 + 1.4 * k))], amb=.95), tone='pop', bloom=.35 + .15 * k, shake=(t0, d, 6 + 5 * k))
    return f
@beat
def eater_burst(t0, cue=None):
    """...and it bursts into a million coloured sparks over the street (flash, shock ring), Jake small in front of it"""
    def f(T_, u, d):
        b = B(); c = R(cue, t0 + .15); o, q = jake_fire(b, T_, .8, expr='shock' if T_ > c else 'angry')
        if T_ < c: eater(b, T_, mouth=1., lit=1., arms={'l': (-2.4, .9), 'r': (-2.4, .9)})
        else:
            PV.spark_rain(b, (0, 9, IT[2] + 1), T_, c, n=190, r=17., dur=5.); v = T_ - c
            if v < .7: rr = 34 * eo(v / .7); b.add((0, 6, IT[2]), (rr, .25, rr), PV.FLM2, mesh=CYL, emis=.9 * (1 - v / .7), fog=0.) if v < .25 else None
        cam = cmv((1.9, 1.3, IH[2] + 7.4), (1.8, 1.4, IH[2] + 8.6), (0, 7.4, IT[2]), u, d, 66)
        return dict(dyn=b, cam=cam, env=tenv([((0, 9, IT[2] + 3), 36., acol(1.7))], amb=.95), tone='pop', bloom=.45, flash=c, shake=(c, .9, 18), punch=(c, 1.1, (540, 800)))
    return f
@beat
def kane_fizzle(t0, cue=None):
    """Kane tries to throw a bolt: one arm out... pfff, a grey puff and two sparks; the people beside him snort"""
    def f(T_, u, d):
        T_now[0] = T_; b = B(); p = (1.0, 0, IM[2] - 5.6); c = R(cue, t0 + .9); fa = to_yaw(p, IM); ax = -2.8 + 1.4 * ease((T_ - c + .6) / .15)
        o = CFG['rival'](b, p, fa, sword_k=1., broken=1., expr='angry' if T_ < c else 'shock', arms={'r': (ax, -.1)}, blink=0.); q = pt(o['r'])
        if T_ > c:
            for k in range(7): v = clamp((T_ - c) * .9 - k * .05); b.add((q[0] + .2 * math.sin(k * 2), q[1] + v * 1.1, q[2] + .1 * math.cos(k * 3)), (.12 + .3 * v,) * 3, '#B9B4C8', mesh=SPH, fog=.1) if 0 < v < 1 else None
        G.acrowd(b, [(p[0] + 1.5, 0, p[2] - .9), (p[0] - 1.5, 0, p[2] - 1.1), (p[0] + .3, 0, p[2] - 2.2)], T_, p, 'happy' if T_ > c else 'neutral', laugh=float(T_ > c), seed=3)
        hp = pt(o['head']); a = fa - .35; cam = cmv((hp[0] + math.sin(a) * 4.8, hp[1] + .1, hp[2] + math.cos(a) * 4.8), (hp[0] + math.sin(a) * 4.3, hp[1] + .1, hp[2] + math.cos(a) * 4.3), (hp[0], hp[1] - .45, hp[2]), u, d, 54)
        return dict(dyn=b, cam=cam, env=CFG['day'], tone='pop', bloom=.25, sweat=(head_top(o, .1), c + .2))
    return f
@beat
def candle_sting(t0, view=0, cue=None):
    """THE STING (rhymes frame 0: Jake + his candle): on top of the wall at night. view 0 = from behind him, only darkness out there; view 1 = whip-in to his
    eyes as an orange light hits his face; view 2 = from behind him: far out a mountain-sized thing has lit a candle back, its golden eyes on him"""
    def f(T_, u, d):
        b = B(); jp = opt(0, 9.3, .5); c = R(cue, t0 + .1); k = {0: 0., 1: 1., 2: eo((T_ - c) / .55)}[view]; PV.gate(b, 0.)
        o = jake(b, jp, 0., expr='shock' if view else 'neutral', arms={'r': (-1.3, -.4)}, glow=.2, blink=0.); PV.candle_giant(b, opt(-1.5, 0, 92), T_, k)
        if view == 1: e = pt(o['head'], (0, .25, .26)); q = eo(u / .28); cam = dict(eye=lerp((e[0] + .3, e[1] + .1, e[2] + 4.4), (e[0] - .1, e[1], e[2] + 2.5), q), tgt=(e[0] + .28, e[1] - .05, e[2]), fov=48); return dict(dyn=b, cam=cam, env=oenv([((e[0], e[1] + .5, e[2] + 2.5), 7., (2.2, 1.2, .4))], shc=opt(0, 9, 0)), tone='pop', bloom=.35, lines=(t0, t0 + .3), shake=(t0 + .25, .25, 7))
        cam = cmv(opt(1.3, 11.6, -4.4), opt(1.2, 11.5, -3.9), opt(-.8, 15.4, 60), u, d, 60)
        out = dict(dyn=b, cam=cam, env=oenv([olight(o['icicle'], .6), (opt(-1.5, 26, 76), 90., (2.4 * k, 1.3 * k, .45 * k)), (opt(0, 12, -3), 7., (.7, .6, 1.0))]), tone='pop', bloom=.35)
        if view == 2: out.update(shake=(c, .5, 6), punch=(c, 1.05, (540, 700)))
        return out
    return f
@beat
def crowd_wait(t0):
    """the crowd in front of the dais leaning in, mouths open, waiting for the boom; Jake's back at the tower"""
    def f(T_, u, d):
        b = B(); sym(b, T_, glow=.6); jake(b, (JT[0], JT[1], JT[2]), math.pi, expr='angry', arms={'r': (-1.5, -.1), 'l': (-1.5, .1)}, lean=.12)
        cam = cmv(qp(2.3, 2.3, 1.6), qp(2.1, 2.2, 2.0), qp(-.3, 1.3, 9), u, d, 60)
        crowd_all(b, T_, cam, 'neutral', look=JT, stands=False); G.acrowd(b, [qp(x, 0, z) for x, z in ((-1.5, 5.8), (-.4, 6.3), (.7, 5.9), (1.7, 6.4), (-2.6, 6.8), (2.8, 7.0))], T_, JT, 'worried', seed=8, cam=cam, cull=1.5)
        return dict(dyn=b, cam=cam, env=CFG['day'], tone='pop', bloom=.25)
    return f
XMULTI |= {'volt_hook', 'crowd_wait', 'kane_blast', 'kane_shove', 'kane_say', 'gate_slam', 'wall_watch', 'gate_visit', 'over_wall', 'bolts_feed', 'lights_out', 'mouth_over', 'kane_fizzle', 'kane_throw', 'night_eyes', 'eater_burst', 'fire_aim', 'lantern_fill', 'kane_shock', 'lean_emma'}
XCLOSE |= {'candle_insert', 'breath_in', 'kane_shock'}
XPLACE.update({k: 'outside' for k in ('eater_tease', 'kane_blast', 'kane_shove', 'kane_say', 'gate_slam', 'wall_watch', 'night_eyes', 'gate_visit', 'breath_train', 'eater_hungry', 'candle_sting')})
XPLACE.update({k: 'street' for k in ('kane_throw', 'swallow', 'kane_shock', 'eater_grin', 'bolts_feed', 'lights_out', 'lean_emma', 'candle_insert', 'mouth_over', 'breath_in', 'fire_aim', 'fire_struggle', 'lantern_fill', 'eater_burst', 'kane_fizzle')})

# =============================================================== SKY (23 Dec 2026, 'Feather Boy', P3 the useless power / S5 too big to measure)
# Skyhold, a city on floating islands: the ICE + VOLT beats re-skinned by props_sky.py (hammers, feather, the Edge outside the wall, the Cloud Titan, a 60 m
# feather). New beats: feather_float (HIDDEN SIGN: he lets go, it floats, pebbles rise) and hook_rhyme (E7 LOOP ENDING: the frame-0 framing again, now glowing).
@beat
def feather_float(t0, view=0, cue=None):
    """HIDDEN SIGN outside the wall at night: view 0 = medium on Jake, he opens his hand on the cue and the feather does NOT fall, it floats up out of his palm
    and hangs there glowing; view 1 = low wide: the pebbles all around his feet lift off the ground and float up with it"""
    def f(T_, u, d):
        b = B(); c = R(cue, t0 + .35); PV.gate(b, 0.); k = eo((T_ - c) / .9) if T_ > c else 0.
        o = jake(b, OJ, .25, icicle_=False, expr='shock' if T_ > c + .2 else 'neutral', arms={'r': (-1.15, -.3)}, blink=0.)
        hp = pt(o['r']); fp = (hp[0], hp[1] + .08 + .75 * k + .05 * math.sin(T_ * 2.2), hp[2] + .15)
        PI.icicle(b, T(fp) @ Rm(rotZ(.3 * math.sin(T_ * 1.7))), .35 + .4 * k)
        rg = np.random.default_rng(3); L = [olight(fp, .4 + .5 * k)]
        for i in range(26):
            a = rg.uniform(0, 6.28); r = rg.uniform(.6, 3.2); s = rg.uniform(.06, .16); kk = clamp((T_ - c - .15 - r * .12) / .7) if view else clamp((T_ - c - .5) / .8) * (r < 1.6)
            y = s * .5 + kk * (.4 + 1.3 * rg.random()) + .05 * math.sin(T_ * 2 + i) * kk
            b.addM(T((OJ[0] + math.cos(a) * r, y, OJ[2] + math.sin(a) * r)) @ Rm(rotY(i + T_ * .4 * kk)) @ Sc((s * 1.3, s, s)), '#8E8A82', mesh=RBOX)
            if kk > .2 and i % 3 == 0: b.add((OJ[0] + math.cos(a) * r, y - s * .6, OJ[2] + math.sin(a) * r), (s, .02, s), PV.FLM, mesh=CYL, emis=.8, fog=.1)
        if view == 0: hd = pt(o['head']); cam = cmv((hd[0] + 1.3, hd[1] - .2, hd[2] + 3.2), (hd[0] + 1.1, hd[1] - .15, hd[2] + 2.8), (hd[0] + .15, hd[1] - .35, hd[2]), u, d, 54)
        else: cam = cmv(opt(3.4, .9, 13.6), opt(3.0, 1.0, 12.8), opt(.1, 1.0, 8.), u, d, 58)
        return dict(dyn=b, cam=cam, env=oenv(L + [(opt(0, 6, 9), 14., (.6, .55, 1.0))]), tone='pop', bloom=.35, sweat=(head_top(o, .1), c + .3) if view == 0 else None)
    return f
@beat
def hook_rhyme(t0, out=None, side=-16, dist=4.3, up=.5):
    """E7 LOOP ENDING (the last shot = frame 0's framing, place and pose): the plaza, everybody swinging their hammers again, Jake in the middle with the
    feather thrust up exactly like frame 0... but now it glows lilac and his pill says MAX. The camera ends where volt_hook starts, so the replay joins."""
    def f(T_, u, d):
        PI.SWING[0] = 1.; b = B(); sym(b, T_)
        o = jake(b, JH, 0., glow=1., expr='happy', arms={'r': (-1.85, -.42), 'l': (-.3, .3)}, blink=blink(T_))
        aura(b, o, T_, .6, PV.FLM, .8)
        cam = cam_on(JH, 0., 'medium', side=side, dist=dist); cam['tgt'] = (cam['tgt'][0], cam['tgt'][1] + .45, cam['tgt'][2]); cam['eye'] = (cam['eye'][0], cam['eye'][1] + up, cam['eye'][2])
        cam = mv(cam, lerp(cam['tgt'], cam['eye'], 1.1), cam['eye'], u, max(.4, d - .25))
        G.acrowd(b, HOOKR, T_, (JH[0], 1.0, JH[2] - 3), 'happy', seed=5, cam=cam, cull=2.0); PI.SWING[0] = 0.
        L = itags(cam, [p for p in HOOKR if math.dist(p, cam['eye']) > math.dist(JH, cam['eye']) + .6], 3, .34, near=(head_top(o, .7), 640)) + [htag(cam, o, ('MAX', PI.MAXH), .36, 1., .85)]
        return dict(dyn=b, cam=cam, env=ienv('day', [((JH[0], 2.5, JH[2] + 1), 7., acol(.8))]), tone='pop', bloom=.3, decals=kz(L))
    return f
XMULTI |= {'hook_rhyme'}
XCLOSE |= set()
XPLACE.update({'feather_float': 'outside', 'hook_rhyme': 'plaza'})
# ------------------------------------------------------------------ SLING (25 Dec 2026, 'Slingshot Boy', kits/slingshot-boy/; props_sling.py re-skins props_sky)
SLING_TREE = (PI.LAKE[0] + 3.0, 0., PI.LAKE[2] + 34.)          # the crow's tree out in the Dark Woods
@beat
def sling_sign(t0, view=0, cue=None, hit=None):
    """HIDDEN SIGN outside the wall at night (a skill sign, not a float): view 0 = medium on Jake from the front, slingshot up, the pebble glows orange
    on `cue` and he lets fly (an orange streak flies at the lens); view 1 = far over his shoulder into the Dark Woods: a crow on a branch with an acorn
    in its beak, the orange streak arrives on `hit`, the acorn pops out in a burst of sparks, the crow jumps"""
    def f(T_, u, d):
        b = B(); c = R(cue, t0 + .4); h = R(hit, c + .6); PV.gate(b, 0.); k = eo((T_ - c) / .4) if T_ > c else 0.
        jp = OJ; o = jake(b, jp, .1, glow=.6 * k if T_ < c + .25 else 0., expr='angry' if T_ < c + .25 else 'shock', arms={'r': (-1.55, -.12), 'l': (-1.45, .25)}, blink=0.)
        pc = o['icicle']; tp = SLING_TREE; bp = (tp[0] - 1.6, 4.3, tp[2] - .4)
        b.add((tp[0], 4.5, tp[2]), (.7, 9, .7), '#2A2028', mesh=CYL); b.addM(T((tp[0] - .9, 4.2, tp[2] - .4)) @ Rm(rotZ(1.3)) @ Sc((.18, 2.2, .18)), '#2A2028', mesh=CYL)
        b.add((tp[0], 9.6, tp[2]), (5., 3.6, 5.), '#3A3450', mesh=SPH, fog=.4)
        jmp = eo((T_ - h) / .25) * (1 - eo((T_ - h - .5) / .3)) if T_ > h else 0.
        NV.bird(b, (bp[0], bp[1] + .1 + .7 * jmp, bp[2]), math.pi, '#1C1C26', 1.3, head=.3 * math.sin(T_ * 2), peck=0.)
        ac = (bp[0], bp[1] + .47, bp[2] - .28)
        if T_ < h: b.add(ac, (.12, .14, .12), '#8A5A2A', mesh=SPH); b.add((ac[0], ac[1] + .08, ac[2]), (.13, .05, .13), '#5A3A1E', mesh=SPH)
        else:
            q = clamp((T_ - h) / .9); b.add((ac[0] + 1.4 * q, ac[1] + 1.2 * q - 3.5 * q * q, ac[2] - .4 * q), (.12, .14, .12), '#8A5A2A', mesh=SPH); P.burst(b, ac, T_, h, PV.FLM, n=16, r=.9, size=.12)
        if c + .25 < T_ < h + .05:                                                 # the orange streak
            q = clamp((T_ - c - .25) / max(.1, h - c - .25)); a = np.array(pc, np.float32); e = np.array(ac, np.float32); p_ = a + (e - a) * q
            PV.seg(b, a + (e - a) * max(0., q - .12), p_, .07, PV.FLM, .9, .05); b.add(tuple(p_), (.18, .18, .18), PV.FLM2, mesh=SPH, emis=1., fog=.05)
        L = [olight(pc, .3 + .9 * k), (opt(0, 6, 9), 14., (.6, .55, 1.0))]
        if view == 0: hd = pt(o['head']); cam = cmv((hd[0] + 1.0, hd[1] - .15, hd[2] + 3.0), (hd[0] + .85, hd[1] - .1, hd[2] + 2.6), (hd[0] - .1, hd[1] - .3, hd[2]), u, d, 56)
        else:
            NV.moon(b, (bp[0] - 3., bp[1] + 3.5, bp[2] + 30.), 5.)
            cam = cmv((bp[0] + 1.5, bp[1] - .3, bp[2] - 4.4), (bp[0] + 1.2, bp[1] - .2, bp[2] - 3.7), (bp[0], bp[1] + .5, bp[2]), u, d, 50); L.append(((bp[0] + .5, bp[1] + 1.5, bp[2] - 2.5), 6., (.7, .65, 1.2)))
        return dict(dyn=b, cam=cam, env=oenv(L), tone='pop', bloom=.35, flash=h if view else None, shake=(c + .25, .2, 5) if view == 0 else (h, .25, 4))
    return f
XMULTI |= {'sling_sign'}
XPLACE.update({'sling_sign': 'outside'})
# ------------------------------------------------------------------ KAZOO (26 Dec 2026, 'Kazoo Boy', kits/kazoo-boy/; props_kazoo.py re-skins props_sling)
# Shellport harbour behind a sea wall. Needs props_kazoo imported in the film (PK below is bound lazily). New beats: buzz_sign (hidden sign + one-line training:
# a pink buzz flies from the kazoo and a rock / boulder / cliff splits in two) and keeper_visit (the mentor with a lantern by her lighthouse outside the wall).
class _LazyK:
    def __getattr__(s, k):
        import props_kazoo; return getattr(props_kazoo, k)
PK = _LazyK()
BUZZ_T = {1: (.6, 12.5, .6), 2: (-1.8, 17., 1.7), 3: (2.5, 40., 7.0)}      # size -> (x, z, radius) of the target out on the rocks (relative to the gate)
@beat
def buzz_sign(t0, view=0, cue=None, hit=None, size=1, label=None):
    """HIDDEN SIGN / TRAINING outside the sea wall at night: view 0 = medium on Jake from the front, kazoo up, it glows pink on `cue` and a pink buzz of
    rings flies off it; view 1 = over his shoulder at the target (size 1 rock, 2 boulder, 3 a whole cliff): the buzz arrives on `hit` and it SPLITS in two
    with a pink flash and dust"""
    def f(T_, u, d):
        b = B(); c = R(cue, t0 + .3); h = R(hit, c + .7); PV.gate(b, 0.); k = eo((T_ - c) / .3) if T_ > c else 0.
        jp = opt(0, 0, 6.5); o = jake(b, jp, 0., glow=.8 * k, expr='angry' if T_ < h else 'shock', arms={'r': (-1.75, .45)}, blink=0.)
        tx, tz, r = BUZZ_T[size]; tp = opt(tx, 0, tz); sp = clamp((T_ - h) / .45) if T_ > h else 0.
        PK.boulder(b, tp, r, sp, T_, tall=2.0 if size == 3 else 1.)
        if T_ > h: PI.snow_burst(b, (tp[0], r * .9, tp[2]), T_, h, .9 + .5 * size, n=18, r=1.2 * r + .6, rise=1.2 * r); P.burst(b, (tp[0], r, tp[2]), T_, h, PK.PNK2, n=14, r=r + .8, size=.12 + .05 * size)
        kz_ = o['icicle']; tgt = (tp[0], r * .9, tp[2])
        if c + .15 < T_ < h + .1:                                                   # the pink buzz travels
            q = clamp((T_ - c - .15) / max(.1, h - c - .15)); M, L = PK._frame_to(kz_, tgt)
            for i in range(5):
                y = L * (q - i * .05)
                if 0 < y < L and view: PK.lring(b, M, y, .18 + .25 * size * (y / L) + .1, PK.PNK if i % 2 else PK.PNK2, th=.05 + .02 * size, emis=.95, n=14, fog=.05)
        L_ = [olight(kz_, .3 + .9 * k), (opt(0, 6, 7), 14., (.5, .55, .9))]
        if T_ > h and T_ < h + .4: L_.append(((tp[0], r + 1, tp[2] - 1.5), 6 + 2 * r, (2.2, .6, 1.4)))
        if view == 0:
            hd = pt(o['head']); cam = cmv((hd[0] + 1.3, hd[1] - .1, hd[2] + 4.4), (hd[0] + 1.1, hd[1] - .05, hd[2] + 3.9), (hd[0] + .05, hd[1] - .35, hd[2]), u, d, 56)
        else:
            back = 3.4 + .6 * size; cam = cmv((jp[0] + 2.0, 2.5 + .5 * size, jp[2] - back), (jp[0] + 1.8, 2.5 + .5 * size, jp[2] - back + .5), (tp[0] * .6 + jp[0] * .4, 1.0 + r * .5, tp[2]), u, d, 54 + 3 * size)
        out = dict(dyn=b, cam=cam, env=oenv(L_[:6]), tone='pop', bloom=.35, flash=h if view else None, shake=(h, .3, 4 + 3 * size) if view else (c + .15, .2, 4))
        if label: out['label'] = (label, t0 + .03)
        return out
    return f
@beat
def keeper_visit(t0, text=None, dur=3., label=None, front=False):
    """the mentor outside the wall at night: old Pearl with a lantern by her red-and-white lighthouse, Jake sitting on a rock with his kazoo (text = her bubble)"""
    def f(T_, u, d):
        b = B(); PV.gate(b, 0.); jp = opt(-6.4, 0, 9.0); rp = opt(-5.0, 0, 9.8)
        PK.rock(b, jp[0], jp[2] - .1, .6, fog=.6, col='#2E3438')
        o = jake(b, (jp[0], -.08, jp[2]), to_yaw(jp, rp) - .25, sit=1., expr='sad' if not text else 'neutral', arms={'r': (-1.1, .1)}, head=(0, .05, 0), blink=blink(T_))
        w = PI.sven(b, rp, to_yaw(rp, jp) - .45, expr='smile', arms={'l': (-.55, -.2)}, mouth=talk(T_, t0 + .1, t0 + dur) if text else 0., blink=blink(T_, 2))
        q = pt(w['l']); lp = (q[0], q[1] - .32, q[2]); b.add(lp, (.3, .38, .3), '#FFD27A', mesh=RBOX, emis=.55); b.add((lp[0], lp[1] + .25, lp[2]), (.34, .08, .34), '#2A2A2E', mesh=RBOX)
        mid = lerp(jp, rp, .5)
        if text and front:                                                  # front=True: the camera in front of the mentor's face (28 Dec)
            yw = to_yaw(rp, jp) - .45; fx, fz = math.sin(yw), math.cos(yw)
            cam = cmv((rp[0] + fx * 3.9 - fz * 1.3, 1.85, rp[2] + fz * 3.9 + fx * 1.3), (rp[0] + fx * 3.5 - fz * 1.2, 1.85, rp[2] + fz * 3.5 + fx * 1.2), (rp[0], 1.55, rp[2]), u, d, 52)
        elif text: cam = cmv((rp[0] + 1.6, 1.85, rp[2] - 2.6), (rp[0] + 1.4, 1.85, rp[2] - 2.3), (rp[0] - .2, 1.7, rp[2]), u, d, 52)
        else: cam = cmv((mid[0] + 3.6, 1.7, mid[2] - 4.4), (mid[0] + 3.2, 1.7, mid[2] - 3.9), (mid[0] - .6, 2.4, mid[2] + 1.2), u, d, 58)
        out = dict(dyn=b, cam=cam, env=oenv([(lp, 7., (1.8, 1.25, .55)), olight(o['icicle'], .5), (opt(-6, 9, 12), 18., (.5, .5, .9))]), tone='pop', bloom=.3)
        if text: out.update(nocap=True, bubbles=[(text, t0 + .12, t0 + dur + .05, head_top(w, .5), 'l')])
        elif label: out['label'] = (label, t0 + .08, 250)
        return out
    return f
XMULTI |= {'keeper_visit'}
XPLACE.update({'buzz_sign': 'outside', 'keeper_visit': 'outside'})
