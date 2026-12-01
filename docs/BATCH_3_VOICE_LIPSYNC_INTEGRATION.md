# Batch 3 — Voice, Lip-sync & Scene Production Integration

## Implemented
- Voice Studio loads screenplay dialogue from the active local project when available.
- Exported voice cue metadata is versioned and saved into the active project's `audio_cues` collection.
- Lip-sync Studio restores cues from the active project and saves generated viseme animation tracks to `animation_tracks`.
- Viseme tracks have stable IDs derived from their dialogue cue, allowing replacement rather than duplicate insertion.
- Audio & Performance Studio restores saved cue and viseme metadata from the active project and carries project/cue references into timeline exports.
- Scene Production and Production Hub already load active project data, validate selected cast, audio cues, animation references and production frame budgets, and provide a Stage handoff.

## Important limitations
- Voice output uses installed browser voices for preview and Windows System.Speech for offline WAV rendering; voice availability and output quality vary by Windows installation.
- Lip-sync is approximate letter-to-viseme timing distributed across the WAV duration. It is not phoneme recognition or neural audio analysis.
- Audio media itself is not embedded in IndexedDB project JSON. Re-select original WAV/MP3/OGG files when building a mix after a reload, and keep exported audio files with the project backup.
- No external AI APIs, paid voice services, cloud GPU or neural voice cloning are used.

## Verification still required
- Open the deployed site in a real browser and test the complete story → voice cues → WAV render → lip-sync → audio mix → scene manifest → Stage handoff path.
- Test Windows PowerShell voice rendering on the target Lenovo; it has not been run on that device.
- Keep initial audio and scene tests short because the target laptop has 4 GB RAM.
