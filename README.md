# PAUL AI STUDIOS

A local-first toolkit for creating lightweight 3D animated stories and short films.

## Project principles
- No paid AI APIs, subscriptions, cloud GPU, Kaggle, or Colab.
- The application runs locally; internet is needed only to obtain approved software/assets.
- Low-resource mode is the default and targets modest Windows laptops.
- Start with procedural 3D scenes, reusable characters, deterministic animation, and structured story data. Neural text-to-video is not part of the first milestone.
- Every engine communicates through versioned internal data contracts.
- Existing project files must remain readable as the format evolves.

## Current milestone
**Early prototype milestone.** The repository now contains a dependency-free Python core, data contracts, browser-based creative workspaces, and automated regression tests. Hardware testing and integration into a true 3D rendering/animation pipeline remain outstanding.

## Requirements
- Python 3.10 or newer
- Windows 10, Linux, or macOS
- No third-party Python packages required for the foundation

## Run on Windows
Open Command Prompt in this folder:

```bat
py -3 --version
set PYTHONPATH=src
py -3 -m unittest discover -s tests -v
py -3 -m paul_ai --help
py -3 -m paul_ai add-scene projects/my-first-story "Opening Scene" --duration 15
py -3 -m paul_ai list-scenes projects/my-first-story
```

If the Python launcher is unavailable, install Python 3.10+ from the official Python website and enable the launcher during setup.

## Create a project
```bat
py -3 -m paul_ai create-project "My First Story" --output projects
py -3 -m paul_ai inspect-project projects/my-first-story
```

## Repository map
- `src/paul_ai/` — application core, project/scene/character/rig/pose/animation/story/environment data contracts
- `tests/` — regression tests
- `docs/` — roadmap, architecture, and development rules
- `projects/` — local story projects (not committed by default)
- `assets/` — approved reusable assets
- `exports/` — rendered output

## Local Studio Shell (Phase 1)
Open `studio/app.html` in a current Chrome or Edge browser to create, save, close, reopen, browse and back up projects on this device. Projects are stored in the browser's IndexedDB database; they are not uploaded. Use **Export backup** or **Export all projects** before clearing browser data or switching browsers. Import a `.paulfilm.json` backup to restore a project. Studio settings are stored locally too. This is a browser-based local workspace, not a packaged Windows desktop installer.

## Story & Screenplay Studio (Phase 6)
Open `studio/screenplay-studio.html` from the dashboard. Create a three-act story outline, manage a cast linked to Character Library IDs, write scene headings and action, add dialogue with emotion and parentheticals, and plan storyboard panels with shot type, camera notes and duration. The workspace autosaves in browser storage and exports portable `.paulstory.json` data plus a formatted screenplay `.txt`. It uses deterministic templates and creator-authored text; it is not an AI story generator and storyboard panels are written shot plans, not generated images. Import story JSON into Project Workspace, and import the matching characters separately so dialogue references validate.

## Browser workspaces
Open `studio/dashboard.html` for all creative workspaces. Start with Project Workspace to combine the individual JSON exports into one portable `.paulfilm.json` project bundle. The browser tools are lightweight local HTML prototypes; no external AI APIs or runtime services are used.

## Integrated project workspace
Open `studio/project-workspace.html`. Import story, character, environment, scene, animation-track and audio-cue JSON exported by the other workspaces, then export one project bundle. The Python project validator checks IDs and important cross-references. The browser workspace does not upload data and does not yet render a movie.

## 3D Scene Builder (Phase 2)
Open `studio/scene-builder.html` in a modern browser. It now uses the browser's built-in WebGL renderer (no CDN or external runtime) for a lightweight 3D viewport. It supports cube/sphere/ground-plane primitives, camera orbit/pan/zoom, object selection, ground-plane dragging, position/rotation/scale/color controls, adjustable light/background, grid/axes toggles, Low/Balanced/High preview quality, browser-local scene autosave and `.paulscene.json` import/export. The editor is a primitive-scene foundation, not a complete 3D modelling or movie-rendering application. Run `docs/PHASE_2_TEST_CHECKLIST.md` on the target laptop and record FPS before declaring hardware acceptance.

