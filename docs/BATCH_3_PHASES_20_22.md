# Batch 3 — Phases 20–22

## Phase 20 — Complete Movie Production
- Added `studio/movie-production.html`.
- Builds an ordered film from image sequences grouped into scenes.
- Supports scene ordering, cut/crossfade transitions, scene captions, timed subtitles, audio start offsets, gain and fade-in/fade-out automation.
- Previews the sequence and records a local WebM using Canvas capture, MediaRecorder and Web Audio.
- Exports a production-plan JSON. Source image/audio files remain external and must be selected again after reopening a plan.
- WebM only; not MP4. Crossfade is a lightweight visual overlap, not a broadcast-grade transition system.

## Phase 21 — Series and Studio Organization
- Added `studio/series-manager.html`.
- Stores a series bible and episode list in browser localStorage.
- Tracks episode number, title, production status and continuity notes.
- Supports editing, deleting, import and export of a portable series backup.
- This is a separate lightweight series register; it does not yet automatically bind episode files to project bundles.

## Phase 22 — Windows launch and final hardening
- Added `START-PAUL-AI-STUDIOS.bat`, a portable launcher that opens the dashboard in Microsoft Edge or the default browser.
- No installer, Python runtime, Electron or background server is required for the static browser workspaces.
- The launcher does not make browser storage portable; project/series backups must still be exported.
- Automated Python tests and JavaScript syntax checks are required. Actual target-laptop rendering and codec checks remain manual.

## Low-resource settings
Start with 480p, 8–12 FPS, short sequences and audio clips under 60–90 seconds. Close other browser tabs. Increase quality only after a successful short export.

## Manual verification
See `docs/BATCH_3_TEST_CHECKLIST.md`.
