# Kit: Matchstick / the Lamp Warden (kits/matchstick/), made in the owner's chat, 26 Dec 2026
First whole Short in the Blender look (the owner asked for it on 25 Dec, "a whole vid on my pc ... at 3am"). 58.9 s, 24 fps, 35 shots, quiet shots move on twos (1,222 pictures drawn).

Story: in this town, if your light goes out, IT comes for you, so everybody carries fire, and the bigger your fire, the stronger you are. Rico's burns like the sun, Grandma has two (she uses them as jets).
Jake has one tiny blue spark on a matchstick ("Matchstick"). One night every streetlight dies and the Lamp Warden walks in. It eats fire: it swallows Rico's and grows. Emma trips, Jake steps in front of her,
it laughs, takes a big bite of his spark and SCREAMS: blue fire burns the hottest (true: blue flames are the hotter ones). The match becomes a sword; the fight is the one from kits/blender-fight. "Lights out."
The whole town burns blue, Rico asks Jake for a light, "Just remember..." and the wind blows the lamps out: last frame = frame 0 (tableau() in film.py).

Files: scene.py (street, avatars Av, Warden, effects, render settings; uses the graphics card by itself when there is one), film.py (cast, fire, the shots), words.py + voice.json (word times), post.py (blade fire, bloom,
impact frames, captions), score.py + snd.py -> mix.wav, master.py -> master.wav, finish.py, faces2.py (drawn faces), hair_*.npz (python3 hair.py engine/hair_cache), prep.py (voice cutting).
Status: drawn in the cloud (his PC was not connected on 26 Dec) at 540x960, 8 samples, 2 cores, about 7.5 s a picture. POSTED 27 Dec 2026 11:31 UTC on the owner's order ("post it see how it goes"), as an extra next to the daily.
27 Dec change: s01 redone, the giant lunges from the very first frame (the bell Short opened on a still picture and only 60% stayed); frame 0 itself is unchanged, so the loop still fits. cover.jpg = frame 14.
Run: python3 faces2.py; python3 prep.py dl/narr.mp3 dl/ps.json; python3 words.py; python3 film.py shots > shots.txt; python3 dry.py (poses every shot); python3 film.py still s05:0.9,... 270 6 (previews in st/);
python3 film.py render 540 8 PART PARTS (resumes by itself); python3 score.py; python3 master.py; python3 post.py; python3 finish.py -> Matchstick.mp4.  On the PC: RENDER.bat does all of it (film.py auto HOURS times real frames and picks size + samples).
Lessons: read matrix_basis or Av.hand(), matrix_world is stale until the view layer updates; torches stand up by themselves with td=(x,y,z); light tree OFF halves the time per frame with no visible loss;
fire needs low emission (about 1) or AgX turns it white; eyes of the Warden are pure black, otherwise its own light washes them out; smoke needs see-through edges.
