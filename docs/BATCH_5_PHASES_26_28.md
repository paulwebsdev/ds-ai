# Batch 5 — Phases 26–28

## Phase 26 — 3D Character Animator upgrade
- Hierarchical joint position calculation now applies local X, Y and Z Euler rotations through the parent chain.
- Added editable smile, mouth-open and blink controls to the procedural face.
- Imported animation tracks remain compatible with the existing track format.
- The renderer still uses separate ellipsoid body parts, not continuous skinned meshes.

## Phase 27 — 3D Scene Stage
- Added a native WebGL2 multi-character stage with imported project, scene manifest, optional blocking and animation tracks.
- Includes orbit/zoom camera, simple environment props, cast layout and basic procedural motion.
- Exports PNG stills and short PNG frame sequences.
- This is a lightweight 3D blocking/render preview, not a cinematic renderer or mesh importer.

## Phase 28 — Stage render safety
- Added quality presets and bounded frame-sequence export.
- Added Python stage-job validation and tests for project references, output dimensions, FPS and frame count.
- Target laptop browser and WebGL2 testing are still required. The Lenovo's 4 GB RAM and Intel HD 520 make low quality and short sequences the recommended starting point.

See `docs/BATCH_5_TEST_CHECKLIST.md`.
