# Batch 1 — Unified Project Integration

## What is connected

- `studio/shared-project.js` provides a browser-only IndexedDB bridge to the same `paul-ai-studios-local` / `projects` store used by My Projects.
- Story & Screenplay, Character Library, Environment Studio, Animation Studio, Scene Production, Production Hub and Audio & Performance Studio save supported data into the active project.
- Scene Integration Studio loads the active project, restores a saved scene blocking layout and saves actor placements/actions into `scene_blockings`.
- 3D Scene Stage automatically opens the active project and latest production manifest; a matching saved blocking layout is used when available.
- Shot Sequencer automatically opens the active project's latest production manifest and writes shot edits back to that manifest.
- Series & Episode Manager syncs series details and episodes into the active project's `series` collection while retaining localStorage fallback.
- Project Workspace bundles now preserve and import `production_manifests`, `scene_blockings` and `series` alongside the existing project collections.

## Data and compatibility

The bridge performs no network requests. Data is stored in the current browser profile's IndexedDB. The project format remains version 1 because the new collections are optional and older projects are normalized with empty arrays. Existing localStorage series data is retained; a stable `series_id` is assigned when saved.

## Verification

Static JavaScript syntax checks passed for the bridge, Project Workspace, Scene Integration Studio, 3D Scene Stage, Shot Sequencer and Series & Episode Manager.

## Manual release check still required

On the target Windows laptop/browser:
1. Open My Projects and create a test project.
2. Add a story, character, environment, animation track and scene production manifest.
3. Open Scene Integration Studio, place an actor, choose an action and confirm it saves.
4. Open 3D Scene Stage and Shot Sequencer; confirm the active project and manifest load without manual JSON import.
5. Create/edit a series and episode; confirm they appear in the project bundle.
6. Export the project bundle, reopen it in Project Workspace and verify the collections remain present.
7. Test a short low-quality render/export before increasing resolution or duration.

This completes the Batch 1 code integration. It does not claim that real-browser end-to-end behavior or Lenovo performance has already been tested.
