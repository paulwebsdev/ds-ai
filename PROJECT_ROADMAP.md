# PAUL AI STUDIOS — Project Roadmap

## 1. Product goal
Build a local-first desktop 3D animation studio that helps a creator turn a story idea into a scripted, storyboarded, animated and rendered short film or episode. The first target is stylized, low-poly 3D cartoon animation. The project should grow in small, testable stages without breaking earlier work.

## 2. Non-negotiable constraints
- No paid services, subscriptions, hosted GPU notebooks, or cloud GPU rendering.
- No external AI-provider APIs in the application. Engines communicate through internal code interfaces and versioned data contracts; these are not third-party APIs.
- The application must run locally on the user's laptop and should be able to work offline after required software and assets have been downloaded.
- The initial development target is a low-resource Windows 10 laptop with an Intel Core i3-6006U, 4 GB RAM and Intel HD Graphics 520. Performance must be measured, not assumed.
- Default to low-poly assets, small scenes, modest preview resolution and conservative memory use.
- Do not require a phone for development or operation.
- Reuse open-source tools and assets only after checking their licenses and redistribution restrictions.
- Keep rendering, voice and model backends replaceable so a future hardware upgrade does not require rewriting the studio.

## 3. Reality check and first release scope
The current laptop is not a realistic target for training a foundation model or running large text-to-video, image-generation or neural lip-sync models. Those are not promised features for the first release.

The first working product will use procedural 3D construction, reusable character rigs, keyframe/viseme animation, structured story templates and lightweight offline utilities where they fit the hardware. This creates a real movie-making pipeline first. Optional local AI models may be evaluated later, one at a time, only after measuring memory, speed, compatibility and license terms.

## 4. Build phases

### Phase 0 — Project foundation and safety rails
- Establish repository structure, project documentation and development rules.
- Select a minimal toolchain after checking Windows compatibility and laptop performance.
- Add configuration, logging, error handling, version information and a basic test command.
- Define versioned project, character, scene, timeline and dialogue data formats.
- Add sample project data and a small automated regression-test suite.
**Exit check:** a clean checkout can be set up using documented steps, tests pass, and sample project data validates.

### Phase 1 — Studio shell
- Create the local application entry point and simple dashboard.
- Add project create/open/save flows.
- Add a project browser and settings page.
- Keep the interface lightweight; avoid a large framework unless testing proves it is viable.
**Implementation:** Local Studio Shell at `studio/app.html` now provides project creation, browser-local IndexedDB storage, project browsing, open/close, JSON import/export backups, bulk backup export and persistent studio settings.\n**Exit check:** create, save, close and reopen a project without losing data on the target laptop. Code is in place; the real-device browser test is still required before marking Phase 1 fully complete.

### Phase 2 — 3D viewport and graphics foundation
- Build a minimal WebGL viewport with camera, basic lighting and primitive geometry.
- Add camera orbit, pan, zoom, object selection and basic transforms.
- Add low-resource preview quality settings and a graphics status/FPS readout.
- Provide browser-local scene autosave and portable scene JSON import/export.
**Implementation:** `studio/scene-builder.html` now uses native WebGL 1 without external libraries. It supports cubes, spheres and a ground plane; orbit/pan/zoom; object selection and ground-plane dragging; position, Y rotation, scale, color and brightness controls; adjustable light/background; grid/axes toggles; Low/Balanced/High quality; local autosave; and `.paulscene.json` import/export. The graphics test remains at `studio/index.html`.
**Exit check:** a scene opens, controls and save/restore work, and measured performance remains usable on the target laptop. The browser code has been added, but the actual Intel HD 520 performance/compatibility test is still required.

### Phase 3 — Character system
- Start with a small library of original or properly licensed low-poly characters.
- Support identity records, names, proportions, colors, clothing and reusable presets.
- Store character definitions separately from scene placement.
- Add a simple skeleton/rig only after the viewport baseline is stable.
**Implementation:** `studio/character-library.html` now provides five starter appearance presets, editable skin/hair/clothing colours, hair style, body build, height, role and continuity notes; browser-local library persistence; safe duplication; deletion; single-character JSON import/export; and full-library backup. `src/paul_ai/character.py` validates appearance and identity contracts and creates separate scene-placement records referencing character IDs. Automated tests cover presets, cloning, invalid appearance values and placements.
**Exit check:** the same saved character can be placed in two scenes with its identity and appearance intact. Real-device browser testing and full scene-placement integration remain to be verified.

