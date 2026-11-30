# Phase 1 — Target Laptop Acceptance Test

Run this checklist on the Lenovo Windows 10 laptop in a current Chrome or Edge browser.

## Start
1. Open `studio/app.html` from the repository (or the deployed studio URL, if GitHub Pages is enabled).
2. Confirm the status says local project storage is ready.
3. Confirm the project manager, project list and settings controls appear without a blank page or browser error.

## Create, save, close and reopen
1. Enter a project name such as `Phase 1 Test Film` and select **Create project**.
2. Confirm the project appears under **Projects on this device**.
3. Change the project name and confirm it saves when the name field loses focus.
4. Select **Close project**.
5. Select **Open** beside the saved project.
6. Confirm the renamed project opens and its name is unchanged.
7. Refresh the browser tab and confirm the last-opened project is restored.

## Backup and restore
1. Select **Export backup** and confirm a `.paulfilm.json` file downloads.
2. Close the project, then use **Open project file** to import that backup.
3. Confirm it appears in the local project list and opens.
4. Select **Export all projects** and confirm the all-project backup JSON downloads.

## Settings
1. Change preview quality, default width and frame rate.
2. Refresh the tab.
3. Confirm the selected settings remain saved.

## Pass criteria
- No uncaught browser errors.
- Project create, save, close and reopen all work.
- The name survives refresh and reopening.
- Single-project and all-project backup files download.
- Settings survive refresh.
- No noticeable slowdown or memory pressure during these basic actions.

If any step fails, record the browser name/version and the failing step before changing project files. Keep exported backups before clearing browser data.
