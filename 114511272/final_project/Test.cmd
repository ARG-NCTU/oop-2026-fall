@echo off
cd /d "%~dp0"
set "NEON_NODE=%~dp0runtime\node.exe"
if not exist "%NEON_NODE%" set "NEON_NODE=node.exe"
"%NEON_NODE%" --test tests/engine.test.mjs tests/tactical.test.mjs tests/teams.test.mjs tests/map.test.mjs tests/knife.test.mjs tests/server.test.mjs tests/mouse-look.test.mjs tests/mouse-tracker.test.mjs
pause
