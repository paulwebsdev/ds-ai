# Phase 4 — Animation System Test Checklist

## Startup and preview
- [ ] Open `studio/animation-studio.html` in current Chrome or Edge.
- [ ] Confirm the articulated character preview appears without a console error.
- [ ] Confirm the default idle pose is visible.

## Built-in actions
- [ ] Play **Walk** and confirm the arms and legs alternate.
- [ ] Play **Run** and confirm the faster alternating cycle loops.
- [ ] Play **Wave hello** and confirm the right arm moves repeatedly.
- [ ] Play **Turn around** and confirm the torso/head turn keyframes play.
- [ ] Scrub the timeline and confirm the pose updates at the selected time.
- [ ] Stop and reset playback.

## Editing and portability
- [ ] Change the character ID and confirm new action tracks use that ID.
- [ ] Add a joint keyframe at a new time and confirm the preview updates.
- [ ] Export a `.paulanim.json` file.
- [ ] Reload the page and confirm browser-local action data remains available for the active preset.
- [ ] Import the exported animation and confirm tracks and keyframes are restored.
- [ ] Import the animation tracks into Project Workspace and validate the project bundle.

## Performance and limitations
- [ ] Test in Low-power conditions on the target Lenovo laptop.
- [ ] Confirm playback remains responsive and browser memory use is reasonable.
- [ ] Record browser and approximate frame rate if available.
- [ ] Confirm no external library, AI API, network model or cloud GPU is required.

## Pass criteria
The five built-in actions play repeatably, scrubbing and custom joint keys work, and animation JSON can be exported and imported without losing the character ID or keyframes. The Python regression suite must pass.

## Known limitations
The preview is a lightweight 2D articulated skeleton. It is not yet connected to the procedural WebGL2 character mesh, and does not yet produce a rendered video. Facial expression and viseme data are still renderer-independent metadata; audio-driven lip-sync is a later phase.
