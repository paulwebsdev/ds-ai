# PAUL AI STUDIOS — Architecture

## 1. Architectural principles
1. Local-first: project files, settings and assets are stored on the user's machine.
2. Modular: each engine has one clear responsibility and can be tested independently.
3. Contract-first: modules exchange versioned data structures rather than reaching into one another's private state.
4. Replaceable backends: viewport, renderer, audio and optional model implementations sit behind internal interfaces.
5. Low-resource by default: load assets on demand, keep previews small and avoid unnecessary background work.
6. Reversible operations: user content is never silently destroyed or overwritten.
7. No external AI-provider APIs or cloud inference dependencies in the application.

## 2. High-level layers

### Application layer
Owns the desktop entry point, navigation, user interaction and application lifecycle.

### Core layer
Owns project management, configuration, logging, validation, file access, version migrations and shared data types.

### Domain layer
Owns story, character, environment, animation, dialogue, scene and movie concepts. It should not depend on UI widgets or a specific renderer.

### Engine layer
Implements graphics, character, animation, environment, story assistance, voice, lip-sync, scene assembly and movie export.

### Presentation layer
Contains dashboard, story editor, character editor, animation timeline, scene editor and movie/export views.

### Storage and assets
Stores project documents, local asset files, audio, textures, meshes, render output and metadata. Project documents should use readable, versioned formats where practical.

## 3. Proposed repository layout
```text
ds-ai/
├── core/
│   ├── system/
│   ├── configuration/
│   ├── project_manager/
│   ├── data_contracts/
│   └── validation/
├── engines/
│   ├── graphics/
│   ├── character/
│   ├── animation/
│   ├── environment/
│   ├── storytelling/
│   ├── voice/
│   ├── lipsync/
│   ├── scene_production/
│   └── movie_production/
├── studio/
│   ├── dashboard/
│   ├── story_studio/
│   ├── character_studio/
│   ├── animation_studio/
│   ├── scene_editor/
│   └── movie_editor/
├── assets/
│   ├── characters/
│   ├── environments/
│   ├── animations/
│   ├── voices/
│   └── sounds/
├── projects/
├── exports/
├── tests/
├── docs/
├── scripts/
├── PROJECT_ROADMAP.md
├── ARCHITECTURE.md
├── DEVELOPMENT_RULES.md
└── README.md
```
Directories may be introduced gradually; do not create empty scaffolding for every future feature before it is needed.

## 4. Core data contracts
The first schemas should be small and explicitly versioned. Exact fields will be defined in implementation with validation tests.

- Project: project id, title, schema version, settings, asset references and ordered scenes.
- Character: stable character id, display name, appearance parameters, rig reference, voice profile reference and metadata.
- Rig/pose: a hierarchical humanoid bone tree, local rest transforms, and named joint rotations; renderer-independent so a future mesh skinning layer can consume it.
- Environment: stable environment id, object/prop references, lighting and background settings.
- Scene: stable scene id, duration, environment reference, character placements, shots, dialogue and animation references.
- Timeline: timebase, duration, tracks and typed events/keyframes.
- Dialogue: speaker character id, text, timing, voice/audio reference and viseme timing where available.
- Asset reference: stable asset id, relative path, media type, license/provenance metadata and optional checksum.
- Export job: source project version, output preset, frame range, resolution, frame rate and output location.

Rules:
- Use stable IDs; do not use display names as identifiers.
- Store paths relative to the project root where possible.
- Validate references before loading or exporting.
- Include schema_version and migration logic for persisted project documents.
- Missing optional assets should produce clear warnings, not crash the whole project.
- Never silently discard unknown fields when loading a newer or partially compatible project.

## 5. Engine responsibilities and boundaries

| Engine | Owns | Must not own |
| --- | --- | --- |
| Graphics | viewport, camera, rendering adapter | story logic or project persistence |
| Character | character definitions, presets, rig metadata | scene timeline ownership |
| Animation | tracks, keyframes, interpolation, motion evaluation | renderer-specific UI state |
| Environment | reusable locations, props and environment settings | character identity |
| Storytelling | story beats, screenplay and storyboard structures | direct mesh rendering |
| Voice | voice backend selection and audio generation/playback | dialogue ownership |
| Lip-sync | viseme mapping and timing | audio file ownership |
| Scene production | assembling scene-level references and shot plans | silently editing source assets |
| Movie production | render/export orchestration and output manifests | rewriting screenplay or character data |

## 6. Internal interfaces
Internal interfaces are ordinary functions/classes and typed data contracts inside this application. They are not external web APIs and do not send data to third-party services.

Examples of intended operations:
- ProjectManager.create_project(), open_project(), save_project()
- CharacterEngine.load_character(), validate_character()
- AnimationEngine.evaluate_timeline()
- SceneAssembler.validate_scene(), assemble_scene()
- Renderer.render_frame()
- MovieExporter.export_sequence()

Names are illustrative. Final signatures should be defined alongside the relevant schemas and tests.

## 7. Dependency direction
- Presentation may call application services.
- Application services coordinate core and domain operations.
- Engines depend on domain contracts and narrowly scoped ports.
- Core/domain code must not depend on presentation widgets.
- One engine must not import another engine's private implementation. Cross-engine work goes through public interfaces or application-level orchestration.
- Avoid circular imports and global mutable state.

## 8. Local storage layout
A user project should be portable and self-contained where licensing permits:
```text
MyFilm.project/
├── project.json
├── scenes/
├── characters/
├── environments/
├── audio/
├── assets/
├── previews/
└── exports/
```
Large shared library assets may live in an application asset library, but project references must remain resolvable and portability must be documented. Do not embed huge binary assets in JSON.

## 9. Performance strategy
- Default to low-poly meshes and limited texture sizes.
- Load only assets needed by the current project/scene.
- Use thumbnails and lightweight proxies in the editor.
- Separate interactive preview quality from final export quality.
- Avoid expensive real-time effects until profiling supports them.
- Keep background jobs bounded and cancellable.
- Measure memory, startup time, frame rate and export time on the target laptop.
- If a feature cannot meet the hardware budget, keep it optional or defer it rather than making the core unstable.

## 10. Optional local model boundary
Any future local language/audio/vision model must be an optional backend behind an internal interface. Before adoption, record its license, download size, runtime requirements, RAM/VRAM needs, CPU performance and offline behavior. No model is allowed to make an external network call by default. The core product must still open and edit projects when no model is installed.

## 11. Rendering and media tools
The first viewport should be a minimal, measurable implementation. A browser-based WebGL viewport may be evaluated, but compatibility and responsiveness must be tested on Intel HD 520. A heavyweight 3D package is not a mandatory runtime dependency. External command-line media tools may be optional adapters after compatibility testing.

## 12. Error handling and observability
- Return actionable errors with the affected project, scene or asset identifier.
- Log technical details locally without logging private story content unnecessarily.
- Keep user-facing messages understandable.
- A failed render must not corrupt the source project.
- Export to a temporary destination and finalize only after successful completion.
