# Phase 13 — 3D Character Animation

## What is included
- Native WebGL2 procedural low-poly humanoid with a hierarchical 20-bone starter rig.
- Imports the Rig Workshop `{rig, pose}` JSON export.
- Imports one or more animation JSON files containing `tracks`, `animation_tracks`, or a single `track`.
- Built-in Idle, Walk, Run, Wave and Turn motion presets.
- Real-time playback, scrubbing, orbit and zoom camera controls.
- Editable skin, clothing, hair and background colours.
- Exports the current joint pose as a rig + pose JSON file.

## Test on the target laptop
1. Open `studio/3d-character-animator.html` in Chrome or Edge.
2. Confirm the status reports WebGL2 ready and a humanoid is visible.
3. Drag the viewport and scroll to orbit/zoom.
4. Load a character rig JSON exported by Rig Workshop.
5. Load an animation track JSON or choose each built-in preset.
6. Play, stop and scrub the timeline; check that arms and legs articulate.
7. Change the appearance colours and export the current pose.
8. Repeat with a small viewport and close other tabs if performance is poor.

## Known limitations
- Uses procedural ellipsoid/segment geometry rather than a deforming continuous skinned mesh.
- The current renderer primarily applies Z-axis rotations; X/Y rotation channels remain in imported data but are not fully visualized.
- Torso and face geometry are simple static forms; facial expressions and true phoneme-aligned lip-sync are not implemented here.
- No final scene/environment integration or movie export from this page yet.
- Actual browser and Intel HD 520 performance testing is still required.
