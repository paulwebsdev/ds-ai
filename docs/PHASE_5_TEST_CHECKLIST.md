# Phase 5 — Environment System Test Checklist

## Launch and rendering
- [ ] Open `studio/environment-studio.html` in current Chrome or Edge.
- [ ] Confirm the WebGL viewport starts and the initial village set is visible.
- [ ] If rendering is slow, set Viewport quality to Low.
- [ ] Confirm orbit, pan, zoom and camera reset work.

## Reusable location presets
- [ ] Build African village and inspect house, trees and terrain.
- [ ] Build Ancient forest, Red desert, Modern city, Mountain valley, Tropical coast and Mystic realm.
- [ ] Confirm each preset changes the biome, palette, sky background and set dressing.
- [ ] Add a building, tree/rock and terrain object; rename, move, rotate, scale, recolor and delete objects.

## Environment settings and portability
- [ ] Change biome, palette, time of day and lighting preset.
- [ ] Export a `.paulenv.json` environment file.
- [ ] Import it again and confirm the environment settings, terrain and props return.
- [ ] Reload the page and confirm the active environment is restored from browser storage.
- [ ] Import the environment file into Project Workspace.
- [ ] Export the project bundle and validate it with the Python project validator.
- [ ] Reuse the same environment ID in more than one scene rather than copying the environment definition.

## Regression and hardware
- [ ] Run `set PYTHONPATH=src` then `py -3 -m unittest discover -s tests -v` on Windows.
- [ ] Test the page on the target Lenovo with Low quality selected first.
- [ ] Note whether the viewport remains responsive during orbit and object editing.

## Pass criteria
All seven location presets load, objects can be edited, environment JSON round-trips without losing terrain or prop IDs, Project Workspace accepts the export, and the automated regression suite passes.

## Known limitations
This is a low-poly layout tool built from cube and sphere geometry. It does not yet include terrain sculpting, detailed procedural foliage, texture painting, physically based materials, advanced shadows, or final movie rendering. Hardware performance has to be checked on the actual laptop.