### Phase 4 — Animation system
- Add timeline, tracks, keyframes and interpolation.
- Support basic body movement, turns, walking/standing poses and facial expression states.
- Use a simple viseme set for mouth shapes.
- Keep animation data independent from the renderer.
**Exit check:** a character performs a repeatable short action and the animation can be saved and reopened.

**Implementation:** `studio/animation-studio.html` now previews repeatable idle, walk, run, wave and turn actions on a lightweight articulated 2D skeleton. It supports playback, scrubbing, FPS selection, custom joint-rotation keyframes, browser-local autosave, and `.paulanim.json` import/export. `src/paul_ai/animation.py` now evaluates scalar/vector tracks with linear, smooth and step interpolation and generates renderer-independent action presets. Automated tests cover interpolation and action presets. The existing generic Timeline remains available for transform, expression and viseme tracks.
**Limitations:** the preview is 2D and does not yet deform the procedural WebGL2 3D character mesh. Facial expression and viseme channels remain data-only; audio-driven lip-sync is Phase 8.
**Exit check:** repeatable actions can be played, exported, imported and evaluated; hardware performance and integrated 3D character playback still require verification.

### Phase 5 — Environment system
- Create reusable low-poly locations and props.
- Support scene layout, object placement, simple materials, lights and background settings.
- Provide reusable environment presets.
**Exit check:** a saved environment can be reused in another scene without duplicating its source definition.

**Implementation:** `studio/environment-studio.html` now provides a native WebGL 1 low-poly environment viewport with starter presets for African village, ancient forest, red desert, modern city, mountain valley, tropical coast and mystic realm. It supports reusable terrain/building/vegetation set pieces, object selection and transforms, color/brightness, camera orbit/pan/zoom, lighting controls, biome/palette/time-of-day settings, browser-local autosave, and `.paulenv.json` import/export. The export preserves terrain and prop IDs so environment definitions can be imported into Project Workspace. `src/paul_ai/environment.py` adds biome presets and stricter environment/prop validation, with automated tests.
**Limitations:** starter geometry is built from cubes and spheres; detailed terrain sculpting, texture maps, advanced shadows, foliage systems and final scene rendering are not implemented. Browser rendering/performance still requires testing on the target Lenovo laptop.
**Exit check:** export an environment, import it into Project Workspace, validate its props and references, and verify it can be reused in more than one scene without duplicating its source definition.

### Phase 6 — Story and screenplay tools
- Accept a story premise and let the creator edit structured story beats, scenes and dialogue.
- Begin with deterministic templates and rule-based assistance; do not label this as generative AI.
- Add screenplay, character list, scene list and storyboard views.
- Preserve creator edits and provide explicit regenerate/undo behavior if assistance is added.
**Exit check:** a story can be represented as editable scenes and dialogue in a saved project.

**Implementation:** `studio/screenplay-studio.html` now provides a browser-local story and screenplay workspace: story bible (title, genre, logline, theme, setting, tone), cast entries linked to Character Library IDs, three-act scene outline templates, editable scene headings/action/duration/transitions, dialogue with emotion and parenthetical delivery notes, storyboard shot panels with camera notes and durations, screenplay preview, JSON import/export and formatted TXT export. The workspace autosaves locally. `src/paul_ai/story.py` now validates story beats, dialogue and storyboard panels; project validation calls the story validator and preserves the existing dialogue-to-project-character reference checks. Regression tests cover storyboard panel creation and invalid/duplicate story data.
**Limitations:** outline generation is a deterministic starter template, not generative AI. Storyboard panels are written shot descriptions, not generated drawings. No screenplay pagination, automatic script breakdown, or AI writing model is included.
**Exit check:** create a story with three acts, link cast IDs, add scenes/dialogue/storyboard panels, export/import the story JSON, import it into Project Workspace alongside the matching character definitions, and pass project validation.

