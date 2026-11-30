# Phase 9 — Scene Production

## Purpose
Connect the project bundle's characters, environment, screenplay dialogue, audio cues and animation tracks into a versioned scene-production manifest.

## Use
1. Open Scene Production Studio from the dashboard.
2. Export a combined `.paulfilm.json` from Project Workspace and import it.
3. Select a scene and its cast, then add ordered camera shots and durations.
4. Select relevant screenplay dialogue, matching audio cues and character animation tracks.
5. Validate and export `.paulscene-production.json`; optionally export a shot report TXT.

## Manifest contract
- Format: `paulscene-production`, version 1.
- References the project and scene IDs; selected characters and environment must belong to that scene.
- Camera shots use the existing renderer-independent shot contract.
- Dialogue IDs must exist in the project's story; audio cues must reference selected dialogue and selected cast.
- Animation tracks are referenced by their index in the imported project's `animation_tracks` collection and must target a selected character.

## Current limits
This phase assembles and validates production data. It does not render a 3D scene, deform a rigged character, play animation on a 3D mesh, mix WAV files, or export a finished MP4. The browser studio performs client-side checks; the Python validator provides the stricter reference implementation. Browser and laptop hardware testing remain necessary.
