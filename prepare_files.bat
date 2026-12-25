@echo off
rem Drag your own copy of the game (disc image or folder) onto this file.
cd /d "%~dp0"
if "%~1"=="" (echo Drag your own copy of the game onto this file.& pause & exit /b 1)
where py >nul 2>nul && (py -3 prepare_files.py "%~1" & goto end)
where python >nul 2>nul && (python prepare_files.py "%~1" & goto end)
echo Python 3 is needed: https://www.python.org/downloads/
:end
pause
