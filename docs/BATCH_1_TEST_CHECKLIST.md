# Batch 1 — Phases 14–16 test checklist

## Phase 14 — Hierarchical rig evaluation
- [ ] Run the Python test suite.
- [ ] Confirm the rig runtime resolves every bone to a world-space position.
- [ ] Confirm rotating a parent changes its child offset.
- [ ] Confirm the existing 3D Character Animator still opens and accepts rig/pose JSON.

## Phase 15 — Scene integration
- [ ] Open Scene Integration Studio from the dashboard.
- [ ] Import a Project Workspace `.paulfilm.json` bundle containing a scene, characters and an environment.
- [ ] Select a scene and confirm its cast appears.
- [ ] Add two actors and drag them to different stage positions.
- [ ] Change facing and scale, then export a `.paulblocking.json` file.
- [ ] Validate that actor and environment references match the selected scene.

## Phase 16 — Action blocking
- [ ] Assign idle, walk, run, wave, fight, dance and turn to actors.
- [ ] Play and scrub the timeline.
- [ ] Export and inspect the selected actions, actor transforms and scene duration.
- [ ] Test with Low preview quality/browser settings on the Lenovo.

## Known limitations
The new stage is a lightweight isometric blocking preview, not final 3D scene rendering. Action choices are stored as production instructions and preview cues; they do not yet create finished cinematic motion. Browser behavior and laptop performance have not been verified on the target device.