## Character Library (Phase 3)
Open `studio/character-library.html` to create and manage reusable character definitions. It includes five starter appearance presets, skin/hair/clothing colours, hair style, body build, height, story role, continuity notes, safe duplication, browser-local persistence, single-character JSON import/export and full-library backup. The Python character contract validates identity and appearance data and creates scene-placement records that reference a character definition instead of copying it. The 2D library illustration is a design aid, not a 3D rigged model.

## Rig Workshop
Open `studio/rig-workshop.html` to create a 20-bone humanoid skeleton, link it to a character ID, pose joints, and export rig + pose JSON. Import that JSON into Project Workspace. This is rig metadata and a skeleton preview; mesh skinning and 3D deformation are not implemented yet.

## Animation timeline
Open `studio/timeline.html` to create keyframe tracks for transforms, expressions and visemes, then export timeline JSON. The current preview advances the timeline clock; it does not yet animate a rigged character.

## Animation Studio (Phase 4)
Open `studio/animation-studio.html` to preview repeatable idle, walk, run, wave and turn actions on a lightweight articulated 2D skeleton. Edit joint-rotation keyframes, scrub or play the action, and export/import `.paulanim.json` files. The Python animation engine evaluates numeric, vector, step and smooth keyframes and provides reusable action presets. These tracks are renderer-independent and can be imported into Project Workspace. This is a 2D skeleton preview; rig-to-3D-mesh deformation and final movie rendering are not implemented yet.

Run `docs/PHASE_4_TEST_CHECKLIST.md` to verify built-in actions, scrubbing, keyframe editing, import/export and laptop performance.

## Environment Studio (Phase 5)
Open `studio/environment-studio.html` to build reusable low-poly 3D locations in the native WebGL 1 viewport. Starter location presets include an African village, ancient forest, red desert, modern city, mountain valley, tropical coast and mystic realm. Add and arrange buildings, vegetation, rocks and terrain; adjust transforms, colors, lighting, biome, palette and time of day; and save locally. Export `.paulenv.json` environment definitions for import into Project Workspace. The Python environment contract includes biome presets, reusable prop metadata and validation. The viewport uses simple cube/sphere geometry; it is a low-poly set-layout foundation, not a detailed landscape sculptor or final movie renderer. Run `docs/PHASE_5_TEST_CHECKLIST.md` on the target laptop.

## Graphics hardware test
Open `studio/index.html` directly in a modern browser while online or offline. It uses built-in WebGL and no external libraries. Check that the cube rotates and note the approximate FPS shown below the preview.

## Current limitations
This foundation does not yet generate AI images, neural video, voices, or finished films. The first procedural WebGL2 character preview is now in place, but performance must still be measured on the actual laptop. Rig-to-mesh skinning, joint-driven 3D deformation and movie export remain unfinished. The Phase 4 Animation Studio now plays and edits repeatable actions on a 2D skeleton preview.

## Dialogue & Voice Studio (Phase 7)
Open `studio/voice-studio.html` from the dashboard. Import screenplay dialogue from a `.paulstory.json` file, preview available browser/system voices, and export a `.paulvoice.json` job. On Windows 10, run `tools/render-voices.ps1` in PowerShell to generate WAV clips using installed Windows System.Speech voices, without a cloud service or paid API. See `docs/PHASE_7_TEST_CHECKLIST.md` for the exact command. The browser preview and PowerShell renderer are separate; voice availability varies by device. This is basic system TTS, not cinematic voice acting, and audio cue JSON does not embed the WAV files.

## Lip-Sync Studio (Phase 8)
Open `studio/lipsync-studio.html` from the dashboard. Import audio cue metadata from Voice Studio, select the matching rendered WAV file, read its duration, generate approximate mouth-shape events, preview the mouth indicator alongside playback, and export a `.paullipsync.json` bundle or viseme animation tracks. The deterministic local engine is in `src/paul_ai/lipsync.py`. It maps letters to broad viseme groups and spreads them over the supplied audio duration; it does not perform true phoneme recognition or forced alignment. Actual 3D face deformation is a later renderer integration task. See `docs/PHASE_8_TEST_CHECKLIST.md`.


