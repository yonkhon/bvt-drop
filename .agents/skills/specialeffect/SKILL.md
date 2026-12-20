---
name: specialeffect
description: Design, build, critique, or port stylized 3D game VFX. Use for anime-style attacks, auras, impacts, Niagara emitter and material work, concept-to-render comparisons, and layered Unreal Niagara to Roblox Studio previews. Supports Roblox-native approximations when only visual references exist.
---

# Specialeffect

Choose the workflow from the requested result. A new effect starts with **Author**. An existing Niagara system going to Studio starts with **Transfer**. For feedback or a targeted fix, start with **Compare** and isolate the smallest failing layer. Run both production stages only when requested.

Inspect the available project, assets, editor versions and tools first. Use a working copy or isolated preview. Preserve the user's engine, style and existing controls. If implementation is requested, make and test the changes wherever possible. If an editor is unavailable, provide the usable files or precise setup steps and identify what remains untested. This Markdown supplies a method. It does not bundle an exporter, viewer or asset library.

## Author

1. **Block the action.** Identify the source, path, contact points, player scale, gameplay camera and release condition. For a skipping ring, place both splash points before adding wind. For a held beam, test the hands and hit point at short and long distances. Define what follows the caster, what follows the target and what remains in world space.
2. **Choose key poses.** Start with the moment that best explains the move, usually full extension. Sketch or describe charge, peak and impact or release. Use the user's concept if present. For a new concept, specify silhouette, scale, motion direction, palette, ground response, camera and exclusions. A slightly elevated view over a neutral grid helps judge contact. Keep style references separate from the new composition.
3. **List the layers.** For each, record its visual job, renderer, anchor, start event, end condition, motion and texture or mask. In Niagara, separate independently timed elements into emitters or controllable groups. Expose meaningful controls such as source, endpoint, radius, charge and release. Prove the main volume from the side and behind the player before adding detail.
4. **Shape the light.** For a toon look, start with a bright core, saturated body and darker cuts. Use irregular hard edges for energy and rounded masses for dust. Leave gaps through the silhouette. Keep bloom low enough to preserve the dark shapes. Add rings, streaks or sparks only when they clarify force, direction or contact.
5. **Give each texture a job.** Check available assets first. Use a visibility mask to reveal the shape and a second moving breakup mask to erode its edges. Separate looping motion, changing end folds and one-shot release so holding the move never repeats its impact. Choose frame counts by playback duration and motion detail. Let detached pieces continue after the core vanishes.
6. **Time the aftermath.** Trigger dust locally as the front passes. Let the flash end first, then the streaks, then drifting dust and settling debris. Stop spawning on release while existing particles finish. Test an early cancel, a long hold and a rapid retrigger.

### Pick the relevant motion pattern

| Effect | Build | Check |
| --- | --- | --- |
| Energy wave | Span the anchors with a core. Wrap two offset moving folds around it, opening gaps and curling the impact end back. Push dust sideways. | From behind, distinguish launch from impact. On release, watch the beam tear into moving fragments. |
| Charged orb or aura | Move highlights toward the rim. Alternate interior bursts and preserve a dark band through growth. | Lock the camera. Check internal motion both halfway through charge and just before release. |
| Explosion or falling rock | Separate the flash, rising torn cloud, low spreading dust and ballistic stones. Change the cloud's 3D contour and detach wisps at different times. | Look down to locate each hit, then sideways to check vertical lift. Keep portions of the rock visible through flame. |
| Ice eruption | Separate the central pillar, broken crown, chips, frost, light and contact shadow. Let chips scatter while frost stays anchored. | Orbit the peak. Look between spikes and check that the dust stays on the floor. |
| Wind or water | Show direction through displaced spray, ripples or debris. Time each contact to the path. | Hide the main shape and check whether the environment still describes the move. |

## Transfer from Niagara to Roblox Studio

For a faithful bake, locate the source system, materials, meshes and textures. A clip cannot reveal hidden geometry. If only a clip or concept exists, label the result a reconstruction. For a Roblox-native build, use anchored attachments, beams, trails, particles and animated meshes as appropriate. Reserve a single camera-facing flipbook for views where flattening is acceptable.

