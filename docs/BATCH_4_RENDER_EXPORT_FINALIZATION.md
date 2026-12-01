# Batch 4 — Rendering, Movie Export & Finalization

## Implemented in this release
- Movie Production connects to the active IndexedDB project and restores saved movie-production settings.
- Production plans can be exported as JSON and saved into the active project's export metadata.
- A successful Movie Production WebM export records the output filename, byte size, dimensions, frame rate, frame count, duration and export timestamp in project metadata.
- Movie Assembly connects to the active project, restores saved timeline settings and subtitles, and saves the movie timeline metadata back into the project.
- A successful Movie Assembly WebM export records output metadata in the project.
- Both movie export routes enforce a 1,200-frame safety cap to reduce the chance of exhausting memory on low-resource computers.
- Source frames and audio remain local files; project metadata stores filenames and timing, not the media bytes. Re-select original media after reload or keep the original files with the project backup.
- Existing stage ZIP import, dialogue subtitle handoff, scene reordering, soundtrack tracks, and local WebM recording remain available.

## Product limits
- Export format is WebM in supported browsers, not MP4.
- The current pipeline renders from generated PNG frames / scene ZIPs. It is not neural text-to-video or a full cinematic 3D renderer.
- The 1,200-frame guard is a maximum, not a performance promise. On the target 4 GB RAM Lenovo, start with 480p, 6–8 FPS and a 5–10 second scene (roughly 30–80 frames).
- Browser codec support and recording performance vary by browser and device.

## Final verification checklist
1. Open My Projects and select the active film.
2. Create screenplay dialogue, characters, environment, animation and a scene production manifest.
3. Render a short scene from 3D Scene Stage and export its ZIP.
4. Add that ZIP to Movie Assembly or Complete Movie Production.
5. Select the matching WAV/MP3 audio files and preview subtitles.
6. Export a short WebM and play it locally.
7. Reload the project and verify its timeline/export metadata remains available.
8. Repeat on the Lenovo at low resolution before attempting longer films.