## Scene Production Studio (Phase 9)
Open `studio/scene-production.html` from the dashboard and import a combined `.paulfilm.json` project. Select a scene and its cast/environment, arrange ordered camera shots with durations, then select screenplay dialogue, matching audio cues and character animation tracks. Validate and export a versioned `.paulscene-production.json` manifest or a plain-text shot report. This is a scene-assembly and validation stage; it does not yet render animated 3D frames or a finished MP4. See `docs/PHASE_9_TEST_CHECKLIST.md`.


## Scene Frame Renderer (Phase 10)
Open `studio/frame-renderer.html` from the dashboard. Import a project bundle and its matching scene-production manifest to preview a perspective low-poly 3D-style scene, scrub simple character position/scale tracks, choose 16:9, 9:16 or square framing, and export a PNG still or contact sheet. This is an early software-rendered preview built from projected procedural shapes; it is not a full mesh/rig renderer and does not export MP4 or mix audio. See `docs/PHASE_10_TEST_CHECKLIST.md`.


## Movie Assembly Studio (Phase 11)
Open `studio/movie-assembly.html` from the dashboard. Arrange PNG/JPG frames into ordered scene groups, add audio files with start offsets and volume, choose output FPS/resolution, preview and export a locally recorded WebM video using Canvas capture, MediaRecorder and Web Audio. Export a `.paulmovie.json` timeline to preserve edit metadata. Keep source media files separately. WebM is currently supported; MP4 encoding and advanced editing transitions are not implemented. See `docs/PHASE_11_TEST_CHECKLIST.md`.


## Character Animation Renderer (Phase 12)
Open `studio/character-animation-renderer.html` from the dashboard. Import a humanoid rig/pose, import animation or lip-sync tracks, apply Idle/Walk/Run/Wave/Turn presets, preview the articulated character and export numbered PNG frames for Movie Assembly. This is a lightweight 2D articulated puppet renderer using Z-axis rotations, not a full 3D skinned-mesh renderer. See `docs/PHASE_12_TEST_CHECKLIST.md`.


## 3D Character Animator (Phase 13)
Open `studio/3d-character-animator.html` from the dashboard. Import the 20-bone rig and pose exported by Rig Workshop, then import joint animation tracks or use Idle/Walk/Run/Wave/Turn presets. The native WebGL2 viewport displays articulated procedural 3D body segments with playback, scrubbing, orbit/zoom controls and appearance colours. Export the current rig pose as JSON. This is a lightweight skeletal 3D preview, not production mesh skinning: torso/face deformation, full X/Y joint rotation, true facial lip-sync, final scene integration and movie export are still future work. Test WebGL2 compatibility and performance on the target Lenovo using `docs/PHASE_13_TEST_CHECKLIST.md`.


## Batch 1 — Character, environment and animation integration (Phases 14–16)
Open `studio/scene-integration-studio.html` from the dashboard. Import a Project Workspace `.paulfilm.json`, select a scene, load its cast and environment, place actors on the stage, adjust facing/scale, assign idle/walk/run/wave/fight/dance/turn blocking, play or scrub the timeline, validate references and export `.paulblocking.json`. The new `src/paul_ai/scene_runtime.py` evaluates hierarchical rig joint rotations into world-space bone positions and rotations. This batch connects the production workflow, but the stage is a lightweight blocking preview rather than a final 3D scene renderer; action labels are production instructions, not finished cinematic animation. Run `docs/BATCH_1_TEST_CHECKLIST.md` and `py -3 -m unittest discover -s tests -v` to check the new contracts.


