# Phase 2 — 3D Viewport Acceptance Test

Run on the Lenovo Windows 10 laptop in the same browser used for PAUL AI STUDIOS. Open `studio/scene-builder.html` from the deployed studio.

## Graphics startup
1. Confirm the viewport reports that the WebGL renderer is ready.
2. Confirm the starter cube and sphere are visible on the ground grid.
3. Open `studio/index.html` and note the graphics-test FPS as a separate baseline.
4. Return to Scene Builder and note the FPS shown in its status bar after it settles.

## Camera controls
1. Drag empty viewport space to orbit around the scene.
2. Choose **Pan**, drag, and confirm the camera target moves.
3. Scroll to zoom in and out.
4. Choose **Reset camera** and confirm the default view returns.
5. Toggle the grid and axes independently.

## Geometry and selection
1. Add a cube, sphere and ground plane.
2. Select each item from the Scene Objects list and by clicking its visible center in the viewport.
3. Confirm the selected item is highlighted in the list.
4. Drag a selected object and confirm it moves across the ground plane.
5. Delete a selected object and confirm it disappears.

## Transforms, lighting and quality
1. Change position, Y rotation, scale, color and surface brightness, then choose **Apply changes**.
2. Adjust light intensity and background color.
3. Switch between Low, Balanced and High preview quality.
4. Confirm the scene remains interactive at Low quality.

## Save and restore
1. Refresh the page and confirm the current scene is restored from this browser's local storage.
2. Export a `.paulscene.json` file.
3. Create a new scene, then import the exported file.
4. Confirm object types, names, positions, rotation, scale and colors are restored.

## Pass criteria
- No blank viewport or WebGL initialization error.
- Camera orbit, pan and zoom work.
- Cube, sphere and ground plane render.
- Selection, transform controls, delete and import/export work.
- Low quality remains usable on the target laptop.
- Record approximate FPS and any browser slowdown. Do not mark the hardware performance exit check passed until this is tested on the actual laptop.

## Known limitations
This is a lightweight WebGL 1 primitive editor. It is not yet a full DCC application: no mesh sculpting, UV editing, physically based material system, shadow maps, rigged character skinning, animation playback or movie rendering. Scene JSON is currently a standalone viewport scene file; integration with the larger story/project bundle is a later milestone.
