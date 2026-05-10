#!/usr/bin/env pwsh
# Frontend Setup Script for College Portal (PowerShell)

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "College Portal - Frontend Setup" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Change to frontend directory
Set-Location c:\Users\yamini\project\frontend

# Step 1: Check Node.js
Write-Host "Step 1: Checking Node.js installation..." -ForegroundColor Yellow
$nodePath = Get-Command node -ErrorAction SilentlyContinue
if (-not $nodePath) {
    Write-Host "ERROR: Node.js is not installed or not in PATH" -ForegroundColor Red
    Write-Host "Please install Node.js 16+ from https://nodejs.org" -ForegroundColor Red
    Read-Host "Press Enter to exit"
    exit 1
}
Write-Host "Node.js found!" -ForegroundColor Green
node --version
npm --version
Write-Host ""

# Step 2: Install dependencies
Write-Host "Step 2: Installing npm dependencies..." -ForegroundColor Yellow
npm install
Write-Host "Dependencies installed!" -ForegroundColor Green
Write-Host ""

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Setup Complete!" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "To start the frontend server, run:" -ForegroundColor Yellow
Write-Host "  npm start" -ForegroundColor Cyan
Write-Host ""
Write-Host "The app will open at http://localhost:3000" -ForegroundColor Green
Write-Host ""
Read-Host "Press Enter to exit"
