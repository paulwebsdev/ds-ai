# PAUL AI STUDIOS — Local Device QA Checklist

Run this checklist on the Lenovo Windows 10 laptop in Microsoft Edge after the current release is live.

## 1. Open and protect the project
- Open `https://paul-ai-studios.onrender.com/dashboard.html`.
- Open **Project Shell** and create a small test project.
- Export a `.paulfilm.json` backup before adding media.
- Close and reopen the browser; confirm the project still appears in the same browser profile.
- Import the backup into a separate test project and confirm the original remains unchanged.

## 2. Graphics and character stage
- Open **3D Scene Stage** and import a small project plus its scene manifest, or the single Production Hub handoff file.
- Confirm WebGL2 reports ready and the stage displays the environment and cast.
- Select Low quality first. On this 4 GB RAM / Intel HD 520 laptop, keep the scene to one or two characters and a small number of props for the first test.
- Scrub the timeline and check that actors move, imported joint tracks apply, and shot cameras change at shot boundaries.
- Drag the view to test manual orbit; use **Follow shot cameras** to restore shot-camera mode.
- Check Character Library skin, clothing, hair and height changes on a newly exported project.

## 3. Dialogue and audio
- Open Voice Studio and preview a short line using an installed voice.
- If using the Windows voice renderer, run the PowerShell script from the project folder and confirm a WAV file is created.
- Open Lip-Sync Studio and confirm the WAV duration is detected.
- In 3D Scene Stage, export a short frame-sequence ZIP. Confirm `frames/sequence.json` contains dialogue and audio cue metadata.
- In Movie Assembly or Movie Production, import the ZIP's PNG frames and reconnect the matching WAV files. Confirm subtitles appear at the intended times and audio tracks use the expected offsets.
- Export and re-import a `.paulmovie.json` backup. Re-select local audio files when prompted; media bytes are not embedded in the timeline backup.

## 4. Movie export
- Start with a 5–10 second test, Low preview quality, and a small output size.
- Confirm the preview plays, subtitles are readable, and audio is audible.
- Export WebM and play it in Edge or VLC.
- Do not begin with a long film. Increase duration, resolution and cast size gradually.

## 5. Browser and system checks
- Allow multiple downloads for the studio site when exporting PNG sequences.
- Keep other heavy browser tabs and applications closed during rendering.
- If the browser becomes slow, reduce quality, output size, frame rate, duration and number of characters.
- Keep the laptop plugged in and allow it to cool during longer exports.
- Keep project backups outside the browser profile.

## Known limitations to record
- The current character renderer uses procedural articulated segments, not continuous skinned meshes.
- Facial expressions and visemes are approximations, not phoneme-aligned facial animation.
- Browser WebM export depends on Edge's MediaRecorder codec support.
- Render hosts the static studio pages only. Project data and rendering remain in the local browser; no cloud GPU or AI-provider API is used.
- The laptop has not been physically tested by the development workflow. Record any failure, exact page, browser message and approximate project size before changing code.
