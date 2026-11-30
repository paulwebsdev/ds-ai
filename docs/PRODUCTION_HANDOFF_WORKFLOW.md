# Production Hub to 3D Stage Handoff

The Production Hub can now package the selected project and scene manifest into one `.paul-stage-handoff.json` file.

## Workflow
1. Open Production Hub.
2. Load the matching `.paulfilm.json` project and `.paulscene-production.json` manifest.
3. Set the low-resource render budget and select **Prepare production packet**.
4. Select **Export one-file 3D Stage handoff**.
5. Open 3D Scene Stage and choose the exported file under **One-file Production Hub handoff**. The Stage loads the project and manifest together and validates that they belong together.
6. Preview and export the numbered PNG frame ZIP.
7. Import that ZIP into either Movie Production or Movie Assembly, add audio/subtitles where needed, and export a local WebM.

## File boundaries
The handoff file contains the project bundle, scene manifest and bounded production packet metadata. It does not embed external media files or render frames. Project assets referenced by path may still need to be imported through their relevant workspace. The handoff is a convenience container, not a new project format.

## Limits
The Stage is still a lightweight procedural renderer. Its articulated character parts are not continuous skinned meshes, facial animation is approximate, and frame ZIP export is capped for low-resource use. Movie output is WebM via browser MediaRecorder; MP4 encoding and cinematic-quality rendering are not implemented. Browser and laptop performance must be tested locally.
