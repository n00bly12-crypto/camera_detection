@echo off
setlocal
title OBJECT_ONLY - EXTERNAL_WEBCAM
pushd "%~dp0.." || exit /b 1
set "PYTHONDONTWRITEBYTECODE=1"
if exist ".venv\Scripts\python.exe" (
    ".venv\Scripts\python.exe" -u live_detection.py objects --source external
) else (
    py -u live_detection.py objects --source external
)
set "status=%errorlevel%"
popd
if not "%status%"=="0" pause
exit /b %status%
