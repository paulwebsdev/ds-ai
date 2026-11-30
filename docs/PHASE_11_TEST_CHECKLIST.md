# Phase 11 — Movie Assembly

## Workflow
1. Export individual PNG frames or a contact sheet from Frame Renderer. For an animation, render individual frames and name them in playback order (0001.png, 0002.png, ...).
2. Open Movie Assembly Studio and add each scene's frames as a separate scene group.
3. Add voice, music and sound-effect files; adjust each track's start offset and volume.
4. Choose frame rate and output resolution, preview, then export a local WebM video.
5. Export the movie timeline JSON to preserve the edit plan. Keep original media files because the timeline JSON stores file names/references, not media bytes.

## Current implementation
- Browser-local timeline with ordered scene groups.
- Still-frame sequence playback at selected FPS.
- Local audio mixing using Web Audio API.
- Canvas capture and MediaRecorder WebM export; no external API or cloud processing.
- Python timeline contract and regression tests.

## Limitations
- WebM is the supported export; MP4 encoding is not included.
- This is frame-sequence assembly, not a full non-linear editor. Crossfades, transitions, subtitles, per-scene audio ducking and waveform editing are future improvements.
- Browser export runs in real time and can be slow. Use 480p/640x360, 8–12 FPS and short sequences on the target 4 GB laptop.
- Browser MediaRecorder, Web Audio, memory and codec support vary. Use a current desktop Chrome or Edge, test a short clip first, and do not close the tab during export.
- Imported stills are treated as frames. Contact sheets are single composite images and will appear as one frame; use individual PNG frames for motion.
