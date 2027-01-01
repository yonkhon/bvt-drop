# FOUR SEASONS (29 Dec 2026), Blender look, one-off on the owner's order
Built on the FRIEND kit (kits/friend/): same scene.py avatars, words.py, prep.py, psalign.py, master.py, snd.py.
- film.py: the whole film. New sets: `park(season, sky=, city=, lamp=, lights=, bloom=, snow=, hearts=)` at x=300 (hill, grass, one tree, bench, lamp, string lights, skyline whose windows can go dark), `freezer(...)` + `fcam()` + `peek()` at x=340 (camera inside the freezer looking out), `cart()` on the old lamp street. Helpers: `st` stand in the park, `sit` on the bench, `stt` stand in the street, `cup`, `fries`, `ball`, `icons(p, lit, k)` (four season lights, drawn in post.py).
- post.py: icons, falling petals / leaves / fireflies, `count` (DAY n), captions, title.
- score.py: song cut on its bars (72 bpm, bar 3.333 s): band enters when Hana sits down (20.0 s), dies with the power cut, silence for the last drop, big part when she walks away (TOTAL - 6 bars), quiet guitar for the last 2 bars so the loop is exact.
- faces2.py: looks for hana, gramps, granny, c1, c2; `python3 faces2.py` draws them all.
- cover_shot.py: the cover picture. rejson.py: refresh the drawn-later data of a shot without drawing it again.
Order: faces2.py, film.py shots, film.py dry, film.py still ..., run.sh (2 processes, about 9.5 s a picture, 1,020 pictures = 2 h 45), score.py, master.py, `PARTS=2 post.py`, finish.py (audio 256k).
Learned: a falling drop in front of a front-facing body looks wrong, film it from the side; the snowflake must stay lit until the drop lands and stay dark after; hands that hold something go on the camera side; the arm that waves must be the one the picture shows.
