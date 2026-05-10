#!/usr/bin/env pwsh
# Backend Setup Script for College Portal (PowerShell)

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "College Portal - Backend Setup" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Change to backend directory
Set-Location c:\Users\yamini\project\college_portal

# Step 1: Check Python
Write-Host "Step 1: Checking Python installation..." -ForegroundColor Yellow
$pythonPath = Get-Command python -ErrorAction SilentlyContinue
if (-not $pythonPath) {
    Write-Host "ERROR: Python is not installed or not in PATH" -ForegroundColor Red
    Write-Host "Please install Python 3.9+ from https://www.python.org" -ForegroundColor Red
    Write-Host "Make sure to check 'Add Python to PATH' during installation" -ForegroundColor Red
    Read-Host "Press Enter to exit"
    exit 1
}
Write-Host "Python found!" -ForegroundColor Green
python --version
Write-Host ""

# Step 2: Create virtual environment
Write-Host "Step 2: Creating virtual environment..." -ForegroundColor Yellow
if (-not (Test-Path "venv")) {
    python -m venv venv
    Write-Host "Virtual environment created!" -ForegroundColor Green
} else {
    Write-Host "Virtual environment already exists, skipping..." -ForegroundColor Green
}
Write-Host ""

# Step 3: Activate virtual environment
Write-Host "Step 3: Activating virtual environment..." -ForegroundColor Yellow
& .\venv\Scripts\Activate.ps1
Write-Host "Virtual environment activated!" -ForegroundColor Green
Write-Host ""

# Step 4: Install dependencies
Write-Host "Step 4: Installing dependencies..." -ForegroundColor Yellow
python -m pip install --upgrade pip
pip install -r requirements.txt
Write-Host "Dependencies installed!" -ForegroundColor Green
Write-Host ""

# Step 5: Migrate database
Write-Host "Step 5: Running database migrations..." -ForegroundColor Yellow
Write-Host "Make sure MySQL is running!" -ForegroundColor Cyan
Read-Host "Press Enter to continue"
python manage.py migrate
Write-Host "Database migrations complete!" -ForegroundColor Green
Write-Host ""

# Step 6: Create superuser
Write-Host "Step 6: Creating superuser..." -ForegroundColor Yellow
python manage.py createsuperuser
Write-Host ""

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Setup Complete!" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "To start the backend server, run:" -ForegroundColor Yellow
Write-Host "  python manage.py runserver" -ForegroundColor Cyan
Write-Host ""
Read-Host "Press Enter to exit"
