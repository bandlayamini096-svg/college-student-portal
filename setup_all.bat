@echo off
REM College Portal - Quick Setup Script
REM This sets up both backend and frontend

setlocal enabledelayedexpansion

REM Define Python path
set PYTHON=C:\Users\yamini\AppData\Local\Programs\Python\Python313\python.exe

cls
echo ========================================
echo College Portal - Complete Setup
echo ========================================
echo.

REM Check Python
if not exist "%PYTHON%" (
    echo ERROR: Python not found at %PYTHON%
    pause
    exit /b 1
)

echo Python found: %PYTHON%
echo.

REM Backend Setup
echo ========================================
echo BACKEND SETUP
echo ========================================
cd /d c:\Users\yamini\project\college_portal

echo Creating virtual environment...
"%PYTHON%" -m venv venv

echo Activating virtual environment...
call venv\Scripts\activate.bat

echo Installing dependencies...
pip install --upgrade pip
pip install Django==4.2.0
pip install djangorestframework==3.14.0
pip install django-cors-headers==4.0.0
pip install python-decouple==3.8
pip install PyJWT==2.8.0
pip install mysqlclient==2.2.0
pip install django-filter==23.1
pip install drf-spectacular==0.26.1
pip install bcrypt==4.0.1

echo Backend setup complete!
echo.

REM Frontend Setup
echo ========================================
echo FRONTEND SETUP
echo ========================================
cd /d c:\Users\yamini\project\frontend

if not exist "node_modules" (
    echo Installing Node.js dependencies...
    call npm install
) else (
    echo Node.js dependencies already installed.
)

echo Frontend setup complete!
echo.

echo ========================================
echo Setup Complete!
echo ========================================
echo.
echo Next steps:
echo.
echo 1. Create MySQL Database:
echo    CREATE DATABASE college_portal CHARACTER SET utf8mb4;
echo    CREATE USER 'college_user'^@'localhost' IDENTIFIED BY 'secure_password';
echo    GRANT ALL PRIVILEGES ON college_portal.* TO 'college_user'^@'localhost';
echo.
echo 2. Update .env file in college_portal folder
echo.
echo 3. Start Backend (Terminal 1):
echo    cd c:\Users\yamini\project\college_portal
echo    venv\Scripts\activate.bat
echo    python manage.py migrate
echo    python manage.py runserver
echo.
echo 4. Start Frontend (Terminal 2):
echo    cd c:\Users\yamini\project\frontend
echo    npm start
echo.

pause
