# PAUL AI STUDIOS — Combined Batches 6–7

## Objective
Connect character performance, screenplay dialogue, audio cue metadata, rigged stage playback and scene-to-movie delivery into one practical local workflow.

## Integrated handoff
1. Open **Production Hub** and load the project bundle and selected scene-production manifest.
2. Prepare and export the one-file Stage handoff.
3. Open **3D Scene Stage** and import the handoff. The Stage resolves project characters, available rigs, poses, selected animation tracks, environment and shot cameras.
4. Export the scene as a numbered PNG sequence ZIP.
5. Open **Movie Production** and add the Stage ZIP as a scene.
6. The ZIP timing metadata sets the movie frame rate and image hold timing. Selected screenplay dialogue is imported as timed subtitles.
7. Add the locally rendered WAV files. If a filename matches an audio cue in the imported metadata, Movie Production pre-fills its scene-relative start time and volume.
8. Add music/effects as needed, preview and export a WebM movie.

## Metadata included in Stage ZIP
- Project and scene identifiers and scene name.
- Frame rate, duration, frame count and aspect ratio.
- Shot list and camera metadata.
- Selected screenplay dialogue: dialogue ID, character ID, text, emotion, start and duration.
- Selected audio cue metadata: cue/dialogue/character IDs, output filename, start, duration, volume and emotion.

The ZIP does not contain audio recordings. Audio files stay on the user's computer and must be selected in Movie Production. Subtitle duration is estimated when screenplay/audio timing is missing. If scenes are reordered after import, users should review subtitle and soundtrack offsets.


## Additional Batch 6–7 improvements
- Stage blocking placements now apply all three actor position coordinates and actor Euler rotation to the articulated skeleton.
- When a character has no explicit joint track for a bone, the Stage supplies lightweight procedural blocking motion for idle, walk, run, wave, turn, dance and fight actions. Explicit joint tracks take precedence for the matching bone.
- Stage actors use Character Library appearance data (skin, hair, clothing colour, height and broad/average/slim build).
- Procedural face preview responds to supported expression labels and a numeric `blink` expression property, including simple eyebrow movement.
- Environment props render according to their stored kind (vegetation, buildings, furniture, water/terrain, rocks, decorations or primitive geometry).
- Movie Assembly now imports Stage ZIP dialogue cues as timed subtitles, overlays subtitles in preview and WebM export, and matches selected local audio files to cue filenames to prefill scene-relative timing and volume.
- Movie Assembly timeline backups preserve subtitle cues and audio cue metadata. Media files themselves are still reselected after restoring a backup.

## Current limitations
- Stage characters use procedural articulated segments, not continuous skinned character meshes.
- Face and viseme previews are approximate; this is not phoneme-level alignment.
- Stage environment props are simplified low-poly representations.
- The movie exporter currently produces WebM, not MP4.
- Browser rendering, codec support, memory use and export speed have not yet been verified on the target Lenovo Windows 10 laptop.

## Verification checklist
- [ ] Production Hub handoff imports in Stage.
- [ ] Selected rig and animation tracks appear on the shared timeline.
- [ ] Shot cameras follow manifest shot boundaries; manual orbit still works.
- [ ] Stage ZIP contains numbered PNGs and valid sequence metadata.
- [ ] Dialogue metadata is exported only for manifest-selected dialogue.
- [ ] Audio metadata is exported only for manifest-selected cues.
- [ ] Movie Production imports the ZIP and honors FPS timing.
- [ ] Dialogue subtitles are added at the scene's global timeline offset.
- [ ] Matching audio filenames prefill cue timing and volume.
- [ ] Manual subtitle/audio edits still work.
- [ ] A short WebM export completes without errors on the target laptop.

## Honest completion status
The metadata and handoff integration is implemented in code. These batches are not fully signed off until the verification checklist has been run in a real browser and on the target laptop.
