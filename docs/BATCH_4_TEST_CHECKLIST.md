# Batch 4 manual test checklist

1. Open Scene Performance Studio from the dashboard.
2. Import one project bundle and its matching scene production manifest.
3. Import the matching actor blocking file.
4. Import a joint animation track JSON whose target_id matches a character in the scene cast.
5. Confirm the scene loads and the character appears.
6. Play and scrub; verify imported arm/leg/torso tracks visibly change the puppet.
7. Try a track for a character not in the scene; the page should show a clear validation error.
8. Export a still PNG.
9. Export a short 480px, 8 FPS PNG sequence (3–5 seconds); allow multiple downloads.
10. Add the exported frames to Movie Production and test a short WebM assembly.

11. Open Motion Library, import the project and create Walk and Wave clips for a real character ID.
12. Export the motion library and import its `.paulanim.json` into Scene Performance Studio; verify the matching actor moves.
13. Open Shot Sequencer, import the project and scene manifest, reorder shots and change a duration.
14. Add camera/framing notes, export the manifest and reopen it in Scene Render Studio.
