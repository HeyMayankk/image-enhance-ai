@echo off
echo ========================================
echo   AI Room Enhancement Tool - Setup
echo ========================================
echo.

REM Check Python installation
echo Checking Python installation...
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] Python is not installed!
    echo Please install Python 3.8+ from https://www.python.org/downloads/
    echo Make sure to check 'Add Python to PATH' during installation
    pause
    exit /b 1
)

python --version
echo [OK] Python found
echo.

REM Create virtual environment
echo Creating virtual environment...
if exist venv (
    echo Virtual environment already exists. Skipping...
) else (
    python -m venv venv
    echo [OK] Virtual environment created
)
echo.

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat
echo [OK] Activated
echo.

REM Create .env file
echo Creating configuration file...
if exist .env (
    echo .env file already exists. Skipping...
) else (
    copy .env.example .env
    echo [OK] Configuration file created
)
echo.

REM Install requirements
echo Installing required packages...
echo This may take 5-10 minutes (downloading ~2GB)...
echo.

python -m pip install --upgrade pip
pip install -r requirements.txt

if %errorlevel% neq 0 (
    echo.
    echo [ERROR] Installation failed!
    pause
    exit /b 1
)

echo.
echo [OK] All packages installed!
echo.

REM Create folders
echo Creating necessary folders...
if not exist uploads mkdir uploads
if not exist output mkdir output
if not exist templates mkdir templates
if not exist static mkdir static
echo [OK] Folders ready
echo.

REM Run test
echo Running system check...
echo.
python test_setup.py
echo.

echo ========================================
echo   Setup Complete!
echo ========================================
echo.
echo To start the application:
echo   1. Activate virtual environment: venv\Scripts\activate.bat
echo   2. Run: python app.py
echo   3. Open browser: http://localhost:5000
echo.

pause
