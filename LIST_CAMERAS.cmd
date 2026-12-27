@echo off
setlocal
title LIST_CAMERAS - Camera_Detection
pushd "%~dp0" || exit /b 1
set "PYTHONDONTWRITEBYTECODE=1"
if exist ".venv\Scripts\python.exe" (
    ".venv\Scripts\python.exe" -u camera_sources.py list
) else (
    py -u camera_sources.py list
)
set "status=%errorlevel%"
popd
pause
exit /b %status%
