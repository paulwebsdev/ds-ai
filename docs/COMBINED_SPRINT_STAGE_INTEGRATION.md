# Combined Release Sprint — Rig-Driven 3D Stage Integration

## Implemented
- The 3D Scene Stage now looks up each actor's humanoid rig from the imported project bundle, rather than always drawing only the original fixed actor layout.
- It evaluates bone world positions through the imported parent hierarchy and rest-position offsets.
- Imported pose joint rotations are applied as the base pose.
- Manifest-selected animation tracks are loaded directly from the project bundle when no separate animation file is supplied.
- Joint-rotation tracks are sampled at the stage's shared playback time and used to pose the corresponding rig joints.
- The stage follows each manifest shot's camera position, target and focal-length setting as the timeline crosses shot boundaries.
- A default starter skeleton remains available for characters that do not yet have an assigned rig, so older projects can still preview.
- Low-resource procedural ellipsoid rendering is retained; this is articulated segment rendering, not continuous mesh skinning.

## Validation
- Browser script syntax check: PASS.
- Python production pipeline regression suite previously passed all 117 tests (GitHub Actions run #214).
- Actual WebGL2 rendering, imported character proportions, camera motion and laptop performance still require manual browser testing.

## Next integration tasks
1. Apply full XYZ joint orientation to segment geometry (currently world joint offsets use XYZ; the low-poly segment mesh orientation is still simplified).
2. Connect manifest shot boundaries to camera framing and timeline playback.
3. Add expression/viseme tracks to actual facial geometry and audio playback timing.
4. Export frame sequences in a format the movie-production workspace can ingest as a single batch, avoiding one-download-per-frame.
5. Connect audio cues, subtitles and final WebM assembly.
