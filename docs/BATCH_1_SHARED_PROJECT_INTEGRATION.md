# Batch 1 — Shared project integration

## Implemented
- Added `studio/shared-project.js`, a browser-only bridge over the existing `paul-ai-studios-local` IndexedDB database. It exposes project listing, retrieval, active-project resolution, save/update, and duplicate-safe collection upserts.
- Project Workspace now uses the same database as My Projects, lists and opens saved projects, saves combined bundles into that library, and exports/imports portable backups.
- Successful JSON imports in Project Workspace now save automatically to My Projects.
- Story & Screenplay Studio continues its local autosave and also writes the story bible, cast, scenes, dialogue and storyboard data into the active project's `story` field.
- Character Library writes saved character records into the active project's `characters` collection.
- Environment Studio writes its environment contract and props into the active project's `environments` collection.
- Animation Studio writes its joint tracks into the active project's `animation_tracks` collection.
- Scene Production Studio opens the active project automatically and saves validated scene manifests in the shared `production_manifests` collection.
- Production Hub automatically opens the active project and its most recently saved scene manifest.
- Audio & Performance imports audio cue metadata and lip-sync/performance tracks into the active project's shared collections.

## Shared project contract
- Database: `paul-ai-studios-local`
- Object store: `projects`, keyed by `project_id`
- Last active project pointer: `localStorage['paul-ai-studios-last-project']`
- Collections: `characters`, `environments`, `scenes`, `animation_tracks`, `rigs`, `poses`, `audio_cues`, `production_manifests`, `assets`; story bible stored in `story`.

## Verification
- JavaScript syntax compilation passed for the shared bridge and all six updated workspaces.
- This is static syntax validation only. Actual IndexedDB persistence, browser compatibility, cross-page behavior and laptop performance still require end-to-end browser testing.
- Existing browser localStorage data remains in each studio as a fallback; it is not automatically migrated into the shared project until the user saves or imports from that studio.
