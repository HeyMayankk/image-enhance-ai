# AI Room Enhancement Tool - Automated Setup Script
# This script will set up everything for you automatically

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  AI Room Enhancement Tool - Setup" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Check if Python is installed
Write-Host "Checking Python installation..." -ForegroundColor Yellow
try {
    $pythonVersion = python --version 2>&1
    Write-Host "✅ Found: $pythonVersion" -ForegroundColor Green
} catch {
    Write-Host "❌ Python is not installed!" -ForegroundColor Red
    Write-Host "Please install Python 3.8+ from https://www.python.org/downloads/" -ForegroundColor Red
    Write-Host "Make sure to check 'Add Python to PATH' during installation" -ForegroundColor Yellow
    pause
    exit
}

# Check Python version
$versionMatch = $pythonVersion -match '(\d+)\.(\d+)'
if ($versionMatch) {
    $major = [int]$Matches[1]
    $minor = [int]$Matches[2]
    
    if ($major -lt 3 -or ($major -eq 3 -and $minor -lt 8)) {
        Write-Host "❌ Python version too old. Need 3.8 or higher." -ForegroundColor Red
        pause
        exit
    }
}

Write-Host ""

# Create virtual environment
Write-Host "Creating virtual environment..." -ForegroundColor Yellow
if (Test-Path "venv") {
    Write-Host "⚠️  Virtual environment already exists. Skipping..." -ForegroundColor Yellow
} else {
    python -m venv venv
    Write-Host "✅ Virtual environment created" -ForegroundColor Green
}

Write-Host ""

# Activate virtual environment
Write-Host "Activating virtual environment..." -ForegroundColor Yellow
$activateScript = ".\venv\Scripts\Activate.ps1"

# Check execution policy
$executionPolicy = Get-ExecutionPolicy -Scope CurrentUser
if ($executionPolicy -eq "Restricted" -or $executionPolicy -eq "Undefined") {
    Write-Host "⚠️  Updating PowerShell execution policy..." -ForegroundColor Yellow
    Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser -Force
    Write-Host "✅ Execution policy updated" -ForegroundColor Green
}

# Activate
& $activateScript
Write-Host "✅ Virtual environment activated" -ForegroundColor Green

Write-Host ""

# Create .env file
Write-Host "Creating configuration file..." -ForegroundColor Yellow
if (Test-Path ".env") {
    Write-Host "⚠️  .env file already exists. Skipping..." -ForegroundColor Yellow
} else {
    Copy-Item ".env.example" ".env"
    Write-Host "✅ Configuration file created" -ForegroundColor Green
}

Write-Host ""

# Install requirements
Write-Host "Installing required packages..." -ForegroundColor Yellow
Write-Host "⏳ This may take 5-10 minutes (downloading ~2GB)..." -ForegroundColor Cyan
Write-Host ""

pip install --upgrade pip
pip install -r requirements.txt

if ($LASTEXITCODE -eq 0) {
    Write-Host ""
    Write-Host "✅ All packages installed successfully!" -ForegroundColor Green
} else {
    Write-Host ""
    Write-Host "❌ Installation failed. Please check the errors above." -ForegroundColor Red
    pause
    exit
}

Write-Host ""

# Create necessary folders
Write-Host "Creating necessary folders..." -ForegroundColor Yellow
$folders = @("uploads", "output", "templates", "static")
foreach ($folder in $folders) {
    if (!(Test-Path $folder)) {
        New-Item -ItemType Directory -Path $folder | Out-Null
        Write-Host "✅ Created $folder/" -ForegroundColor Green
    } else {
        Write-Host "  $folder/ already exists" -ForegroundColor Gray
    }
}

Write-Host ""

# Run test
Write-Host "Running system check..." -ForegroundColor Yellow
Write-Host ""
python test_setup.py

Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  🎉 Setup Complete!" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "To start the application:" -ForegroundColor Yellow
Write-Host "  1. Make sure virtual environment is activated" -ForegroundColor White
Write-Host "     .\venv\Scripts\Activate.ps1" -ForegroundColor Gray
Write-Host "  2. Run the application" -ForegroundColor White
Write-Host "     python app.py" -ForegroundColor Gray
Write-Host "  3. Open browser to http://localhost:5000" -ForegroundColor White
Write-Host ""
Write-Host "Would you like to start the application now? (Y/N)" -ForegroundColor Yellow
$response = Read-Host

if ($response -eq "Y" -or $response -eq "y") {
    Write-Host ""
    Write-Host "🚀 Starting AI Room Enhancement Tool..." -ForegroundColor Cyan
    Write-Host ""
    python app.py
} else {
    Write-Host ""
    Write-Host "You can start the app anytime by running: python app.py" -ForegroundColor Gray
}

Write-Host ""
pause
