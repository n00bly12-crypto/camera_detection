@echo off
setlocal
title CANNY_CLASSIC - EXTERNAL_WEBCAM
pushd "%~dp0.." || exit /b 1
set "PYTHONDONTWRITEBYTECODE=1"
if exist ".venv\Scripts\python.exe" (
    ".venv\Scripts\python.exe" -u camera_sources.py external
) else (
    py -u camera_sources.py external
)
set "status=%errorlevel%"
popd
if not "%status%"=="0" pause
exit /b %status%
