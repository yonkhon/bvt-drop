# Kit: The Six (kits/the-six/)
Story: "The Six" Part 1 (posted 7 Dec 2026) and Part 2 "The Masked King" (posted 8 Dec 2026).
- Part 1: a city kneels every morning and gives its light to six "gods" (the Offering); Jake's light came back to him, the city stood up, the Six were six ordinary people. Sting: a seventh throne glowing in Jake's colour. Vote: TAKE THE THRONE? (viewers: YES).
- Part 2: Jake sits on the seventh throne; a white hooded robe and a steel-blue mask form on him; he fixes the city from the throne (fountain, houses, market). Rule: your light is your life force; when it goes out you fade into golden dust and go to "the lands between" (never say died). Clues: thicker threads + tired people, Emma's light flows to him though she never kneels, the throne won't let him stand (light-roots), the mask won't come off, an older cracked mask in the offering bowl. Night: Mum (voice Nora) and Emma climb up with a lantern; Grandpa (young, same robe, same throne) broke his mask to free the city and went to the lands between (the family thought he just left). Twist: the throne is the real god. Choice: keep the mask = evil god (city crumbles, Mum and Emma's lights pulled toward him) / break it = everyone safe but he goes to the lands between. The mask only lets him say "I'm sorry." Vote: BREAK THE MASK?
- Ideas for Part 3 (owner's note): never show Jake dying; the lands between is a place and Grandpa is still there, so a hopeful way through is possible (reach Grandpa there, or the city and his family give their light back).

Copy into bve/the-six2/ (sibling of engine/). Part 2 files: film_2.py, words_2.py, score_2.py, props_two.py, king.py, cover_2.py, photo_2.py, script_2.txt, words.json (Part 2 timings; Part 1's are words_p1.json).
Part 1 files: film_6.py, words_6.py (reads words.json: rename words_p1.json back to words.json to re-run Part 1), score_6.py, cover_6.py, props_six.py, gods.py, film_poptest.py, house_test.py.

## Modules
- gods.py: the six god designs + throne(b, p, name), god(...).
- props_six.py (Part 1 world): plaza_set(), crowd(), kneeler(), stander(), gods_row(), cracks(), seventh() (kid-sized seventh throne), shrunk(), guard(), portal(), pop/popout/squash/xadd/beam/burst/orb, DAY/GOLD/night_env.
- king.py: king(b, p, yaw, t, sit, hand, mask (0..1.15 pops it on), glow, lean, tears, grip (both hands on the mask), robe (colour override, dark vision), trim, face (look overrides: JAKE_FACE / GP_FACE for unmasked Jake / young Grandpa), crack, chest (his light), head, expr, tug (straining shake)). Returns world matrices of head and hands. Approved look: white, thin dim gold; light it with DAYW (neutral white sun).
- props_two.py (Part 2): plaza_set2() = Part 1 plaza without the static thrones/stalls/3 right houses + fountain basin + THE LANDS BETWEEN at LB=(-400,0,0) (golden field, hills, tree trunk). broken_thrones() (six stumps pushed apart to |x|>=5.5 so the seventh is visible), whole_thrones(b, gods) (recaps), throne7(b, t, lit, eye) (seventh + an eye that opens), KP (king seat), KCH (his chest, thread target), KCAM (approved throne camera), king7(), roots() (light-roots gripping wrists/knees), bowl() + reflection() (older cracked mask in the water), lantern(), mask_piece(), dust() (golden dust drifting up), chest() (life light in a chest), tears() (crying face), fountain(b, t, water, t0), rebuild_house(b, i, t, t0, broken) (pop rebuild / crumble), food_stall(b, i, t, t0, full), crowd2() (kneeling city with chest lights, threads to the king: w thickness, tired, grey vision, stand/cheer), lands_between(b, t, k_gp, look_back) (glowing canopy + Grandpa silhouette), night_summit(), night_floor() (darker summit tiles at night), moon(), envs DAYW / LBE.
- film_2.py: 71 shots. Helpers: face_cam(), kcam(), aerial() (city + summit from above the plaza), visit() (night visit layout: Mum kneeling at the foot of the throne facing him, Emma behind, lantern between), vis_two() (over the king's shoulder onto Mum's face: the readable angle), mum_close(), VIS_WIDE, visions() (two glowing visions beside the throne), danger(), replay() (blue flashback), sepia flashback env EF().
- words_2.py: at()/ate() phrase lookups; side-voice slots SIDE_T (mum1-3, emma1); SORRY = voice span of the mask's line.
- score_2.py: Part 1 helpers + airy pad, piano, wind, splash, chime_fade, rumble2; cue sheet per section; the mask's "I'm sorry" is cut from the narration, pitched down 4 semitones and echoed.
- cover_2.py: cover background (king raising his hand, threads rising into him). Text "YOU SAID / TAKE IT", top.
- photo_2.py: renders gp_photo.png (young Grandpa unmasked on the throne) used as the sepia photo decal (run it before the film).

## Cameras that worked
- King: KCAM; face_cam() (3.7 m, never closer); side 3/4 eye (KP.x-2.3, KP.y+1.6, KP.z+4.4).
- City + king: aerial(): eye (7.5, 19, 9) -> (0, 7.5, -36), fov 50 (the summit hides the plaza from any camera on the summit lower than ~y 15).
- Night visit: vis_two() over the king's left shoulder onto Mum's face; Emma close: eye (-1.0, KP.y+2.25, KP.z+.3) -> Emma.
- Lands between: eye (TREE.x+6.5, 3, TREE.z+22) -> (TREE.x+.8, 3.6, TREE.z+1), fov 42.

## Voices / looks
Narrator Liam VCgLBmBjldJmfphyB8sZ (tempo 1.0), Mum Nora 6ooyygnh6gmgrYeRdEjq, Emma Isabel RwZADRjd8b3vxKTsTtLP. Looks: king (KING_LOOK), me, sis, mom, young Grandpa = king(face=GP_FACE, mask=0).

## Known flaws / next time
- The white robe blooms in bright close-ups; keep bloom <= .2 and amb .5 (DAYW).
- A kneeling or crying character facing the throne shows the back of the head from most cameras: shoot from beside the king (vis_two).
- Thread beams near the camera become thick white bars: cull extras within ~4 m of the eye.
- Emma's chest thread reads as a stick in side views.
- Decals (photo, mural) are 2D overlays: nothing may pass in front of them.
