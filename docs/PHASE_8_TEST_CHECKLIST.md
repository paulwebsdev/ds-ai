# Phase 8 — Lip-Sync Test Checklist

1. Open `studio/voice-studio.html`, import screenplay dialogue and export audio cues.
2. Render the voice job on Windows using `tools/render-voices.ps1`.
3. Open `studio/lipsync-studio.html` and import the audio-cues JSON.
4. Select a dialogue cue and choose the matching generated WAV file.
5. Wait for the browser to read its duration, then choose **Generate mouth timing**.
6. Play the preview and confirm mouth shapes change while the WAV plays.
7. Export a single `.paullipsync.json` or all animation tracks.
8. Import the exported animation tracks into Project Workspace.

## What the current lip-sync does
- Maps letters to broad mouth-shape groups and distributes those events across the supplied WAV duration.
- Uses actual WAV duration metadata but does not analyse waveform, phonemes or spoken word boundaries.
- Exports renderer-independent `viseme` keyframe tracks using step interpolation.
- The preview is a simple mouth-shape indicator, not a deforming 3D face.

## Remaining integration
A future facial rig/renderer must consume the exported viseme tracks and deform or switch the character's actual mouth geometry. True audio-to-phoneme alignment and expressive facial performance are not included in this lightweight offline phase.