## Batch 2 — Scene rendering, story assistance and audio (Phases 17–19)
- **Scene Render Studio** (`studio/scene-render-studio.html`): imports the project bundle, scene-production manifest and optional actor-blocking layout; previews a lightweight stylized 2.5D scene and exports PNG stills, contact sheets or numbered frames for Movie Assembly. It is not a full skinned 3D renderer.
- **Story Production Assistant** (`studio/story-production-assistant.html`): creates an editable six-beat, three-act outline from a creator premise using deterministic offline templates; exports `.paulstory.json` and screenplay TXT. It is not a neural/LLM story generator.
- **Audio & Performance Studio** (`studio/audio-performance-studio.html`): imports voice cue and lip-sync metadata, arranges local audio clips with gain and fades, previews overlapping dialogue/music/effects, exports a mixed WAV (up to 90 seconds) and exports audio/viseme timeline metadata. It does not perform phoneme recognition; imported lip-sync remains approximate.
- Python contracts: `scene_renderer.py`, `story_assistant.py`, and `audio_timeline.py`. Tests: `tests/test_batch_2.py` and `tests/test_audio_timeline.py`.
- Manual browser and target-laptop performance checks remain required. Keep the first tests at 480–640px, Draft quality, short scenes and short audio clips.

## Batch 3 — Movie production and studio organization (Phases 20–22)
- **Complete Movie Production** (`studio/movie-production.html`): assemble ordered image sequences into scenes, add cut/crossfade transitions, captions, timed subtitles and audio with offsets, gain and fades; export local WebM.
- **Series & Episode Manager** (`studio/series-manager.html`): keep a local series bible and episode register with production status and continuity notes; import/export backups.
- **Windows launcher** (`START-PAUL-AI-STUDIOS.bat`): opens the static dashboard in Edge/default browser without a Python runtime or Electron. WebM codec and laptop export speed need manual testing.

## Batch 4 — Scene performance, motion and shot planning (Phases 23–25)
- **Scene Performance Studio** (`studio/scene-performance-studio.html`): combine project, scene manifest, optional blocking and joint tracks; preview cast as articulated 2D puppets and export PNG frame sequences.
- **Motion Library Studio** (`studio/motion-library.html`): create reusable Idle/Walk/Run/Wave/Turn keyframe clips with duration/intensity controls and export `.paulanim.json` tracks.
- **Shot Sequencer** (`studio/shot-sequencer.html`): reorder scene shots, edit shot types/durations and camera/framing notes, then export an updated scene manifest.
- Python contracts: `scene_performance.py`, `motion_library.py`, `shot_sequence.py`; regression tests cover the contracts.
- These are lightweight 2D/procedural production tools, not full 3D mesh skinning, motion capture or AI-generated motion. See `docs/BATCH_4_PHASES_23_25.md` and `docs/BATCH_4_TEST_CHECKLIST.md`.

## Batch 5 — 3D character and scene stage (Phases 26–28)
- **3D Character Animator upgrade:** hierarchical X/Y/Z joint rotations and editable smile, mouth-open and blink controls.
- **3D Scene Stage** (`studio/3d-scene-stage.html`): native WebGL2 multi-character stage, project/manifest/blocking/track import, orbit/zoom camera, simple environment props, basic procedural motion and PNG still/short sequence export.
- **Stage safety contract:** `src/paul_ai/stage_3d.py` bounds output width, FPS and frame count; regression tests cover validation.
- This remains a lightweight procedural stage, not continuous mesh skinning or cinematic rendering. Test on the Lenovo at Low quality and short durations first. See `docs/BATCH_5_PHASES_26_28.md` and `docs/BATCH_5_TEST_CHECKLIST.md`.


## Combined release sprint integration foundation
Open `studio/production-hub.html` from the dashboard to prepare a scene production packet from a project bundle and scene manifest. The Python `paul_ai.production_pipeline` module provides hierarchical rig evaluation, shared-time joint/expression/viseme sampling, and bounded production packet validation. Use low-resource output settings by default. This is an integration foundation; final scene rendering, full mesh skinning, AI generation and target-laptop acceptance remain release gates. See `docs/COMBINED_RELEASE_SPRINT.md`.