### Phase 7 — Dialogue and offline voice
- Add dialogue records linked to characters and scene timeline events.
- Evaluate lightweight offline text-to-speech options for Windows and the target hardware.
- Keep generated audio optional; allow imported audio files.
- Store voice settings and audio references in the project.
**Exit check:** dialogue can be played or attached to a scene without requiring an online service.

**Implementation:** `studio/voice-studio.html` imports dialogue from screenplay JSON, previews voices exposed by the browser's installed speech system, and exports versioned `.paulvoice.json` jobs plus audio cue metadata. `tools/render-voices.ps1` uses Windows `System.Speech` to generate local WAV files from a job without external APIs. `src/paul_ai/audio.py` now defines voice-profile and audio-cue contracts, with regression tests.
**Limitations:** this is basic system text-to-speech, not cinematic voice acting. Browser preview is not guaranteed offline, Windows voice availability varies, and the actual PowerShell renderer still needs testing on the target Lenovo. Emotion is retained as metadata and does not guarantee expressive delivery. WAV files are generated separately and are not embedded in the project JSON.
**Exit check:** import screenplay dialogue, preview a local voice, render WAV clips with the Windows script, play the WAVs, and attach their references to a project.

**Integration update (Batch 3):** Voice Studio now connects to the active local project, can load screenplay dialogue automatically, and saves exported cue metadata into the project's `audio_cues` collection. Lip-sync Studio restores project cues and persists generated viseme tracks into `animation_tracks`. Audio & Performance Studio restores saved cues/viseme tracks and includes project IDs and cue metadata in its timeline export. This is timing-by-text estimation, not phoneme recognition; audio files remain local and must be selected again for mixing after a page reload.

### Phase 8 — Lip-sync
- Map dialogue timing or supplied audio timing to mouth visemes.
- Start with manual timing and simple timing assistance.
- Avoid neural video lip-sync models in the first release.
**Implementation:** `src/paul_ai/lipsync.py` now maps dialogue letters to broad mouth-shape groups, distributes those events across a supplied WAV duration, and converts them into step-interpolated `viseme` animation tracks. `studio/lipsync-studio.html` imports audio-cue metadata, accepts a matching WAV file, reads its duration, generates and previews mouth-shape events during audio playback, and exports individual lip-sync bundles or animation tracks. Regression tests cover timing boundaries, offsets, repeated shapes and track validity.
**Limitations:** this is deterministic text-to-viseme timing, not waveform analysis, phoneme recognition or forced alignment. The preview is a simple mouth indicator, not actual 3D face deformation. A facial rig/renderer must later consume the tracks to animate the character mesh.
**Exit check:** import audio cues, match a WAV, generate viseme events, preview them against playback, export the tracks, and verify the data can be imported into a project.

### Phase 9 — Scene production
- Connect story scenes, characters, environments, dialogue and animation.
- Provide a scene checklist and a basic shot/camera setup.
- Make scene generation explicit and reversible; never overwrite user work silently.
**Exit check:** one complete scene can be assembled from saved project assets.

### Phase 10 — Rendering and movie assembly
- Render image sequences or short clips at conservative preview settings.
- Evaluate a local video assembly tool only after checking installation size, compatibility and memory use.
- Add output presets for vertical short-form and horizontal video.
- Keep source scene data so a movie can be re-rendered.
**Exit check:** export a short, playable animated clip locally.

### Phase 11 — Integrated studio workflow
- Connect the story, character, environment, animation, dialogue, scene and movie tools in one guided workflow.
- Add progress indicators, validation and actionable error messages.
- Add sample projects and a first-run tutorial.
**Exit check:** a creator can go from a story idea to a short exported animation using the studio.

### Phase 12 — Advanced capabilities (only after the core is stable)
- Evaluate optional small local language models or other local models.
- Consider additional rigs, procedural character variation, advanced lighting and effects.
- Improve rendering performance and batch production.
- Add episode/series continuity tools, character bibles and reusable locations.
- Consider larger-model support only on hardware that can realistically run it; never make cloud inference a hidden requirement.

