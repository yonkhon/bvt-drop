# Kit: Five Crazy Rules (kits/five-rules/), made in the owner's chat, 24 Dec 2026
Asked for by the owner: "do a crazy rules in this town vid, then clift hanger". One-off, NOT zero-to-hero. It ends on a cliffhanger and the outro says SUB FOR PART 2.

Story: a town with five rules on a board. 1 never be last in line, 2 hear humming? don't turn around, 3 nine o'clock: lock the door, 4 full moon: hide in the bunker,
5 is boarded up. Jake is always last, hums all the time, sleeps behind eleven locks (all on the outside) and is never invited to the bunker. Rico the baker was last in
line, right in front of Jake; next morning his shop is empty. Jake goes to catch whoever does it, rips the boards off at midnight and reads rule 5: NEVER LET JAKE FIND OUT.
Then something behind him starts humming. "Rule two. Don't turn around. ... I turned around."

Hidden truth (for a Part 2, if the owner wants one): it is Jake's SHADOW. Jake is a good guy and has no idea. The shadow keeps his haircut, and gets a long neck, four spider
arms, glowing eyes and a thin smile. It takes whoever stands right in front of him. The whole town knows, Emma too (she puts on the locks and is in the window at the end).
Planted on screen: frame 0 (a dark arm runs from Jake, far behind, to the man in the pool), 0:18 (floor), 0:41 (over his bed), 0:52 (behind Rico), 1:01 (beside the window).
Open questions: where are the people, can the shadow be talked to, what happens when Jake turns around, what does Emma know.

Run it (folder next to engine/): prep_rl.py dl/narr.mp3 words_ps.json (raw narration: ElevenLabs flow A8nF5ENJJVL2FN9vg5wZ) -> voice.wav + voice.json; words_rl.py; dry.py (errors only, fast); film_rl.py lint | still s05:1.0 | render s01,s02,...;
strips.py (3 moments of every shot); tile.py out.jpg cols s01:0,s02:.5; halves.py; outro_rl.py -> scenes_o/outro.mp4; score_rl.py -> mix.wav; master.py -> master.wav; mux_rl.sh Out.mp4; cover_rl.py cover.png.
- props_rl.py: town square with the rule board (board_art states 0-3 hide or reveal rule 5), planks(), bakery street, clock tower, hallway with locks(), bedroom, bunker, hatch(),
  scooter(), snail(), net(), notes(), hud() rule cards, torch2d(), shad()/wall_shadow()/floor_shadow() (his shadow, k = how far it has changed), arm_img().
- score_rl.py: humv() is a synthesised closed-mouth hum. The tune (MOT, ours) is hummed in major by Jake and in minor by the shadow.
- common_ml.py is kits/million/props_ml.py; snd.py, pophelp.py and psalign.py are shared with that kit; engine files as in kits/million/engine/.
