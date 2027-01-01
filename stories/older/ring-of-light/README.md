# Kit: The Ring of Light (kits/ring-of-light/)
Story: The Ring of Light. Part 1 posted 5 Dec 2026 (code lost); this kit is from Part 2 "Revenge" (posted 6 Dec 2026, https://www.youtube.com/shorts/0-yXGenKrUk).
Copy these files into bve/<slug>/ (sibling of engine/). film_r2.py imports props_ring + words_r2; score_r2.py imports film_r2 + words_r2.

## Modules
- props_ring.py: everything reusable. `sets_ring()` = STATIC set (town street + ceremony square + VIP box + notice board + Town Hall office + cavern).
  - Square (Q = ring centre (0,0,-150); `qp(x,y,z)` = local->world; +z = carpet/south, hall north at local z=-15): `square()`, `hall()` (columns, 4 rank banners), `stands(side)`, `stall()`, `rope_posts()`, `bunting()`, `town_ring()` (houses round the square), `vip_box()` (VIP=(-6.2,0,11.2), top .6), `notice_post()` + `notice_quad()` (decal corners).
  - Ring: `stones(b,t,col,lit)` 12 rune stones (gap at the front so cameras can see the centre), `pillar()`, `sparks()`.
  - Rank board: `board_frame()` (static), `board_panel(b, flip)`, `board_quad(flip)`, `board_img('p1'|'fake')` (RGBA decal).
  - Props: `amulet(b,M,glow,crack)` sun-stone amulet, `scroll()` + `scroll_img()` (torn page), `page_img()` ("A SUN-STONE CAN FAKE ANY LIGHT"), `office_drawer()`, `wings(b,o,t,k,flap)` (Emma's wings of light), `glow_aura(b,o,t,k)` (Preston's gold glow), `red_eyes(b,o,k)`, `beam(b,a,c,k)`.
  - Creatures: `fire_lion(b,p,yaw,t,s,run,bow,roar,lit,sneeze)` (s=.16 is the kitten; returns nose point), `dragon(b,base,yaw,t,rise,head_drop,jaw,wing,lit,neck_h,head_fwd)` -> dict(top, mouth, M) (Jake can stand on `top`), `dragon_head()`, `cave()` + `big_eye(b,k_open,col)` (gold = the dragon, red '#FF2A1A' = the new thing under the ring).
  - Looks: 'prest' (blond, white-gold plaid), 'dex' (purple tee), 'keeper' (grey bun, purple/gold stripes), 'mayor' (navy suit; use `mayor()` for gold trim + amulet), plus crowd looks 'gran','dad2','mum2'. `crowd()`, `stand_spots()`, `floor_spots()`.
- film_r2.py: all 62 shots + helpers `at(phrase)`, `replay(shot, u)` (blue flashback of an earlier shot), env presets DAY/MORN/STREET_AM/SUNSET/`night_sq()`/`night_town()`/`OFF_ENV()`, places JD (Jake on dais), PT (Preston on carpet), MV (mayor in VIP box), KP (Keeper), PS (Preston sitting on the dais at night).
- words_r2.py: timeline with side-voice gaps (SIDE / SIDE_T dicts).
- score_r2.py: epic score helpers (saw/pad/brass/taiko/roll/riser/shimmer/roar/rumble/crackfx/sneeze/heartbeat) + cue sheet + outro block + voices.

## Main cameras
Cold open on the dragon head: eye = top + (2.7, .6, 5.9), tgt = top + (.25, .95, .9). Grand sunset wide: eye qp(9,11.5,30) -> qp(0,1.5,3). Rank board: 12-13 m in front of BOARD_C, fov 46. Night sting: cam_on((PS[0], DAIS_H-.54, PS[2]), 0, 'medium'|'close').

## Voices
Narrator Liam VCgLBmBjldJmfphyB8sZ (tempo 1.04 in voiceprep), Preston Aaron B6uUx2p7cRgxseOUyP6P, Mayor Vale Brian UGTtbzgh3HObxRjWaSpr, Emma Isabel RwZADRjd8b3vxKTsTtLP, Dex Will bIHbv24MWmeRgasZH58o, Keeper Genevieve QQdwP5hk1JyyWIo7BGvS.

## Known flaws / next time
- Dragon head is boxy (snout = rounded box); give it a tapered snout and nostril ridges. Neck is a chain of spheres.
- Blue flashback replays of daytime shots come out pale; the film darkens them (patched apply_fx) but they are still light.
- Stones sometimes block low cameras near the dais; shoot through the front gap (side=0).
- Part 3 hook: a huge RED eye under the ring chose Preston through a red sun-stone chip (his eyes glow red). Vote: SAVE PRESTON?
