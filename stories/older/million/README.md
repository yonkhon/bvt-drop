# Kit: Saving a Life Pays $1,000,000 (kits/million/), owner test, posted 22 Dec 2026 17:46 UTC
https://www.youtube.com/watch?v=CzYRTprHfR8 - "Save his life, get $1,000,000. Would you do it? 🚇 #shorts" - 0:54.9, 173 words, 33 shots + 2 s outro.
One-off test asked for by the owner: a reward rule + a hole in the system + "would you do it?". NOT zero-to-hero.
Story: saving a life pays a million; the man falls, the train is early, Victor (90 lives, $90,000,000) steps back, Jake shoves the man into the gap between the
rails and lies on top; $0 -> $1,000,000; "I didn't fall. He PUSHED me!"; ninety people remember a hand on their back; push, save, get paid; the town splits
Victor's money; Jake gives his back: "I would've done it for free. Would you?" (last picture = frame 0 with the price at $0).

Run it (folder next to engine/): prep_ml.py narr.mp3 words.json -> voice.wav + voice.json; words_ml.py; film_ml.py lint | sheet | still s05:1.0 | render s01,s02,...;
strips.py (3 moments of every shot); outro_ml.py -> scenes_o/outro.mp4; score_ml.py -> mix.wav; mux_ml.sh Out.mp4; cover_ml.py -> cover.png.
- prep_ml.py: every line gets its own speed (0.98-1.42x, pitch kept), loudness and pause, so a flat reading still lands; PHRASES in P must match the script.
- score_ml.py + snd.py: all sound is synthesised; auto-duck gives every quiet line 6-9 dB over the bed; the bed goes muffled while he whispers under the train.
- props_ml.py: subway station (platform, tracks, gap, tunnel, posters, train()), cut-away side view under the train, wooden pier, money tags, quest marker, cash_burst.
- engine/ holds the four engine files with small additions this film needs (eng2.py env key `shn` = sun near plane so a ceiling casts no shadow; story.py bigger
  hand icon in the outro; robloxfit.py PROPS['small']; hairmesh.py beanie). They are not in the published engine; copy them over engine/ only for this film.
