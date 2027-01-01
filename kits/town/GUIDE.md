# THE TOWN LOOK (Blender, Cycles): real objects, real cloth, one whole town, camera that glides
Made 31 Dec 2026 for ZERO REELS after the owner said: "it just looks like painted blocks not actual objects", "i need an actual town not some 2d wall", "a camera moving around not frame snapping", "texture detailed". **2 Jan 2027: he saw it and said "too detailed ... like low poly type". Keep the town, the long takes and the camera; replace the realistic materials and cloth with simple low-poly shapes and clean colours, and put the work into the animation (see CLAUDE.md).**
## Set up
In this repo everything is unpacked, work right here. `pip install bpy` (5.x), or only Blender on his PC.
## What is what
- `base.py` matrices, noise, meshes, `setv` (touch a material value only when it changes: every change makes the renderer prepare all materials again, 5.7 s -> 1.8 s a frame).
- `cloth.py` -> `cloth.npz` (simulated sweater + jeans in A pose), `lowres.py` -> `cloth_lo.npz` for the crowd. Never simulate again for a film, only new garments need it.
- `mats.py` all materials (knit, denim, cotton, skin, hair, stone, brick, plaster, wood, tile, asphalt, grass, canvas ..), nothing is downloaded.
- `cast.py` people: `jake() mum() mayor() baker() bell() crowd(n)`; `body(..)` = a new one (top, pants or skirt, hood, short sleeves, hair). Skeleton, poses, faces and hair are the ones of the fast kit (`fk/`), so every move in `moves.py` works.
- `bville.py` the town: square (0,0) with the big tree, town hall north, bakery + cafe west, books + toys east, south street x -7..7 y -20..-90, hill with tower (26,74), screen TOP SCROLLERS. New buildings: `house(..)`, `stall`, `car`, `tree`, `fence`, `bench`.
- `light.py` noon / gold / dusk / night, or a mix of two; `stage.py` numbers, phones, sofa, dog, plug, floating pictures, `along` (walk a line), `path` (one long camera move that never swings past a point).
- `film.py` = the film as 8 long takes: `frame(T)` puts everything where it is at time T. `render.py still 3.2 ..` = pictures, `preview.py a-b x step width samples` = moving draft, `go.cmd` = the whole film on his PC, `encode.py` = parts, `captions.py` + `score.py` + `master.py` here.
## Rules learned
- 6 to 10 takes of 6-24 s, camera always moving; a fast pan instead of a cut. Points of the path every 0.6-1.5 s.
- 9:16 is narrow: at 4 m only about 2 m fit. Crowds stand close to the line camera-hero, backs to the camera are good.
- Look at a contact sheet of the whole draft: people walking into the lens, phones in front of faces, heroes at the edge.
- Phones: `hold()` after `pose()`; every person has an own phone number, Jake 14, mayor 16.
- Signs fade when the camera is nearer than 1.4-2.4 m.
- Songs of other people are never mixed in; make a version without music so he can add the sound inside the app.
