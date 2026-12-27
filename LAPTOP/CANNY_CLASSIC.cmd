@echo off
setlocal
title CANNY_CLASSIC - LAPTOP
pushd "%~dp0.." || exit /b 1
set "PYTHONDONTWRITEBYTECODE=1"
if exist ".venv\Scripts\python.exe" (
    ".venv\Scripts\python.exe" -u camera_sources.py laptop
) else (
    py -u camera_sources.py laptop
)
set "status=%errorlevel%"
popd
if not "%status%"=="0" pause
exit /b %status%
