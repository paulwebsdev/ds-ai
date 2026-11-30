@echo off
setlocal
cd /d "%~dp0"
echo Starting PAUL AI STUDIOS...
if exist "%ProgramFiles(x86)%\Microsoft\Edge\Application\msedge.exe" (
  start "" "%ProgramFiles(x86)%\Microsoft\Edge\Application\msedge.exe" "%CD%\studio\dashboard.html"
) else if exist "%ProgramFiles%\Microsoft\Edge\Application\msedge.exe" (
  start "" "%ProgramFiles%\Microsoft\Edge\Application\msedge.exe" "%CD%\studio\dashboard.html"
) else (
  start "" "%CD%\studio\dashboard.html"
)
echo.
echo Studio opened in your default browser.
echo Keep this project folder together and export project backups regularly.
pause
