# AI Room Enhancement Tool - Quick Start Script
# Double-click this file to start the application quickly

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  AI Room Enhancement Tool" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Check if virtual environment exists
if (!(Test-Path "venv")) {
    Write-Host "❌ Virtual environment not found!" -ForegroundColor Red
    Write-Host "Please run setup.ps1 first" -ForegroundColor Yellow
    Write-Host ""
    pause
    exit
}

# Activate virtual environment
Write-Host "Activating virtual environment..." -ForegroundColor Yellow
& .\venv\Scripts\Activate.ps1

# Start the application
Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  Starting Application..." -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "The application will start in a few seconds..." -ForegroundColor White
Write-Host "When ready, open your browser to:" -ForegroundColor White
Write-Host "  http://localhost:5000" -ForegroundColor Cyan
Write-Host ""
Write-Host "Press Ctrl+C to stop the server" -ForegroundColor Yellow
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

python app.py

Write-Host ""
pause
