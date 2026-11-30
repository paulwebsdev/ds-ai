# Phase 10 — Scene Frame Renderer

## What it does
- Imports a combined `.paulfilm.json` project and a matching `.paulscene-production.json` scene package.
- Draws a lightweight perspective, low-poly 3D-style scene preview in a local Canvas 2D renderer.
- Uses project character appearance records, environment biome and props, camera shot framing, and selected character position/scale animation tracks.
- Supports 16:9, 9:16 and square output, preview quality/resolution controls, a time scrubber and playback.
- Exports a single PNG frame or a contact-sheet PNG of selected timestamps.

## Run
1. Export a project bundle from Project Workspace.
2. Build and export a matching scene package from Scene Production Studio.
3. Open Frame Renderer and import both files.
4. Select a shot and output aspect/resolution.
5. Scrub time or play the preview, then export a PNG or contact sheet.

## Honest limitations
This is an early software-rendered 3D-style preview using projected procedural shapes. It is not a full polygon mesh renderer, does not deform rigged characters, does not evaluate joint-rotation or viseme tracks, and does not mix WAV audio. It exports still PNGs/contact sheets, not a finished MP4 or GIF. Lighting and shadows are stylized approximations. Keep resolution low on the target 4 GB laptop; performance has not yet been measured on that device.
