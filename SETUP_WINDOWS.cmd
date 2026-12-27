@echo off
setlocal
pushd "%~dp0" || exit /b 1
if not exist ".venv\Scripts\python.exe" (
    py -m venv .venv
    if errorlevel 1 goto failed
)
".venv\Scripts\python.exe" -m pip install -r requirements.txt
if errorlevel 1 goto failed
echo Ready. Close this window and double-click a camera launcher.
popd
pause
exit /b 0
:failed
echo Setup failed. Check Python and your internet connection.
popd
pause
exit /b 1
