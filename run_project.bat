@echo off
REM Run College Portal backend and frontend using explicit Python and Node paths.

set "PYTHON=C:\Users\yamini\AppData\Local\Programs\Python\Python313\python.exe"
set "NODE_HOME=C:\Program Files\nodejs"
set "PATH=%NODE_HOME%;%PATH%"

echo Starting backend in new window...
start "College Portal Backend" cmd /k "cd /d %~dp0college_portal && "%PYTHON%" manage.py runserver 8000"

echo Starting frontend in new window...
start "College Portal Frontend" cmd /k "cd /d %~dp0frontend && "%NODE_HOME%\npm.cmd" start"

echo Backend and frontend should now launch in separate windows.
pause
