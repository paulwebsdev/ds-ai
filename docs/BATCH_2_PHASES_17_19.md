# Batch 2 — Phases 17–19

## Phase 17 — Scene Render Studio
Import the project bundle, a matching Scene Production manifest and optionally the Scene Integration blocking layout. Preview a stylized 2.5D scene with cast, environment props, actor positions and action cues. Export a PNG still, contact sheet or up to 60 numbered PNG frames for Movie Assembly.

## Phase 18 — Story Production Assistant
Enter a premise, genre, setting, target duration and optional project cast. Generate an editable six-beat, three-act outline with scene headings, action descriptions, durations and storyboard shot suggestions. Export `.paulstory.json` and screenplay TXT. The outline is created by deterministic offline templates, not an LLM or neural model.

## Phase 19 — Audio & Performance Studio
Import Voice Studio cue metadata and lip-sync tracks. Add local audio files, arrange dialogue/music/ambience/effects with start offsets, gain and fades, preview overlapping tracks, render a local WAV mix up to 90 seconds, and export audio timeline metadata and combined viseme tracks. Keep source audio files with the timeline export.

## Automated checks
Run from the repository root on Windows:
```bat
set PYTHONPATH=src
py -3 -m unittest discover -s tests -v
```
New tests: `tests/test_batch_2.py` and `tests/test_audio_timeline.py`.

## Manual checks
- [ ] Import a real project bundle and matching production manifest in Scene Render Studio.
- [ ] Import a blocking layout and verify actors appear in the correct positions.
- [ ] Export a still, contact sheet and a short frame sequence; add the frames to Movie Assembly.
- [ ] Generate an outline from a real premise, edit its beats, export JSON and import it into Project Workspace.
- [ ] Import dialogue cues and WAV files into Audio & Performance Studio.
- [ ] Arrange overlapping voice and music, adjust gain/fades, preview and render a short WAV mix.
- [ ] Import lip-sync tracks and export the combined animation tracks.
- [ ] Test on the target Lenovo at Draft/480–640px with short scenes and audio clips.

## Known limitations
The scene renderer is a stylized 2.5D canvas renderer, not a full 3D mesh renderer or continuous skinned character pipeline. Story generation is deterministic template assistance, not AI/LLM generation. Lip-sync timing is approximate and no phoneme recognition or expressive voice cloning is included. WAV rendering is capped at 90 seconds to limit memory use. Real browser and target-laptop testing remains required.
