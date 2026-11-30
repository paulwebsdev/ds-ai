# Batch 4 — Scene Performance Integration

## Phase 23 — Scene Performance Studio
- Added `studio/scene-performance-studio.html`.
- Imports project, scene production manifest, optional actor blocking and one or more animation track exports.
- Verifies project/scene references and rejects joint tracks targeting characters outside the scene cast.
- Renders a lightweight 2D articulated puppet for each cast member; external joint-rotation tracks can drive upper arms, forearms, legs and torso.
- Provides preview playback, timeline scrubbing, aspect-ratio/resolution controls, still PNG and up to 120 PNG frames.
- Frame sequence can be added to Movie Production for assembly with dialogue/music.
- It is not full 3D mesh skinning, a motion-capture solver or an AI motion generator.

## Python validation
- `src/paul_ai/scene_performance.py` validates the scene manifest, optional blocking and animation-track references.
- `tests/test_scene_performance.py` covers valid input, out-of-cast animation, mismatched blocking and invalid tracks.

## Low-resource guidance
Use 480px width, 8 FPS and a short 3–5 second scene for the first test. PNG frames download individually; allow multiple downloads in the browser. Browser rendering and actual Lenovo performance remain to be checked manually.