## 5. Current implementation notes\n- Phase 1 Studio Shell is implemented in `studio/app.html`. It stores project bundles and settings in browser IndexedDB, supports create/open/close, project browsing, import/export and all-project backup. It is a browser-local app shell, not a packaged Windows installer. Browser storage is tied to the browser/device profile; users should keep exported backups. Target-laptop verification remains outstanding.
- Project Workspace combines exported story, character, environment, scene, animation-track and audio-cue JSON into one portable `.paulfilm.json` bundle in the browser. It does not upload files.
- The Python project contract includes these pipeline collections and validates unique character/environment/scene IDs plus scene-to-character/environment and animation-to-target references.
- Existing v1 projects that predate the new optional collections remain loadable. The format version remains unchanged because the additions are optional and backward-compatible.
- The browser workspace is an integration prototype, not yet a full renderable movie. Native file save/load and a complete renderer remain future work.
- A 20-bone humanoid rig contract and Rig Workshop prototype now create skeleton hierarchies and joint poses. Project bundles validate rig/character/pose references and can import the rig + pose export.\n- A native WebGL2 procedural low-poly humanoid preview now renders directly in the browser without external libraries or model downloads. It supports camera orbit/zoom and basic appearance/proportion controls. The mesh is not yet bound to the rig; skinning, joint-weight painting, joint-driven 3D deformation and inverse kinematics remain future milestones.

## 6. Milestone order
1. Repository foundation and tests.
2. Local project create/save/open.
3. First 3D viewport scene.
4. First reusable character.
5. First character animation.
6. First reusable environment.
7. First structured screenplay/storyboard.
8. First dialogue playback.
9. First viseme lip-sync preview and export.
10. First complete animated scene.
11. First locally exported short clip.
12. Integrated studio workflow.

## 7. Definition of done for every phase
A phase is not complete just because code was added. It must have:
- A working demonstration.
- Tests for important behavior.
- Updated documentation.
- A sample project or reproducible test case where applicable.
- A performance check on the target laptop.
- No known regression in previously completed milestones.

## 8. Out of scope for the initial release
- Training a Pixar-scale or foundation video model from scratch.
- Promising photorealistic or studio-grade neural text-to-video on 4 GB RAM.
- Dependence on Kaggle, Colab, remote desktops, paid APIs or cloud GPUs.
- Automatic access to copyrighted characters, voices or assets without permission.


### Phase 9 — Scene production assembly
- Connect project characters, environments, screenplay dialogue, audio cues and animation tracks to a chosen scene.
- Create an ordered camera shot list with framing type and duration.
- Validate IDs and cross-references, then export a versioned scene-production manifest and shot report.

**Implementation:** `studio/scene-production.html` imports a `.paulfilm.json` project bundle, selects scene assets, builds an ordered shot list, links dialogue/audio/animation references and exports `.paulscene-production.json`. `src/paul_ai/scene_production.py` provides the stricter Python validator and shot helpers; automated tests cover valid manifests and invalid references.
**Limitations:** this phase assembles production data only. It does not yet render 3D frames, play animation on a skinned character, deform facial geometry, mix audio or export MP4. Run `docs/PHASE_9_TEST_CHECKLIST.md`; browser interaction and target-laptop testing remain outstanding.
**Exit check:** import a project, build a scene manifest with at least one shot, validate it, export it and reopen the JSON without losing references.


### Phase 10 — Scene frame rendering
- Load a project bundle and its matching scene-production manifest.
- Preview a perspective low-poly 3D-style composition using project characters, environment props and camera shots.
- Scrub/play simple character position and scale animation; support 16:9, 9:16 and square output.
- Export a still PNG or multi-time contact sheet PNG.
- Add frame scheduling and render-job validation contracts with regression tests.

**Implementation:** `studio/frame-renderer.html`, `src/paul_ai/render.py`, `tests/test_render.py` and `docs/PHASE_10_TEST_CHECKLIST.md`.
**Limitations:** projected procedural shapes rather than a full mesh renderer; no skinning, joint-driven animation, viseme deformation, audio mixing or MP4 export. Test at low resolution on the target laptop before increasing quality.


