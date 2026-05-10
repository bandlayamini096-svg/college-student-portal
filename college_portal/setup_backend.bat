@echo off
REM Backend Setup Script for College Portal
REM This script sets up the Django backend with MySQL

cls
echo ========================================
echo College Portal - Backend Setup
echo ========================================
echo.

REM Change to backend directory
cd /d c:\Users\yamini\project\college_portal

echo Step 1: Checking Python installation...
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.9+ from https://www.python.org
    echo Make sure to check "Add Python to PATH" during installation
    pause
    exit /b 1
)
echo Python found!
echo.

echo Step 2: Creating virtual environment...
if not exist venv (
    python -m venv venv
    echo Virtual environment created!
) else (
    echo Virtual environment already exists, skipping...
)
echo.

echo Step 3: Activating virtual environment...
call venv\Scripts\activate.bat
echo.

echo Step 4: Installing dependencies...
pip install --upgrade pip
pip install -r requirements.txt
echo Dependencies installed!
echo.

echo Step 5: Setting up database...
echo Make sure MySQL is running!
pause
python manage.py migrate
echo.

echo Step 6: Creating superuser...
python manage.py createsuperuser
echo.

echo Setup complete!
echo To start the server, run: python manage.py runserver
pause
