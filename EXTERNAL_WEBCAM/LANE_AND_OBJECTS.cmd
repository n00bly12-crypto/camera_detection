@echo off
setlocal
title LANE_AND_OBJECTS - EXTERNAL_WEBCAM
pushd "%~dp0.." || exit /b 1
set "PYTHONDONTWRITEBYTECODE=1"
if exist ".venv\Scripts\python.exe" (
    ".venv\Scripts\python.exe" -u live_detection.py combined --source external
) else (
    py -u live_detection.py combined --source external
)
set "status=%errorlevel%"
popd
if not "%status%"=="0" pause
exit /b %status%