### Phase 11 — Movie assembly
- Arrange exported still frames into ordered scene groups.
- Add voice, music and sound effects with start offsets and volume controls.
- Preview the sequence and locally record WebM video at selected FPS/resolution.
- Save/import a portable movie timeline metadata file.
- Add Python timeline contracts and regression tests.

**Implementation:** `studio/movie-assembly.html`, `src/paul_ai/movie.py`, `tests/test_movie.py` and `docs/PHASE_11_TEST_CHECKLIST.md`.
**Limitations:** WebM only, browser real-time recording; no MP4 encoder, transitions, subtitle editor or waveform timeline. Browser codec support and laptop performance must be tested with a short clip first.


### Phase 12 — Character animation rendering
- Apply hierarchical humanoid joint rotations to an articulated character preview.
- Import rig/pose and animation/lip-sync tracks.
- Provide Idle, Walk, Run, Wave and Turn presets.
- Preview and export numbered PNG frame sequences for Movie Assembly.
- Add Python sampling/frame schedule contracts and regression tests.

**Implementation:** `studio/character-animation-renderer.html`, `src/paul_ai/character_animation.py`, `tests/test_character_animation_render.py` and `docs/PHASE_12_TEST_CHECKLIST.md`.
**Limitations:** 2D articulated puppet, not 3D mesh skinning; Z-axis rotations only; approximate viseme timing; PNGs download individually.


### Phase 13 — 3D character animation foundation
- Render the starter humanoid as articulated 3D procedural segments using native WebGL2.
- Import the existing humanoid rig/pose and renderer-independent joint-rotation tracks.
- Provide low-resource real-time playback, timeline scrubbing, camera orbit/zoom and appearance controls.
- Export a reusable current pose for the rig pipeline.

**Implementation:** `studio/3d-character-animator.html` provides a native WebGL2 articulated humanoid preview, Rig Workshop import, animation track import, Idle/Walk/Run/Wave/Turn presets, playback/scrubbing, camera controls, appearance settings and pose JSON export. `docs/PHASE_13_TEST_CHECKLIST.md` records the target-device verification steps.
**Limitations:** procedural ellipsoid/segment geometry rather than continuous mesh skinning; current preview primarily visualizes Z-axis rotations; torso/face deformation, true lip-sync, final scene integration and movie export remain future work. The actual browser and Intel HD 520 performance test is still outstanding.


## Batch 1 implementation — Phases 14–16 (character, environment and animation integration)

**Phase 14 — Hierarchical rig evaluation:** `src/paul_ai/scene_runtime.py` resolves local bone offsets and joint Euler rotations through the parent hierarchy into world-space bone transforms. This improves the rig runtime contract without claiming continuous vertex-weight mesh skinning.

**Phase 15 — Scene integration:** `studio/scene-integration-studio.html` imports a project bundle, selects a scene, loads the scene cast and environment, places actors, and stores per-actor position, facing and scale. It exports a portable `.paulblocking.json` layout with project/scene/character/environment references.

**Phase 16 — Action blocking:** Actors can be assigned idle, walk, run, wave, fight, dance or turn. Timeline playback and scrubbing support rough action timing. These action labels are production blocking metadata and do not yet drive final full-body cinematic animation.

**Validation:** `tests/test_scene_runtime.py` covers hierarchical transform evaluation, actor/cast references, environment matching, supported actions and scale bounds. See `docs/BATCH_1_TEST_CHECKLIST.md`.

**Limitations:** The new stage is an isometric-style blocking preview, not the final 3D scene renderer. Continuous mesh skinning, full-body motion generation, collision/physics, motion capture and final integrated 3D rendering remain future milestones. Browser behavior and performance must be checked on the target Lenovo.


## Batch 2 implementation — Phases 17–19

**Phase 17 — Scene Render Studio:** `studio/scene-render-studio.html` imports a project bundle, matching scene-production manifest and optional scene-blocking layout. It previews a stylized 2.5D scene using project characters, environment props, shot data and actor positions, then exports PNG stills, contact sheets or up to 60 numbered frames for Movie Assembly. Python render-job contracts validate project/manifest/blocking references and resource bounds. This is not continuous mesh skinning or a full cinematic renderer.