1. **Inventory and synchronize.** Solo every renderer from one camera, including floor light, shadows and view-dependent glow. Classify surfaces, rigid pieces and camera-facing sprites. Lock seed, warm-up, origin and time across passes. Start with one effect and one peak frame. The tutorial sampled at 60 Hz. Adjust for motion and cost.
2. **Capture deformation.** For a moving surface, sample positions after material displacement on a stable grid or vertex index. Record coordinate space, axes, units, pivot and encoding bounds. Use sufficient precision and linear data for position channels. Keep unlit color and visibility aligned to the same frame and UVs. Check for empty captures, clipped bounds and flipped axes before batching.
3. **Rebuild one frame.** Decode positions into the target basis, connect grid neighbors into triangles or preserve source topology, and verify winding. Omit fully hidden triangles while retaining partially visible boundaries for the mask. Compare wireframe first, then textured output. Check UV seams and the tips of narrow shapes. Reuse geometry and transforms where possible.
4. **Package the sequence.** Export mesh files and color/alpha sheets with matching UVs. Record sample times, asset references, atlas regions, local transforms, facing rules and active intervals per layer in a manifest. Track captured, rebuilt and verified layers separately. Treat floor projection and camera-dependent glow as explicit passes when the surface bake misses them.
5. **Preview locally.** In an isolated Studio test place, use noncolliding visual MeshParts and supported material settings. Align every layer to a shared root. Use one elapsed clock. For each active layer, select the last sample at or before local time, hide its previous sample, and skip stale frames after a hitch. Hide inactive layers and clear everything on stop or replay. Turn only designated sprites toward the camera. Keep ground shading aligned to the surface and moving light under its source.
6. **Separate playback from gameplay.** A baked beam needs runtime endpoint or clipping logic to stop at a wall. Keep damage and collision independent of visual playback. Keep asset publishing and live integration outside a local preview unless requested.
7. **Budget the result.** Keep a high-detail reference. Measure asset count, load time, memory and frame time where possible. Try fewer samples on slow layers, simpler geometry, shared meshes and native particles for small debris. Compare again at gameplay distance. Identify any device or live environment still untested.

## Compare and correct

- Match camera position, lens, framing, scale, lighting and elapsed time. Align the concept to the peak pose, hold it fixed at 50% opacity and play the effect underneath. Use a split view for edge differences. Disable the overlay for the final playback.
- Check an earlier pose, peak, release and tail at full speed. Orbit a frozen peak and inspect overhead, floor-level and player views. Check what becomes visible behind foreground layers. Use a stationary camera to separate internal motion from camera movement.
- For color drift, compare with bloom temporarily disabled in the preview. Render a grayscale ramp under the same settings, measure displayed values and derive a correction for color only. Preserve position and mask data. Restore the intended lighting and recheck bright edges.
- Fix the largest visible mismatch first. Name the frame, layer, change and result. If paired captures exist, compare aligned frames and inspect high-error regions around the effect. A large unchanged background can hide failures in a whole-frame average.
- Return the requested artifact with a short replay instruction, exposed controls, verified views and any missing layers or untested steps. Report only measurements actually taken.

## Example requests

- `$specialeffect Build a held blue Niagara wave from the hand socket to the hit point. Show the release from behind the player and from the side.`
- `$specialeffect Port the selected Niagara eruption into a local Roblox Studio preview. Check the crown first, then compare the full effect from a matched camera.`
- `$specialeffect Compare my orb concept with this recording. Find where the dark band disappears and test one correction.`

## Tutorial references

- YorusDevs, [Stylized Niagara effects](https://www.youtube.com/watch?v=8SPHFJUQk1s) · [Ground contact](https://www.youtube.com/watch?v=8SPHFJUQk1s&t=284s) · [Concept overlay](https://www.youtube.com/watch?v=8SPHFJUQk1s&t=355s)
- YorusDevs, [Unreal VFX to Roblox Studio](https://www.youtube.com/watch?v=PCqbjtha_6o) · [Color and mask](https://www.youtube.com/watch?v=PCqbjtha_6o&t=207s) · [Studio playback](https://www.youtube.com/watch?v=PCqbjtha_6o&t=276s)
