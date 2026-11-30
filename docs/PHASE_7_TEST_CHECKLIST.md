# Phase 7 — Dialogue & Offline Voice Test

1. Open Voice Studio from the dashboard.
2. Import a `.paulstory.json` file or load demo lines.
3. Preview a line with an available device voice.
4. Export the `.paulvoice.json` job.
5. On Windows 10, open PowerShell in the repository folder and run:

```powershell
powershell -ExecutionPolicy Bypass -File .\tools\render-voices.ps1 -InputJson .\paulvoice-job.paulvoice.json -OutputFolder .\exports\voice
```

6. Confirm WAV files appear in `exports\voice` and play them in a media player.

## Limitations
- Uses Windows System.Speech installed voices; it does not download voices or call cloud services.
- Output is system TTS, not expressive studio voice acting. Emotion remains metadata.
- Browser preview and PowerShell rendering are separate and may offer different voices.
- Audio cue JSON contains metadata, not embedded WAV audio.
- Actual rendering still needs testing on the target Lenovo laptop.