**Phase 18 — Story Production Assistant:** `studio/story-production-assistant.html` builds an editable six-beat, three-act outline from the creator's premise using local deterministic genre templates. It exports a screenplay-compatible `.paulstory.json` and TXT draft. It is not an LLM, neural writer or autonomous finished screenplay generator.

**Phase 19 — Audio & Performance Studio:** `studio/audio-performance-studio.html` imports dialogue cues and lip-sync tracks, arranges local audio clips with start offsets, gain and fades, previews overlapping tracks, renders a local WAV mix up to 90 seconds and exports audio timeline plus combined viseme-track metadata. It does not perform phoneme detection or automatically generate expressive voice acting.

**Tests:** `tests/test_batch_2.py` covers story outline structure and scene render contracts; `tests/test_audio_timeline.py` covers audio timeline validation. Manual browser tests and low-resource performance checks on the target Lenovo are still required. Start with Draft/480–640px, short scenes and short audio clips.

\n\n## Batch 3 implementation — Phases 20–22\n\n**Phase 20 — Complete Movie Production:** `studio/movie-production.html` assembles ordered scene frame sequences, supports cut/crossfade scene transitions, captions, timed subtitles, audio offsets/gain/fade-in/fade-out and local WebM export. It exports a production-plan JSON; original media files remain separate and must be reselected after importing a plan. WebM only; browser codec and laptop performance still need manual verification.\n\n**Phase 21 — Series & Episode Manager:** `studio/series-manager.html` stores a series bible and episode register locally, including episode numbers, status and continuity notes, with backup import/export. It is not yet an automatic episode-to-project-bundle linker.\n\n**Phase 22 — Windows launch and hardening:** `START-PAUL-AI-STUDIOS.bat` opens the static studio dashboard in Edge or the default browser without Python, Electron or a background server. Automated regression and JavaScript syntax checks are required; actual Intel HD 520 rendering/export performance remains to be tested on the target laptop. See `docs/BATCH_3_PHASES_20_22.md` and `docs/BATCH_3_TEST_CHECKLIST.md`.\n\n\n## Batch 4 implementation — Phase 23\n\n**Phase 23 — Scene Performance Integration:** `studio/scene-performance-studio.html` imports a project, matching scene production manifest, optional actor blocking and animation tracks. It validates scene/cast references, renders a lightweight articulated 2D puppet for each cast member, applies matching joint-rotation tracks to major limbs/torso, previews playback and exports stills or up to 120 PNG frames for Movie Production. `src/paul_ai/scene_performance.py` and `tests/test_scene_performance.py` validate manifest, blocking and animation references. This is a 2D performance renderer, not full 3D mesh skinning, motion capture or AI-generated motion. See `docs/BATCH_4_PHASES_23.md` and `docs/BATCH_4_TEST_CHECKLIST.md`. Target-laptop and browser testing remain required.\n
**Phase 24 — Motion Library Studio:** `studio/motion-library.html` creates reusable Idle, Walk, Run, Wave and Turn keyframe clips for a selected character, with duration/intensity controls, preview and `.paulanim.json` export. `src/paul_ai/motion_library.py` provides deterministic, bounded motion clip generation and `tests/test_motion_library.py` covers clip structure and limits. This is a procedural starter library, not AI motion capture.

**Phase 25 — Shot Sequencer:** `studio/shot-sequencer.html` edits a scene production manifest by reordering shots, changing shot names/types/durations and recording camera/framing notes. `src/paul_ai/shot_sequence.py` and `tests/test_shot_sequence.py` validate shot IDs and duration bounds. It is a planning editor, not a physical camera renderer.

## Batch 5 implementation — Phases 26–28

**Phase 26 — 3D Character Animator upgrade:** `studio/3d-character-animator.html` now computes hierarchical local X/Y/Z Euler rotations for joint positions and adds editable smile, mouth-open and blink controls. The procedural body still uses separate ellipsoid segments rather than continuous skinned meshes.

