@echo off
setlocal
title ROS 2 - objects
wsl.exe -d Ubuntu-22.04 --cd "%~dp0." -- bash ./run_ros.sh objects %*
if errorlevel 1 (
    echo Check the Ubuntu-22.04 environment and ROS requirements in README.txt.
    pause
    exit /b 1
)
exit /b 0
