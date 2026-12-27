@echo off
setlocal
title Camera Detection - test
pushd "%~dp0" || exit /b 1
if exist ".venv\Scripts\python.exe" (
    ".venv\Scripts\python.exe" -u "live_detection.py" test %*
) else (
    py -u "live_detection.py" test %*
)
if errorlevel 1 (
    echo See README.txt for Python setup and camera options.
    popd
    pause
    exit /b 1
)
popd
if "%~1"=="" pause
exit /b 0