**Phase 27 — 3D Scene Stage:** `studio/3d-scene-stage.html` imports a project bundle, matching scene production manifest, optional actor blocking and animation tracks. It presents a multi-character native WebGL2 stage with camera orbit/zoom, simple environment props, basic procedural motion, still PNG export and short PNG frame-sequence export.

**Phase 28 — Stage render safety:** low/balanced/high preview quality and bounded frame output are included. `src/paul_ai/stage_3d.py` and `tests/test_stage_3d.py` validate project references, resolution, FPS and frame limits. This is a lightweight 3D blocking preview, not a cinematic mesh renderer. Actual browser and Lenovo hardware testing remains required; low quality and short sequences are recommended on 4 GB RAM.


## Combined release sprint (Batches 6–9 integration)
The remaining roadmap is being executed as one coordinated release sprint rather than isolated batches. The first integration foundation adds `src/paul_ai/production_pipeline.py` for hierarchical rig evaluation, a shared-time character performance sampler (joint rotations, expressions and visemes), and a bounded production packet builder. `studio/production-hub.html` provides a browser workflow to load the project and scene manifest, inspect cast/rig/shot references, calculate a conservative frame budget and export a packet. Automated tests cover these contracts. Remaining exit gates are live rig-driven stage integration, shot/camera and environment playback, frame/audio/movie pipeline connection, facial-track integration, full regression, browser/hardware validation and Windows packaging. This milestone is not a claim that all release work is complete.


## Combined Batches 6–7 — Character, performance and scene-production integration

**Implemented integration milestone:**
- The Production Hub prepares a single project/scene handoff for the 3D Scene Stage.
- The 3D Stage evaluates imported humanoid rig hierarchies, base poses and selected joint animation tracks on the shared scene timeline, while following manifest camera shots unless the user manually orbits the camera.
- The Stage frame-sequence ZIP now carries the scene's selected screenplay dialogue and matching audio-cue metadata in addition to PNG frames, shot data and timing.
- Movie Production reads the ZIP metadata, imports dialogue as timed subtitles using scene-relative offsets, and matches manually selected audio files to cue filenames to prefill their start times and volume.
- These handoffs carry metadata only: the actual WAV/MP3 files remain local and must be selected by the user. Missing dialogue timings use a conservative estimated subtitle duration.
- Character rendering remains articulated procedural geometry rather than continuous skinned meshes. Lip-sync remains approximate, and the WebM exporter still requires browser/hardware validation.

**Remaining within these batches:** improve visual character/environment quality, strengthen facial and body performance, refine asset/prop rendering, and verify the full project → Production Hub → Stage ZIP → Movie Production flow on the target Windows laptop.

**Exit checks:** dialogue subtitles appear at the right scene offset; audio cue filenames prefill the correct soundtrack timing; rig and animation references remain valid; stage ZIP imports without manual extraction; no existing project or export workflow regresses. Real browser and target-device checks are still required before marking these batches fully complete.


### Batch 6–7 continuation — integrated scene performance and movie handoff
- Stage blocking placements apply position and Euler rotation; procedural idle/walk/run/wave/turn/dance/fight motion fills bones without explicit joint tracks, while explicit joint tracks take precedence.
- Character Library appearance settings and environment prop kinds now influence Stage rendering.
- Procedural faces support approximate viseme mouth shapes, expression-driven smile/brow cues and numeric blink tracks.
- Stage ZIP dialogue/audio cue metadata now feeds both Movie Production and Movie Assembly. Both can import subtitle cues; Movie Assembly draws timed subtitles in preview and WebM export and can prefill local voice-file cue timing by filename.
- Movie Assembly backups preserve subtitle and cue metadata. Audio recordings and source image media remain local and are reselected when restoring a timeline.
- Browser syntax checks have passed. Full visual, audio and export verification on the target laptop remains outstanding; this is not yet a full skinned-mesh or cinematic renderer.

