# Batch 1 — Phases 14–16

This batch connects the character, environment and animation production workflow.

## Phase 14 — Hierarchical rig evaluation
Added `src/paul_ai/scene_runtime.py`, which evaluates local bone offsets and joint Euler rotations through each bone's parent hierarchy and returns world-space transforms. This is a runtime transform contract, not continuous vertex-weight mesh skinning.

## Phase 15 — Scene integration
Added `studio/scene-integration-studio.html`. Import a Project Workspace `.paulfilm.json`, choose a scene, load its cast and environment, place actors, set facing and scale, validate references and export a `.paulblocking.json` layout.

## Phase 16 — Action blocking
Assign idle, walk, run, wave, fight, dance or turn to each actor. Play or scrub the blocking timeline. The chosen actions are production instructions and preview cues, not finished full-body cinematic motion.

## Verification
Run `set PYTHONPATH=src` and `py -3 -m unittest discover -s tests -v`. New tests cover hierarchical transforms, actor references, environment matching, action names and scale bounds.

## Limitations
The stage is an isometric-style blocking preview, not the final 3D scene renderer. Browser interaction and performance still require manual testing on the target Lenovo. Continuous mesh skinning, physics/collision, motion capture and final integrated 3D rendering remain future work.