## Batch 1 implementation — unified project library bridge
- Updated `studio/project-workspace.html` to connect to the same IndexedDB project store used by `studio/app.html` (`paul-ai-studios-local`, store `projects`).
- Project Workspace can list and open saved projects, create a new project, save the combined bundle back into My Projects, and import/export portable `.paulfilm.json` backups.
- Workspace imports now use a candidate copy so a failed import does not partially mutate the open project. Duplicate IDs are rejected for characters, environments, scenes, rigs, audio cues and animation tracks.
- Project Workspace restores the last active project when opened from the studio shell, while keeping all data local to the same browser profile.
- JavaScript syntax validation passed for the updated workspace.
- **Remaining Batch 1 work:** migrate each individual creative workspace to read/write the shared project store directly, add cross-workspace validation and migration handling, and test the full flow in a real browser on the target Lenovo. Until those integrations are done, some tools still require JSON/ZIP export and import.

- Further Batch 1 integrations: added a reusable browser-only shared project bridge and connected Story & Screenplay, Character Library, Environment Studio, Animation Studio, and Production Hub to the active local project. Successful imports in Project Workspace now autosave to My Projects. See `docs/BATCH_1_SHARED_PROJECT_INTEGRATION.md`.
- Static JavaScript syntax validation passed for the bridge and all updated workspaces. End-to-end browser and Lenovo testing remains outstanding; legacy studio localStorage content is retained as fallback and may require an explicit save/import to migrate.
- Batch 1 expanded: added a shared `production_manifests` project collection; Scene Production Studio now loads the active project and saves validated manifests into it; Production Hub auto-loads the most recent manifest; Audio & Performance imports audio cue metadata and performance tracks directly into the active project. Details: `docs/BATCH_1_SHARED_PROJECT_INTEGRATION.md`.


### Batch 1 completion — unified local project workflow

The shared browser-only project bridge now also connects the 3D Scene Stage, Scene Integration Studio, Shot Sequencer and Series & Episode Manager to the active project. Scene blocking layouts are stored in the project's `scene_blockings` collection; the Stage automatically opens the active project and latest saved production manifest; shot edits update the saved production manifest; series details and episodes sync to the project's `series` collection. The Project Workspace bundle schema now preserves and imports scene blocking and series data alongside the existing collections.

**Batch 1 status:** implementation and static JavaScript syntax checks are complete for the shared bridge and connected workspaces. The project data stays in the browser's IndexedDB; no server upload or external AI API is used. Existing localStorage series records remain available and gain a stable ID when next saved. Older projects are normalized with empty optional collections.

**Remaining release gate (not a code batch):** open the deployed site in the target browser, create a test project, save a screenplay/character/environment/animation/scene manifest/blocking layout, reopen it in the Stage and Shot Sequencer, then export and re-import a `.paulfilm.json` backup. Browser storage behavior, visual rendering and performance still need real-device verification on the Lenovo. Batch 1 is code-complete, but this manual end-to-end check is not claimed as passed.


## Recent integration progress — Batch 2

- Rig Workshop is connected to the active local project: it loads a saved character rig/pose, writes rig and pose edits into project collections, and links the rig ID back to the character.
- 3D Character Animator loads the active project's character appearance, rig, pose and joint tracks. Preset/imported tracks and saved poses sync back to the same project while portable JSON export remains available.
- Implementation details and first-use checks: `docs/BATCH_2_CHARACTER_ANIMATION_INTEGRATION.md`.
- Static JavaScript syntax checks passed. Browser end-to-end and low-end Lenovo performance checks remain release gates.


## Batch 2 integration progress — character, animation and environment

- Rig Workshop and 3D Character Animator share active-project rig, pose, character appearance and animation data.
- Animation Studio restores saved project tracks and synchronizes edits; Environment Studio restores and saves reusable environments through My Projects.
- Character edits preserve rig and voice-profile references. See `docs/BATCH_2_COMPLETION.md` for implementation and verification notes.
- Static JavaScript checks passed. Real-browser workflow and Lenovo performance checks remain required before device QA sign-off.


**Batch 4 integration update:** Complete Movie Production and Movie Assembly now connect to the active project, persist movie plan/timeline metadata, record successful WebM export details, and enforce a 1,200-frame low-memory safety cap. Source media remains external and must be re-selected after reload. See `docs/BATCH_4_RENDER_EXPORT_FINALIZATION.md`.
